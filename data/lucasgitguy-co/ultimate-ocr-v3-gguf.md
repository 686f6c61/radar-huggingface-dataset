# Lucasgitguy-co/Ultimate-OCR-v3-GGUF

## Resumen

Ultimate-OCR-v3-GGUF es la version cuantizada en formato GGUF de Ultimate-OCR-v3, un modelo multimodal de tipo image-text-to-text especializado en reconocimiento optico de caracteres (OCR) y extraccion de texto de imagenes de documentos. Lo desarrolla el autor independiente Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El modelo parte de una base Qwen3.5 (segun las etiquetas del repositorio) y ha sido afinado sobre el dataset FUNSD para tareas de comprension de documentos escaneados.

El modelo cuenta con 752.393.024 parametros totales (aproximadamente 752 millones), lo que lo situa en la gama de modelos pequenos y desplegables en hardware de consumo. La version GGUF incluye los pesos del modelo de lenguaje en BF16 (`model.gguf`) y el proyector de vision en un fichero separado (`mmproj.gguf`), lo que permite ejecutarlo con la CLI multimodal de llama.cpp (`llama-mtmd-cli`).

Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable localmente para pipelines de digitalizacion de documentos, con cuantizaciones dinamicas propias que reducen la divergencia KL respecto a BF16 en comparacion con cuantizaciones estandar del mismo tipo. El autor mantiene ademas una linea evolutiva con Ultimate-OCR-4 y Ultimate-OCR-4-Autocorrect, orientadas a mejorar el reconocimiento de escritura manuscrita y la correccion ortografica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5, segun etiquetas) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF BF16, Q3_K_M, Q4_K_M, Q5_K_M (variantes dinamicas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model.gguf` + `mmproj.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de tipo image-text-to-text que combina un modelo de lenguaje (identificado en las etiquetas como Qwen3.5) con un proyector de vision separado que transforma las representaciones visuales en tokens comprensibles por el modelo de lenguaje. El repositorio GGUF mantiene el proyector de vision sin cuantizar (`mmproj.gguf`), de modo que las cuantizaciones afectan unicamente al modelo de lenguaje.

El modelo base Ultimate-OCR-v3 fue afinado sobre el dataset `nielsr/funsd`, orientado a comprension de formularios y documentos escaneados. La model card no detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta version GGUF son las cuantizaciones dinamicas: los ficheros `*-dyn-*.gguf` emplean una importance matrix (`imatrix.gguf`) generada a partir de un conjunto de calibracion propio del modelo, asignando mas bits a las capas de embeddings, salida, atencion V, FFN down y bloques de borde. Segun los datos del autor, estas cuantizaciones reducen la divergencia KL frente a BF16 respecto a cuantizaciones planas del mismo tipo (por ejemplo, Q4_K_M dinamica: KLD 0.020853 frente a 0.027305 de la plana). La calibracion y la medicion de KLD se realizaron solo con texto, por lo que la calidad image-to-text no fue medida en ese proceso.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos escaneados y formularios.
- Extraccion de texto a partir de imagenes mediante prompts en lenguaje natural (por ejemplo, "Extract the text in the image.").
- Comprension de documentos de tipo formulario, gracias al ajuste sobre FUNSD.
- Procesamiento multimodal image-text-to-text: acepta imagen y texto como entrada y genera texto.
- Ejecucion local mediante llama.cpp con soporte multimodal (`llama-mtmd-cli`).
- Disponibilidad en multiples formatos derivados del mismo modelo base: GGUF, MLX y OpenVINO.
- Soporte de conversacion (etiqueta `conversational`) y compatibilidad con endpoints.
- No se documentan capacidades de tool calling, razonamiento multi-paso, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de formularios administrativos: el modelo puede extraer los campos de texto de formularios escaneados, aprovechando su ajuste sobre FUNSD para estructuras de documento similares.
- Procesamiento por lotes de facturas y albaranes: al ser un modelo de 752 millones de parametros en GGUF, puede ejecutarse en local sobre lotes de imagenes sin depender de APIs externas, reduciendo costes y manteniendo los datos en la infraestructura propia.
- Archivado y busqueda documental: extraer el texto de escaneos para indexarlo en sistemas de busqueda o repositorios documentales.
- Digitalizacion en entornos con hardware limitado: las cuantizaciones Q3_K_M (427,8 MiB) y Q4_K_M (516,5 MiB) permiten desplegar el modelo en equipos de consumo o en el borde (edge), alli donde no cabe un modelo mayor.
- Preprocesado en pipelines de NLP: usar el modelo como primer paso para convertir imagenes en texto que luego alimente tareas posteriores (clasificacion, extraccion de entidades, resumen).
- Prototipado e investigacion en OCR: el repositorio incluye scripts de calibracion, conjuntos de evaluacion y herramientas (`lvw-calibrate`), lo que facilita reproducir experimentos y comparar cuantizaciones.
- Integracion en aplicaciones de escritorio o moviles mediante llama.cpp, al no requerir GPU dedicada para las cuantizaciones mas pequenas.

## Benchmarks y rendimiento

La model card de esta version GGUF no incluye resultados de benchmarks de OCR (CER/WER) para el modelo en si; remite a la model card del modelo principal para las puntuaciones. Los unicos datos numericos publicados en esta ficha son las divergencias KL de las cuantizaciones dinamicas frente a BF16:

| Fichero | Tamano (MiB) | KLD | Tamano cuantizacion plana (MiB) | KLD plana |
|---|---:|---:|---:|---:|
| `Ultimate-OCR-v3-dyn-Q3_K_M.gguf` | 427,8 | 0,06694 | 449,9 | 0,098369 |
| `Ultimate-OCR-v3-dyn-Q4_K_M.gguf` | 516,5 | 0,020853 | 509,9 | 0,027305 |
| `Ultimate-OCR-v3-dyn-Q5_K_M.gguf` | 634,8 | 0,004023 | 553,9 | 0,009178 |

Como referencia contextual, la model card menciona que Ultimate-OCR-4 (entrenado a partir de este modelo) alcanza un CER de 2,63 % en IAM, 6,07 % en GNHK y 3,49 % en FUNSD. No se han publicado resultados de benchmarks comparativos de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB para el modelo de lenguaje en Q3_K_M/Q4_K_M/Q5_K_M, mas el proyector de vision (`mmproj.gguf`), cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre deberia ser suficiente para las cuantizaciones mas pequenas; el modelo tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso en CPU para las cuantizaciones Q3 y Q4.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (metodo documentado por el autor); tambien existen versiones MLX y OpenVINO del mismo modelo base para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de este modelo que permitan una comparacion cuantitativa fiable con alternativas. A continuacion se comparan caracteristicas estructurales con modelos OCR de gama similar, indicando "no disponible" donde no hay datos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ultimate-OCR-v3-GGUF | 752 M | no disponible | Apache 2.0 | GGUF | OCR especializado, cuantizaciones dinamicas propias |
| Ultimate-OCR-4 | no disponible | no disponible | no disponible | no disponible | Version posterior del mismo autor, mejor CER en manuscrito (IAM 2,63 %) |
| Qwen2.5-VL (variantes pequenas) | no disponible en esta ficha | no disponible | no disponible | safetensors, GGUF | Modelo multimodal generalista de referencia de la familia Qwen |
| Donut | no disponible en esta ficha | no disponible | no disponible | safetensors | Modelo OCR/documento de referencia, orientado a comprension de documentos |

## Limitaciones y advertencias

- La calibracion y la medicion de KLD de las cuantizaciones dinamicas se hicieron solo con texto; la calidad image-to-text de las cuantizaciones no fue medida, por lo que puede degradarse respecto a BF16 de forma no cuantificada.
- El ajuste se realizo sobre FUNSD, un dataset de formularios escaneados; el rendimiento en otros dominios (manuscrito libre, tablas complejas, idiomas distintos del ingles) no esta documentado.
- Los idiomas soportados no se especifican; el dataset de entrenamiento (FUNSD) es en ingles, lo que sugiere un sesgo hacia ese idioma.
- Riesgo de alucinacion en la extraccion de texto: como modelo generativo, puede producir texto no presente en la imagen, especialmente con cuantizaciones agresivas o imagenes de baja calidad.
- No se documentan evaluaciones de sesgo; al ser un modelo pequeno y especializado, su comportamiento fuera del dominio OCR es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud en produccion; se recomienda validacion propia antes de desplegar.
- El modelo tiene 0 likes y un autor independiente sin historial publico de soporte; la mantenibilidad a largo plazo es una consideracion a tener en cuenta.
- El proyector de vision no se cuantiza, por lo que el ahorro de memoria de las cuantizaciones afecta solo al modelo de lenguaje.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Version MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Version OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Version posterior Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Version con autocorreccion: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v3
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Conjunto de calibracion: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3/tree/main/calibration
- Dataset de entrenamiento: https://huggingface.co/datasets/nielsr/funsd
