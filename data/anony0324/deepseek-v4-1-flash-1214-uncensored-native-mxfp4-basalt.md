# AnonY0324/DeepSeek-V4.1-Flash-1214-Uncensored-Native-MXFP4-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-Native-MXFP4-Basalt es un pack no oficial en formato Basalt del modelo OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, a su vez una version sin censura (abliterated) del DeepSeek-V4.1-Flash-1214 de DeepSeek. Lo publica el usuario AnonY0324 y no es un fine-tune nuevo: es una conversion de formato que conserva los valores MXFP4 originales de los expertos enrutados y la tabla Engram (n-gramas) sin compresion adicional. El modelo resultante es multimodal (pipeline image-text-to-text) y de arquitectura MoE, orientado a inferencia de gran escala en GPUs Ampere.

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo de cientos de miles de millones de parametros en 8x A100 40 GB gracias a la cuantizacion nativa MXFP4 de los expertos, con tabla Engram en RAM o en disco. El repo ocupa 510,7 GB repartidos en dos ficheros `.basalt` (288,8 GB y 222,0 GB) y solo carga en el motor Basalt, no en Transformers, vLLM, SGLang ni llama.cpp. El modelo base incorpora vision encoder, tokenizer y un drafter DSpark para decodificacion especulativa.

La ficha se publica el 2026-12-31 con 0 descargas y 0 likes, y el propio autor advierte de que estos ficheros exactos aun no se han ejecutado; las cifras de rendimiento provienen de un pack anterior con los mismos tamanos de archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion transformer, vision encoder y drafter DSpark; 40 capas con 384 expertos enrutados por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (max-context de la configuracion de ejemplo) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; FP8 (E4M3) con escalas en la tabla Engram; MXFP8 o BF16 exacto en matrices FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt (dos ficheros `.basalt`); no compatible con safetensors, GGUF, vLLM, SGLang, llama.cpp ni Transformers |
| Tamano del repo | 510,7 GB (288.792.511.757 y 221.954.725.752 bytes) |
| Modelo base | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (revision `2d1d634fd464e987ab41fbe4ce073468192d064b`) |
| Motor de inferencia | Basalt (`dunkman/Basalt-Ampere` v0.11.0-ampere.2) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE con 40 capas y 384 expertos enrutados por capa. Los expertos enrutados se almacenan como MXFP4 conservando los codigos y escalas del checkpoint original; las matrices en FP8 se guardan como MXFP8 o BF16 de forma exacta; y la tabla Engram (n-gramas) se mantiene en FP8 E4M3 con sus escalas, ocupando aproximadamente 189 GiB, sin compresion adicional. El pack incluye ademas el codificador de vision, el tokenizer y el drafter DSpark, lo que apunta a decodificacion especulativa como mecanismo de aceleracion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La unica informacion de entrenamiento y validacion disponible es de procedencia: el modelo de partida es una version uncensored (abliterated) de DeepSeek-V4.1-Flash-1214 publicada por OpenUncensored, donde se habrian eliminado los mecanismos de rechazo del modelo original. La conversion a Basalt se realizo con un wrapper acelerado del conversor de Basalt: los 48 shards de origen se verificaron contra SHA-256 y los 12 tramos del pack final cuadran con sus SHA-256 almacenados. Solo los primeros 79 GB se compararon byte a byte con la salida del conversor sin modificar (identicos); el resto no se comparo de ese modo.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base, sin benchmarks propios en esta ficha).
- Entrada de imagenes: pipeline image-text-to-text con vision encoder incluido y modo `vision: dynamic`.
- Tool calling y function calling, comprobados en el pack anterior equivalente.
- Ejecucion de respuestas sin filtros de rechazo por ser una variante uncensored/abliterated; responde a peticiones que el modelo original rechaza.
- Soporte de decodificacion especulativa mediante el drafter DSpark incluido.
- Capacidades multilingues: no disponibles.
- Etiquetas think: la model card no las menciona y no se documenta un modo razonamiento explicito.

## Casos de uso

