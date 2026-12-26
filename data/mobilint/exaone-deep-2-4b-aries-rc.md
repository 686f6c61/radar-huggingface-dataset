# mobilint/EXAONE-Deep-2.4B-aries-rc

## Resumen
EXAONE-Deep-2.4B-aries-rc es una compilación cuantizada del modelo LGAI-EXAONE/EXAONE-Deep-2.4B (LG AI Research), generada por Mobilint para ejecutarse sobre la NPU aries-rc con su runtime qb y el paquete transformers-mblt. Se distribuye como un artefacto listo para despliegue en hardware de Mobilint, no como un checkpoint genérico de PyTorch, e incluye el grafo compilado (`decoder.mxq`) junto con los pesos y el tokenizador.

El modelo base es un transformer causal de 2,4B de parámetros orientado a generación de texto y conversación, con un modo de razonamiento profundo que emplea etiquetas think. La versión publicada mantiene la arquitectura del original, pero fija límites propios de la compilación: longitud máxima de secuencia de 1024 tokens, caché de hasta 16384 y batch de runtime igual a 1.

Su relevancia es acotada pero específica: permite ejecutar un modelo de razonamiento de 2,4B en un acelerador propietario de bajo consumo sin recompilar, con anchos de bits heterogéneos (4 y 8 bits) por proyección. La licencia heredada (EXAONE AI Model License Agreement 1.1 - NC) restringe el uso comercial, por lo que el interés principal es de evaluación e integración en entornos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base LGAI-EXAONE/EXAONE-Deep-2.4B), compilado para NPU aries-rc |
| Parametros totales | 2.621.440.000 (~2,4B) según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima en la compilación (maxSequenceLength); caché de hasta 16384 (maxCacheLength) |
| Tipos de cuantizacion | Pesos de 4 y 8 bits según proyección; activaciones de 8 y 16 bits; sin sobrescritura por capa |
| Idiomas soportados | No disponible |
| Licencia | Other — EXAONE AI Model License Agreement 1.1 - NC |
| Formato de pesos | safetensors (`model.safetensors`) + artefacto compilado MXQ (`decoder.mxq`) |

Detalle de cuantización por proyección:

| Proyeccion | Bits de peso | Bits de activacion |
|---|---|---|
| ffn.down | 4 | 16 |
| ffn.gate | 4 | 16 |
| ffn.up | 4 | 16 |
| head | 4 | 8 |
| key | 4 | 8 |
| output | 4 | 16 |
| query | 4 | 8 |
| router | 8 | 8 |
| value | 8 | 8 |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer causal decoder-only del linaje EXAONE-Deep, de aproximadamente 2,4B de parámetros, tal como confirma el recuento de pesos del Hub. Mobilint no entrena el modelo: parte del checkpoint `LGAI-EXAONE/EXAONE-Deep-2.4B@69d80cdf4784e2c182854d83e9b2d02494626a3e` y lo cuantiza con la variante `aries-rc-all-nopair-rk`, esquema de inferencia `all` y soporte para tres modos de núcleo (`single`, `global4`, `global8`, con `global8` como valor por defecto). Los tamaños de chunk de prefill asociados son 128, 256 y 512 tokens respectivamente.

No se dispone en la información proporcionada de datos sobre corpus de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO; esos detalles pertenecen a la model card del modelo base de LG AI Research y no se reproducen aquí. Tampoco se documenta en esta información ninguna innovación técnica específica del modelo base, como decodificación especulativa o mecanismos de atención lineal.

Sí son propios de esta compilación los parámetros de despliegue: `maxSequenceLength` de 1024, `maxCacheLength` de 16384, `maxCoreDataLength` de 256 y batch de runtime fijado a 1. El repositorio incluye un proxy Python (`proxy_exaone.py`) y un manifiesto de runtime (`HF_RUNTIME_MANIFEST.json`) que el runtime qb consume al cargar el modelo.

## Capacidades
- Generación de texto y conversación multi-turno en tareas de razonamiento, siendo el modo Deep su rasgo distintivo mediante etiquetas think.
- Resolución de problemas matemáticos y de lógica a nivel de modelo pequeño, sujeto a las limitaciones de contexto de 1024 tokens impuestas por la compilación.
- Generación de código y explicación de código, presumiblemente heredada del modelo base, aunque sin benchmarks verificables en esta información.
- Capacidades multilingües: el modelo base las tiene, pero este repositorio no declara lista de idiomas; se marca como no disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el batch de runtime igual a 1 y la ventana de 1024 tokens limitan de hecho los flujos agénticos largos.
- Ejecución exclusiva en NPU Mobilint aries-rc con runtime qb y driver compatibles; no funciona en CPU ni en GPU convencionales.

