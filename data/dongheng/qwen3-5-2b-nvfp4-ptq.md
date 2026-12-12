# dongheng/Qwen3.5-2B-NVFP4-PTQ

## Resumen

Qwen3.5-2B-NVFP4-PTQ es una cuantizacion post-entrenamiento (PTQ) del modelo multimodal Qwen/Qwen3.5-2B, desarrollada por el usuario dongheng. El checkpoint reduce el coste de memoria del modelo original mediante una combinacion de NVFP4 (pesos de 4 bits en formato E2M1 con escalas E4M3 por bloque de 16 pesos) en las capas MLP y el `lm_head`, y FP8 (W8A8) en las capas de atencion. El objetivo es servir el modelo con un footprint notablemente menor manteniendo un comportamiento razonablemente cercano al original en BF16.

El modelo base Qwen3.5-2B es un transformer multimodal (image-text-to-text) de aproximadamente 2.780 millones de parametros con arquitectura hibrida: combina atencion completa con atencion lineal Gated DeltaNet en la mayoria de capas, e incorpora una torre de vision y una cabeza MTP (multi-token prediction). Esta cuantizacion conserva las partes sensibles en BF16 (embeddings, normas, proyecciones de la atencion lineal como `in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`, torre de vision y cabeza MTP) y solo cuantiza las partes de mayor peso parametrico.

La relevancia de este checkpoint es practica: permite desplegar un modelo de 2B con vision en GPUs con tensor cores FP4 (o mediante el kernel Marlin W4A16 en GPUs sin soporte nativo FP4) reduciendo el uso de VRAM, a costa de una perdida de calidad medible y documentada por el autor (por ejemplo, −14,5 puntos en MATH-500 y −15,4 en AIME25 frente al BF16). Es una pieza util para experimentacion con cuantizacion NVFP4 en vLLM, no un sustituto sin reservas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal (atencion completa + atencion lineal Gated DeltaNet), con torre de vision y cabeza MTP; cuantizacion NVFP4/FP8 |
| Parametros totales | 2.782.629.184 (~2,78 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (MLP y `lm_head`), FP8 W8A8 (atencion completa y atencion lineal), KV cache FP8 E4M3; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen3.5-2B) |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido: 6 capas de atencion completa y 18 capas de atencion lineal Gated DeltaNet, segun el desglose de modulos cuantizados de la model card (24 capas MLP en total). Incorpora una torre de vision (pipeline image-text-to-text) y una cabeza MTP para prediccion multi-token. Esta cuantizacion no entrena ni recalibra pesos con GPTQ/AWQ: usa NVIDIA Model Optimizer 0.48.0 con la receta `model_type/qwen3_5/ptq/w4a16_nvfp4_mse-fp8_attn-kv_fp8_cast`, el mismo esquema que `nvidia/Qwen3.6-27B-NVFP4`.

La calibracion se realizo con 512 secuencias de 512 tokens de WikiText-2 (raw train), que solo fijan las escalas de activacion FP8; las escalas de bloque NVFP4 se eligen por busqueda MSE sobre valores E4M3 a partir de los pesos. Los grupos FP8 que vLLM fusiona (`q/k/v_proj`; `in_proj_qkv` + `in_proj_z`) comparten una unica escala de peso FP8 por grupo para que vLLM sirva exactamente el modelo cuantizado. Los modulos cuantizados suman: 906M en MLP, 509M en `lm_head`, 88M en atencion completa y 377M en atencion lineal; quedan en BF16 510M (embeddings, `in_proj_a/b`, `conv1d`, normas, `A_log`, `dt_bias`) y ~390M (torre de vision y cabeza MTP).

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (la model card evalua con thinking mode).
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de vision conservada en BF16.
- Razonamiento matematico (evaluado en MATH-500 y AIME25) y respuesta a preguntas de conocimiento cientifico (GPQA-Diamond).
- Seguimiento de instrucciones con formato estricto (evaluado en IFEval prompt strict).
- Prediccion multi-token mediante la cabeza MTP del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con cuantizacion NVFP4 en vLLM: sirve como referencia para medir el impacto de NVFP4 W4A16 + FP8 en un modelo de 2B, comparando contra el BF16 original con las metricas ya publicadas (MATH-500, AIME25, GPQA-Diamond, IFEval).
- Despliegue en GPUs con tensor cores FP4: al reducir el peso de MLP y `lm_head` a 4 bits, permite servir el modelo en GPUs de gama media con menos VRAM que la version BF16, manteniendo la torre de vision en BF16.
- Prototipado de asistentes multimodales de bajo coste: el pipeline image-text-to-text permite procesar imagenes y texto en un solo modelo de ~2,8B, adecuado para demos y entornos de desarrollo.
- Evaluacion de pipelines de cuantizacion con Model Optimizer: el repositorio de especificacion (github.com/UAACC/qwen3.5-2b-nvfp4-ptq-spec) documenta cada modulo y escala, lo que facilita reproducir o adaptar la receta a otros modelos.
- Base para QAD/QAT: los checkpoints `Qwen3.5-2B-NVFP4-QAD` y `Qwen3.5-2B-NVFP4-QAT` parten de este layout y escalas, por lo que este checkpoint sirve como punto de partida para experimentos de destilacion o entrenamiento consciente de cuantizacion.
- Razonamiento y matematicas en entornos con restricciones de memoria: aunque la calidad cae frente al BF16 (MATH-500 de 64,0 a 49,5), sigue siendo util para tareas de razonamiento no criticas donde el ahorro de VRAM prima sobre la precision.

