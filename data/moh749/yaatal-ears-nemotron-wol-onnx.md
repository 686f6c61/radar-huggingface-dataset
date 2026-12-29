# MOH749/yaatal-ears-nemotron-wol-onnx

## Resumen

Boo ears (Wolof streaming ASR, Speech Core ONNX bundle) es un paquete ONNX para reconocimiento automatico del habla (ASR) en wólof en modo streaming, exportado a partir del ajuste fino `MOH749/boo-ears-wo-nemo`, a su vez derivado del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` de NVIDIA. El autor es MOH749 y el modelo se publica bajo licencia OpenMDW-1.1. La exportacion no incluye entrenamiento adicional: es una conversion de pesos a ONNX en precision FP16 con entradas y salidas FP32.

El modelo resuelve la transcripcion en tiempo real de audio en wólof, un idioma con escasa representacion en sistemas ASR comerciales, mediante una arquitectura FastConformer con cabeza RNNT (transducer) y un esquema de streaming con cache de 320 ms por fragmento. Su relevancia radica en que ofrece un formato portable (ONNX Runtime) con paridad verificada frente a la implementacion NeMo original, lo que facilita su despliegue en entornos C++ o de bajo nivel sin depender de PyTorch.

El repositorio ocupa 3,4 GB e incluye `encoder.onnx`, `decoder.onnx`, `joint.onnx` (con sus ficheros `.data`), `config.json`, `languages.json` y `vocab.json`, siguiendo la estructura de `soniqo/Nemotron-3.5-ASR-Streaming-Multilingual-0.6B-ONNX-FP16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeza RNNT (transducer), cache-aware para streaming |
| Parametros totales | No disponible explicitamente; el modelo base se denomina 0.6B (aproximadamente 600 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens de texto; en audio: fragmento de 320 ms (32 tramas mel + 9 tramas de pre-cache), contexto izquierdo 56, contexto derecho 3, 4 tramas de salida por fragmento |
| Tipos de cuantizacion | FP16 (pesos) con entradas y salidas FP32; INT8 no producido (la model card menciona export ONNX FP16 e INT8, pero indica que INT8 no se genero) |
| Idiomas soportados | Wolof (`wo`, `wo-SN`) |
| Licencia | OpenMDW-1.1 (heredada del modelo base de NVIDIA) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joint.onnx` con ficheros `.data`), biblioteca ONNX Runtime |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer con cabeza de tipo RNNT (Recurrent Neural Network Transducer), un diseno habitual para ASR en streaming por su capacidad de emitir hipotesis parciales de forma incremental. La inferencia se organiza en fragmentos de 320 ms: cada fragmento procesa 32 tramas mel junto con 9 tramas de pre-cache, manteniendo 56 tramas de contexto a la izquierda y 3 a la derecha, y produce 4 tramas de salida por fragmento. El slot de prompt de idioma para wólof es el indice 105 (`language_mask` en one-hot en la posicion 105), y `languages.json` asigna `wo` y `wo-SN` a dicho indice.

No consta entrenamiento adicional en este repositorio: se trata de una exportacion a ONNX del ajuste fino `MOH749/boo-ears-wo-nemo`, que a su vez parte de `nvidia/nemotron-3.5-asr-streaming-0.6b`. No se dispone de informacion sobre volumen de tokens de audio, composicion del dataset de entrenamiento ni tecnicas de RLHF/DPO. La exportacion replica la estructura del paquete de referencia de soniqo, pero no reproduce su reescritura de arbol de concatenacion para WebGPU de las salidas de cache. La validacion de paridad se realizo con Torch 2.8.0, NeMo 3.0.0, ONNX 1.23.2, ONNX Runtime 1.31.1 y Python 3.12.12.

## Capacidades

- Reconocimiento automatico del habla en wólof (`wo`, `wo-SN`) en modo streaming con latencia por fragmento de 320 ms.
- Decodificacion greedy RNNT con emision incremental de 4 tramas por fragmento.
- Seleccion explicita de idioma mediante `language_mask` (indice 105 para wólof).
- Inferencia portable via ONNX Runtime, con backend independiente de PyTorch.
- Compatibilidad con el front-end mel de NeMo en la evaluacion de paridad (el front-end C++ de Speech Core no forma parte de dicha comprobacion).
- Factor de tiempo real del encoder de 0,594 en CPU de 8 hilos (medido en el entorno de evaluacion del autor).
- No dispone de: vision, tool calling, capacidades de agente, generacion de texto general, traduccion ni otros idiomas distintos del wólof.

## Casos de uso

- Transcripcion de voz en tiempo real para servicios de atencion ciudadana en Senegal: el modelo emite hipotesis cada 320 ms, adecuado para subtitulado o dictado en wólof con contexto de 56 tramas a la izquierda.
- Integracion en aplicaciones moviles o embebidas mediante ONNX Runtime: al no requerir PyTorch, puede desplegarse en runtimes C++ o C# con un paquete de 3,4 GB y precision FP16.
- Sistemas de dictado para entornos con recursos limitados: el factor de tiempo real de 0,594 en CPU de 8 hilos permite operar sin GPU en escenarios de una sola sesion.
- Investigacion en ASR de bajos recursos: sirve como punto de partida reproducible y con paridad verificada frente a NeMo para experimentos sobre wólof en FLEURS `wo_sn`.
- Pipeline de transcripcion por lotes en servidores CPU: el streaming cache-aware permite procesar audio de larga duracion por fragmentos sin recargar el contexto completo.
- Prototipado de interfaces de voz para ONG o administraciones publicas que necesiten procesar audio en wólof sin depender de APIs comerciales.
- Evaluacion comparativa de exportaciones ONNX: el paquete incluye metricas de paridad (WER y acuerdo de transcripcion) que permiten validar integraciones de runtime.

## Benchmarks y rendimiento

Evaluacion de paridad ONNX frente a NeMo sobre `google/fleurs` `wo_sn`, test, primeras 40 clips de hasta 18 s, decodificacion greedy RNNT, streaming de 320 ms, mel del front-end de NeMo:

| Sistema | WER (%) |
|---|---|
| NeMo streaming (FP32) | 57,66 |
| ONNX FP16 | 57,79 |

Acuerdo de transcripcion NeMo frente a ONNX: 38/40 identicas, 40/40 con diferencia de como maximo 1 palabra. Factor de tiempo real del encoder en CPU del job (8 hilos): 0,594. Criterio de aceptacion (WER ONNX a menos de 1,0 punto de NeMo y acuerdo mayor o igual al 90 %): PASS.

No se han publicado resultados de benchmarks en la informacion disponible adicionales a la tabla de paridad anterior (no hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos ASR).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete ocupa 3,4 GB en disco en FP16, por lo que cabe en GPUs consumer con al menos 4 GB de VRAM en inferencia.
- GPU recomendadas: no especificadas por el autor; por tamano del paquete, GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB) o RTX 4090 son suficientes. No se mencionan A100, H100 ni configuraciones de servidor.
- Cabe en GPU consumer: si, segun el tamano del bundle FP16 (3,4 GB); no hay una recomendacion oficial del autor.
- Opciones de despliegue: ONNX Runtime (biblioteca declarada del repositorio); la model card menciona compatibilidad estructural con el paquete de referencia de soniqo, que incluye una reescritura de arbol de concatenacion para WebGPU que este repositorio no replica.
- Latencia y throughput: factor de tiempo real del encoder de 0,594 en CPU de 8 hilos (entorno de evaluacion del autor). No se proporcionan latencias ni throughput en GPU.
- INT8: la model card indica que no se ha producido una version cuantizada a INT8, pese a mencionar en un parrafo "FP16 e INT8"; prevalece la nota tecnica de precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boo ears (este modelo) | ~0,6B (base nemotron-3.5-asr-streaming-0.6b) | Streaming 320 ms, cache 56/3, 4 tramas de salida | WER 57,79 en FLEURS `wo_sn` (40 clips) | OpenMDW-1.1 | ONNX Runtime, 3,4 GB |
| `MOH749/boo-ears-wo-nemo` (modelo origen) | ~0,6B | Streaming NeMo equivalente | WER 57,66 en la misma evaluacion | OpenMDW-1.1 (heredada) | Formato NeMo `.nemo` |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` (modelo base) | ~0,6B | Streaming | No disponible para wólof en la informacion proporcionada | OpenMDW-1.1 | Modelo base de NVIDIA, multilingue |
| `soniqo/Nemotron-3.5-ASR-Streaming-Multilingual-0.6B-ONNX-FP16` (referencia de layout) | ~0,6B | Streaming | No disponible | No disponible | ONNX FP16 |

## Limitaciones y advertencias

- El WER en wólof es elevado (57,79 % en FLEURS `wo_sn` sobre 40 clips), por lo que la calidad de transcripcion es baja para produccion sin postprocesado o ajuste adicional.
- La evaluacion de paridad cubre solo 40 clips de hasta 18 s en `wo_sn`; no hay validacion sobre dominios distintos ni sobre hablantes fuera de FLEURS.
- El front-end C++ de Speech Core no forma parte de la comprobacion de paridad; el rendimiento puede variar si se usa un front-end distinto al mel de NeMo.
- Modelo monocultivo en wólof: no soporta otros idiomas y fallara o producira salidas inutiles con audio en otras lenguas.
- No se ha generado version INT8, pese a la mencion en un parrafo de la model card; la precision efectiva es FP16 con E/S FP32.
- La licencia OpenMDW-1.1 se hereda del modelo base de NVIDIA y obliga a conservar licencia y avisos, ademas de citar y acreditar a NVIDIA.
- Riesgo de alucinacion o bucle en decodificacion RNNT en audio ruidoso o silencios largos, comportamiento comun en transducers sin mecanismos adicionales; no consta informacion del autor al respecto.
- Sesgos de genero, dialecto, acento o registro no documentados; el wólof tiene variacion dialectal que puede no estar cubierta por el ajuste.
- No se dispone de documentacion sobre el dataset de ajuste fino ni sobre su composicion, lo que limita la evaluacion de cobertura y sesgos.
- El paquete ocupa 3,4 GB, por lo que el despliegue en dispositivos embebidos con poco almacenamiento requiere particionado o carga selectiva de los ficheros `.data`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MOH749/yaatal-ears-nemotron-wol-onnx
- Modelo base de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Paquete de referencia de layout: `soniqo/Nemotron-3.5-ASR-Streaming-Multilingual-0.6B-ONNX-FP16` (referenciado en la model card)
- Modelo origen del ajuste: `MOH749/boo-ears-wo-nemo` (referenciado en la model card)
- Dataset de evaluacion: google/fleurs (`wo_sn`) (referenciado en la model card)
