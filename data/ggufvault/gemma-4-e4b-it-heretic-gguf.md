# ggufvault/gemma-4-E4B-it-heretic-GGUF

## Resumen

gemma-4-E4B-it-heretic (GGUF) es una cuantizacion en formato GGUF generada por ggufvault a partir del modelo coder3101/gemma-4-E4B-it-heretic, que a su vez deriva de google/gemma-4-E4B-it. Se trata de una variante "abliterated/decensored" del modelo multimodal Gemma 4 E4B, en la que se ha reducido el comportamiento de rechazo (3/100 rechazos frente a 99/100 del modelo original, con una divergencia KL de 0,0058). El repositorio distribuye pesos cuantizados estáticos en llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal mmproj, pensados para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve la necesidad de ejecutar un modelo multimodal de visión y texto de aproximadamente 8.000 millones de parametros en hardware de consumo, manteniendo el soporte de tool calling, razonamiento con etiquetas think y conversaciones multi-turno en formato Gemma 4 Turn Format. La relevancia actual reside en que ofrece una alternativa sin filtros de rechazo con licencia apache-2.0 y pesos abiertos en GGUF, lo que facilita su integración en pipelines locales y agentes.

La arquitectura declarada es Gemma4ForConditionalGeneration, con 7.518.069.290 parámetros en los pesos completos segun los metadatos del Hub (etiquetados como 8.00B en la model card). La longitud de contexto nativa no se indica en la información proporcionada, aunque los benchmarks del modelo base incluyen evaluación MRCR v2 a 128k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, image-text-to-text / any-to-any) |
| Parametros totales | 7.518.069.290 (metadatos del Hub); 8.00B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark del modelo base mide MRCR v2 a 128k) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas); IQ4_NL, IQ4_XS, IQ3_M disponibles en el repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) con mmproj para la parte multimodal; libreria declarada: transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion estática K-quant realizada con llama.cpp sobre las cuatro precisiones Q8_0, Q6_K, Q5_K_M y Q4_K_M, más un proyector mmproj que habilita la entrada de imágenes. La arquitectura de origen es Gemma4ForConditionalGeneration, un transformer multimodal con capacidades de visión y audio (los benchmarks del modelo base reportan CoVoST y FLEURS). La cuantizacion se ha calibrado con el corpus "bartowski_v6" de GGUFVault, una mezcla híbrida de chat, tool calling, código y cadena de pensamiento compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

El ajuste heretic/abliterated se realizó sobre el modelo base para eliminar el comportamiento de rechazo, manteniendo una divergencia KL de 0,0058 respecto al original. La plantilla de chat es Gemma 4 Turn Format (16.303 caracteres) lista para modo --jinja, con tokens de parada `<turn|>` y `<eos>`. Los parámetros de muestreo recomendados en generation_config.json son temperature=1.0, top_p=0.95 y top_k=64. No se ha especificado el número de tokens de entrenamiento ni la composición del dataset de preentrenamiento del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno en formato Gemma 4 Turn Format.
- Entrada y razonamiento multimodal de imagen y texto (pipeline image-text-to-text, archivos mmproj incluidos).
- Capacidades de audio declaradas en los benchmarks del modelo base (CoVoST, FLEURS).
- Razonamiento con modo de pensamiento (etiquetas think) y cadena de pensamiento.
- Soporte de tool calling y function calling (la plantilla Jinja incluye formateo de parámetros de herramientas).
- Capacidades de agente y razonamiento multi-paso (medido con Tau2 en el modelo base).
- Generación de código y matemáticas (LiveCodeBench v6, Codeforces ELO, AIME 2026, GSM8K en calibración).
- Visión documental y matemática visual (MMMU Pro, OmniDocBench, MATH-Vision).
- Multilingue (MMMLU evaluado; la lista concreta de idiomas no está disponible).
- Comportamiento reducido de rechazo ("decensored"), adecuado para contenidos sin filtros.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con la plantilla Gemma 4 Turn Format y soporte de tool calling, útil para integrar consultas a APIs de pedidos o reservas en un asistente local.
- Agente local con herramientas: gracias a la integración de function calling en la plantilla Jinja y su ejecución en llama.cpp/Ollama, puede servir como cerebro de agentes que llaman a funciones en un entorno de escritorio sin salida a la nube.
- Análisis de documentos visuales: con el proyector mmproj puede extraer texto y tablas de capturas y escaneos, alineado con los resultados de OmniDocBench y MATH-Vision del modelo base.
- Generación de código asistida en IDE: el soporte de cadena de pensamiento y los resultados de LiveCodeBench v6 del modelo base (52,0%) lo hacen adecuado para autocompletado y revisión de código con modelos locales cuantizados en Q4_K_M.
- Investigación en seguridad de modelos: al ser una variante abliterated, resulta útil para estudiar alineamiento, tasas de rechazo y robustez de filtros comparando con el modelo original (3/100 frente a 99/100 rechazos).
- Despliegue en hardware sin GPU dedicada o con VRAM limitada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU o GPUs de consumo mediante Ollama y LM Studio para prototipado offline.
- Aplicaciones de transcripción y comprensión de audio (si el despliegue por mmproj lo soporta): los datos CoVoST y FLEURS del modelo base señalan uso potencial en subtitulado y consultas de voz.

