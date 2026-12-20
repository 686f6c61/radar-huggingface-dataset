# artificialpossum/DrawThings-TE

## Resumen

DrawThings-TE es un repositorio de pesos cuantizados de codificadores de texto (text encoders) de reemplazo para la aplicacion DrawThings, una herramienta de generacion de imagenes en local para macOS, iOS y iPadOS. Lo publica el usuario `artificialpossum` en Hugging Face y su proposito es sustituir los ficheros de text encoder originales que DrawThings descarga para distintos modelos de difusion, reduciendo su tamano en disco y en memoria.

El repositorio no contiene un modelo entrenado desde cero, sino conversiones cuantizadas de codificadores Qwen 3 VL (32B y 8B) para su uso con los pipelines Minimax H3, Ideogram 4.6 y Qwen Image 2.1. La cuantizacion aplicada (etiquetada como `i4x`, `i5x` e `i8x`) reduce el peso de los ficheros entre un 25 % y un 36 % respecto a los originales, lo que facilita ejecutar estos flujos en equipos con memoria unificada limitada.

Es relevante porque el cuello de botella de memoria en los pipelines de difusion modernos suele estar en el text encoder, no en el modelo UNet o DiT. Ofrecer variantes cuantizadas de los codificadores permite usar modelos como Minimax H3 o Qwen Image 2.1 en hardware Apple con 16-32 GB de memoria unificada. El repo ocupa 41,0 GB en total y no tiene descargas ni valoraciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto multimodal tipo Qwen 3 VL (no se detalla la arquitectura interna en la model card) |
| Parametros totales | 32B (variante qwen_3_vl_32b_50_i4x) y 8B (variante qwen_3_vl_8b_instruct_i5x) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `i4x`, `i5x`, `i8x` (cuantizacion de enteros propietaria de DrawThings) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `.ckpt` (formato de checkpoint de DrawThings) |

## Arquitectura y entrenamiento

El repositorio no documenta ningun proceso de entrenamiento propio: se trata de conversiones de codificadores de texto Qwen 3 VL (Vision-Language) a formatos cuantizados compatibles con DrawThings. La model card indica que la variante de 32B se obtiene a partir de un fichero `qwen_3_vl_32b_50_i8x.ckpt` que pesa 26,5 GB y se sustituye por un `i4x` de 17 GB; la variante de 8B parte de un `qwen_3_vl_8b_instruct_q8p.ckpt` de 8,4 GB y se sustituye por un `i5x` de 6,36 GB. El sufijo numerico (`_50_`) sugiere una tasa de cuantizacion del 50 % de los pesos, aunque la model card no lo confirma.

No se especifican detalles sobre el dataset de entrenamiento, el numero de tokens, ni si los modelos base Qwen 3 VL recibieron RLHF o DPO. La innovacion tecnica relevante es la propia cuantizacion: DrawThings usa un esquema de cuantizacion por bloques con escalas por grupo (`i4x`, `i5x`, `i8x`) que permite reducir el espacio de pesos manteniendo la fidelidad numerica suficiente para la codificacion de prompts de texto a imagen. El proceso de instalacion exige renombrar el fichero descargado al nombre esperado por DrawThings (por ejemplo, descargar `qwen_3_vl_32b_50_i4x.ckpt` y renombrarlo a `qwen_3_vl_32b_50_i8x.ckpt`), lo que indica que DrawThings carga por nombre de fichero sin comprobar el contenido.

## Capacidades

- Codificacion de texto para pipelines de difusion: convierte prompts en embeddings que alimentan el UNet/DiT de modelos como Minimax H3, Ideogram 4.6 y Qwen Image 2.1.
- Compatibilidad con DrawThings: los ficheros `.ckpt` estan disenados para colocarse en la carpeta de modelos de DrawThings y ser cargados automaticamente por nombre.
- Reduccion de huella de memoria: las variantes cuantizadas permiten ejecutar los pipelines con menos RAM/VRAM que los codificadores originales.
- No se documentan capacidades de generacion de texto, razonamiento, tool calling, agentes, vision ni audio: el modelo actua exclusivamente como componente de codificacion dentro de un pipeline text-to-image.
- No se documenta soporte multilingue explicito, aunque los Qwen 3 VL base suelen cubrir varios idiomas; la model card no lo confirma.

## Casos de uso