## Casos de uso
- Evaluación de hardware Mobilint aries-rc: el repositorio sirve como referencia funcional para medir latencia, consumo y calidad de una NPU concreta antes de comprometer una integración de producción.
- Asistentes conversacionales de turno corto en dispositivos de borde: con 1024 tokens de secuencia base y la caché de 16384, encaja en diálogos de pocos intercambios donde prima el consumo energético sobre el tamaño de contexto.
- Tareas de razonamiento breve con modo think: clasificación compleja, resolución de problemas de aritmética o preguntas de opción múltiple que se benefician de un análisis intermedio explícito.
- Prototipado de pipelines en transformers-mblt: mediante `trust_remote_code=True` y el paquete `transformers-mblt 0.8.0`, se puede integrar el modelo en un entorno Python de pruebas sin tocar el graf二级 compilado.
- Inferencia con vLLM en hardware Mobilint: instalando `transformers-mblt` y `vllm-mblt` se expone el modelo a través de la API de vLLM, útil para entornos de laboratorio que ya usen ese servidor.
- Análisis de viabilidad previa a la compra de aceleradores: comparar la calidad de salida del modelo cuantizado frente a su versión original permite decidir si la pérdida por cuantización de 4 bits es aceptable para la aplicación objetivo.
- Generación de resúmenes o extracción de información en documentos cortos: con temperatura controlada y prompts cortos, el modelo puede cubrir tareas extractivas de baja complejidad en entornos con restricciones de memoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No se han encontrado datos de MMLU, HumanEval, GSM8K ni de comparativas frente al checkpoint original de LG AI Research en la información proporcionada. Tampoco se indican cifras de latencia o throughput para la NPU aries-rc.

## Requisitos de hardware
- Hardware objetivo único: NPU Mobilint aries-rc, con runtime qb y driver compatibles. El modelo no está pensado para ejecutarse en GPU o CPU convencionales.
- VRAM equivalente: no disponible; el repositorio ocupa 2,5 GB en disco, de los cuales 1.488.082.190 bytes corresponden a `decoder.mxq` y 1.048.576.128 bytes a `model.safetensors`.
- Consumo de memoria: no se especifica en la model card. Los pesos cuantizados (mayoritariamente 4 bits, con proyecciones `router` y `value` a 8 bits) sugieren una huella sensiblemente menor que la del checkpoint original de 2,4B en fp16.
- GPU recomendadas: no aplica al no ser un modelo para GPU; no se documenta ninguna correspondencia con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no, al requerir la NPU aries-rc y el runtime qb.
- Opciones de despliegue: `transformers` con `transformers-mblt 0.8.0` (`trust_remote_code=True`), y vLLM mediante `vllm-mblt`. No se documentan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conocen únicamente parámetros de configuración del runtime: batch 1, modos de núcleo `single`/`global4`/`global8` con chunks de prefill de 128, 256 y 512 tokens, `maxCoreDataLength` de 256 y caché máxima de 16384.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Benchmark |
|---|---|---|---|---|---|
| EXAONE-Deep-2.4B-aries-rc (este) | 2,4B | 1024 (secuencia), 16384 (caché) | EXAONE 1.1 - NC | NPU Mobilint aries-rc | No disponible |
| LGAI-EXAONE/EXAONE-Deep-2.4B (base) | 2,4B | No disponible en esta ficha | EXAONE 1.1 - NC | GPU/CPU convencionales | No disponible |
| Alternativas de 2-3B de propósito general (por ejemplo Qwen2.5-3B, Llama-3.2-3B, Gemma-2-2B) | 2-3B | 4K-32K habituales | Apache 2.0 / Llama / Gemma | GPU/CPU convencionales | No disponible |

La comparación cuantitativa de rendimiento no se puede establecer con los datos disponibles. La diferencia principal frente al checkpoint base reside en la portabilidad: este repositorio gana en ejecución sobre hardware de bajo consumo pero pierde flexibilidad de plataforma y limita la secuencia a 1024 tokens. Frente a alternativas de tamaño similar, la ventaja del original de LG es el modo de razonamiento explícito, mientras que la de este fork es exclusivamente la disponibilidad en la NPU aries-rc.

## Limitaciones y advertencias
- Dependencia de licencia: el modelo hereda la EXAONE AI Model License Agreement 1.1 - NC, de carácter no comercial. Cualquier uso productivo o comercial requiere autorización de LG AI Research.
- Restricción de plataforma: solo funciona en NPU Mobilint aries-rc con runtime qb y driver compatibles; no es ejecutable en GPU, CPU ni otros aceleradores.
- Cuantización agresiva: pesos en 4 bits en casi todas las proyecciones, por lo que cabe esperar pérdida de calidad frente al modelo original de 2,4B; no se han publicado mediciones que cuantifiquen esa degradación.
- Contexto efectivo reducido: la secuencia máxima de la compilación es de 1024 tokens, muy inferior a los contextos habituales en modelos de su clase, lo que limita documentos largos y conversaciones extensas.
- Batch de runtime fijado a 1: el despliegue no permite paralelizar peticiones en un mismo dispositivo sin recurrir a varias instancias.
- Riesgo de alucinación y sesgos: no se documenta ningún análisis de sesgos o de seguridad en la información disponible; al tratarse de un modelo de 2,4B cuantizado, la cautela debe ser alta en tareas de alta responsabilidad.
- Idiomas sin declarar: el repositorio no indica la lista de idiomas soportados; la cobertura multilingüe heredada del base está sin verificar en esta variante.
- Carga con código remoto: la integración con transformers exige `trust_remote_code=True` y el paquete `transformers-mblt 0.8.0`, lo que implica confiar en código ajeno al núcleo de transformers.
- Sin benchmarks verificables: no hay evidencia pública de rendimiento en esta compilación, por lo que cualquier decisión de despliegue debe apoyarse en pruebas propias.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-Deep-2.4B-aries-rc
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B
- Checkpoint base fijado: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B/tree/69d80cdf4784e2c182854d83e9b2d02494626a3e
- Licencia upstream: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B/blob/69d80cdf4784e2c182854d83e9b2d02494626a3e/LICENSE
