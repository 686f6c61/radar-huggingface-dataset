# ibm-granite/granite-docling-v2-2b

## Resumen

Granite Docling V2 2B es un modelo compacto de visión-lenguaje desarrollado por el equipo Docling de IBM (publicado bajo la organización `ibm-granite`). Su función es convertir la imagen de una página en DocLang, un vocabulario XML propietario que registra el tipo, la posición (bounding box en una rejilla de 512 × 512) y el orden de lectura de cada elemento, además de su contenido: encabezados, párrafos, listas, tablas con celdas combinadas, fórmulas en LaTeX, código, imágenes con sus pies y el texto impreso dentro de ellas, y cabeceras y pies de página.

El modelo parte de `ibm-granite/granite-4.0-1b` mediante fine-tuning y suma un codificador visual, alcanzando 2.683.522.544 parámetros totales. Sustituye a SmolDocling y a Granite-Docling 258M, y su propuesta de valor es doble: por un lado, la estructura forma parte de la salida (cada elemento lleva tipo y caja), lo que permite exportar a Markdown, HTML o JSON de forma mecánica mediante `docling-core`; por otro, es ligero y rápido (unas 10 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP).

Es relevante ahora porque cubre el pipeline completo de parsing documental en una sola generación, con soporte multilingüe ampliado (12 idiomas declarados, con mejora notable en chino, japonés, coreano, hindi, ruso y árabe respecto a su predecesor) y con licencia Apache 2.0, lo que facilita su integración en productos comerciales de digitalización, RAG y extracción de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (encoder visual + LLM decoder); fine-tune de `ibm-granite/granite-4.0-1b` |
| Parametros totales | 2.683.522.544 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica safetensors; se mencionan ejecuciones en Transformers, vLLM y MLX) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); compatible con vLLM y MLX |

## Arquitectura y entrenamiento

El modelo es un VLM de tipo image-text-to-text construido por fine-tuning sobre el LLM `granite-4.0-1b`, al que se añade un codificador visual para procesar la imagen de la página. La salida no es texto libre, sino DocLang, un vocabulario XML en el que cada etiqueta y cada coordenada de la rejilla 512 × 512 se codifica como un único token. Esto reduce de forma sustancial el coste en tokens de representar la estructura completa de una página frente a alternativas como HTML, y permite validar la salida de forma mecánica y convertirla sin pérdida a `DoclingDocument` y de ahí a Markdown, HTML o JSON. Las tablas usan tokens de celda OTSL (`<ched/>`, `<fcel/>`, `<nl/>` y tokens de combinación), las fórmulas se emiten en LaTeX y el formato en línea (negrita, superíndices, escritura manual) se marca dentro del texto corrido.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, y tampoco menciona si hubo RLHF o DPO. Sí se indica que el modelo incorpora decodificación especulativa MTP (multi-token prediction) para acelerar la inferencia en vLLM, y que admite prompts selectivos que limitan la decodificación a un subconjunto de elementos (solo tablas, solo fórmulas o texto con cajas). El informe técnico está referenciado como arXiv:2611.37727.

## Capacidades

- Conversión de imagen de página a DocLang con tipos de elemento, bounding boxes y orden de lectura.
- Reconocimiento de layout: encabezados, párrafos, listas numeradas, notas al pie, cabeceras y pies de página.
- Reconocimiento de tablas con estructura completa de celdas, celdas de cabecera y celdas combinadas.
- Reconocimiento de fórmulas matemáticas en LaTeX, incluidas fórmulas en línea.
- Detección de código dentro de la página.
- Procesamiento de imágenes: tipo, pie de foto y texto impreso dentro de la figura; el prompt `[<detailed>]` añade una descripción generada.
- OCR multilingüe en 12 idiomas, con refuerzo específico en chino, japonés, coreano, hindi, ruso, árabe y páginas mixtas chino-inglés.
- Lectura de escritura manual (notas y formularios), con menor precisión que el texto impreso.
- Prompts selectivos para decodificar únicamente tablas, únicamente fórmulas o texto con cajas.
- Exportación de la salida a Markdown, HTML o JSON mediante `docling-core`.
- Compatibilidad de despliegue con Transformers, vLLM y MLX; endpoints compatibles según los tags del repo.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso orientado a agentes.

## Casos de uso

