# AtomGradient/Qwen3-Chronos-ASR-0.6B-OpenVINO-INT8

## Resumen

Qwen3-Chronos-ASR-0.6B-OpenVINO-INT8 es un paquete de reconocimiento automatico del habla (ASR) derivado de los pesos de Qwen/Qwen3-ASR-0.6B, adaptado por AtomGradient para ejecutarse sobre el runtime de Intel OpenVINO en formato IR con cuantizacion INT8. El modelo esta pensado para inferencia on-device en plataformas x86_64, y se distribuye como una carpeta autocontenida que consume el SDK `chronos-infer` (version 0.6.15) mediante la clase `ASRSession`.

El paquete incluye un manifiesto con tamanos y checksums SHA-256 de los ficheros requeridos, ademas de ficheros puente `.v9rk` que habilitan funciones opcionales de memoria de Chronos. La entrada esperada es audio PCM de 16 kHz, mono y 16 bits, y la salida es texto transcrito con un parametro de idioma explicito (el ejemplo de la model card usa `language="English"`).

Su relevancia radica en ofrecer una ruta de despliegue ligera (repo de 1,0 GB, pesos INT8) para transcripcion de voz en CPU Intel sin depender de GPU, aunque con informacion publica muy limitada: no se declaran licencia, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3-ASR-0.6B; arquitectura base no detallada en la informacion proporcionada) |
| Parametros totales | 0,6B (segun el nombre del modelo y el modelo origen Qwen3-ASR-0.6B) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (formato OpenVINO IR) |
| Idiomas soportados | no disponible (el ejemplo de uso pasa `language="English"`, lo que sugiere soporte al menos de ingles) |
| Licencia | no disponible |
| Formato de pesos | OpenVINO IR (INT8), con manifiesto de ficheros y checksums SHA-256; ficheros puente `.v9rk` |
| Tamano del repositorio | 1,0 GB |
| Backend de ejecucion | Intel OpenVINO (x86_64) |
| SDK requerido | `chronos-infer==0.6.15` |
| Entrada de audio | WAV PCM 16 kHz, mono, 16 bits |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. El paquete es una adaptacion de los pesos de Qwen/Qwen3-ASR-0.6B para el backend OpenVINO de Chronos, con cuantizacion INT8 del grafo. El autor no publica detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable es de despliegue, no de modelado: la conversion a OpenVINO IR INT8 permite ejecutar un modelo ASR de 0,6B parametros en CPU x86_64 con un footprint de repositorio de 1,0 GB. El SDK `chronos-infer` expone una sesion (`ASRSession.open_openvino`) que carga la carpeta del modelo preservando su estructura, y los ficheros `.v9rk` actuan como puente para funciones opcionales de memoria de Chronos. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) sobre audio PCM de 16 kHz, mono y 16 bits.
- Parametro de idioma explicito en la llamada de transcripcion (`language`), con ingles confirmado en el ejemplo de la model card.
- Ejecucion on-device en CPU Intel x86_64 mediante OpenVINO, sin requisito de GPU.
- Integracion programatica a traves de `chronos-infer` (`ASRSession`, metodo `transcribe`).
- Funciones opcionales de memoria de Chronos mediante los ficheros `.v9rk`.
- Verificacion de integridad de los ficheros del paquete mediante manifiesto con SHA-256.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Transcripcion de reuniones en puesto de trabajo: el modelo procesa audio WAV de 16 kHz mono generado por el cliente de videoconferencia y devuelve la transcripcion mediante `ASRSession.transcribe`, ejecutandose en la CPU del portatil o del equipo de sobremesa sin GPU dedicada.
- Subtitulado de contenido grabado en lote: un pipeline en Python recorre ficheros WAV, normaliza a 16 kHz mono 16 bits y llama al modelo por cada segmento, aprovechando el formato INT8 para procesar horas de audio en servidores x86_64 sin acelerador.
- Dictado por voz en aplicaciones de escritorio: integracion del SDK Chronos en una aplicacion nativa que captura microfono, convierte a PCM y transcribe en local, evitando enviar audio a servicios en la nube.
- Asistentes de voz para atencion al cliente en entornos con requisitos de privacidad: la inferencia on-device mantiene el audio dentro de la infraestructura del cliente, con verificacion de integridad de los pesos mediante SHA-256 en el despliegue.
- Transcripcion en entornos industriales o de campo: equipos x86_64 sin GPU (paneles industriales, estaciones de trabajo) pueden ejecutar el modelo en CPU para registrar ordenes verbales o incidencias.
- Prototipado de pipelines ASR en investigación: el paquete sirve como referencia reproducible de un modelo Qwen3-ASR cuantizado a INT8 sobre OpenVINO para comparar latencia y calidad frente a otras rutas de despliegue.
- Indexado de audio para busqueda: transcripcion previa de archivos de voz para alimentar un indice de texto y habilitar busqueda por contenido en archivos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el backend OpenVINO x86_64, que ejecuta en CPU; no se proporciona consumo de memoria RAM.
- GPU recomendadas: no disponibles; el paquete esta orientado a CPU Intel x86_64 con OpenVINO.
- Compatibilidad con GPU de consumo: no documentada; el backend declarado es CPU x86_64.
- Opciones de despliegue: SDK `chronos-infer==0.6.15` con soporte OpenVINO (`ASRSession.open_openvino`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: repositorio de 1,0 GB; es necesario descargar la carpeta completa y preservar su estructura.
- Requisito de audio: WAV PCM 16 kHz, mono, 16 bits (el SDK lanza `ValueError` si no se cumple).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Chronos-ASR-0.6B-OpenVINO-INT8 | 0,6B | no disponible | OpenVINO IR INT8 (CPU x86_64) | no disponible | Hugging Face (0 descargas, 0 likes en la informacion proporcionada) |
| Qwen/Qwen3-ASR-0.6B | 0,6B | no disponible | pesos originales (no detallado) | no disponible en la informacion proporcionada | Hugging Face (modelo origen citado por el autor) |
| Otras alternativas ASR on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa fundamentada por la informacion disponible es frente al modelo origen Qwen/Qwen3-ASR-0.6B: misma familia de pesos, pero empaquetados para OpenVINO INT8 y el SDK Chronos en lugar de su formato original. No se dispone de datos de rendimiento ni de licencia de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara licencia; antes de cualquier uso comercial es imprescindible consultar `NOTICE.md` y la licencia de Qwen/Qwen3-ASR-0.6B, ya que el paquete es una adaptacion de esos pesos.
- No se declaran idiomas soportados; el unico idioma confirmado por el ejemplo es el ingles, y el parametro `language` debe pasarse de forma explicita.
- La cuantizacion INT8 puede degradar la precision de transcripcion respecto a los pesos originales en flotante; no se publican mediciones de WER que permitan cuantificar la perdida.
- El paquete depende de una version concreta del SDK (`chronos-infer==0.6.15`) y de un backend especifico (OpenVINO en x86_64); no es portable a otros runtimes sin reconversion.
- La entrada de audio esta restringida a WAV PCM 16 kHz mono 16 bits; cualquier otro formato o frecuencia requiere remuestreo y conversion previos.
- El repositorio registra 0 descargas y 0 likes, con creacion y actualizacion el mismo dia; se trata de un artefacto sin validacion comunitaria publica.
- No hay informacion sobre sesgos, riesgo de alucinacion en la transcripcion ni comportamiento con audio ruidoso o con acentos.
- La estructura de la carpeta del modelo debe preservarse y los ficheros `.v9rk` deben mantenerse junto al modelo si se usan las funciones de memoria de Chronos.
- No se documentan requisitos de RAM ni latencia, por lo que el dimensionamiento en produccion debe medirse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3-Chronos-ASR-0.6B-OpenVINO-INT8
- Modelo origen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Aviso de atribucion de pesos: NOTICE.md (referenciado en la model card, sin URL publica en la informacion proporcionada)
