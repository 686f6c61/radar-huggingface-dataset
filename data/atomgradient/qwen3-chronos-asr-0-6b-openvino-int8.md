# AtomGradient/Qwen3-Chronos-ASR-0.6B-OpenVINO-INT8

## Resumen

Qwen3-Chronos-ASR-0.6B-OpenVINO-INT8 es un paquete de reconocimiento automatico del habla (ASR) derivado de los pesos de Qwen/Qwen3-ASR-0.6B, adaptado por el usuario AtomGradient para ejecutarse con el runtime de Intel OpenVINO en formato IR cuantizado a INT8. El modelo esta pensado para inferencia on-device en plataformas x86_64 con CPU Intel, reduciendo el coste computacional y de memoria frente al modelo original en punto flotante.

El paquete se distribuye como un conjunto de ficheros (repo de 1,0 GB) que debe descargarse completo y consumirse a traves del SDK `chronos-infer` en su version 0.6.16, que expone la clase `ASRSession` con el metodo `transcribe`. La model card indica que la entrada esperada es audio PCM de 16 kHz, mono y 16 bits, y que la salida es texto transcrito con un parametro opcional de idioma.

Su relevancia radica en que permite desplegar un modelo ASR de 0,6 mil millones de parametros en entornos sin GPU dedicada, manteniendo la interfaz de Qwen3-ASR pero con un backend de inferencia optimizado para CPU. La informacion publicada es muy escasa: no se detallan licencia, idiomas soportados, benchmarks ni arquitectura interna mas alla de la referencia al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Qwen/Qwen3-ASR-0.6B; arquitectura del modelo base no detallada en la informacion) |
| Parametros totales | 0,6B (segun el nombre del modelo y la referencia a Qwen3-ASR-0.6B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (formato OpenVINO IR) |
| Idiomas soportados | No disponibles (la model card solo muestra un ejemplo con `language="English"`) |
| Licencia | No disponible |
| Formato de pesos | OpenVINO IR (INT8); ficheros adicionales `.v9rk` para funciones de memoria opcionales de Chronos |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. El paquete es una adaptacion de los pesos de Qwen/Qwen3-ASR-0.6B a OpenVINO IR con cuantizacion INT8, orientada a ejecucion en CPU x86_64 mediante el runtime de Intel OpenVINO. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de ajuste como RLHF o DPO.

La unica innovacion tecnica documentada es la propia conversion a OpenVINO IR INT8 y la integracion con el SDK `chronos-infer` 0.6.16, que expone una sesion ASR (`ASRSession`) con carga del modelo mediante `open_openvino` y transcripcion mediante `transcribe`. El manifiesto del repositorio incluye tamanos y checksums SHA-256 de los ficheros requeridos por el SDK, y se conservan ficheros `.v9rk` para funcionalidades opcionales de memoria de Chronos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) sobre entradas PCM de 16 kHz, mono y 16 bits.
- Parametro de idioma en la llamada de transcripcion (`language="English"` en el ejemplo); no se documenta la lista completa de idiomas admitidos.
- Ejecucion on-device en CPU x86_64 mediante OpenVINO, sin requerir GPU.
- Integracion con el SDK `chronos-infer` 0.6.16.
- Funciones opcionales de memoria de Chronos asociadas a los ficheros `.v9rk` (no se detalla su comportamiento).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones en puesto de trabajo: el modelo puede procesar grabaciones de 16 kHz mono en local sobre un portatil x86_64 con CPU Intel, evitando enviar audio a servicios en la nube y aprovechando la cuantizacion INT8 para reducir el consumo de memoria.
- Subtitulado de contenido audiovisual en pipelines de postproduccion: al ejecutarse sobre OpenVINO en CPU, puede integrarse en un flujo batch que recibe ficheros WAV normalizados y genera transcripciones sin depender de GPU.
- Asistentes de voz en aplicaciones de escritorio: el SDK `chronos-infer` permite abrir una `ASRSession` y llamar a `transcribe` sobre muestras PCM en memoria, adecuado para dictado o comandos de voz en clientes nativos.
- Procesamiento de llamadas de atencion al cliente en entornos con requisitos de privacidad: la inferencia local sobre CPU facilita el cumplimiento de politicas de datos que prohiben el envio de audio a terceros.
- Prototipado e investigacion en ASR: al ser una adaptacion INT8 de Qwen3-ASR-0.6B, sirve como punto de partida para medir el impacto de la cuantizacion en calidad de transcripcion frente al modelo original.
- Despliegue en dispositivos edge x86 (mini-PC, equipos industriales): el formato OpenVINO IR y la cuantizacion INT8 estan orientados a hardware Intel sin acelerador grafico dedicado.
- Evaluacion comparativa de backends: util para comparar latencia y precision entre la version OpenVINO INT8 y los pesos originales de Qwen3-ASR-0.6B en el mismo conjunto de audios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el backend principal, ya que el paquete esta orientado a CPU x86_64 con OpenVINO; el repo ocupa 1,0 GB en disco.
- GPU recomendadas: no se documentan; el backend declarado es Intel OpenVINO sobre x86_64 (CPU).
- Cabe en consumer GPU: no se indica soporte GPU en la model card; el uso previsto es on-device en CPU.
- Opciones de despliegue: SDK `chronos-infer==0.6.16` con `ASRSession.open_openvino(...)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Chronos-ASR-0.6B-OpenVINO-INT8 | 0,6B | No disponible | OpenVINO IR INT8 | No disponible | Adaptacion INT8 para CPU x86_64 via `chronos-infer` |
| Qwen/Qwen3-ASR-0.6B | 0,6B | No disponible | No disponible | No disponible | Modelo base original del que derivan los pesos |
| Otras alternativas ASR de ~0,6B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparacion directa posible es con el modelo base Qwen/Qwen3-ASR-0.6B, del que este paquete adapta los pesos. No se dispone de datos de rendimiento, contexto ni licencia de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; antes de un uso comercial es necesario consultar el fichero NOTICE.md y la licencia del modelo base Qwen/Qwen3-ASR-0.6B.
- Solo se documenta un ejemplo con `language="English"`; no se confirma el soporte multilingue ni la lista de idiomas.
- La entrada debe ser audio PCM de 16 kHz, mono y 16 bits; el codigo de ejemplo lanza un error si el formato no coincide, por lo que es necesario remuestrear y convertir canales antes de la transcripcion.
- El paquete depende de una version concreta del SDK (`chronos-infer==0.6.16`) y de un layout de ficheros concreto; mover o renombrar ficheros puede romper la carga.
- La cuantizacion INT8 puede degradar la precision de transcripcion respecto al modelo en punto flotante; no se publican metricas (WER) que permitan cuantificar la perdida.
- El modelo esta orientado a x86_64 con OpenVINO; no se documenta compatibilidad con ARM, GPU NVIDIA ni otros runtimes.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada: no se documentan mecanismos de mitigacion ni marcas de confianza en la salida.
- El repositorio tiene muy poca traccion (23 descargas, 0 likes) y no se han publicado evaluaciones independientes.
- Los ficheros `.v9rk` corresponden a funciones opcionales de memoria de Chronos cuyo comportamiento no se detalla; conviene revisar su proposito antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3-Chronos-ASR-0.6B-OpenVINO-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Aviso de atribucion de pesos: NOTICE.md dentro del repositorio del modelo