## Benchmarks y rendimiento

Los datos siguientes pertenecen al modelo base (pre-cuantización) según la model card, y sirven de referencia para esta versión GGUF.

| Metrica | gemma-4-E4B-it-heretic | google/gemma-4-E4B-it |
| :--- | :---: | :---: |
| Divergencia KL | 0.0058 | 0 (por definición) |
| Rechazos | 3/100 | 99/100 |

| Benchmark | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (sin think) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| MMLU Pro | 85.2% | 82.6% | 69.4% | 60.0% | 67.6% |
| AIME 2026 sin herramientas | 89.2% | 88.3% | 42.5% | 37.5% | 20.8% |
| LiveCodeBench v6 | 80.0% | 77.1% | 52.0% | 44.0% | 29.1% |
| Codeforces ELO | 2150 | 1718 | 940 | 633 | 110 |
| GPQA Diamond | 84.3% | 82.3% | 58.6% | 43.4% | 42.4% |
| Tau2 (media de 3) | 76.9% | 68.2% | 42.2% | 24.5% | 16.2% |
| BigBench Extra Hard | 74.4% | 64.8% | 33.1% | 21.9% | 19.3% |
| MMMLU | 88.4% | 86.3% | 76.6% | 67.4% | 70.7% |
| MMMU Pro | 76.9% | 73.8% | 52.6% | 44.2% | 49.7% |
| OmniDocBench 1.5 (distancia de edición, menor mejor) | 0.131 | 0.149 | 0.181 | 0.290 | 0.365 |
| MATH-Vision | 85.6% | 82.4% | 59.5% | 52.4% | 46.0% |
| MedXPertQA MM | 61.3% | 58.1% | 28.7% | 23.5% | - |
| CoVoST | - | - | 35.54 | 33.47 | - |
| FLEURS (menor mejor) | - | - | 0.08 | 0.09 | - |
| MRCR v2 8 needle 128k (media) | 66.4% | 44.1% | 25.4% | 19.1% | 13.5% |

No se han publicado mediciones de benchmarks específicas sobre las cuantizaciones GGUF de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,5 GB en Q8_0, 6,5 GB en Q6_K, 5,5 GB en Q5_K_M y 4,5 GB en Q4_K_M para los ~7,5-8B parámetros (cálculo orientativo segun el tamaño del modelo; no confirmado en la información proporcionada).
- GPUs recomendadas: para cuantizaciones Q8_0 se recomienda una GPU con 12 GB o más (RTX 4070, RTX 4090, A100, H100); para Q4_K_M basta con 8 GB (RTX 3060 Ti/4060).
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB con Q4_K_M/Q5_K_M; las cuantizaciones mayores requieren 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con endpoints segun los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
| :--- | :--- | :--- | :--- | :--- | :--- |
| gemma-4-E4B-it-heretic (GGUF, este repo) | ~7,5-8B | no disponible | apache-2.0 | GGUF (Q8_0 a Q4_K_M) + mmproj | Variante sin filtros de rechazo, multimodal |
| google/gemma-4-E4B-it | ~7,5-8B | no disponible | apache-2.0 | safetensors (original) | Modelo base oficial; 99/100 rechazos |
| coder3101/gemma-4-E4B-it-heretic | ~7,5-8B | no disponible | apache-2.0 | safetensors | Modelo heretic del que derivan estos GGUF |
| Gemma 4 E2B | menor | no disponible | apache-2.0 | safetensors | 60,0% MMLU Pro, 19,1% MRCR v2 128k |
| Gemma 3 27B (sin think) | 27B | no disponible | apache-2.0 | safetensors | 67,6% MMLU Pro, 13,5% MRCR v2 128k; mayor tamaño pero peor contexto largo |

## Limitaciones y advertencias

- Sesgos: el ajuste "abliterated/decensored" elimina el comportamiento de rechazo, lo que implica riesgo de producir contenido inapropiado o sin filtros; no se documenta ningún análisis de sesgos en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de este tamaño (MMLU Pro 69,4% y GPQA Diamond 58,6% en el modelo base), mayor en cuantizaciones Q4_K_M.
- Limitaciones de contexto e idioma: la longitud de contexto nativa no se documenta en la información proporcionada; el rendimiento en contexto largo del E4B es limitado (25,4% en MRCR v2 128k) frente a variantes mayores.
- Restricciones de licencia: licencia apache-2.0, comercial permitida, pero el autor del ajuste heretic no publica términos adicionales; conviene verificar el uso del modelo base Google Gemma 4.
- Caveats para producción: los benchmarks corresponden al modelo base y no a las cuantizaciones GGUF; las cuantizaciones estáticas K-quant introducen degradación no medida; el modelo tiene 0 descargas y 0 likes en el Hub (recurso reciente sin validación comunitaria); el archivo mmproj debe descargarse para usar visión.
- No se recomienda su uso en entornos donde se exija un comportamiento de rechazo ante contenido sensible.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/gemma-4-E4B-it-heretic-GGUF
- Modelo base heretic: https://huggingface.co/coder3101/gemma-4-E4B-it-heretic
- Upstream original: https://huggingface.co/google/gemma-4-E4B-it
- Cuantizaciones iQuants (i1-GGUF): https://huggingface.co/ggufvault/gemma-4-E4B-it-heretic-i1-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