- Generacion de imagenes en local con DrawThings en Mac con memoria unificada limitada: sustituir el text encoder original (26,5 GB) por la variante `i4x` (17 GB) permite cargar Minimax H3 en equipos de 24-32 GB de memoria unificada.
- Uso de Ideogram 4.6 en iPad o iPhone con DrawThings: la variante `i5x` de 6,36 GB reduce el consumo frente a los 8,4 GB del `q8p` original, haciendo viable el pipeline en dispositivos con 8-12 GB de RAM.
- Ejecucion de Qwen Image 2.1 y Qwen Image 2.1 Turbo en Mac con 16 GB: el codificador de 6,36 GB deja mas margen para el modelo de difusion y los buffers de atencion.
- Despliegue de flujos de generacion de imagenes en produccion sobre hardware Apple (Mac Studio, MacBook Pro): reduce el tiempo de carga del modelo y la presion de memoria en inferencia por lotes.
- Pruebas comparativas de calidad de cuantizacion: permite evaluar la degradacion perceptible entre `i4x`, `i5x` e `i8x` en prompts reales, util para decidir que variante usar en cada pipeline.
- Integracion en scripts de automatizacion de DrawThings (por ejemplo, generacion por lotes desde CLI): al ser ficheros `.ckpt` con nombres predecibles, se pueden intercambiar por script segun el pipeline objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de imagen (FID, CLIP score, etc.) ni comparaciones numericas entre las variantes cuantizadas y los codificadores originales.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: al menos el tamano del fichero del text encoder mas el del modelo de difusion y los buffers. Para `qwen_3_vl_32b_50_i4x` (17 GB) se recomienda un minimo de 24-32 GB de memoria unificada; para `qwen_3_vl_8b_instruct_i5x` (6,36 GB) se recomienda un minimo de 12-16 GB.
- GPU recomendadas: no aplica GPU dedicada en el sentido tradicional; DrawThings esta optimizado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documenta soporte para CUDA ni ROCm en esta model card.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada de 16 GB o superior (variante 8B) y 32 GB o superior (variante 32B). En GPUs NVIDIA consumer no se documenta compatibilidad.
- Opciones de despliegue: DrawThings (macOS, iOS, iPadOS). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ckpt` y el uso como text encoder de difusion no encajan con esos servidores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrawThings-TE (este repo) | 32B y 8B (cuantizados) | No disponible | `.ckpt` | No disponible | Hugging Face, 0 descargas |
| Qwen 3 VL 32B original | 32B | No disponible | safetensors/GGUF | No disponible en esta ficha | Hugging Face (Qwen) |
| Qwen 3 VL 8B Instruct original | 8B | No disponible | safetensors/GGUF | No disponible en esta ficha | Hugging Face (Qwen) |
| Text encoders originales de DrawThings | No disponible | No disponible | `.ckpt` | No disponible | Distribucion via DrawThings |

La comparativa se limita a los codificadores base Qwen 3 VL y a los ficheros originales que este repo sustituye. No se dispone de datos de rendimiento ni de licencia de las alternativas en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si el uso comercial esta permitido. Antes de usar en produccion hay que verificar la licencia de los modelos Qwen 3 VL subyacentes y la del propio repositorio.
- Sin benchmarks: no hay evidencia publicada de la perdida de calidad de imagen al usar las variantes cuantizadas frente a los codificadores originales.
- Instalacion manual y propensa a errores: requiere descargar el fichero y renombrarlo al nombre esperado por DrawThings; un renombrado incorrecto puede provocar que la aplicacion cargue el fichero equivocado o falle.
- Dependencia de DrawThings: los ficheros `.ckpt` no son directamente utilizables en otros frameworks (diffusers, ComfyUI, etc.) sin conversion.
- Sin soporte documentado fuera de Apple Silicon: no se indica compatibilidad con CUDA, ROCm ni CPU.
- Riesgo de alucinacion en la codificacion de prompts: como cualquier text encoder de difusion, puede ignorar o malinterpretar partes del prompt, especialmente en prompts largos o con multiples objetos; la cuantizacion puede acentuar este efecto.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni issues que permitan evaluar su fiabilidad a largo plazo.
- Fecha de creacion futura (2026-12-19) en los metadatos: conviene verificar la integridad de los ficheros antes de usarlos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/artificialpossum/DrawThings-TE
- Fichero qwen_3_vl_32b_50_i4x.ckpt: https://huggingface.co/artificialpossum/DrawThings-TE/blob/main/qwen_3_vl_32b_50_i4x.ckpt
- Fichero qwen_3_vl_8b_instruct_i5x.ckpt: https://huggingface.co/artificialpossum/DrawThings-TE/blob/main/qwen_3_vl_8b_instruct_i5x.ckpt
- DrawThings (aplicacion): no se proporciona enlace en la informacion disponible
