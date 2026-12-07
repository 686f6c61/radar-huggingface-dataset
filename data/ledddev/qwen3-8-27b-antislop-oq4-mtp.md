# ledddev/Qwen3.8-27B-antislop-oQ4-mtp

## Resumen

Qwen3.8-27B-antislop-oQ4-mtp es una cuantizacion comunitaria en formato oMLX del checkpoint AlexWortega/Qwen3.8-27B-antislop, un ajuste fino orientado a escritura sobre el modelo base Qwen3.8-27B de Qwen. El autor, ledddev, publica esta edicion de 4 bits mixtos empaquetada especificamente para Apple Silicon, con un peso total de 17,52 GB distribuido en cuatro shards de safetensors. El modelo conserva tanto el codificador de vision como la cabeza de prediccion multi-token (MTP) del checkpoint original, de modo que no requiere un proyector ni un modelo borrador separados.

La relevancia de esta ficha es practica: permite ejecutar un modelo multimodal de 27.781 millones de parametros en un Mac con memoria unificada de 48 GiB, con soporte opcional de decodificacion especulativa nativa via MTP. La cuantizacion es de precision mixta afin (grupo de 64) con capas empaquetadas a 4, 5, 6 y 8 bits, calibrada con 128 muestras de 256 tokens sobre 64 capas. El resultado es un artefacto listo para oMLX 0.8.5, no un GGUF y no un checkpoint para vLLM ni llama.cpp.

Se trata, por tanto, de un modelo de nicho para flujos de trabajo locales en macOS con entrada de texto e imagen, orientado a generacion de prosa y con licencia Apache 2.0 heredada del modelo base. No hay datos publicados de benchmarks comparativos ni de calidad de escritura frente a la variante oQ5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5 segun tags), con cabeza de prediccion multi-token (MTP) |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oMLX oQ4 mixto: capas empaquetadas a 4, 5, 6 y 8 bits, afin por grupos de tamano 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 17,52 GB decimales), libreria mlx |
| Tamano del repositorio | 17,5 GB |
| Modelo base | AlexWortega/Qwen3.8-27B-antislop (a su vez, Qwen/Qwen3.8-27B) |
| Modalidad de entrada | texto e imagen (pipeline image-text-to-text) |
| Runtime probado | oMLX 0.8.5 sobre Apple M5 Max con 48 GiB de memoria unificada |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint Qwen3.8-27B de Qwen, un transformer multimodal con codificador de vision integrado. Sobre esa base, AlexWortega aplico un post-entrenamiento orientado a escritura (marca "antislop"), cuyos detalles de dataset, numero de tokens y uso de RLHF o DPO no se recogen en la informacion disponible; la model card remite a la ficha del modelo original para esos datos. La innovacion tecnica diferencial de este release es la cabeza MTP, que actua como borrador nativo para decodificacion especulativa: en modo MTP activado, el modelo acepta tokens propuestos por si mismo y valida varios por paso de decodificacion.

La cuantizacion la realiza el autor de esta ficha, no el autor del modelo base. Se aplico un pase oQ4 independiente con calibracion sobre 64 capas y 128 muestras de 256 tokens, con precision mixta afin y grupo de 64. El empaquetado incluye el codificador de vision y la cabeza MTP en la misma descarga, lo que simplifica el despliegue. No se documento ninguna modificacion adicional de pesos, destilacion ni poda.

## Capacidades

- Generacion de texto y prosa: el ajuste fino esta orientado explicitamente a escritura, lo que se traduce en un sesgo hacia texto narrativo y creativo.
- Razonamiento y codigo: heredados del modelo base Qwen3.8-27B; la model card menciona un "coding prompt" en las pruebas de validacion, aunque no aporta resultados de calidad.
- Vision: entrada de imagen verificada con dos imagenes de prueba; el modelo leyo correctamente los codigos K7 y M4 impresos en cada una.
- Modo thinking opcional: la API acepta `enable_thinking` en `chat_template_kwargs`, con valor booleano; las pruebas locales se hicieron con thinking desactivado.
- Decodificacion especulativa nativa: soporte MTP activable por perfil (`mtp_enabled`) en oMLX, sin modelo borrador externo.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible; no se detallan idiomas soportados.
- Entrada de video: no probada por el autor.

## Casos de uso

- Generacion de ficcion y narrativa local: el ajuste "antislop" esta pensado para prosa; en un Mac con 48 GiB se puede mantener una sesion de escritura interactiva con el modelo cargado en memoria unificada y contexto moderado, sin enviar texto a servicios externos.
- Asistencia editorial con imagenes: el modelo acepta texto e imagen en el mismo turno, de modo que se puede usar para describir ilustraciones, transcribir codigos o etiquetas de figuras y redactar pies de foto o descripciones alt en un pipeline local.
- Prototipado de aplicaciones multimodales en Apple Silicon: al exponer una API compatible con OpenAI en `127.0.0.1:8000`, sirve como backend de pruebas para interfaces de chat que necesiten entrada de imagen sin depender de la nube.
- Extraccion de texto de capturas y documentos escaneados: la validacion con codigos de dos caracteres demuestra lectura de texto en imagen; es adecuado para tareas de OCR ligero con salida en lenguaje natural.
- Generacion de codigo en local con decodificacion especulativa: con MTP activado, el tiempo de pared medido bajo de 13,24 s a 6,20 s para 96 tokens de salida en el mismo prompt, lo que lo hace util para iteraciones rapidas en un editor local.
- Escritura asistida con privacidad estricta: al ejecutarse integramente en el equipo, encaja en flujos con material confidencial (manuscritos, notas internas) donde no es aceptable enviar contenido a una API remota.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparen oQ4 frente a oQ5 o frente a otros formatos pueden usar este checkpoint como referencia reproducible, dado que el autor publica `validation.json` con prompts, ajustes y mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica tabla de validacion del autor mide tiempos de pared y aceptacion de tokens MTP, no calidad:

