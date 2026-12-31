# moganai/MoganOCR-TR

## Resumen

MoganOCR-TR es un modelo de vision-lenguaje (VLM) de 2.000 millones de parametros especializado en OCR y comprension de documentos en turco. Lo desarrolla MoganAI y se construye como un ajuste fino completo de Qwen/Qwen3.5-2B, incluyendo el codificador de vision, sobre 357.763 paginas de las cuales el 77 % son turcas. Su tarea concreta es recibir la imagen de una pagina y transcribirla integra en orden de lectura como Markdown, con tablas en HTML y formulas en LaTeX.

El modelo es relevante porque ataca un nicho poco cubierto: el OCR de alta fidelidad sobre documentos turcos, incluyendo escaneos antiguos, formularios, manuscritos y tablas complejas. Con solo 2B de parametros obtiene 89,9 en TurkishOCR-Bench (TOB), cuarto puesto de 18 modelos y primero entre los modelos especificos de OCR, por delante de modelos generalistas cientos de veces mas grandes. El prompt de uso es fijo ("Sayfayı markdown olarak yaz.") y el autor recomienda decodificacion voraz con las etiquetas think desactivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) basada en Qwen3.5-2B, ajuste fino completo con codificador de vision |
| Parametros totales | 2B (segun la model card; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM: `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes cuantizadas) |
| Idiomas soportados | Turco (tr) e ingles (en); entrenamiento con 77 % de paginas turcas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,6 GB), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

MoganOCR-TR es un ajuste fino completo (full fine-tune) de Qwen/Qwen3.5-2B, un modelo de vision-lenguaje de 2B de parametros, incluyendo el codificador de vision. El modelo recibe una imagen de pagina y genera la transcripcion completa en orden de lectura, con un formato de salida estricto: texto, encabezados y listas en Markdown; tablas en HTML con celdas combinadas mediante `rowspan` y `colspan`; formulas en LaTeX inline (`$...$`) y en bloque (`$$...$$`); y encabezados y pies de pagina delimitados con `<header>...</header>` y `<footer>...</footer>`.

El entrenamiento se realizo sobre 357.763 paginas, de las que el 77 % son turcas. No se detallan en la informacion disponible el numero total de tokens, la composicion completa del dataset ni si hubo fases de RLHF o DPO. El repositorio incluye ademas una cabeza MTP (`mtp.safetensors`) entrenada especificamente para este modelo, que habilita decodificacion especulativa en vLLM con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`, con una mejora de velocidad de 1,73x en peticiones individuales y 1,22x con 64 peticiones concurrentes sobre RTX PRO 6000. El procesador acepta imagenes de hasta 4.194.304 pixeles por defecto, de modo que una pagina A4 a 200 dpi entra sin reescalado (unos 3.800 tokens visuales).

## Capacidades

- Transcripcion OCR de paginas completas en orden de lectura, con salida estructurada en Markdown.
- Conversion de tablas a HTML con soporte de celdas combinadas (`rowspan` y `colspan`).
- Reconocimiento de formulas matematicas y conversion a LaTeX (inline y en bloque).
- Deteccion y marcado de encabezados y pies de pagina repetidos (`<header>` y `<footer>`).
- Transcripcion de texto manuscrito tal cual aparece, sin corregir errores ortograficos del autor.
- Transcripcion de elementos visibles como numeros de pagina, notas al pie y marcas de agua.
- Comprension de documentos escaneados antiguos (por ejemplo, paginas del Boletin Oficial de 2001), formularios, recibos, facturas, diapositivas y libros academicos.
- Capacidad conversacional heredada del modelo base (pipeline `image-text-to-text`), aunque el uso previsto es el prompt fijo de OCR.
- Soporte de decodificacion especulativa mediante cabeza MTP incluida en el repositorio.
- Capacidades multilingues limitadas a turco e ingles.

## Casos de uso

- Digitalizacion masiva de archivos turcos: procesar lotes de paginas escaneadas (incluidos documentos historicos como boletines oficiales) y generar Markdown estructurado listo para indexar en un buscador o base de datos documental, aprovechando que el modelo maneja escaneos antiguos y de baja calidad.
- Extraccion de tablas de informes financieros y academicos: el modelo convierte tablas complejas con celdas combinadas a HTML, lo que permite alimentar pipelines de extraccion de datos sin pasar por heuristicas fragiles de deteccion de lineas.
- Procesamiento de facturas, recibos y formularios: la transcripcion fiel de todos los elementos visibles (numeros de pagina, notas, marcas de agua) facilita la captura de documentos administrativos turcos en flujos de contabilidad o gestion documental.
- Conversion de articulos academicos con formulas: la salida LaTeX para formulas en bloque permite reconstruir papers en Markdown/LaTeX para repositorios de conocimiento o herramientas de lectura.
- Digitalizacion de manuscritos y archivos historicos: el modelo transcribe la escritura tal cual, preservando la ortografia original, lo que es adecuado para archivos y proyectos de humanidades digitales que necesitan fidelidad al documento fuente.
- Automatizacion de accesibilidad documental: generar versiones Markdown de documentos escaneados para lectores de pantalla o sistemas de busqueda full-text, con encabezados y pies de pagina correctamente delimitados.
- Integracion en pipelines de RAG documental: desplegado en vLLM con contexto de 32.768 tokens y decodificacion especulativa MTP, puede servir paginas a un sistema de recuperacion aumentada en produccion con latencia reducida.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| TurkishOCR-Bench (TOB) | 89,9 | 4.º de 18 modelos; 1.º entre modelos especificos de OCR |
| Texto turco (Text_TR) | 2.º puesto | Solo por detras de GPT-6.1 Sol |

Detalles del benchmark: TurkishOCR-Bench contiene 488 paginas dificiles de 368 documentos en 10 categorias (academico, tablas, formulas, escaneados, Boletin Oficial antiguo y nuevo, libros, recibos/facturas/formularios, diapositivas y manuscritos), con verdad de referencia verificada por humanos y 115.116 pruebas unitarias. La metrica principal es TOB = (Text_TR + Table + Formula) / 3, con tablas evaluadas por TEDS, formulas en bloque por CDM y Text_TR como media geometrica de precision en pruebas unitarias y usabilidad de pagina. El autor advierte de que las paginas se eligieron por ser dificiles y que los resultados comparan modelos, no representan la precision esperable en un documento medio. Tambien indica que el equipo que construyo el benchmark es el mismo que desarrollo el modelo, que se comprobo que no hubiera solapamiento entre entrenamiento y benchmark, que todos los modelos se puntuan con reglas deterministas y que las salidas en bruto de los 18 modelos se publican con el benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 4,6 GB en safetensors, por lo que la inferencia en bfloat16 requiere aproximadamente 5-6 GB de VRAM mas el overhead de la cache KV (contexto de hasta 32.768 tokens).
- GPU recomendadas: el autor reporta mediciones de decodificacion especulativa sobre RTX PRO 6000; no se publican recomendaciones de GPU concretas.
- Encaje en GPU de consumo: por tamano (2B en bfloat16), es esperable que quepa en GPU de consumo con 8 GB o mas de VRAM, aunque el autor no lo confirma en la informacion disponible.
- Opciones de despliegue: vLLM (con soporte de MTP para decodificacion especulativa) y transformers (`AutoModelForImageTextToText` con `bfloat16` y `device_map="auto"`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: mejora de 1,73x en decodificacion para peticiones individuales y 1,22x con 64 peticiones concurrentes al activar la cabeza MTP en vLLM sobre RTX PRO 6000. No se publican cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TOB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoganOCR-TR | 2B | 32.768 | 89,9 (4.º de 18) | Apache 2.0 | Hugging Face |
| GPT-6.1 Sol | no disponible | no disponible | 1.º en texto turco | propietaria | no disponible |
| Modelos generalistas del benchmark | cientos de veces mayores | no disponible | por detras de MoganOCR-TR en TOB | no disponible | no disponible |

La informacion disponible no identifica los nombres concretos de los otros 17 modelos evaluados en TurkishOCR-Bench, solo que MoganOCR-TR queda por delante de modelos generalistas cientos de veces mayores y por detras de GPT-6.1 Sol en texto turco. No se dispone de datos detallados de alternativas comparables de OCR turco.

## Limitaciones y advertencias

- Riesgo de repeticion: en algunas paginas el modelo puede quedarse repitiendo el mismo texto hasta alcanzar el limite de tokens; el autor sugiere usar `repetition_penalty=1.15` como mitigacion.
- El prompt esta fijado a "Sayfayı markdown olarak yaz." y el autor recomienda decodificacion voraz y etiquetas think desactivadas; desviarse de esta configuracion puede degradar la salida.
- Los resultados del benchmark provienen de un conjunto de paginas deliberadamente dificiles y del mismo equipo que desarrollo el modelo; no deben interpretarse como precision esperable en documentos medios.
- Cobertura linguistica limitada a turco e ingles; no hay soporte declarado para otros idiomas.
- El modelo transcribe manuscritos sin corregir errores ortograficos, lo que puede no ser adecuado si se espera texto normalizado.
- Alucinacion: no se documenta de forma especifica, pero como VLM generativo existe riesgo en paginas degradadas o con contenido ambiguo; no hay datos publicados sobre tasas de error por categoria.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales en la informacion disponible.
- La cabeza MTP solo se ha validado en vLLM; no se documenta su uso en transformers.
- No se publican variantes cuantizadas (GGUF, AWQ, etc.) en el repositorio.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/moganai/MoganOCR-TR)
- [Pagina del modelo en moganai.com](https://moganai.com/en/models/moganocr-tr)
- [Paper en arXiv](https://arxiv.org/abs/2612.41708)
- [Benchmark TurkishOCR-Bench (Space)](https://huggingface.co/spaces/moganai/TurkishOCR-Bench)
- [Modelo base Qwen/Qwen3.5-2B](https://huggingface.co/Qwen/Qwen3.5-2B)
- [Buy Me a Coffee del autor](https://buymeacoffee.com/moganai)
