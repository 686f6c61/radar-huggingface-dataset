# HangGlidersRule/Darkstar-JEV-27B-Decision-QAD-ModelOpt-W4A4-NVFP4

## Resumen

Darkstar-JEV-27B-Decision-QAD-ModelOpt-W4A4-NVFP4 es una compilación cuantizada del modelo de decisión JEV-27B (System 1), derivado a su vez de Qwen/Qwen3.8-27B mediante la fusión de un adaptador LoRA de rango 32. Lo publica el usuario HangGlidersRule dentro del proyecto Darkstar/model-forge. No es un modelo generativo de propósito general: devuelve decisiones tipadas como probabilidades calibradas a partir de una única pasada forward con lectura de un solo token.

La relevancia de esta versión es la velocidad. Todos los lineales del modelo de lenguaje, excepto `lm_head`, se ejecutan en NVFP4 W4A4 (pesos y activaciones FP4 E2M1, grupo 16, escalas de bloque FP8 E4M3), lo que reduce la latencia p50 entre un 15 % y un 32 % frente a la compilación mixta de la misma familia: 64 ms frente a 94 ms en prompts de ~314 tokens y 210 ms frente a 250 ms en prompts de ~3,8k tokens a 600 W.

El checkpoint pesa 20,6 GB y contiene 15.193.246.960 parámetros reales según safetensors (el nombre comercial "27B" no coincide con el recuento del fichero). Está pensado para servirse en vLLM sobre hardware Blackwell (SM120) y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: atención completa + atención lineal (Gated DeltaNet), con torre de visión y cabecera MTP; derivado de Qwen3.8-27B |
| Parametros totales | 15.193.246.960 (según safetensors) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible (los prompts de evaluación llegan a ~3,8k tokens) |
| Tipos de cuantizacion | NVFP4 W4A4 (FP4 E2M1, grupo 16, escalas de bloque FP8 E4M3) en 192 lineales MLP, 64 proyecciones de self-attention y 144 proyecciones de atención lineal; BF16 en `lm_head`, embeddings, norms, `in_proj_a`/`in_proj_b`, `conv1d`, torre de visión y MTP; KV cache en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estándar de ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) con el adaptador LoRA `adapter_vllm` de JEV-27B (revisión `14b425269ed24452e0a5ad5a8f3e51d139647a88`) fusionado. El adaptador es de rango 32, alpha 64 y 401 pares; el par correspondiente a `lm_head` constituye la cabecera de decisión. La fusión se calcula como `W + 2·(B·A)` en FP32 con un único redondeo a BF16, y se verificó que coincide exactamente con `merge_and_unload` de PEFT (diferencia absoluta máxima 0.0). La torre de visión y la cabecera MTP se copian sin cambios del modelo base.

La cuantización se realizó con NVIDIA ModelOpt `0.48.0rc1`. Las escalas estáticas de pesos provienen de Local-Hessian con barrido de escalas FP8; las activaciones son dinámicas. La calibración usó 512 muestras: 256 prompts de decisión de `SargeDev/jev-distill-corpus-v3` y 256 muestras de chat de `nvidia/Nemotron-SFT-Instruction-Following-Chat-v2`. La destilación consciente de cuantización (QAD) entrenó únicamente las escalas de bloque NVFP4 de pesos, con todo lo demás congelado, usando la pérdida de logits de NVIDIA (KL sobre el vocabulario completo entre el profesor BF16 y el estudiante NVFP4). Se emplearon AdamW con lr 1e-4, 596 pasos de ~16k tokens de prompt (9,8M tokens, 5,8 h en una RTX PRO 6000) y se eligió el paso 500 por menor KL de validación (de 0,0245 a 0,0222). El resultado modificó el 23,6 % de las 1,52B escalas de bloque FP8; los 1.588 tensores no entrenados son idénticos byte a byte al punto de partida.

## Capacidades

- Emisión de decisiones tipadas como probabilidades calibradas en una sola pasada forward con lectura de un token: `noul` (sí/no), `choice` (hasta 16 opciones nativas) y `score` (0 a 5).
- Clasificación de texto (pipeline declarado: text-classification).
- Modo de decisión System 1 con thinking desactivado y pasada única.
- Conserva la torre de visión del modelo base (no cuantizada), aunque no se documentan evaluaciones de visión para este checkpoint.
- Conserva la cabecera MTP del modelo base.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Generación de texto libre (System 2): la model card indica explícitamente que la fusión del LoRA de `lm_head` en el backbone altera la generación de texto y que su calidad no se ha medido ni se reclama.

## Casos de uso

- Enrutamiento y clasificación de intenciones en producción: el modelo devuelve `choice` entre hasta 16 opciones nativas con probabilidad calibrada, lo que permite umbrales de confianza y fallback ante baja certeza en un solo paso forward.
- Verificación binaria de respuestas o documentos: la salida `noul` sirve para validar si un texto cumple una condición, integrándose como guardarraíl en pipelines previos a la respuesta final.
- Puntuación de calidad o relevancia: la salida `score` de 0 a 5 permite ordenar candidatos (respuestas, fragmentos recuperados en RAG) con una escala discreta calibrada.
- Puerta de decisión de baja latencia en agentes: con p50 de 64 ms en prompts de ~314 tokens y 210 ms en ~3,8k tokens a 600 W, encaja como primer filtro antes de invocar un modelo generativo mayor.
- Moderación y filtrado en línea: al ser una decisión de una sola pasada con contexto de varios miles de tokens, puede clasificar conversaciones completas en tiempo real sin coste de decodificación autoregresiva.
- Clasificación sobre entradas multimodales: la torre de visión se mantiene en BF16, por lo que el checkpoint conserva la ruta de entrada de imagen del modelo base para tareas de decisión sobre capturas o documentos escaneados (sin métricas publicadas para este uso).