- Digitalización masiva de archivos PDF escaneados: el modelo procesa cada página como imagen y emite DocLang con estructura y orden de lectura, lo que permite reconstruir documentos completos exportables a Markdown o JSON sin heurísticas de layout adicionales.
- Construcción de pipelines RAG sobre documentación técnica: al conservar tablas, fórmulas y jerarquía de secciones, el texto extraído mantiene la semántica necesaria para chunking estructurado y recuperación precisa.
- Extracción de tablas financieras o científicas: los tokens OTSL preservan celdas de cabecera y combinaciones, lo que facilita poblar hojas de cálculo o bases de datos a partir de informes en PDF.
- Procesamiento de literatura científica: la conversión de fórmulas a LaTeX y la detección de figuras con sus pies permiten generar versiones estructuradas de papers para motores de búsqueda académica.
- Automatización de back office con formularios: la capacidad de lectura de escritura manual, aunque inferior al texto impreso, habilita la captura de formularios cumplimentados a mano y su conversión a JSON validable.
- Indexación multilingüe de corpus corporativos: con 12 idiomas declarados y mejora específica en CJK y árabe, sirve para digitalizar documentación internacional heterogénea con un único modelo.
- Enriquecimiento de repositorios documentales con descripciones de imágenes: el prompt `[<detailed>]` genera descripciones de figuras, útil para accesibilidad y para búsqueda semántica sobre contenido gráfico.
- Despliegue en entornos con recursos limitados: su tamaño de 2B parámetros y el rendimiento reportado de aproximadamente 10 páginas por segundo en una H100 permiten procesar lotes grandes en infraestructura modesta comparado con VLMs de mayor tamaño.

## Benchmarks y rendimiento

La model card reporta un resultado agregado: 95,8 % de contenido (1 − NED) agrupado sobre 20.502 páginas de diez benchmarks, por delante de todos los sistemas comparados, incluidos modelos de más del doble de tamaño. La distancia de edición baja del 23,3 % con Granite-Docling 258M al 4,2 %. También se indica que la edición Flash del modelo de 2B alcanza una precisión del 94,0 % en el modelo de 500M a unas 18,5 páginas por segundo, y que la edición Flash del 2B opera a unas 12 páginas por segundo.

| Metrica | Valor |
|---|---|
| Contenido 1 − NED (agregado, 20.502 páginas, 10 benchmarks) | 95,8 % |
| Distancia de edición (NED) frente a Granite-Docling 258M | 4,2 % frente a 23,3 % |
| Throughput en 1× H100 con vLLM y MTP | ~10 páginas/s (≈7 sin MTP) |
| Throughput edición Flash 2B | ~12 páginas/s |
| Throughput hermano 500M | ~18,5 páginas/s (94,0 % de precisión) |

No se desglosan en la información disponible resultados por benchmark individual (MMLU, HumanEval, GSM8K u otros), por lo que no se presentan cifras por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,68B parámetros, en fp16 serían necesarios aproximadamente 5,4 GB solo para pesos, más el codificador visual y el KV cache.
- GPU recomendadas: la model card cita una H100 como referencia de throughput (~10 páginas/s con vLLM y MTP).
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU consumer en la información disponible; el tamaño de pesos en fp16 sugiere que cabría en GPUs con 8 GB o más, pero no hay validación publicada.
- Opciones de despliegue: Transformers, vLLM (con decodificación especulativa MTP) y MLX. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~10 páginas/s en una H100 con vLLM y MTP, ~7 sin MTP; ~12 páginas/s para la edición Flash 2B; ~18,5 páginas/s para el hermano de 500M.
- Tamaño del repositorio: 9,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B | 2,68B | No disponible | 95,8 % (1 − NED agregado) | Apache 2.0 | Hugging Face, vLLM, MLX |
| Granite-Docling 258M | 258M | No disponible | NED 23,3 % (frente a 4,2 % del V2) | No disponible en la información | Hugging Face |
| SmolDocling-256M-preview | 256M | No disponible | No disponible | No disponible en la información | Hugging Face |
| Granite Docling V2 500M (hermano) | 500M | No disponible | 94,0 % | No disponible en la información | Hugging Face |

La model card menciona además comparaciones frente a dots.mocr, MinerU 2.5 Pro, Chandra, Unlimited-OCR 2, LightOnOCR 3 y Nemotron 3.5 Parse en el gráfico de precisión frente a velocidad, pero no se proporcionan sus cifras numéricas en la información disponible.

## Limitaciones y advertencias

- La precisión sobre escritura manual es inferior a la de texto impreso, según reconoce la propia model card.
- El formato de salida es DocLang, un vocabulario específico del ecosistema Docling; su uso requiere `docling-core` para la conversión a Markdown, HTML o JSON. No es un modelo de chat generalista.
- No se documentan datos sobre sesgos, composición del dataset de entrenamiento ni evaluaciones de robustez frente a documentos degradados o dominios muy alejados del corpus de entrenamiento.
- Riesgo de alucinación inherente a un modelo generativo: la descripción de imágenes con el prompt `[<detailed>]` y la transcripción de texto pueden introducir contenido no presente en la página.
- La longitud de contexto no está publicada, lo que dificulta planificar el procesamiento de páginas de gran densidad o de doble página.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, por lo que no debe emplearse como agente autónomo.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar las condiciones de los modelos base y de las dependencias del ecosistema Docling antes de un despliegue en producción.
- El rendimiento reportado se mide en una H100; no hay datos publicados de latencia en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Informe técnico: https://arxiv.org/abs/2611.37727
- Paper de OTSL: https://arxiv.org/abs/2305.03393
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo (Space): https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Docling Core: https://github.com/docling-project/docling-core
- Hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Ediciones comerciales Docling en IBM watsonx: https://www.ibm.com/products/docling
