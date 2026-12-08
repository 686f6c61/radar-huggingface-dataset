# HangGlidersRule/Darkstar-JEV-27B-Decision-ModelOpt-W4A4-NVFP4-Mixed-FP8

## Resumen

Darkstar-JEV-27B-Decision-ModelOpt-W4A4-NVFP4-Mixed-FP8 es un checkpoint cuantizado del modelo de decisión System 1 de `autotrust/JEV-27B`, construido fusionando un adaptador LoRA sobre `Qwen/Qwen3.8-27B` y posteriormente comprimido con NVIDIA ModelOpt. El modelo no genera texto libre: devuelve decisiones tipadas (`noul` sí/no, `choice` con hasta 16 opciones nativas y `score` de 0 a 5) como probabilidades calibradas en un único forward pass con lectura de un token. Lo publica el usuario HangGlidersRule dentro del proyecto model-forge, con licencia Apache 2.0.

La relevancia de esta ficha es doble. Por un lado, ilustra una técnica de despliegue concreta: cuantización mixta NVFP4 W4A4 en las capas MLP del modelo de lenguaje y FP8 W8A8 en las proyecciones de atención, manteniendo BF16 en `lm_head`, embeddings, normas, torre de visión y cabeza MTP. Por otro, documenta una metodología de evaluación poco habitual, con KL contra distribuciones maestras, intervalos de confianza por bootstrap emparejado y comparación explícita contra el baseline desplegado.

El nombre comercial menciona 27B, pero el recuento real de parámetros en safetensors es de 18.800.348.400 (unos 18,8 mil millones), con un repositorio de 23,8 GB. El modelo base declarado es Qwen3.8-27B, una arquitectura híbrida con atención lineal Gated DeltaNet, torre de visión y cabeza de predicción multi-token (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa y atención lineal Gated DeltaNet, torre de visión y cabeza MTP (derivado de Qwen3.8-27B) |
| Parametros totales | 18.800.348.400 (según safetensors) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | NVFP4 W4A4 (FP4 E2M1, grupo 16, escalas de bloque FP8 E4M3) en 192 lineales MLP; FP8 W8A8 en 64 proyecciones de self-attention y 144 de atención lineal; BF16 en `lm_head`, embeddings, normas, `in_proj_a`/`in_proj_b`, `conv1d`, torre de visión y MTP; KV cache en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización NVIDIA ModelOpt) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B: un transformer híbrido que combina capas de atención completa con capas de atención lineal basadas en Gated DeltaNet, más una torre de visión y una cabeza MTP. Sobre esa base se aplica un adaptador LoRA de rango 32 y alpha 64 con 401 pares que cubren atención, atención lineal, MLP y `lm_head`; el par sobre `lm_head` constituye la cabeza de decisión. La fusión se realiza como `W + 2·(B·A)` en FP32 con un único redondeo a BF16, y el autor verifica que coincide exactamente con `merge_and_unload` de PEFT (diferencia máxima absoluta 0.0 sobre 26 tensores fusionados).

La cuantización emplea ModelOpt 0.48.0rc1 con la receta de NVIDIA para Qwen3.8-27B (`nvfp4_w4a4_mlp_fp8_attn_local_hessian`), con un cambio: `lm_head` se mantiene en BF16 porque tras la fusión aloja la cabeza de decisión, mientras que en la receta original de NVIDIA va en NVFP4. La calibración usa 512 muestras por capas con semilla 1234: 256 prompts de decisión del split de calibración de `SargeDev/jev-distill-corpus-v3` y 256 muestras de chat de `nvidia/Nemotron-SFT-Instruction-Following-Chat-v2`. Se compararon dos builds: el layout mixto de NVIDIA (KL 0.0203, 69,5 filas/s) y una variante con todas las lineales en NVFP4 W4A4 (98,5 filas/s pero KL 0.0220, peor que el baseline desplegado), que fue rechazada.

## Capacidades

