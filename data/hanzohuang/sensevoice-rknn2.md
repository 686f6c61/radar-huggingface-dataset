# HanzoHuang/SenseVoice-RKNN2

## Resumen

SenseVoice-RKNN2 es un paquete de pesos convertidos al formato RKNN (Rockchip Neural Network) para ejecutar el modelo de reconocimiento de voz SenseVoice-Small sobre SoC Rockchip RK3576 y RK3588. El repositorio, publicado por el usuario HanzoHuang, no contiene el modelo original sino bundles de ejecución listos para desplegar mediante RK Speech, un servicio Docker offline para ARM64 con interfaz de navegador y API REST, que utiliza Rockchip RKNN Runtime 2.3.2 y la NPU del dispositivo.

El modelo subyacente, SenseVoice-Small, fue desarrollado por el equipo FunAudioLLM de Alibaba (ModelScope) y es un modelo de reconocimiento automatico de habla (ASR) no auto-regresivo, diseñado para inferencia muy rapida y soporte multilingue. La version original se distribuye en Hugging Face y ModelScope; esta conversion permite llevarla a hardware edge sin depender de la nube.

Su relevancia reside en el creciente interes por inferencia de voz 100% local en placas SBC (single-board computers) con NPU, evitando costes de API, latencia de red y envio de datos personales a terceros. Los idiomas probados en estos bundles son ingles (en) y chino (zh), aunque el modelo original admite mas lenguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoice-Small (ASR no auto-regresivo basado en transformer), convertido a RKNN |
| Parametros totales | no disponible (el modelo original es de tamano "small"; el repo ocupa 1,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | conversion RKNN (detalles de precision no disponibles) |
| Idiomas soportados | en, zh (probados en estos bundles; el modelo original es multilingue) |
| Licencia | FunASR Model Open Source License (requiere atribucion de fuente y autor) |
| Formato de pesos | RKNN (Rockchip RKNN Runtime 2.3.2), derivado de exportacion ONNX |

## Arquitectura y entrenamiento

Los archivos de este repositorio son conversiones modificadas de SenseVoice-Small de FunAudioLLM, realizadas a traves de la exportacion ONNX de lovemefan y con recursos de sherpa-onnx de csukuangfj, y posteriormente compiladas al formato RKNN para las NPU de Rockchip. SenseVoice-Small emplea una arquitectura de tipo transformer no auto-regresiva que emite transcripciones en un solo paso, lo que explica su baja latencia frente a modelos seq2seq tradicionales. El modelo original se entreno con grandes volumenes de audio multilingue etiquetado y añade capacidades como deteccion de eventos de audio y etiquetado de emocion e idioma; los detalles concretos de tokens de entrenamiento no estan disponibles en la informacion proporcionada.

No se ha documentado en la model card ningun ajuste adicional (RLHF, DPO ni fine-tuning) sobre los pesos convertidos: se trata de una recompilacion para inferencia en NPU, no de un reentrenamiento.

## Capacidades

- Reconocimiento automatico de habla (ASR) offline en las placas RK3576 y RK3588, sin conexion a la nube.
- Transcripcion en ingles y chino (idiomas probados en estos bundles; el modelo original soporta mas lenguas, pero no estan verificadas aqui).
- Inferencia acelerada por NPU mediante Rockchip RKNN Runtime 2.3.2.
- Despliegue como servicio Docker ARM64 con API REST e interfaz web incluidas (proyecto RK Speech).
- Verificacion de integridad de los ficheros mediante hashes SHA-256 durante la descarga.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de transcripcion de voz.

## Casos de uso

- Transcripcion offline en dispositivos edge: ideal para kioscos, terminales industriales o equipos sin conexion, ejecutando el servicio Docker directamente en la placa RK3588.
- Asistentes de voz locales: integracion con un pipeline de wake-word y TTS en un dispositivo domestico, sin enviar audio a servicios externos.
- Subtitulado en tiempo real en reuniones locales: la API REST del servicio permite enviar audio desde una aplicacion cliente y recibir transcripciones con baja latencia gracias a la NPU.
- Transcripcion de notas de voz en aplicaciones embebidas: un sistema embebido con RK3576 puede procesar grabaciones de forma masiva sin coste por minuto de API.
- Automatizacion industrial con comandos de voz: reconocimiento de comandos en ingles o chino en entornos de fabrica sin dependencia de red.
- Prototipado de productos de voz: los desarrolladores pueden validar la calidad del ASR sobre hardware Rockchip antes de producir un dispositivo comercial, usando la interfaz web incluida para pruebas rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original tampoco incluye metricas de WER (word error rate) ni de latencia para estas conversiones RKNN.

## Requisitos de hardware

- SoC requerido: Rockchip RK3576 o RK3588, con la NPU (RKNPU) habilitada y el driver de Rockchip instalado; los pesos RKNN no son ejecutables en GPU NVIDIA ni en CPU x86.
- VRAM: no aplicable en el sentido tradicional; la inferencia se realiza en la NPU, cuya asignacion de memoria depende de la configuracion del driver RKNPU (no disponible).
- Ejecucion mediante el servicio Docker RK Speech para ARM64; la build descarga los ficheros de este repositorio y verifica sus hashes SHA-256.
- Opciones de despliegue: Docker con RKNN Runtime 2.3.2. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no tratarse de pesos para LLM ni de formato GGUF/safetensors.
- Latencia y throughput: no disponibles; el proyecto RK Speech enlazado puede incluir guias de hardware y medidas de rendimiento.
- Tamaño del repositorio: aproximadamente 1,0 GB en total para ambas variantes.

## Comparativa con modelos similares

| Modelo | Formato / destino | Idiomas probados | Licencia | Disponibilidad |
|---|---|---|---|---|
| SenseVoice-RKNN2 (este repo) | RKNN para RK3576/RK3588 | en, zh | FunASR Model Open Source License | Hugging Face, 1,0 GB |
| SenseVoice-Small (FunAudioLLM) | PyTorch / ONNX (original) | Multilingue (en, zh, ja, ko, yue) | FunASR Model Open Source License | Hugging Face y ModelScope |
| SenseVoice-onnx (lovemefan) | ONNX (CPU/GPU generica) | Multilingue (segun original) | Hereda la licencia del original | Hugging Face |

La alternativa directa si el hardware no es Rockchip es usar la exportacion ONNX de lovemefan con sherpa-onnx, que funciona en CPU y GPU convencionales; para NPU Rockchip, este repo es la via recomendada.

## Limitaciones y advertencias

- Idiomas limitados en estos bundles: solo se han probado ingles y chino; otras lenguas del modelo original no estan verificadas en esta conversion.
- Hardware muy especifico: los pesos RKNN solo funcionan en RK3576 y RK3588 con el driver RKNPU adecuado; no sirven para otras plataformas.
- Licencia con obligaciones: la FunASR Model Open Source License exige atribucion de fuente y autor; conviene revisar sus terminos antes de un uso comercial.
- Calidad de la conversion no auditada: al tratarse de conversiones modificadas de terceros (no oficiales de Alibaba), pueden existir diferencias de precision o WER respecto al modelo original; no se publican metricas de validacion.
- Repositorio de bajo uso: 0 descargas y 0 likes en el momento de la ficha, sin pipeline declarado ni model card detallada, lo que sugiere escasa madurez y pruebas limitadas por la comunidad.
- Riesgo de alucinacion: como en todo ASR, el modelo puede generar transcripciones erroneas en audio ruidoso, con acentos no representados o vocabulario tecnico; conviene validar en el dominio de uso.
- Sesgos: los sesgos del modelo original (rendimiento desigual por acento, genero o dominio acustico) se heredan en la conversion; no hay estudios de sesgo disponibles para estos bundles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/SenseVoice-RKNN2
- Modelo original SenseVoice-Small (FunAudioLLM): https://huggingface.co/FunAudioLLM/SenseVoiceSmall/tree/a55fe714873a85f65ef41d6d89072995b95d13b0
- Exportacion ONNX de lovemefan: https://huggingface.co/lovemefan/SenseVoice-onnx/tree/8a5ee5b014950890a07246bc590a4f77b3ef67a4
- Proyecto RK Speech (build y guia de hardware): https://github.com/Hanzo-Huang/rk-speech#build-and-publish
- Licencia FunASR: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