| Prueba | MTP desactivado | MTP activado |
|---|---:|---:|
| Codigo leido de una imagen distinta en cada modo | K7 | M4 |
| Mismo prompt de codigo, 96 tokens de salida (tiempo de pared) | 13,24 s | 6,20 s |
| Tokens borrador MTP aceptados | desactivado | 67 / 73 |

Estas cifras corresponden a peticiones unicas ya calentadas, con thinking desactivado y temperatura cero, y no representan throughput tipico ni calidad comparativa entre versiones.

## Requisitos de hardware

- Memoria: el peso en disco es de 17,52 GB, pero la memoria necesaria depende de la longitud de contexto y del KV-cache; el autor advierte explicitamente que el tamano en disco no equivale al consumo en contexto largo.
- Hardware probado: Apple M5 Max con 48 GiB de memoria unificada, oMLX 0.8.5. No se documento funcionamiento en otros equipos.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato oMLX no esta pensado para CUDA.
- GPUs de consumo: no aplica en el sentido habitual; el modelo esta empaquetado para memoria unificada de Apple Silicon, no para VRAM de tarjetas graficas.
- Opciones de despliegue: unicamente oMLX ha sido probado. No es un checkpoint GGUF, por lo que llama.cpp y Ollama no lo cargan directamente; vLLM y TGI no estan soportados segun la informacion disponible.
- Latencia: 6,20 s con MTP y 13,24 s sin MTP para 96 tokens de salida en una peticion unica calentada sobre M5 Max; no hay datos de throughput sostenido ni de concurrencia.
- Descarga: `hf download ledddev/Qwen3.8-27B-antislop-oQ4-mtp --local-dir "$HOME/.omlx/models/Qwen3.8-27B-antislop-oQ4-mtp"`; verificacion de integridad con `shasum -a 256 -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-antislop-oQ4-mtp (este) | 27,78 mil millones | no disponible | oMLX oQ4, 17,52 GB | Apache 2.0 | Vision y MTP incluidos; solo oMLX |
| ledddev/Qwen3.8-27B-antislop-oQ5-mtp | 27,78 mil millones (mismo base) | no disponible | oMLX oQ5, 20,45 GB | Apache 2.0 | Misma funcionalidad, mayor precision y 2,93 GB mas; sin evaluacion comparativa de calidad |
| AlexWortega/Qwen3.8-27B-antislop | 27,78 mil millones | no disponible | BF16 safetensors | Apache 2.0 | Checkpoint original sin cuantizar; requiere mucha mas memoria |
| Qwen/Qwen3.8-27B | no disponible | no disponible | safetensors | Apache 2.0 | Modelo base sin el ajuste de escritura |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no publica evaluacion de calidad de escritura entre oQ4 y oQ5; la eleccion entre ambas es un compromiso entre memoria y precision, no una decision validada empiricamente.
- Los tiempos de la tabla de validacion son peticiones unicas calentadas y no sirven para dimensionar produccion ni concurrencia.
- La cuantizacion a 4 bits mixtos puede degradar tareas sensibles a precision numerica (matematicas, codigo extenso); no hay mediciones que lo cuantifiquen.
- Solo se ha probado oMLX 0.8.5; cualquier otro runtime carece de validacion del autor.
- La vision se valido con dos imagenes de prueba; el video no se probo y no hay garantias sobre ese modo.
- No se detallan idiomas soportados, sesgos conocidos ni tasas de alucinacion; al ser un ajuste orientado a escritura, es esperable un sesgo estilistico hacia prosa, pero no esta cuantificado.
- El modelo base es de diciembre de 2026 y el ajuste comunitario; el soporte y las actualizaciones dependen de un unico autor.
- Licencia Apache 2.0: permite uso comercial y redistribucion con las obligaciones habituales de atribucion y aviso; conviene revisar el archivo LICENSE del repositorio y la ficha del modelo base.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ledddev/Qwen3.8-27B-antislop-oQ4-mtp
- Variante oQ5: https://huggingface.co/ledddev/Qwen3.8-27B-antislop-oQ5-mtp
- Modelo base del ajuste: https://huggingface.co/AlexWortega/Qwen3.8-27B-antislop
- Checkpoint BF16 de origen: https://huggingface.co/AlexWortega/Qwen3.8-27B-antislop/tree/395c2c057ac4d7d6fa333dd9774a652039ebddb6
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Otras cuantizaciones del mismo checkpoint: https://huggingface.co/models?other=base_model%3Aquantized%3AAlexWortega%2FQwen3.8-27B-antislop
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Licencia Apache 2.0: https://huggingface.co/ledddev/Qwen3.8-27B-antislop-oQ4-mtp/blob/main/LICENSE
