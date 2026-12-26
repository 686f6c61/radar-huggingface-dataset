# ibrahima2222/ocr-long-horizon-258m

## Resumen

ocr-long-horizon-258m es un modelo de visión-lenguaje (VLM) ultraligero para OCR y conversión de documentos a Markdown, publicado por el usuario ibrahima2222 en Hugging Face. Se construye sobre ibm-granite/granite-docling-258M (257,5 M de parámetros) y utiliza la arquitectura estándar Idefics3ForConditionalGeneration, sin necesidad de trust_remote_code. Está orientado a la extracción de texto con orden de lectura, tablas y estructura de documentos en PDF, con salida en Markdown limpio y separadores de página.

Su rasgo diferencial es la ventana de contexto de 32.768 tokens combinada con una compresión agresiva de la imagen: cada página de 512×512 se reduce a 64 tokens visuales, de modo que hasta 100 páginas caben en una sola pasada (6.400 tokens visuales y 26.368 tokens de Markdown de salida). El modelo se ha entrenado conjuntamente con documentos de una página y documentos cosidos de varias páginas para mantener el rendimiento más allá de las 40 páginas.

La relevancia práctica es que ofrece OCR multilingüe (latino, chino simplificado y tradicional, japonés, coreano, árabe, cirílico, devanagari, griego y hebreo) con licencia Apache-2.0 y despliegue local en transformers, vLLM, SGLang, Docker, Ollama y llama.cpp, con artefactos GGUF de solo 178 MB (Q8_0) más 190 MB de proyector multimodal. Aun así, el propio autor reporta que queda por detrás del modelo base en OmniDocBench cero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje Idefics3ForConditionalGeneration (12 capas de visión + 30 capas de texto) |
| Parametros totales | 257,5 M (según la model card; recuento del Hub sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (rope_theta = 1.000.000) |
| Tipos de cuantizacion | GGUF Q8_0 (178,0 MB, texto), GGUF F16 (331,7 MB, texto), proyector mmproj F16 (190,0 MB); también bf16 en safetensors |
| Idiomas soportados | multilingüe; latino, chino simplificado y tradicional, japonés, coreano, árabe, cirílico, devanagari, griego y hebreo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Idefics3 (modelo condicional de imagen a texto): un codificador de visión de 12 capas que proyecta cada página a 64 tokens visuales y un decodificador de texto de 30 capas con vocabulario multilingüe de 100.352 tokens. El contexto de 32.768 tokens se logra con roPE de base 1.000.000, y el formato de entrada admite varias imágenes por prompt para procesar lotes de páginas. La model card indica que la cuantización de los pesos deriva del modelo base granite-docling-258M.

El entrenamiento combina los conjuntos allenai/olmOCR-mix-1025 y nvidia/OCR-Synthetic-Multilingual-v2, con 28.133 ejemplos de página única y documentos cosidos de entre 2 y 6 páginas (el texto de la model card se trunca en este punto, por lo que no se detalla más). El ajuste se realizó conjuntamente sobre documentos de una sola página y documentos multi-página «one-shot» con marcadores `<!-- Page N -->`, lo que explica la estabilidad declarada al superar las 40 páginas. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Conversión de páginas de documento a Markdown respetando el orden de lectura, con separadores `<!-- Page N -->` entre páginas.
- Procesamiento multi-página en una sola pasada: hasta 100 páginas de 512×512 en un contexto de 32.768 tokens.
- OCR multilingüe en 10 sistemas de escritura (Latn, Hans, Hant, Jpan, Hang, Arab, Cyrl, Deva, Grek, Hebr).
- Comprensión de imagen y texto con plantilla conversacional (apply_chat_template) y modo imagen-texto.
- Generación autocontenida y determinista recomendada (do_sample=False, repetition_penalty=1.05).
- Compatible con los backends de servicio estándar (transformers, vLLM, SGLang, Ollama, llama.cpp) sin código remoto.
- Soporte de tool calling o function calling: no disponible en la información facilitada.
- Modo «thinking» o razonamiento extendido: no disponible.

## Casos de uso

- Digitalización masiva de archivos PDF locales: el CLI parse_pdf.py procesa documentos de hasta 100 páginas con lotes de 10 páginas por pasada, generando un único Markdown coherente gracias a la ventana de 32K y a los marcadores de página.
- Ingesta de documentación para bases RAG: el orden de lectura estable y la separación por página facilitan el troceado posterior y la atribución de citas por página.
- Procesamiento de contratos y expedientes administrativos multilingües en borde: con 178 MB de GGUF Q8_0 más 190 MB de proyector se ejecuta en equipos de escritorio sin GPU dedicada de gama alta.
- Normalización de documentos escaneados en cirílico, árabe, hebreo o devanagari: la model card reporta precisión por escritura notablemente superior a la del modelo base en estos sistemas (por ejemplo, 0,4147 frente a 0,1103 en árabe).
- Pipelines de CI/CD para documentos técnicos: los PDFs de manuales o changelogs se convierten a Markdown versionable en cada commit y se comparan por dif.
- Servicio OpenAI-compatible local con vLLM o SGLang: se expone un endpoint de chat multimodal con límite de 100 imágenes por prompt y longitud máxima de 32K para integrarlo en aplicaciones internas.
- Extracción de tablas y estructura en informes extensos de 40-50 páginas, donde el modelo mantiene un NED medio de 0,4859 según la evaluación del autor.
- Aplicaciones sin conectividad o con requisitos de soberanía de datos: todo el procesamiento ocurre localmente mediante Ollama o llama-mtmd-cli.

## Benchmarks y rendimiento

Evaluación reportada por el autor sobre particiones estrictamente reservadas (shard #50 por escritura) y una prueba continua de 50 páginas:

| Metric | este modelo | granite-docling-258M | SmolVLM-256M-Instruct |
|---|---:|---:|---:|
| Parámetros | 257,5 M | 257,5 M | 256,5 M |
| Contexto nativo | 32.768 | 8.192 | 8.192 |
| PDFs reales (olmOCR-mix-1025, exactitud 1 - NED) | 0,8196 | 0,7522 | 0,2066 |
| PDFs reales (OmniDocBench cero-shot, exactitud 1 - NED) | 0,4407 | 0,5174 | 0,0992 |
| Parsing multilingüe 10 escrituras (1 - NED) | 0,4180 | 0,2163 | 0,0569 |
| NED medio en 50 páginas | 0,4859 | no disponible | 0,8677 |
| NED tras la página 40 (páginas 37-50) | 0,4690 | no disponible | 0,7846 |
| Rendimiento (páginas/s, GPU) | 0,08 | 0,03 | 0,1 |

Exactitud por escritura (1 - NED):

| Escritura | Este modelo | granite-docling-258M |
|---|---:|---:|
| Arab | 0,4147 | 0,1103 |
| Cyrl | 0,3523 | 0,1165 |
| Deva | 0,3867 | 0,0141 |
| Grek | 0,4598 | 0,2688 |
| Hang | 0,4560 | 0,1357 |
| Hans | 0,0867 | 0,0080 |
| Hant | 0,2380 | 0,2699 |
| Hebr | 0,4570 | 0,0414 |
| Jpan | 0,5268 | 0,4273 |
| Latn | 0,8021 | 0,7705 |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, ya que el modelo es específico de OCR.

## Requisitos de hardware

- VRAM estimada: la model card no ofrece cifras de VRAM; las tallas de los artefactos GGUF son 178 MB (Q8_0) y 331,7 MB (F16) para el modelo de texto, más 190 MB para el proyector, por lo que la huella completa en Q8_0 es inferior a 400 MB.
- Cabe con holgura en cualquier GPU de consumo, incluidas RTX 3060/4060 de 8 GB, y en CPU mediante llama.cpp u Ollama. GPU de centro de datos (A100, H100) no son necesarias y solo cobran sentido para servir muchas peticiones concurrentes con vLLM o SGLang.
- Opciones de despliegue documentadas: transformers (o el CLI parse_pdf.py), vLLM (`--max-model-len 32768 --limit-mm-per-prompt image=100`), SGLang (`--context-length 32768`), Docker (Dockerfile incluido), Ollama (Modelfile incluido) y llama.cpp (`llama-mtmd-cli`).
- Latencia y rendimiento: 0,08 páginas/s en GPU según la medición del autor, frente a 0,03 páginas/s de granite-docling-258M y 0,1 páginas/s de SmolVLM-256M-Instruct. Para contexto largo conviene fijar `-c 32768`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento principal (según el autor) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| ocr-long-horizon-258m | 257,5 M | 32.768 | 0,8196 en olmOCR Eval; 0,4180 multilingüe; 0,08 páginas/s | Apache-2.0 | Hugging Face, GGUF, Ollama |
| granite-docling-258M (base) | 257,5 M | 8.192 | 0,7522 en olmOCR Eval; 0,5174 en OmniDocBench; 0,2163 multilingüe; 0,03 páginas/s | no disponible | Hugging Face (IBM Granite) |
| SmolVLM-256M-Instruct | 256,5 M | 8.192 | 0,2066 en olmOCR Eval; 0,0569 multilingüe; 0,1 páginas/s | no disponible | Hugging Face |

El modelo destaca en precisión multilingüe y en horizonte largo (el doble de contexto que sus pares), pero pierde en OmniDocBench cero-shot frente a su propio modelo base, lo que sugiere un compromiso de especialización.

## Limitaciones y advertencias

- El modelo es específico de OCR y documentos: no dispone de capacidades generales de razonamiento, matemáticas, generación de código ni tool calling documentadas.
- En OmniDocBench cero-shot obtiene 0,4407 frente a 0,5174 del modelo base, por lo que en documentos fuera de la distribución de entrenamiento puede degradarse respecto al original.
- El chino simplificado presenta una exactitud muy baja (0,0867 en 1 - NED) y el chino tradicional (0,2380) es ligeramente inferior a la del modelo base (0,2699); conviene validar la salida en estos idiomas.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM; utilícense las tallas de los artefactos publicados.
- Todo el rendimiento declarado procede de evaluaciones del autor (shard #50 reservado y 50 páginas continuas), sin replicación independiente; no hay resultados publicados en MMLU, HumanEval ni GSM8K.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse los términos de los conjuntos de datos de entrenamiento (olmOCR-mix-1025 y OCR-Synthetic-Multilingual-v2) si se redistribuyen derivados.
- El rendimiento de 0,08 páginas/s implica unos 12,5 segundos por página en GPU, lo que limita el uso en escenarios de tiempo real.
- El repo es muy reciente (creado el 26-12-2026) y sin descargas ni likes registrados, por lo que no existe una comunidad que haya validado los artefactos; conviene probar tanto el GGUF como la ruta de transformers antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/ibrahima2222/ocr-long-horizon-258m
- Modelo base granite-docling-258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Dataset allenai/olmOCR-mix-1025: https://huggingface.co/datasets/allenai/olmOCR-mix-1025
- Dataset nvidia/OCR-Synthetic-Multilingual-v2: https://huggingface.co/datasets/nvidia/OCR-Synthetic-Multilingual-v2
- Paper, blog o demo: no disponible en la información facilitada.
