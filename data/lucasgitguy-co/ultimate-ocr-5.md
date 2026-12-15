# Lucasgitguy-co/Ultimate-OCR-5

## Resumen

Ultimate-OCR-5 es un modelo de OCR y lectura de documentos en imagen, publicado por Lucasgitguy-co y construido como ajuste fino de Ultimate-OCR-4. Su proposito principal es transcribir texto de imagenes conservando la grafia original, incluidos errores, en lugar de devolver una descripcion breve o un resumen. Segun la model card, aborda un fallo frecuente en clientes de chat con imagenes donde un documento recibe una caption de una linea en vez de una extraccion completa.

El modelo se etiqueta con la arquitectura `qwen3_5` (una variante de la familia Qwen 3.5) y el pipeline `image-text-to-text`, con pesos en safetensors y GGUF. El repositorio ocupa 3,1 GB e incluye un GGUF cuantizado Q5_K_M junto con un `mmproj.gguf` para el proyector multimodal. El ajuste se realizo con LoRA de rango 8 sobre los ocho ultimos bloques de lenguaje, con un total de 450.560 parametros actualizados y fusionados en pesos BF16.

La relevancia de esta publicacion es limitada pero concreta: es un ejemplo de ajuste fino muy pequeno (128 mini documentos sinteticos, entrenamiento en CPU Apple silicon) orientado a corregir un comportamiento especifico de un modelo base de OCR. La licencia es Apache 2.0, aunque la model card advierte de que el linaje de entrenamiento original incluye conjuntos con terminos no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (etiqueta `qwen3_5`), multimodal image-text-to-text con proyector `mmproj` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF); pesos BF16 en safetensors |
| Idiomas soportados | no disponible (la model card menciona textos de entrenamiento en neerlandes e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (con `mmproj.gguf` para vision) |

## Arquitectura y entrenamiento

El modelo parte de Ultimate-OCR-4, que a su vez se apoya en una arquitectura Qwen 3.5 multimodal con codificador de imagen y proyector (`mmproj`). Sobre esa base se aplico un ajuste con LoRA de rango 8 que actualizo 450.560 parametros en los ocho ultimos bloques de lenguaje, posteriormente fusionados en pesos BF16. No se dispone de datos sobre el numero de tokens de preentrenamiento ni sobre la composicion completa del dataset original.

El entrenamiento del ajuste v5 se realizo localmente en una CPU Apple silicon con 128 mini documentos generados sinteticamente. Los datos de entrada incluian texto corto en neerlandes e ingles, precios, fechas, codigos y lineas de cabecera y pie, con tres prompts distintos. La entropia cruzada media en modo teacher-forced sobre 12 ejemplos sinteticos adicionales paso de 0,5310 a 0,1037 tras el ajuste. La validacion usa el mismo generador que el entrenamiento, por lo que no mide generalizacion a documentos reales. No se usaron documentos personales.

Ademas de los pesos, el modelo incluye una plantilla Jinja que convierte un prompt de usuario terminado en "What is in this picture?" en la instruccion de extraccion, para evitar encabezados repetidos en paginas densas. Para transcripcion se recomienda el prompt "Extract the text in the image." con decodificacion greedy.

## Capacidades

- Extraccion de texto (OCR) de imagenes de documentos, con preservacion de la grafia original, incluidos errores.
- Lectura de texto impreso y, segun la model card, soporte orientado a escritura manuscrita (aunque sin garantias de calidad).
- Procesamiento de documentos con precios, fechas, codigos y lineas de cabecera y pie.
- Conversacion multimodal image-text-to-text mediante plantilla de chat.
- Transcripcion de documentos completos mediante un runner Python externo que combina extraccion nativa, Tesseract para maquetas impresas y un captioner opcional VisionPsy2.
- Salida en dos formatos desde el runner: transcripcion unica y descripcion Markdown separada.
- Soporte de despliegue en llama.cpp con `llama-mtmd-cli` y en Transformers con safetensors.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni audio.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede extraer lineas de texto con precios y fechas de imagenes de documentos, y el runner externo permite generar una transcripcion y una descripcion Markdown por separado para archivo.
- Lectura de formularios y documentos con codigos: al conservar la grafia original, es adecuado para transcribir identificadores, referencias y fechas sin normalizacion que altere el valor.
- Procesamiento por lotes en local: al ejecutarse con llama.cpp y un GGUF Q5_K_M de unos pocos GB, puede desplegarse en equipos sin GPU dedicada para transcribir paginas escaneadas.
- Integracion en clientes de chat con imagenes: la plantilla Jinja evita el fallo de caption de una linea y fuerza la extraccion de texto cuando el usuario pregunta por el contenido de la imagen.
- Extraccion de texto en documentos mixtos neerlandes-ingles: el ajuste se entreno con texto corto en esos dos idiomas, por lo que es util en entornos administrativos bilingues de esos idiomas.
- Pipeline de revision con doble lectura: el runner puede comparar reescrituras de baja confianza con una lectura literal usando dos modelos instalados, util para marcar lineas dudosas antes de revision humana.
- Prototipado de OCR sobre documentos sinteticos: sirve como base para experimentos de ajuste fino con LoRA en CPU, dado su bajo coste de entrenamiento.

## Benchmarks y rendimiento

La model card solo publica una prueba de regresion de prompt, no benchmarks estandar. Se realizo sobre cuatro imagenes sinteticas adicionales con 174 caracteres de referencia, usando el prompt "What is in this picture?" y decodificacion greedy, con builds Q5_K_M (cuantizacion dinamica para v4 y estandar para v5) y espacios en blanco normalizados:

| Metrica | Ultimate-OCR-4 | Ultimate-OCR-5 |
|---|---|---|
| Ediciones de caracteres (4 imagenes, 174 caracteres de referencia) | 1547 | 0 |
| Entropia cruzada media (teacher-forced, 12 ejemplos) | 0,5310 | 0,1037 |

El autor advierte explicitamente de que esta prueba no establece precision general de OCR ni calidad de escritura manuscrita, y que las captions fuera de tema pueden producir mas ediciones que caracteres de referencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 3,1 GB y el GGUF Q5_K_M mas el `mmproj.gguf` deberian caber en torno a 3-4 GB de memoria, pero el dato no esta confirmado en la model card.
- GPU recomendadas: no disponibles. El autor entreno en CPU Apple silicon, lo que sugiere que la inferencia es viable en CPU.
- Compatibilidad con GPU de consumo: probable en GPUs con 6-8 GB o mas, pero no confirmado por el autor.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` con `-m` y `--mmproj`), Transformers con `model.safetensors`, y un runner Python externo en GitHub.
- Latencia y throughput: no disponibles. Se recomienda `--temp 0 -n 2048` con decodificacion greedy para transcripcion.
- Para documentos largos o densos, la model card recomienda usar recortes separados por pagina o por linea.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros modelos de OCR en la informacion proporcionada. La unica comparacion disponible es con su modelo base:

| Modelo | Parametros | Contexto | Prueba de regresion (ediciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-5 | no disponible | no disponible | 0 | Apache 2.0 | Hugging Face (589 descargas) |
| Ultimate-OCR-4 | no disponible | no disponible | 1547 | no disponible | Hugging Face (modelo base) |

No se identifican en la informacion disponible alternativas comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Riesgo de alucinacion y reescritura: el modelo puede omitir, duplicar, traducir, inventar o reescribir texto. La model card recomienda revisar texto pequeno, fechas, identificadores, orden de tablas, nombres, palabras manuscritas, texto tachado y mezclas de idiomas.
- Validacion limitada: el ajuste se entreno y evaluo con datos sinteticos del mismo generador, por lo que no hay evidencia de generalizacion a documentos reales.
- La prueba de regresion de 4 imagenes es demasiado pequena para extraer conclusiones de precision general.
- Idiomas: solo se mencionan neerlandes e ingles en el entrenamiento; el comportamiento en castellano u otros idiomas no esta documentado.
- Contexto: no se especifica la longitud de contexto, lo que dificulta planificar documentos largos sin troceado.
- Licencia: el modelo se publica bajo Apache 2.0, pero el linaje de entrenamiento original incluye IAM, GNHK y FUNSD, y la model card remite a un NOTICE con los terminos de datos anteriores, incluidos los terminos de investigacion no comercial de IAM. Esto puede afectar al uso comercial y debe revisarse antes de produccion.
- No se incluye ningun modelo de caption externo en el repositorio; el captioner VisionPsy2 es opcional y se ejecuta desde el runner.
- Algunos clientes ignoran la plantilla Jinja, por lo que el comportamiento de extraccion puede degradarse si no se envia el prompt explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-5
- Modelo base Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Runner Python: https://github.com/Gitguy268/Ultimate-OCR-5