## Benchmarks y rendimiento

| Metrica | Este checkpoint | Compilación mixta (Mixed-FP8) |
|---|---|---|
| Latencia p50, prompt ~314 tokens, 600 W | 64 ms | 94 ms |
| Latencia p50, prompt ~3,8k tokens, 600 W | 210 ms | 250 ms |
| Latencia p50, prompt ~314 tokens, 450 W | 78 ms | 100 ms |
| Latencia p50, prompt ~3,8k tokens, 450 W | 253 ms | 302 ms |
| KL al profesor en test | +2,0 % relativo | referencia |
| KL al profesor fuera de distribución | +17 % relativo | referencia |
| Acuerdo top-1 en distribución | dentro de 0,15 pt | referencia |
| Acuerdo top-1 fuera de distribución | dentro de 0,5 pt | referencia |

La evaluación se realizó en una RTX PRO 6000 Blackwell (SM120) con vLLM `v0.32.0` y el script `serve_decide.py`, sobre las 29.955 filas de `test_set_30k` de `SargeDev/jev-distill-corpus-v3`. No se publican resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,6 GB en safetensors; en inferencia hay que sumar la KV cache en BF16, cuyo tamaño depende de la longitud de contexto y del número de secuencias concurrentes.
- GPU recomendadas: RTX PRO 6000 Blackwell (SM120) es la plataforma de referencia medida; el formato NVFP4 W4A4 requiere soporte de FP4 nativo, por lo que no es viable en GPUs anteriores a Blackwell sin emulación.
- GPU de consumo: no disponible; no se documenta funcionamiento en RTX 4090 u otras GPUs consumer.
- Despliegue: vLLM (versión validada `v0.32.0`) con el lector System 1 `serve_decide.py`. No se mencionan llama.cpp, Ollama ni TGI, y el formato NVFP4 de ModelOpt no es directamente compatible con ellos.
- Latencia: p50 de 64 a 253 ms según longitud de prompt y potencia (600 W frente a 450 W), con una sola petición simultánea. Throughput con concurrencia: no disponible.
- Entrenamiento de las escalas QAD: 5,8 h en una única RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Latencia p50 (~314 tok / ~3,8k tok, 600 W) | Licencia |
|---|---|---|---|---|
| Este checkpoint (Darkstar-JEV-27B-Decision QAD NVFP4) | 15,19B | NVFP4 W4A4 con QAD | 64 ms / 210 ms | Apache 2.0 |
| Darkstar-JEV-27B-Decision-ModelOpt-W4A4-NVFP4-Mixed-FP8 | no disponible | Mixta FP8/NVFP4 | 94 ms / 250 ms | Apache 2.0 |
| Qwen/Qwen3.8-27B (base) | no disponible en la información | BF16 | no disponible | no disponible en la información |

La compilación mixta es la alternativa directa de la misma familia: más fiel al profesor (KL un 2,0 % menor en test y un 17 % menor fuera de distribución) a costa de mayor latencia. No se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no supera el umbral de no inferioridad congelado de la familia; se publicó por decisión del propietario con una tolerancia más laxa a cambio de velocidad.
- Solo está construido y medido para decisiones System 1. La generación de texto libre (System 2) se ve alterada por la fusión del LoRA de `lm_head` y su calidad no se ha medido ni se reclama.
- Mayor deriva respecto al profesor fuera de distribución: KL un 17 % superior al de la compilación mixta, con acuerdo top-1 de 0,5 pt.
- Requiere hardware Blackwell para aprovechar NVFP4; no hay datos de funcionamiento en GPUs consumer ni en plataformas sin soporte FP4.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática; al ser un modelo de clasificación, el riesgo se traslada a decisiones mal calibradas en dominios alejados de los datos de calibración y destilación.
- Las latencias publicadas corresponden a una sola petición simultánea; no se documenta comportamiento bajo concurrencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador de origen deben verificarse por separado si se redistribuye.

## Enlaces

- [Hugging Face: HangGlidersRule/Darkstar-JEV-27B-Decision-QAD-ModelOpt-W4A4-NVFP4](https://huggingface.co/HangGlidersRule/Darkstar-JEV-27B-Decision-QAD-ModelOpt-W4A4-NVFP4)
- [Compilación mixta: Darkstar-JEV-27B-Decision-ModelOpt-W4A4-NVFP4-Mixed-FP8](https://huggingface.co/HangGlidersRule/Darkstar-JEV-27B-Decision-ModelOpt-W4A4-NVFP4-Mixed-FP8)
- [Modelo base: Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Adaptador de origen: autotrust/JEV-27B](https://huggingface.co/autotrust/JEV-27B)
- [Source card](https://github.com/HangGlidersRule/model-forge/blob/main/models/jev-27b/model-card/decision-qad-nvfp4.md)
- [Family record](https://github.com/HangGlidersRule/model-forge/blob/main/models/jev-27b/README.md)
- [Build recipe](https://github.com/HangGlidersRule/model-forge/blob/main/recipes/jev-27b/darkstar-jev-27b-decision-qad-modelopt-w4a4-nvfp4.yaml)
- [QAD results](https://github.com/HangGlidersRule/model-forge/blob/main/models/jev-27b/results/qad-gate-summary.json)
- [Campaign issue](https://github.com/HangGlidersRule/model-forge/issues/20)
