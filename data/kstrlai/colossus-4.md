# KSTRLAI/Colossus-4

## Resumen

Colossus 4 es un modelo multimodal orientado a codigo desarrollado por KSTRL, con 4,66 mil millones de parametros y una ventana de contexto declarada de hasta 262.144 tokens. Acepta entradas de texto e imagen (capturas de pantalla, diagramas) y esta pensado para escribir, explicar y revisar codigo a partir de peticiones en lenguaje natural, tanto en modo solo texto como con referencias visuales.

El modelo se distribuye en Transformers con pesos fusionados en bf16 (9,3 GB) y ademas incluye cuantizaciones GGUF Q4_K_M (2,8 GB) y Q8_0 (4,6 GB), junto con un proyector de vision F16 de 0,67 GB necesario para la entrada de imagen en llama.cpp, LM Studio y herramientas similares. Incorpora modo de razonamiento activado por defecto mediante etiquetas think y soporte de llamadas a herramientas en bloques `<tool_call>`, lo que lo hace apto para bucles de agentes y asistentes de programacion.

Su relevancia actual radica en que ofrece capacidades multimodales y de razonamiento con un tamano que cabe en GPU de consumo de 8 GB en cuantizacion Q4_K_M o Q8_0, bajo licencia Apache 2.0. La ficha se basa en la model card del autor; no hay resultados de benchmarks publicados ni informacion sobre datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3_5` en el repositorio; familia transformer multimodal con proyector de vision) |
| Parametros totales | 4,66 mil millones (segun la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (segun la configuracion del modelo) |
| Tipos de cuantizacion | bf16 (pesos fusionados), GGUF Q4_K_M, GGUF Q8_0; proyector de vision en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, dos shards) y GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. Los metadatos del repositorio incluyen la etiqueta `qwen3_5`, lo que sugiere que el modelo se construye sobre la familia Qwen 3.5, pero no se confirma en la documentacion. El pipeline declarado es `image-text-to-text`, con un procesador de imagen y video incluido en la raiz del repositorio y un proyector de vision separado en formato GGUF F16 (0,67 GB) para el despliegue con llama.cpp y herramientas compatibles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La unica caracteristica de inferencia documentada es el modo de razonamiento por defecto, que abre un bloque de etiquetas think en la plantilla de chat y puede desactivarse con `enable_thinking=False` en `apply_chat_template`.

## Capacidades

- Generacion de texto y codigo: escritura, explicacion y revision de codigo a partir de peticiones en lenguaje natural.
- Entrada multimodal: acepta imagenes junto al texto en el mensaje del usuario (capturas de pantalla, diagramas) mediante el proyector de vision incluido.
- Modo de razonamiento: activado por defecto con etiquetas think; desactivable en Transformers con `enable_thinking=False`.
- Llamadas a herramientas: la plantilla de chat renderiza llamadas a funciones en bloques `<tool_call>`, compatible con bucles de agentes y asistentes de programacion.
- Contexto largo: hasta 262.144 tokens segun la configuracion, con recomendacion de empezar con ventanas mas cortas en tarjetas de 8 GB.
- Conversacion multi-turno con roles `system`, `user` y `assistant`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse en una GPU de 8 GB con Q4_K_M o Q8_0 y generar funciones, explicar codigo existente o proponer correcciones sin salir de la maquina del desarrollador.
- Revision de codigo a partir de capturas: al aceptar imagenes, puede analizar una captura de pantalla de un error o de un editor y sugerir un arreglo de codigo, usando el proyector F16 con llama-mtmd-cli o llama-server.
- Agentes de codigo con tool calling: los bloques `<tool_call>` permiten integrarlo en bucles donde el modelo invoca funciones (lectura de ficheros, ejecucion de tests) y encadena varios pasos de razonamiento.
- Explicacion de diagramas tecnicos: puede recibir diagramas de arquitectura o de flujo junto a una pregunta y devolver una descripcion o un esbozo de implementacion.
- Integracion en pipelines de CI/CD: mediante llama-server con `--jinja` y `--mmproj`, puede exponerse como endpoint compatible con las APIs de chat para tareas de generacion de codigo o resumen de cambios.
- Prototipado rapido en LM Studio u Ollama: los GGUF y el proyector se colocan en el directorio de modelos y permiten probar el modelo sin escribir codigo de integracion.
- Procesamiento de documentos largos con contexto extendido: la ventana de hasta 262.144 tokens permite pasar ficheros de codigo extensos o varios ficheros relacionados en una sola peticion, siempre que la memoria lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M + proyector de vision, unos 3,5 GB en total; Q8_0 + proyector, unos 5,3 GB; bf16 (9,3 GB) no cabe en 8 GB de VRAM por si solo.
- GPU recomendadas: la model card indica que Q4_K_M y Q8_0 con el proyector caben en una GPU de 8 GB; para bf16 se recomienda offload o una GPU con mas memoria. No se mencionan modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con Q4_K_M o Q8_0; en bf16 requiere offload o mas memoria.
- Opciones de despliegue: Transformers (`AutoProcessor` y `AutoModelForImageTextToText`), llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server` con `--jinja` y `--mmproj`), Ollama (mediante Modelfile) y LM Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Colossus 4 (KSTRL) | 4,66 mil millones | Hasta 262.144 tokens | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El codigo generado puede contener errores, APIs obsoletas o patrones inseguros; la model card recomienda revisarlo y probarlo antes de llevarlo a produccion.
- La comprension de imagenes puede ser incorrecta; las respuestas visuales deben tratarse como un punto de partida y no como verdad absoluta.
- El bloque de razonamiento (etiquetas think) es un borrador de razonamiento y no garantiza una solucion correcta.
- No hay informacion sobre sesgos conocidos ni sobre el rendimiento por idioma; los idiomas soportados figuran como no disponibles.
- La ventana de 262.144 tokens es una capacidad de configuracion; en tarjetas de 8 GB la model card recomienda empezar con ventanas mas cortas e incrementarlas segun la memoria disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los parametros declarados no estan verificados por el recuento de parametros de Hugging Face; conviene validar el comportamiento en produccion antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/KSTRLAI/Colossus-4
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