## Benchmarks y rendimiento

Resultados medidos por el autor en modo thinking (T 1.0, top_p 0.95, top_k 20, presence penalty 1.5; limite de 32.768 tokens, 65.536 en AIME25), diferencias emparejadas por pregunta con IC del 95%:

| Benchmark | BF16 original | Este checkpoint | Diferencia |
|---|---|---|---|
| MATH-500 | 64,0 | 49,5 | −14,5 ± 2,3 |
| AIME25 | 26,9 | 11,5 | −15,4 ± 8,5 |
| GPQA-Diamond | 60,5 | 53,7 | −6,8 ± 3,0 |
| IFEval (prompt strict) | 79,7 | 76,4 | −3,3 ± 2,0 |

Divergencia KL respecto al modelo BF16 sobre 128 respuestas GSM8K generadas por el propio modelo: 0,0223 (ambos servidos en vLLM).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,1 GB en safetensors, lo que da una cota inferior del peso en disco. La VRAM real dependera de la longitud de contexto y del KV cache (FP8 E4M3 en las 6 capas de atencion completa).
- GPU recomendadas: el autor probo con vLLM 0.32 en una NVIDIA L40S. En GPUs sin tensor cores FP4, vLLM ejecuta las capas NVFP4 con el kernel Marlin W4A16 y las FP8 con CUTLASS FP8.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; el tamano del checkpoint (3,1 GB) sugiere que podria caber en GPUs de consumo con suficiente VRAM, pero no hay datos de prueba publicados.
- Opciones de despliegue: vLLM (probado), con `kv_cache_dtype="fp8"`, `attention_backend=TRITON_ATTN` y `language_model_only=True`. Soporte en llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Calidad (MATH-500) |
|---|---|---|---|---|---|
| Qwen3.5-2B-NVFP4-PTQ | ~2,78 B | no disponible | NVFP4 + FP8 | Apache-2.0 | 49,5 |
| Qwen3.5-2B (BF16 original) | ~2,78 B | no disponible | BF16 | Apache-2.0 | 64,0 |
| Qwen3.5-2B-NVFP4-QAD | ~2,78 B | no disponible | NVFP4 + FP8 | Apache-2.0 | no disponible |
| Qwen3.5-2B-NVFP4-QAT | ~2,78 B | no disponible | NVFP4 + FP8 | Apache-2.0 | no disponible |

Los checkpoints QAD y QAT, entrenados desde este mismo, conservan el layout y las escalas y solo modifican pesos; no se han publicado sus metricas en la informacion disponible.

## Limitaciones y advertencias

- Perdida de calidad significativa frente al BF16: −14,5 puntos en MATH-500, −15,4 en AIME25, −6,8 en GPQA-Diamond y −3,3 en IFEval. En tareas de razonamiento matematico la degradacion es sustancial.
- La calibracion se hizo solo con WikiText-2 (512 × 512 tokens), lo que puede no representar bien dominios especializados (codigo, matematicas, multimodal).
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no documentado de forma especifica; aplican los riesgos generales del modelo base.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0, heredada del modelo base; el uso comercial esta permitido bajo los terminos de dicha licencia, que se incluye en el repositorio.
- Requiere vLLM 0.32 o compatible con soporte de NVFP4 y FP8; en GPUs sin tensor cores FP4 se usa el kernel Marlin, con posibles diferencias de rendimiento no documentadas.
- El modelo tiene solo 46 descargas y 0 likes, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dongheng/Qwen3.5-2B-NVFP4-PTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Especificacion y script de cuantizacion: https://github.com/UAACC/qwen3.5-2b-nvfp4-ptq-spec
- Checkpoint QAD: https://huggingface.co/dongheng/Qwen3.5-2B-NVFP4-QAD
- Checkpoint QAT: https://huggingface.co/dongheng/Qwen3.5-2B-NVFP4-QAT
- Esquema de referencia: https://huggingface.co/nvidia/Qwen3.6-27B-NVFP4
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
