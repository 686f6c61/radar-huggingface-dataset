# ggufvault/gemma-4-12B-it-i1-GGUF

## Resumen

Este repositorio contiene versiones cuantizadas en formato GGUF del modelo google/gemma-4-12B-it, generadas por el usuario ggufvault mediante llama.cpp con cuantización ponderada por matriz de importancia (imatrix). Se ofrecen únicamente los tipos IQ4_NL e IQ4_XS, orientados a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con un tamaño de repositorio de 21,3 GB y 11.907.350.576 parámetros en los pesos completos del modelo base.

El modelo subyacente es un Gemma 4 de 12B en variante Unified (arquitectura Gemma4UnifiedForConditionalGeneration, identificador gemma4_unified), con capacidades multimodales declaradas en las etiquetas (image-text-to-text, any-to-any), plantilla de chat Gemma 4 Turn Format y licencia Apache 2.0. Su relevancia práctica reside en que permite ejecutar un modelo de 12B con contexto largo (evaluado en MRCR v2 a 128k) en hardware de consumo mediante cuantizaciones de 4 bits optimizadas con imatrix, manteniendo el soporte de tool calling y razonamiento del modelo original.

La ficha documenta las especificaciones de esta edición cuantizada y los benchmarks publicados por el autor del modelo base; los datos internos exactos de entrenamiento del modelo original no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified), transformer multimodal |
| Parametros totales | 11.907.350.576 (~11,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; benchmarks evaluados a 128k}
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (plantilla Jinja2 embebida en tokenizer.chat_template, lista para --jinja) |

Datos adicionales del repositorio: pipeline text-generation; tamaño del repo 21,3 GB; descargas 4720; likes 0; creado el 2026-12-21 y actualizado el 2026-12-24. Parámetros de muestreo recomendados en generation_config.json: temperature=1.0, top_p=0.95, top_k=64. Tokens de parada/EOS: `<turn|>` y `<eos>`.

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Gemma4UnifiedForConditionalGeneration, una variante unificada de Gemma 4 con capacidades multimodales (texto, imagen y audio, según las etiquetas y las tablas de benchmarks). La cuantización se ha realizado con llama.cpp mediante ponderación por matriz de importancia (imatrix), con el archivo imatrix.dat incluido en el repositorio y un método descrito como "tensor-locked kaggle_27b_q8".

El corpus de calibración es bartowski_v6, descrito como GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo declarado es una mezcla estratificada multidominio que cubra conversación multiturno, function/tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código. No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni sobre innovaciones técnicas internas.

## Capacidades

- Generación de texto conversacional multiturno con plantilla de chat Gemma 4 Turn Format.
- Razonamiento matemático y de lógica (evaluado en AIME 2026, GPQA Diamond, BigBench Extra Hard).
- Generación de código y resolución de problemas de programación (LiveCodeBench v6, Codeforces ELO).
- Capacidades multimodales de imagen (MMMU Pro, MATH-Vision, OmniDocBench 1.5, MedXPertQA MM) y de audio (CoVoST, FLEURS), según los benchmarks del modelo base.
- Soporte de tool calling y function calling, con plantilla de chat preparada para bucles de herramientas.
- Manejo de contexto largo: evaluado en MRCR v2 con 8 agujas a 128k.
- Capacidad de razonamiento en modo "think" (la plantilla menciona contenido de pensamiento y las etiquetas incluyen eval-results con variantes "no think").
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multiturno con contexto extenso (evaluado a 128k) y tool calling para consultar sistemas internos, desplegado localmente en Ollama o llama.cpp.
- Asistente de programación en local: generar y revisar código con cuantización IQ4_XS en una GPU de consumo, integrándolo en LM Studio o Open WebUI para revisión antes de commit.
- Análisis de documentos con imágenes: extracción y razonamiento sobre PDFs escaneados o capturas (capacidades de visión medidas en OmniDocBench 1.5), en un equipo sin GPU de datacenter.
- Razonamiento matemático asistido: resolver problemas tipo competición (AIME) o matemáticas con imagen (MATH-Vision) en un flujo de estudio o investigación offline.
- Agentes con herramientas: pipelines multi-paso con function calling y Tau2 como referencia de rendimiento en tareas de herramienta, usando el servidor de llama.cpp con plantilla --jinja.
- Transcripción y traducción de audio: aprovechar las capacidades de audio del modelo base (CoVoST, FLEURS) en un entorno local para procesar grabaciones sin enviar datos a la nube.
- Prototipado de asistentes con soporte de pensamiento: usar el formato de turno con contenido de "think" para depuración de razonamiento en investigación.

