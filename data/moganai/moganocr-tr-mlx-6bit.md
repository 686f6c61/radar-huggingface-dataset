# moganai/MoganOCR-TR-MLX-6bit

## Resumen

MoganOCR-TR-MLX-6bit es la version cuantizada a 6 bits en formato MLX de MoganOCR-TR, un modelo de vision-lenguaje (VLM) de 2.000 millones de parametros especializado en OCR de documentos en turco. Lo desarrolla moganai y esta pensado para Apple silicon: recibe una imagen de pagina y devuelve el contenido completo en orden de lectura como Markdown, con las tablas en HTML y las formulas en LaTeX.

El modelo base esta construido sobre la arquitectura qwen3_5 y se distribuye con licencia Apache 2.0, lo que permite uso comercial. Esta variante concreta mantiene el codificador de vision en bfloat16 y cuantiza el resto a 6 bits, buscando un equilibrio entre velocidad y fidelidad de reconocimiento respecto a las versiones de 8 y 4 bits.

Su relevancia reside en cubrir un nicho poco atendido: el parseo estructurado de documentos turcos (facturas, formularios, informes) hacia Markdown y LaTeX, ejecutable de forma local en equipos Apple con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en qwen3_5 (familia del modelo base) |
| Parametros totales | 2B (segun la model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); el codificador de vision en bfloat16 |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

MoganOCR-TR-MLX-6bit es una cuantizacion de MoganOCR-TR, que emplea una arquitectura de vision-lenguaje derivada de qwen3_5. En esta variante MLX, la parte de lenguaje se cuantiza a 6 bits mientras el vision encoder permanece en bfloat16 para preservar la calidad de extraccion visual. El modelo procesa una imagen de pagina y genera la transcripcion completa como secuencia de texto estructurado con Markdown, tablas HTML y formulas LaTeX.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO o datos sinteticos) no estan disponibles en la informacion proporcionada. La model card no documenta el procedimiento de cuantizacion mas alla de indicar que proviene de MoganOCR-TR y que existe un benchmark asociado, TurkishOCR-Bench.

## Capacidades

- OCR de documentos turcos: transcribe una pagina completa en orden de lectura.
- Salida estructurada en Markdown, con tablas en HTML y formulas en LaTeX.
- Procesamiento de imagenes de pagina individual (image-text-to-text).
- Interaccion conversacional segun las etiquetas del repositorio.
- Uso multilingue limitado a turco e ingles.
- Ejecucion local en Apple silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de archivos turcos en Mac: procesar lotes de facturas y formularios con el prompt "Sayfayı markdown olarak yaz." y temperatura 0 para obtener Markdown consistente.
- Extraccion de tablas financieras: convertir tablas de estados de cuenta turcos a HTML estructurado para su posterior parseo.
- Conversion de articulos academicos: generar Markdown con formulas LaTeX a partir de PDFs renderizados como imagen.
- Pipeline RAG sobre documentos turcos: alimentar un indice de recuperacion con Markdown limpio extraido de escaneos.
- Prototipado offline en portatiles Apple: ejecutar OCR sin servicios en la nube para documentos sensibles.
- Normalizacion de formularios administrativos: convertir escaneos en texto estructurado para validacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Existe un benchmark asociado del autor (TurkishOCR-Bench) en Hugging Face Spaces, pero no se incluyen cifras en la model card.

## Requisitos de hardware

- Disenado para Apple silicon con MLX; no se indica VRAM concreta.
- Tamano del repositorio: 2.2 GB, orientativo del peso en disco.
- Requiere `mlx-vlm` para la inferencia.
- El codificador de vision en bfloat16 aumenta el uso de memoria frente a la version 4bit.
- No se documentan latencias ni throughput.
- Alternativas de despliegue: versiones 8bit, 4bit y GGUF mencionadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MoganOCR-TR-MLX-6bit | 2B | no disponible | Apache 2.0 | MLX safetensors | 6 bits, vision en bfloat16 |
| MoganOCR-TR-MLX-8bit | 2B | no disponible | Apache 2.0 | MLX safetensors | Mayor fidelidad, mayor tamano |
| MoganOCR-TR-MLX-4bit | 2B | no disponible | Apache 2.0 | MLX safetensors | Menor tamano, mayor perdida |
| MoganOCR-TR-GGUF | 2B | no disponible | Apache 2.0 | GGUF | Para llama.cpp y otros |

No se dispone de comparativas con modelos OCR de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Soporte linguistico restringido a turco e ingles.
- Orientado a Apple silicon via MLX; en otras plataformas conviene usar la version GGUF o el modelo original.
- Procesa una sola pagina por peticion.
- Posible degradacion frente a la version 8bit por la cuantizacion a 6 bits.
- Riesgo de alucinacion en texto manuscrito o imagenes de baja calidad no documentado.
- Licencia Apache 2.0 permite uso comercial; se recomienda revisar terminos del modelo base.
- No se han publicado benchmarks que permitan cuantificar la perdida de precision.

## Enlaces

- Hugging Face: https://huggingface.co/moganai/MoganOCR-TR-MLX-6bit
- Modelo base: https://huggingface.co/moganai/MoganOCR-TR
- Version 8bit: https://huggingface.co/moganai/MoganOCR-TR-MLX-8bit
- Version 4bit: https://huggingface.co/moganai/MoganOCR-TR-MLX-4bit
- Version GGUF: https://huggingface.co/moganai/MoganOCR-TR-GGUF
- Pagina del modelo: https://moganai.com/en/models/moganocr-tr
- Benchmark TurkishOCR-Bench: https://huggingface.co/spaces/moganai/TurkishOCR-Bench
- Repositorio MLX: https://github.com/ml-explore/mlx
- Apoyo al autor: https://buymeacoffee.com/moganai
