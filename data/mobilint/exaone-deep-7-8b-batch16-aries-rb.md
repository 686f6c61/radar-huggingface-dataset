# mobilint/EXAONE-Deep-7.8B-Batch16-aries-rb

## Resumen
EXAONE-Deep-7.8B-Batch16-aries-rb es una compilación del modelo LGAI-EXAONE/EXAONE-Deep-7.8B de LG AI Research preparada por mobilint para su acelerador NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: pesos cuantizados a 4 y 8 bits, configurados para una celda de ejecución concreta con batch 16 y ventana de secuencia de 1024 tokens. Resuelve el problema de ejecutar un modelo de razonamiento de 7.8B en hardware específico de NPU con precisión reducida y rendimiento controlado.

El repositorio incluye el binario compilado `decoder.mxq` (4,06 GB) junto con `model.safetensors` (1,68 GB), el tokenizador y un manifiesto de runtime. La evaluación publicada solo cubre MMLU 5-shot, con una retención del 96,82% frente al modelo en coma flotante. Es relevante para equipos que despliegan modelos de razonamiento en NPU con `transformers-mblt` o `vllm-mblt`, no para uso genérico con GPUs estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de EXAONE-Deep-7.8B; el repositorio es una compilación NPU) |
| Parametros totales | 419.430.400 (metadatos de pesos del Hub; el nombre del modelo indica 7.8B, dato no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens de caché máxima; longitud máxima de secuencia de 1024 (configuración NPU) |
| Tipos de cuantizacion | Pesos: 4 bits (ffn.down, ffn.gate, ffn.up, head, key, output, query) y 8 bits (router, value); activaciones de 8 o 16 bits según proyección |
| Idiomas soportados | no disponible |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (`other`) |
| Formato de pesos | safetensors, MXQ compilado (`decoder.mxq`), JSON de configuración |

## Arquitectura y entrenamiento
El artefacto es una compilación para NPU aries-rb de EXAONE-Deep-7.8B. La variante compilada es `llm-b16-s1024-c4k-cut3-global8`, ejecutada con el esquema de inferencia `global8`. La configuración fija `maxSequenceLength` a 1024, `maxCacheLength` a 4096, `maxCoreDataLength` a 256 y una longitud de prefilling en caché de [1024, 2048, 3072]. El batch de runtime es 16. Las capas operan en modos de núcleo mixtos, por lo que `core_mode` debe dejarse en `auto`, con un tamaño de trozo de prefill de 256 por modo.

La cuantización es heterogénea por proyección: la mayoría de las proyecciones usan 4 bits en peso con activación de 16 bits; las proyecciones de atención `query`, `key`, `head` y las de valor/router usan 8 bits. No hay anulaciones de ancho de bit por capa. El proceso de calibración usó el dataset `mobilint/EXAONE-Deep-7.8B_CalibrationDataset`. La model card no describe datos de entrenamiento, composición del dataset ni si el modelo original recibió RLHF o DPO; esa información debería consultarse en el repositorio upstream de LGAI-EXAONE.

## Capacidades
- Generación de texto conversacional, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento profundo, heredado del modelo base EXAONE-Deep-7.8B (etiquetas think mencionadas en la literatura del modelo base; no se detallan en la model card).
- Ejecución en lotes de hasta 16 peticiones simultáneas en NPU aries-rb.
- Modos de núcleo mixtos configurables mediante `core_mode`.
- Cuantización con retención de precisión del 96,82% en MMLU frente al modelo flotante.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling o function calling: no disponible.

## Casos de uso
- Inferencia por lotes en NPU aries-rb: el repositorio está compilado específicamente para ese acelerador, con batch 16 y caché de 4K, por lo que es el artefacto indicado cuando el despliegue se hace sobre esa familia de NPU.
- Servicio de chat con ventana de 1024 tokens: adecuado para diálogos cortos y tareas de razonamiento acotadas en secuencia, donde la ventana limitada no penaliza.
- Evaluación de cuantización extremo a extremo: útil para medir la degradación de precisión (17,03% de pérdida absoluta en MMLU) antes de decidir si el modelo cumple el umbral de calidad de producción.
- Investigación comparativa NPU frente a GPU en LLM de 7B: permite contrastar throughput y precisión en el mismo protocolo de evaluación.
- Despliegue en entornos con restricciones de consumo eléctrico: la ejecución en NPU a 4 y 8 bits reduce el consumo frente a inferencia en FP16 en GPU.
- Prototipado con `transformers-mblt` o `vllm-mblt`: el repositorio documenta ambos clientes y la configuración exacta para reproducir la evaluación publicada.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | mmlu_validation/validation/all-1531 | 1531 | Acc | 0.5173 | 0.5343 | 96,82% |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Mobilint aries-rb (requerido; no es un checkpoint ejecutable en GPU o CPU genérica sin la compilación correspondiente).
- Tamaño de peso cargado: 26,5 GB en el repositorio; `decoder.mxq` ocupa 4,06 GB y `model.safetensors` 1,68 GB.
- Memoria adicional para el batch de 16 y la caché de 4096 tokens: no disponible.
- GPU recomendadas: no aplica; el artefacto está compilado para NPU aries-rb.
- Opciones de despliegue: `transformers-mblt` 0.8.0 y `vllm-mblt` 0.11.0 (ambos documentados en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware |
|---|---|---|---|---|
| mobilint/EXAONE-Deep-7.8B-Batch16-aries-rb | 7.8B (nombre; 419.430.400 en metadatos) | 1024 secuencia / 4096 caché | EXAONE 1.1 NC | NPU aries-rb |
| LGAI-EXAONE/EXAONE-Deep-7.8B | 7.8B | no disponible | EXAONE 1.1 NC | GPU/CPU |
| Otros modelos cuantizados de 7-8B (p.ej. Llama 3.1 8B GGUF) | 8B | 8K-128K | Llama 3.1 | GPU/CPU |

La diferencia clave es que este repositorio no es un cuantizado genérico tipo GGUF o AWQ, sino un artefacto de compilación cerrado para un acelerador concreto. El modelo base (EXAONE-Deep-7.8B) y su variante cuantizada para GPU no están detallados en la información disponible. Modelos comparables de la misma categoría (7-8B razonadores) no están suficientemente documentados aquí; indicar "no disponible" para sus métricas de benchmarks.

## Limitaciones y advertencias
- Licencia EXAONE AI Model License Agreement 1.1 - NC: uso comercial restringido. El repositorio no otorga derechos adicionales sobre los del acuerdo upstream.
- Pérdida de precisión: la cuantización reduce MMLU de 0.5343 a 0.5173 (retención 96,82%); para tareas sensibles a precisión esto puede ser insuficiente.
- Ventana de secuencia limitada a 1024 tokens: documentos largos o conversaciones extensas no caben en una sola pasada.
- Dependencia total de hardware NPU aries-rb y de las librerías `transformers-mblt` y `vllm-mblt`: no es portable a GPU sin recompilación.
- Requiere `trust_remote_code=True` y carga código personalizado (`custom_code`), lo que implica auditar el código remoto antes de ejecutarlo.
- Idiomas soportados no documentados en el repositorio.
- Riesgo de alucinación y sesgos: no evaluados en la model card; el modelo base de LG no tiene detalle en esta información.
- Metadata de parámetros totales (419.430.400) inconsistente con el nombre (7.8B): verificar antes de dimensionar la infraestructura.

## Enlaces
- Hugging Face: https://huggingface.co/mobilint/EXAONE-Deep-7.8B-Batch16-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B
- Checkpoint fijado: `LGAI-EXAONE/EXAONE-Deep-7.8B@8a120673fc7309b55be2175a2e61f9a0839e4f61`
- Licencia: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B/blob/8a120673fc7309b55be2175a2e61f9a0839e4f61/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-Deep-7.8B_CalibrationDataset/tree/78747be341f729725260d63d39b3683bc7de205e
