# moganai/MoganOCR-TR-MLX-8bit

## Resumen

MoganOCR-TR-MLX-8bit es la version cuantizada a 8 bits en formato MLX de MoganOCR-TR, un modelo de vision-lenguaje (VLM) de 2.000 millones de parametros especializado en OCR de documentos en turco. Lo desarrolla moganai y esta pensado para ejecutarse en Apple silicon mediante la libreria MLX y el paquete `mlx-vlm`.

El modelo recibe una imagen de una pagina y devuelve la pagina completa en orden de lectura como Markdown, representando las tablas en HTML y las formulas en LaTeX. Esta variante mantiene el codificador visual en bfloat16, lo que la convierte, segun el autor, en la cuantizacion mas cercana al modelo original frente a las versiones de 6 y 4 bits.

Su relevancia actual radica en que ofrece una alternativa local y con licencia Apache 2.0 para el parseo de documentos turcos en equipos con chips Apple, sin depender de servicios en la nube. El repositorio ocupa 2,7 GB y el modelo se apoya en una arquitectura de la familia Qwen 3.5, aunque el tamano exacto de pesos y los parametros activos no estan verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen 3.5 (tag `qwen3_5`); detalles de capas no disponibles |
| Parametros totales | 2.000 millones (2B) segun la model card; recuento sin verificar |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits en MLX (codificador visual en bfloat16); existen variantes 6 bits, 4 bits y GGUF |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La model card indica que se trata de un modelo de la familia Qwen 3.5 con arquitectura de vision-lenguaje y pipeline `image-text-to-text`, disenado para tareas de OCR y parseo de documentos. El modelo base es MoganOCR-TR, del que esta version es una cuantizacion a 8 bits en MLX con el codificador visual conservado en bfloat16 para preservar la fidelidad en la extraccion de caracteres.

No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas mas alla de la propia cuantizacion MLX. La unica recomendacion operativa explicita es enviar una imagen de pagina por peticion con el prompt `Sayfayı markdown olarak yaz.` y temperatura 0.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de paginas de documentos.
- Conversion de la pagina completa a Markdown respetando el orden de lectura.
- Representacion de tablas en HTML y de formulas matematicas en LaTeX.
- Procesamiento de imagenes y texto de forma conversacional (`image-text-to-text`, tag `conversational`).
- Soporte de los idiomas turco e ingles.
- Salida estructurada en Markdown apta para pipelines de document parsing.
- No se documentan capacidades de tool calling, agentes, audio ni modos de razonamiento extendido.

## Casos de uso

- Digitalizacion de archivos turcos: el modelo convierte imagenes de paginas escaneadas en Markdown con tablas en HTML, lo que facilita su indexacion y busqueda posterior.
- Extraccion de tablas financieras o administrativas: al devolver las tablas en HTML, los datos pueden parsearse directamente con librerias de procesamiento de HTML sin rehacer la deteccion de celdas.
- Transcripcion de documentos cientificos o tecnicos: las formulas se emiten en LaTeX, listas para su renderizado o conversion a formatos de publicacion.
- Procesamiento local en Mac con Apple silicon: al distribuirse en MLX 8 bits, permite ejecutar el OCR en un portatil Apple sin conexion a servicios externos.
- Construccion de corpus de entrenamiento: la salida Markdown en orden de lectura sirve para generar datasets de texto limpio a partir de PDF e imagenes.
- Pipelines de ingestion documental en empresas turcas: la licencia Apache 2.0 permite integrar el modelo en flujos internos de gestion documental con requisitos de soberania de datos.
- Prototipado rapido de asistentes de lectura de documentos: la interfaz conversacional de `mlx-vlm` permite probar el modelo con una sola orden de linea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un espacio de Hugging Face llamado TurkishOCR-Bench, pero no incluye cifras de rendimiento en el texto proporcionado.

## Requisitos de hardware

- El repositorio ocupa 2,7 GB; la model card indica 2B parametros, pero no se confirma el tamano real de pesos ni la VRAM necesaria.
- Disenado para Apple silicon (MLX), por lo que el despliegue natural es en Mac con chips de la serie M.
- No se especifican GPU compatibles (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo; MLX no esta orientado a CUDA.
- Opciones de despliegue: `mlx-vlm` (recomendado por el autor); tambien existen variantes GGUF para otros entornos y versiones 6 y 4 bits para reducir memoria.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoganOCR-TR-MLX-8bit | 2B (segun model card) | No disponible | OCR turco, salida Markdown | Apache 2.0 | Hugging Face (MLX) |
| MoganOCR-TR (base) | 2B (segun model card) | No disponible | OCR turco, salida Markdown | Apache 2.0 | Hugging Face |
| MoganOCR-TR-MLX-6bit / 4bit | 2B (segun model card) | No disponible | OCR turco, cuantizacion menor | Apache 2.0 | Hugging Face (MLX) |
| MoganOCR-TR-GGUF | 2B (segun model card) | No disponible | OCR turco, formato GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado con otros modelos de OCR, por lo que no es posible establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El alcance linguistico se limita a turco e ingles; no se garantiza el rendimiento en otros idiomas.
- No hay datos publicados de benchmarks, sesgos ni tasas de alucinacion en la informacion disponible.
- El modelo esta disenado para una imagen de pagina por peticion; no se documenta el manejo de documentos multipagina.
- La cuantizacion a 8 bits puede introducir degradacion respecto al modelo original, aunque el codificador visual se mantiene en bfloat16.
- Depende de MLX y Apple silicon; para otros entornos hay que recurrir a las variantes GGUF.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base MoganOCR-TR.

## Enlaces

- Hugging Face: https://huggingface.co/moganai/MoganOCR-TR-MLX-8bit
- Modelo base: https://huggingface.co/moganai/MoganOCR-TR
- Variante 6 bits: https://huggingface.co/moganai/MoganOCR-TR-MLX-6bit
- Variante 4 bits: https://huggingface.co/moganai/MoganOCR-TR-MLX-4bit
- Variante GGUF: https://huggingface.co/moganai/MoganOCR-TR-GGUF
- Pagina del modelo: https://moganai.com/en/models/moganocr-tr
- Benchmark TurkishOCR-Bench: https://huggingface.co/spaces/moganai/TurkishOCR-Bench
- Repositorio MLX: https://github.com/ml-explore/mlx