## Benchmarks y rendimiento

Resultados copiados de la model card del modelo base (cifras previas a la cuantización, referencia para Gemma 4 12B Unified):

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (distancia de edición, menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST | 38,5* | - | - | - |
| FLEURS (menor es mejor) | 0,069* | - | - | - |
| MRCR v2 8 needles 128k (media) | 43,4% | 44,1% | 66,4% | 13,5% |

No se han publicado resultados de benchmarks específicos para las versiones cuantizadas IQ4_NL o IQ4_XS en la información disponible. Las cifras marcadas con asterisco (*) aparecen solo en la columna de Gemma 4 12B Unified de la tabla original.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~11,96B parámetros y cuantización de 4 bits (IQ4_NL/IQ4_XS), aproximadamente 6-7 GB para los pesos, más la caché KV (crece con el contexto y depende de la cuantización de KV). El repositorio ocupa 21,3 GB por incluir múltiples archivos.
- GPU recomendadas: para contexto largo a 128k se recomienda H100 o A100; para uso general con 7 GB de pesos, RTX 4090 o RTX 3090 (24 GB) dan margen para caché KV amplia.
- Cabe en GPU de consumo: sí, en GPUs de 8-12 GB para contexto moderado (RTX 4070, RTX 3060 12 GB); en 8 GB puede requerir reducir contexto o cuantizar la caché KV.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan, Open WebUI; permite servidor compatible con endpoints OpenAI mediante llama.cpp.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, el contexto y el tipo de cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de referencia (MMLU Pro / LiveCodeBench v6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (este modelo, GGUF IQ4_NL/IQ4_XS) | ~11,96B | Evaluado a 128k (límite exacto no disponible) | 77,2% / 72,0% (modelo base) | apache-2.0 | Hugging Face, GGUF para llama.cpp/Ollama |
| Gemma 4 26B A4B | 26B (MoE, 4B activos según el nombre) | no disponible | 82,6% / 77,1% | no disponible | Hugging Face |
| Gemma 4 31B | 31B | no disponible | 85,2% / 80,0% | no disponible | Hugging Face |
| Gemma 3 27B (no think) | 27B | no disponible | 67,6% / 29,1% | no disponible | Hugging Face |

La comparativa se limita a la familia Gemma 4 recogida en la model card; no se dispone de datos de modelos externos comparables en la información proporcionada. El 12B Unified sacrifica calidad frente a 26B y 31B (por ejemplo, 77,2% frente a 85,2% en MMLU Pro) a cambio de un tamaño apto para GPU de consumo y con capacidades multimodales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; deben asumirse los del modelo base (no documentados en esta ficha).
- Riesgo de alucinación: presente como en cualquier modelo generativo; las cifras bajas en HLE no tools (5,2%) indican límites claros en conocimiento experto sin herramientas.
- Contexto: los benchmarks de 128k corresponden a MRCR v2 con 43,4% de acierto medio en 8 agujas, por debajo de los modelos mayores de la familia; la ventana mítica del modelo no está documentada explícitamente en la ficha.
- Idioma: no se han declarado los idiomas soportados; la evaluación multilingüe se limita a MMMLU (83,4%).
- Licencia: apache-2.0 según la ficha; verificar si los términos del modelo base google/gemma-4-12B-it imponen condiciones adicionales antes de uso comercial.
- Cuantización: las cuantizaciones IQ4_NL/IQ4_XS pierden precisión frente a los pesos originales; no se han publicado benchmarks específicos de la cuantizada, por lo que el degradado real no está medido.
- Compatibilidad: la plantilla de chat requiere soporte de Jinja (--jinja en llama.cpp); los tokens de parada son `<turn|>` y `<eos>`.
- Metadatos incompletos: likes a 0 y fecha de actualización reciente (24-12-2026) indican un repositorio muy nuevo; conviene verificar la integridad de los archivos antes de producción.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF
- Repositorio de cuantizaciones estáticas K-Quants: https://huggingface.co/ggufvault/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo base pre-entrenado: https://huggingface.co/google/gemma-4-12B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Archivo de calibración: https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
