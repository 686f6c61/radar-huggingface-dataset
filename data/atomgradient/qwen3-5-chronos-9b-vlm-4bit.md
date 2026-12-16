# AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit

## Resumen

Qwen3.5-Chronos-9B-VLM-4bit es un paquete de pesos de un modelo de lenguaje multimodal (VLM) publicado por el usuario AtomGradient. Adapta los pesos del modelo Qwen/Qwen3.5-9B al formato del SDK Chronos (concretamente la version 0.6.15) para su ejecucion local en Apple Metal, con cuantizacion de 4 bits en safetensors y capacidad de vision. El repositorio ocupa 6,0 GB y su proposito declarado es responder preguntas sobre imagenes mediante la API `VLMSession` del SDK.

Su relevancia es limitada y de nicho: no es un modelo base original ni una publicacion de investigacion, sino una conversion de pesos de terceros orientada a "on-device" (ejecucion en dispositivo) en hardware Apple. La model card es muy breve y no documenta arquitectura, datos de entrenamiento, benchmarks ni licencia, por lo que la ficha refleja principalmente los datos tecnicos disponibles y marca explicitamente como no disponibles el resto.

El modelo se distribuye con 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre indica 9B, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (safetensors 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (4-bit); incluye ficheros puente `.v9rk` para funciones de memoria de Chronos |
| Tamano del repositorio | 6,0 GB |
| Backend de ejecucion | Apple Metal (via SDK Chronos 0.6.15) |
| Vision | Si (VLM) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion disponible. La model card solo indica que el paquete adapta los pesos de Qwen/Qwen3.5-9B para el backend Apple Metal de Chronos, y que la cuantizacion es de 4 bits en formato safetensors. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras).

La unica innovacion tecnica documentada es de empaquetado y despliegue: el paquete incluye un manifiesto con los ficheros requeridos por el SDK, sus tamanos y sumas de comprobacion SHA-256, y ficheros puente `.v9rk` que habilitan funciones opcionales de memoria de Chronos. Tambien se especifica un flujo de ejecucion concreto: instalar `chronos-infer==0.6.15`, descargar la carpeta completa preservando su estructura y mantener los ficheros `.v9rk` junto al modelo.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (capacidad VLM declarada en el titulo y en la model card).
- Entrada multimodal: la API `VLMSession` acepta una ruta de imagen (`image_path`) junto con una pregunta en texto.
- Ejecucion local en dispositivo (on-device) sobre Apple Metal.
- Soporte de funciones de memoria opcionales mediante los ficheros puente `.v9rk`.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (thinking), audio u otras modalidades: no disponible.

## Casos de uso

- Descripcion y lectura de imagenes en local: el modelo puede recibir una imagen (por ejemplo, `sign.png`) y responder preguntas como "que pone en este cartel", ejecutandose integramente en un Mac con Apple Metal sin enviar datos a la nube. Es adecuado por su empaquetado 4-bit y su backend on-device.
- Asistentes de accesibilidad en escritorio: un asistente que lea documentos, etiquetas o capturas de pantalla y devuelva texto al usuario, aprovechando la inferencia local para evitar exponer imagenes personales a servicios externos.
- Clasificacion y extraccion de informacion de capturas: procesar capturas de pantalla o fotos de formularios para extraer campos concretos en un flujo de trabajo de escritorio.
- Prototipado de aplicaciones VLM en Apple Silicon: desarrolladores que quieran integrar un VLM en una app de macOS mediante el SDK Chronos y validar el flujo con un modelo cuantizado de 4 bits antes de pasar a produccion.
- Automatizacion de tareas de escritorio con memoria: combinando la API `VLMSession` con las funciones opcionales de memoria habilitadas por los ficheros `.v9rk`, mantener contexto entre consultas sobre imagenes en una sesion local.
- Evaluacion de conversiones de pesos: como referencia para equipos que necesiten comparar el comportamiento de Qwen3.5-9B original frente a una conversion 4-bit para Metal en tareas de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 6,0 GB en pesos 4-bit, lo que da una cota inferior orientativa del espacio de almacenamiento, pero no se documenta el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible. El unico backend documentado es Apple Metal, lo que implica hardware Apple Silicon (Mac con chip M-series); no se especifican modelos concretos.
- Compatibilidad con GPU consumer: no disponible para GPUs NVIDIA/AMD; el paquete esta orientado a Apple Metal.
- Opciones de despliegue: SDK Chronos (`chronos-infer==0.6.15`) con `VLMSession.open_apple`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-9B-VLM-4bit | no disponible (nombre indica 9B) | no disponible | Si | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face (modelo base referenciado) |
| Otras alternativas VLM de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable identificable en la informacion proporcionada es el modelo base Qwen/Qwen3.5-9B, del que este paquete adapta los pesos. No se dispone de datos de rendimiento, contexto ni licencia de ninguno de los dos, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card no documenta licencia, por lo que no se puede confirmar si el uso comercial esta permitido; habria que consultar `NOTICE.md` y la licencia del modelo base Qwen/Qwen3.5-9B.
- No hay datos de benchmarks ni evaluaciones de calidad; el rendimiento real del modelo en tareas de vision es desconocido.
- La cuantizacion a 4 bits puede degradar la precision respecto a los pesos originales; no se documenta el impacto.
- El paquete esta ligado a una version concreta del SDK (`chronos-infer==0.6.15`) y al backend Apple Metal; no hay garantia de portabilidad a otras plataformas.
- El flujo de ejecucion exige preservar la estructura de carpetas y mantener los ficheros `.v9rk` junto al modelo; un empaquetado incorrecto puede romper la carga.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; se recomienda tratar los pesos como no auditados.
- Riesgo de alucinacion y sesgos: no disponible (no hay informacion sobre evaluaciones de sesgo ni de fiabilidad).
- Idiomas soportados: no disponible; no se puede asumir un multilingue completo.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-9B
- Aviso de atribucion de pesos: NOTICE.md (en el repositorio del modelo)
- SDK Chronos: `chronos-infer==0.6.15` (instalable via pip; no se proporciona URL del repositorio en la informacion disponible)
