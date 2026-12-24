# mobilint/Qwen3-VL-8B-Instruct-aries-rb

## Resumen

Qwen3-VL-8B-Instruct-aries-rb es una version compilada y cuantizada del modelo multimodal Qwen3-VL-8B-Instruct de Qwen, publicada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo, sino de un artefacto de despliegue: los pesos y el grafo se han transformado mediante el compilador de Mobilint para ejecutarse sobre ese hardware con un runtime propio, manteniendo la licencia Apache 2.0 del modelo original.

El modelo cubre la tarea image-text-to-text, es decir, procesa imagenes y texto de forma conjunta y genera respuestas conversacionales. La configuracion de compilacion fija una longitud maxima de secuencia de 1024 tokens para la entrada, una cache maxima de 16384 tokens y chunking de prefill de 256 tokens, con precision mixta de 4 y 8 bits en el decoder y 8 bits en el vision encoder. El paquete se publica como safetensors junto a ficheros binarios propietarios del runtime (.mxq) y codigo Python de confianza remota.

Es relevante para equipos que despliegan modelos de vision-lenguaje en entornos edge o en aceleradores dedicados, porque permite ejecutar un VLM de 8B con perdida de precision cuantificada: en MMMU, la retencion respecto al modelo en float es del 96,67%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), compilado para NPU aries-rb |
| Parametros totales | ~8B segun nombre del modelo base; 624.984.064 parametros reportados en metadatos del Hub (pesos cuantizados/formato propietario) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384 (configuracion de compilacion) |
| Tipos de cuantizacion | Peso 4-bit y 8-bit en decoder; activaciones 8-bit y 16-bit; vision encoder a 8-bit (peso y activacion) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), binario propietario .mxq (decoder.mxq, encoder.mxq) y manifest de runtime |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-8B-Instruct, un modelo multimodal de tipo transformer que combina un codificador de vision con un decoder de lenguaje. En esta publicacion, el modelo se ha compilado en dos componentes diferenciados: `decoder` y `vision`. El decoder opera en modo `global4` con un chunk de prefill de 256 tokens y una cache maxima de 16384; el vision encoder opera en modo `global8` repartido sobre los clusters `0:0` y `0:1` de la NPU.

La cuantizacion aplicada es mixta por capa: en el decoder, las proyecciones query y key usan pesos 4-bit con activaciones 8-bit, value y router usan 8-bit, y las proyecciones FFN (up, gate, down) y la salida usan pesos 4-bit con activaciones 16-bit. El vision encoder usa uniformemente pesos y activaciones de 8-bit, con activaciones de 16-bit en la proyeccion de salida y en las FFN. No hay overrides de precision por capa. La calibracion se realizo con un dataset publicado por Mobilint (`Qwen3-VL-8B-Instruct_CalibrationDataset`). No se dispone de informacion detallada sobre los datos de entrenamiento originales, el uso de RLHF o DPO, ni innovaciones tecnicas del entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Comprension imagen-texto: el modelo acepta entrada de imagen y texto y produce texto (pipeline `image-text-to-text`).
- Razonamiento visual basado en el encoder de vision integrado.
- Soporte de plantilla de chat (`chat_template.json`) para formateo de conversaciones.
- Soporte de video a nivel de preprocesador: el repo incluye `video_preprocessor_config.json`, si bien la compilacion fija una longitud de secuencia de 1024 tokens, lo que limita el numero de frames o resolucion procesable.
- Capacidades concretas de tool calling, agentes, matemáticas o codigo: no disponibles en la informacion proporcionada.

## Casos de uso