- Inferencia de modelos de gran escala en infraestructura Ampere: con 8x A100 40 GB y cuantizacion MXFP4 nativa de los expertos se obtiene un despliegue viable de un modelo MoE de varios cientos de miles de millones de parametros que en BF16 no cabria en ese hardware.
- Asistentes multimodales con contexto muy largo: soporte de imagenes junto con 131.072 tokens de contexto permite analisis de documentos extensos con figuras o capturas.
- Generacion de codigo con tool calling: el modelo puede integrarse en pipelines de desarrollo mediante llamadas a funciones, con el drafter DSpark acelerando la emision de tokens.
- Procesamiento de documentos tecnicos en lote: configuracion con `max-running: 2` y KV cache en FP8 permite atender dos peticiones concurrentes con razonable aprovechamiento de GPU.
- Investigacion sobre seguridad y alineamiento: disponer de una variante abliterated permite estudiar el comportamiento de un modelo sin filtros de rechazo y compararlo con el original.
- Evaluacion comparativa de cuantizacion nativa MXFP4: el pack permite medir en produccion el efecto de mantener los expertos en MXFP4 frente a cuantizaciones de menor o mayor precision.
- Escenarios que requieren contenido que el modelo base rechaza, como redaccion creativa o analisis de temas sensibles, siempre con la responsabilidad legal y etica del operador.
- Despliegue mediante servidor local HTTP: Basalt expone `basalt serve --config config.json` con host y puerto configurables (por ejemplo `127.0.0.1:8082`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no se ejecuto ningun benchmark de calidad sobre este pack y remite a la model card del modelo original para sus evaluaciones.

Datos de rendimiento medidos en el pack anterior equivalente (mismo modelo, mismos tamanos de archivo) sobre 8x A100 40 GB, servidor compartido y con carga:

| Metrica | Valor |
|---|---|
| Velocidad con una respuesta activa | 65-100 tokens/s |
| Velocidad con dos respuestas concurrentes | 35-50 tokens/s por respuesta |
| Hardware | 8x A100 40 GB |
| Contexto usado | hasta 131.072 tokens, KV en FP8 |

## Requisitos de hardware

- VRAM: no disponible como cifra exacta. El pack pesa 510,7 GB y la configuracion de referencia se ejecuto en 8x A100 40 GB (320 GB de VRAM) porque la tabla Engram (unos 189 GiB) y los expertos que no caben en GPU residen en RAM del sistema con `"ple-io": "ram"`, o se leen de disco con `"direct"`.
- RAM del sistema: al menos unos 189 GiB para la tabla Engram en modo `ram`, mas el espacio para los expertos no residentes en GPU.
- GPU recomendadas: 8x A100 40 GB (configuracion validada); tambien compatible por diseno con GPUs Ampere de mayor capacidad como 8x A100 80 GB o A100/H100 segun el binario Basalt utilizado (`Basalt-Ampere` es la build documentada).
- GPU de consumo: no cabe; el modelo no es ejecutable en ninguna RTX consumer ni workstation de menos de 320 GB de VRAM combinada.
- Despliegue: unicamente Basalt (`basalt serve --config config.json`). No hay soporte en vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Requisito de compilacion: para modo `peer` con 8 tarjetas fue necesario cambiar `kMaxSecondCards` en `src/models/deepseek41/model.hpp` de 4 a 7 y recompilar Basalt; con 5 tarjetas o menos no hace falta.
- Descarga: `hf download AnonY0324/DeepSeek-V4.1-Flash-1214-Uncensored-Native-MXFP4-Basalt --local-dir models/deepseek`. Ambos ficheros deben estar en la misma carpeta y se apunta Basalt al `-01`.
- Latencia y throughput: 65-100 tokens/s con una respuesta y 35-50 tokens/s por respuesta con dos concurrentes en 8x A100 40 GB (pack anterior equivalente).

## Comparativa con modelos similares

| Modelo | Arquitectura / parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-Native-MXFP4-Basalt (este) | MoE, 40 capas x 384 expertos; parametros no disponibles | 131.072 | MXFP4 expertos, FP8 Engram, MXFP8/BF16 matrices | MIT | Solo Basalt |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | Base del anterior; parametros no disponibles | no disponible | Formato original del checkpoint | No disponible en la informacion | Transformers y otros, segun repositorio |
| DeepSeek-V4.1-Flash-1214 | Modelo original de DeepSeek; parametros no disponibles | no disponible | no disponible | no disponible | no disponible |
| Otras cuantizaciones comunitarias del modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar este pack con su modelo base y con el modelo original; no se encontraron especificaciones detalladas de modelos alternativos comparables en la busqueda web.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: responde a peticiones que el modelo original rechaza. Sin filtros de seguridad, el riesgo de alucinacion, contenido danino o sesgo queda integramente del lado del operador.
- Compatibilidad muy restringida: los ficheros solo cargan en Basalt. No funcionan en Transformers, vLLM, SGLang ni llama.cpp, lo que impide reutilizar infraestructura habitual de inferencia.
- Los ficheros exactos de este repo aun no se han ejecutado; las cifras de rendimiento proceden de un pack anterior con los mismos tamanos de archivo. Un fallo de conversion no detectado podria aparecer solo al cargar.
- Verificacion parcial de la conversion: los primeros 79 GB coinciden byte a byte con el conversor oficial, pero el resto no se comparo de ese modo.
- Requiere modificar el codigo fuente y recompilar Basalt para usar modo `peer` con 8 tarjetas (`kMaxSecondCards` de 4 a 7).
- Requisitos de memoria elevados: unos 189 GiB de RAM solo para la tabla Engram en modo `ram`, que se leen de disco si no hay RAM suficiente, con la latencia que ello implica.
- Profile de rendimiento medido en servidor compartido y con carga: las cifras de 65-100 tokens/s no deben tomarse como garantia en hardware dedicado.
- No se publican datos de idiomas soportados; el soporte multilingue debe verificarse empiricamente antes de usarlo en produccion.
- No se han publicado benchmarks propios de calidad para este pack; las evaluaciones corresponden al modelo original.
- Licencia MIT: permisiva para uso comercial, pero no exime del cumplimiento normativo aplicable (por ejemplo el Reglamento de IA de la UE) ni de la responsabilidad legal sobre el contenido generado sin filtros.
- Repositorio con 0 descargas y 0 likes, creado el mismo dia de esta ficha: no hay validacion de la comunidad, incidencias documentadas ni soporte del autor garantizado.

## Enlaces

- Hugging Face del pack: https://huggingface.co/AnonY0324/DeepSeek-V4.1-Flash-1214-Uncensored-Native-MXFP4-Basalt
- Modelo base en Hugging Face: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Basalt: https://github.com/jesdga95/basalt
- Build de Basalt usado (Basalt-Ampere v0.11.0-ampere.2): https://github.com/dunkman/Basalt-Ampere
- Web de OpenUncensored: https://openuncensored.com