- Clasificación y decisión tipada: devuelve `noul` (sí/no), `choice` (hasta 16 opciones nativas) y `score` (0 a 5) como probabilidades calibradas.
- Lectura de decisión en un solo token: una única pasada forward con `serve_decide.py` y modo thinking desactivado.
- Procesamiento de prompts largos: la evaluación incluye prompts de hasta aproximadamente 3.790 tokens.
- Soporte de visión heredado de la torre del modelo base, copiada sin cambios del backbone.
- Capacidad de generación de texto (System 2) presente en los pesos, pero explícitamente no medida ni reivindicada por el autor.
- Integración con vLLM mediante el endpoint `/v1/decide`.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de peticiones en pipelines de atención al cliente: el modelo puede clasificar cada consulta entrante en una de hasta 16 categorías nativas con probabilidad calibrada, lo que permite umbrales de confianza y derivación a agentes humanos cuando la probabilidad cae por debajo de un valor configurable.
- Moderación y filtrado binario: la salida `noul` con AUROC de 0,9954 sobre el conjunto de evaluación lo hace adecuado para decisiones sí/no de alta precisión donde se necesita una puntuación probabilística, no una etiqueta dura.
- Puntuación de calidad o riesgo en pipelines de datos: la salida `score` de 0 a 5 con MAE de 0,104 permite ordenar documentos, respuestas o candidatos sin generar texto explicativo.
- Gate de decisión en sistemas de agentes: al responder en una sola pasada con latencias p50 de 80 ms en prompts cortos, puede colocarse delante de un modelo generativo grande para decidir si merece la pena invocarlo.
- Clasificación de documentos largos: con prompts de aproximadamente 3.790 tokens y latencia p95 de 330 ms, es viable para triaje de contratos, informes o tickets extensos en lote.
- Evaluación de políticas de decisión en producción: la calibración explícita contra distribuciones maestras y la reproducibilidad del proceso de fusión y cuantización permiten usarlo como referencia en experimentos A/B de enrutamiento.
- Despliegue en infraestructura Blackwell: el formato NVFP4/FP8 está pensado para GPUs SM120, lo que encaja en clústeres con RTX PRO 6000 Blackwell o hardware equivalente para servir decisiones a escala.

## Benchmarks y rendimiento

Evaluación sobre las 29.955 filas de `test_set_30k` de `SargeDev/jev-distill-corpus-v3`, en RTX PRO 6000 Blackwell (SM120) con vLLM v0.32.0. Referencia BF16: Qwen3.8-27B BF16 más el LoRA JEV sin fusionar. Baseline desplegado: `nvidia/Qwen3.8-27B-NVFP4` con el mismo LoRA remapeado.

| Metrica | Valor | Base de calculo |
|---|---|---|
| KL contra el maestro | 0,0203 (referencia BF16 0,0186; baseline desplegado 0,0207) | media sobre 29.955 filas |
| Delta de KL frente al baseline desplegado | −0,00039 (IC 95% −0,00054 a −0,00024) | bootstrap emparejado, 2.000 remuestreos |
| Top-1 frente al maestro | 0,9219 (BF16 0,9270; baseline 0,9200) | 27.324 filas con argmax único |
| Déficit de Top-1 frente al baseline | −0,19 pt (IC 95% −0,41 a +0,02) | bootstrap emparejado |
| Top-1 en `choice` / AUROC en sí-no / MAE en `score` | 0,9050 / 0,9954 / 0,104 | por tipo de decisión |
| Acuerdo con la referencia BF16 | 0,940 (baseline desplegado 0,943) | los cambios de decisión son casi empates (margen top-2 mediano 0,011) |
| Throughput | 69,5 filas/s (baseline 50,1; BF16 45,3) | 16 peticiones concurrentes a `/v1/decide` |
| Latencia p50 / p95 con c=1, prompt corto (~314 tokens) | 80 / 89 ms (baseline 107 / 126) | medición directa |
| Latencia p50 / p95 con c=1, prompt largo (~3.790 tokens) | 270 / 330 ms (baseline 365 / 441) | prompts largos por concatenación sembrada |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 23,8 GB, por lo que se necesita al menos ese margen más el KV cache en BF16 y los buffers de activación; una GPU de 32 GB es el mínimo práctico y 48 GB o más da holgura.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120), que es el hardware de la evaluación; el formato NVFP4 requiere soporte de FP4 nativo, por lo que las GPU anteriores a Blackwell no pueden ejecutar la ruta W4A4 tal cual.
- Cabe en GPU de consumo: no disponible con certeza para el formato NVFP4; en GPUs consumer sin FP4 nativo habría que recurrir a de-cuantización o a otra build.
- Opciones de despliegue: vLLM v0.32.0 con el shim `serve_decide.py` y el endpoint `/v1/decide`; el autor no documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: 69,5 filas/s con 16 peticiones concurrentes; p50 de 80 ms y p95 de 89 ms en prompts cortos, y p50 de 270 ms y p95 de 330 ms en prompts largos con concurrencia 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Darkstar-JEV-27B-Decision (esta ficha) | 18,8 B | no disponible | NVFP4 W4A4 + FP8 W8A8 mixto | Apache 2.0 | KL 0,0203; 69,5 filas/s; solo decisiones |
| Qwen3.8-27B BF16 + LoRA JEV | no disponible | no disponible | BF16 | Apache 2.0 (base) | Referencia de calidad: KL 0,0186; 45,3 filas/s |
| nvidia/Qwen3.8-27B-NVFP4 + LoRA remapeado | no disponible | no disponible | NVFP4 | Apache 2.0 (base) | Baseline desplegado: KL 0,0207; 50,1 filas/s |
| Build B (variante rechazada) | 18,8 B | no disponible | NVFP4 W4A4 en todas las lineales | Apache 2.0 | 98,5 filas/s pero KL 0,0220, peor que el baseline |