- Clasificacion visual asistida: usar el modelo para responder preguntas sobre imagenes en flujos de inspeccion o catalogacion, aprovechando el encoder de vision a 8-bit y la retencion del 96,67% en MMMU respecto al modelo en float.
- Asistentes conversacionales con imagen: integrar el modelo en una aplicacion de chat donde el usuario adjunta una imagen y pregunta; el chat_template y el pipeline conversacional facilitan el encadenado de turnos, aunque la ventana de 1024 tokens limita la longitud de la conversacion.
- Despliegue en hardware edge con NPU: ejecutar el modelo en dispositivos con acelerador aries-rb de Mobilint donde no hay GPU disponible, gracias a la compilacion especifica y al runtime `transformers-mblt`.
- Prototipado rapido de pipelines VLM: cargar el modelo via `AutoModelForImageTextToText` y `AutoProcessor` con `trust_remote_code=True` para validar flujos de entrada imagen-texto antes de invertir en optimizaciones.
- Evaluacion de calidad de cuantizacion: usar los datos de retencion publicados (MMMU NPU 0.5478 vs float 0.5667) como referencia para decidir si la precision 4/8-bit es aceptable en tareas de razonamiento visual.
- Extraccion de informacion de imagenes en aplicaciones de documento o captura: preguntas sobre contenido visual con respuestas de longitud acotada por el limite de 1024 tokens de secuencia.

## Benchmarks y rendimiento

Datos de evaluacion publicados por Mobilint para esta configuracion de despliegue:

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmmu | mmmu/mmmu-val-choice-loglikelihood@1 | mmmu/validation/all-847 | 847 | Acc | 0.5478 | 0.5667 | 96.67% |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador NPU aries-rb de Mobilint; el modelo esta compilado exclusivamente para ese dispositivo (target `aries-rb`), con clusters `0` para decoder y `0:0` y `0:1` para vision.
- VRAM estimada: no aplica directamente al ser ejecucion en NPU; el repo ocupa 52,6 GB en total, con `decoder.mxq` de ~4,14 GB y `encoder.mxq` de ~0,71 GB, ademas de `model.safetensors` de ~2,5 GB.
- GPU recomendadas: no disponibles; el artefacto no esta pensado para ejecucion en GPU generica.
- Compatibilidad con consumer GPU: no disponible; el formato .mxq y el runtime `transformers-mblt` estan orientados a la NPU de Mobilint.
- Opciones de despliegue: `transformers` con `transformers-mblt==0.1.0` y `trust_remote_code=True`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Qwen3-VL-8B-Instruct-aries-rb | ~8B (base) | 1024 (seq) / 16384 (cache) | apache-2.0 | Hugging Face, requiere NPU aries-rb | Compilado para NPU; retencion 96,67% en MMMU |
| Qwen/Qwen3-VL-8B-Instruct | ~8B | no disponible en la informacion | apache-2.0 | Hugging Face | Modelo base en float; referencia de calidad (MMMU 0.5667) |
| Otros VLM de 8B (p. ej. modelos Llama o Gemma vision) | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta compilado y es ejecutable unicamente en hardware Mobilint aries-rb; no es portable a GPU generica ni a otros aceleradores sin recompilacion.
- La longitud maxima de secuencia en la configuracion de compilacion es de 1024 tokens, lo que restringe la entrada y el historial de conversacion; la cache maxima de 16384 no equivale a contexto de entrada.
- La cuantizacion 4/8-bit introduce una perdida medible: en MMMU la exactitud baja de 0,5667 (float) a 0,5478 (NPU), una retencion del 96,67%.
- Requiere `trust_remote_code=True` y el paquete `transformers-mblt==0.1.0`, lo que implica ejecutar codigo no estandar; auditar `proxy_qwen3_vl.py` y el manifest de runtime antes de produccion.
- Los idiomas soportados no estan documentados en la informacion disponible.
- La licencia apache-2.0 se hereda del modelo base y no concede derechos adicionales sobre el runtime propietario de Mobilint.
- Riesgo de alucinacion inherente al modelo base: no se han publicado evaluaciones de fidelidad o seguridad especificas para esta compilacion.
- Los metadatos del Hub reportan 624.984.064 parametros en pesos, muy por debajo de los ~8B del nombre; conviene verificar la correspondencia real de pesos antes de asumir la capacidad completa del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-8B-Instruct-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Checkpoint base (revision): `Qwen/Qwen3-VL-8B-Instruct@0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/Qwen3-VL-8B-Instruct_CalibrationDataset/tree/8a89267118d8bee20f2740510a16ff93c163b5d6
- Paquete PyPI: `transformers-mblt==0.1.0`