## Limitaciones y advertencias

- El propio autor advierte de que fusionar el LoRA de `lm_head` en el backbone altera la generación de texto libre (System 2); la calidad generativa no está medida ni se reivindica.
- El modelo está construido y validado exclusivamente para decisiones System 1; usarlo como generador de texto es un uso fuera de lo documentado.
- El formato NVFP4 W4A4 depende de hardware Blackwell con soporte FP4 nativo; en GPUs anteriores el checkpoint no es directamente desplegable con la ruta prevista.
- El déficit de Top-1 frente al baseline desplegado es de −0,19 puntos, con un intervalo de confianza que roza el cero; el autor fija como criterio que el límite superior no supere 0,5 puntos, pero la diferencia no es estadísticamente concluyente en ese extremo.
- Los cambios de decisión respecto a la referencia BF16 (6% de filas) corresponden a casi empates, con un margen top-2 mediano de 0,011; en producción conviene aplicar umbrales de confianza en lugar de aceptar el argmax ciego.
- La longitud de contexto no se documenta en la información disponible, lo que impide planificar despliegues con prompts muy largos sin verificación previa.
- Los idiomas soportados no están declarados; la calibración usa corpus en inglés, por lo que el comportamiento multilingüe es desconocido.
- Riesgo de alucinación: al ser un clasificador con lectura de un token, el riesgo se traslada a calibración defectuosa fuera de la distribución de calibración, no a texto inventado.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y los corpus de calibración tienen sus propias condiciones que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/HangGlidersRule/Darkstar-JEV-27B-Decision-ModelOpt-W4A4-NVFP4-Mixed-FP8
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo de origen JEV-27B: https://huggingface.co/autotrust/JEV-27B
- Model card de origen: https://github.com/HangGlidersRule/model-forge/blob/main/models/jev-27b/model-card/decision-nvfp4.md
- Registro de la familia: https://github.com/HangGlidersRule/model-forge/blob/main/models/jev-27b/README.md
- Receta de construcción: https://github.com/HangGlidersRule/model-forge/blob/main/recipes/jev-27b/darkstar-jev-27b-decision-modelopt-w4a4-nvfp4-mixed-fp8.yaml
- Resultados del gate: https://github.com/HangGlidersRule/model-forge/blob/main/models/jev-27b/results/decision-gate-summary.json
- Issue de la campaña: https://github.com/HangGlidersRule/model-forge/issues/15
- Corpus de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Dataset de calibración de NVIDIA: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Instruction-Following-Chat-v2
