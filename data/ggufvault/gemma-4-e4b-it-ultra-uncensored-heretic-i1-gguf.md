# ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF

## Resumen
Este repositorio publica una cuantizacion GGUF en formato IQ4_XS del modelo `gemma-4-E4B-it-ultra-uncensored-heretic`, un derivado "abliterated/uncensored" del `google/gemma-4-E4B-it`. Lo mantiene el usuario `ggufvault` y esta orientado a inferencia local en runtime de llama.cpp (Ollama, LM Studio, Jan, Open WebUI) y a entornos compatibles con transformers. El modelo base pertenece a la familia Gemma 4 de Google, con arquitectura `Gemma4ForConditionalGeneration` y alrededor de 8.000 millones de parametros segun la model card.

El principal interes practico de esta ficha es que combina un modelo multimodal (image-text-to-text / any-to-any, con capacidad de vision y audio segun los benchmarks reportados) con una cuantizacion compacta IQ4_XS de tipo imatrix, disenada para reducir la huella de memoria manteniendo protegidos los tensores de embeddings y salida en Q8_0. La variante "uncensored/heretic" reduce drasticamente la tasa de rechazos respecto al modelo original (3/100 frente a 99/100 segun los datos de la model card), a costa de un pequeno desplazamiento de distribucion (KL de 0,0076).

Es relevante ahora porque permite desplegar localmente un modelo multimodal de ~8B con contexto largo (los benchmarks del base reportan pruebas a 128k con MRCR v2), sin recurrir a APIs, y con la flexibilidad de un modelo sin capa de rechazo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, image-text-to-text / any-to-any); detalles internos de atencion y capas: no disponibles |
| Parametros totales | 7.518.069.290 (metadatos del Hub, ~7,52B); la model card indica "8.00B" |
| Parametros activos | no disponible (los metadatos no indican que sea MoE) |
| Longitud de contexto | no disponible en la model card; los benchmarks del base reportan evaluacion a 128k (MRCR v2 8 needle 128k) |
| Tipos de cuantizacion | Esta repo: IQ4_XS (i1-GGUF, imatrix, proteccion `sota_protect` en embeddings y salida a Q8_0). Repo hermano: Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponibles (el upstream apunta a cobertura multilingue y multimodal, pero no se listan idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien etiquetado como transformers |
| Tamano del repositorio | 5,9 GB |
| Metodo de calibracion | Corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tools, codigo, CoT); composicion: `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` |
| Plantilla de chat | Gemma 4 Turn Format (Jinja2, 16.804 caracteres, lista para `--jinja`) |
| Tokens de parada | `<turn|>`, `<eos>` |
| Defaults de muestreo | temperature=1.0, top_p=0.95, top_k=64 |
| Pipeline de Hub | text-generation |

## Arquitectura y entrenamiento
La arquitectura declarada es `Gemma4ForConditionalGeneration`, coherente con una familia de transformers multimodales de Google (Gemma 4) que acepta texto e imagen como entrada y genera texto. Los tags "image-text-to-text" y "any-to-any" confirman la naturaleza multimodal, y los benchmarks del base reportados incluyen secciones de vision (MMMU Pro, MATH-Vision, OmniDocBench, MedXPertQA MM) y audio (CoVoST, FLEURS). La model card de esta repo no detalla el numero de capas, dimensiones de atencion, mecanismo de atencion (global/local, sliding window) ni tokens de entrenamiento; esos datos no estan disponibles en la informacion proporcionada.

Sobre el entrenamiento y las modificaciones: el modelo parte de `google/gemma-4-E4B-it`, pasa por la variante `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic` (probablemente abliteration/abliterated, segun los tags "heretic", "uncensored", "decensored", "abliterated", "ara") y finalmente se cuantiza en este repositorio con llama.cpp usando calibracion imatrix de tipo estratificado en cuatro dominios (chat multi-turno, function/tool calling, razonamiento matematico y codigo). No se ha informado en la model card de si ese proceso intermedio uso RLHF o DPO. La cuantizacion protege tensores de embeddings y salida en Q8_0, lo que suele mitigar la degradacion en tareas de instrucciones y generacion de codigo.

## Capacidades
- Generacion de texto conversacional multilingue (idiomas exactos no disponibles).
- Razonamiento y resolucion de problemas: los benchmarks del base incluyen AIME 2026, GPQA Diamond y BigBench Extra Hard.
- Generacion de codigo: LiveCodeBench v6 y Codeforces ELO reportados para el base Gemma 4 E4B.
- Matematicas: AIME 2026 y calibrator basado en GSM8K.
- Vision: MMMU Pro, MATH-Vision, OmniDocBench, MedXPertQA MM reportados para el base.
- Capacidad audio (CoVoST, FLEURS) segun los datos del base.
- Soporte de function/tool calling: el template Jinja2 incluye macros `format_parameters` para declarar herramientas; ademas el modelo base se evalua en Tau2 (agentic tool use) y el corpus de calibracion incluye funcion/tool calling.
- Compatibilidad con agentes y razonamiento multi-paso (Tau2 en el base).
- Modo thinking: el modelo base upstream se referencia como "Gemma 3 27B (no think)" en comparacion, lo que sugiere que la familia Gemma 4 contempla etiquetas think; en la informacion disponible no se detalla su funcionamiento ni si esta variante las conserva.
- Capacidad multimodal de entrada (image-text-to-text / any-to-any) y generacion de texto.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno con contexto largo (el base se evalua a 128k en MRCR v2), lo que permite recordar el historial completo del cliente y gestionar consultas complejas sin truncar el contexto.
- Generacion de codigo en produccion: soporta tool calling y plantilla Jinja2 lista para `--jinja`, de modo que puede integrarse en pipelines de CI/CD para revisar diffs, generar tests o proponer parches con contexto de multiples ficheros.
- Analisis de documentos con imagenes: al ser multimodal image-text-to-text, es adecuado para extraer informacion de facturas, formularios o graficos (OmniDocBench y MATH-Vision del base son indicativos) en pipelines locales sin salida de datos a la nube.
- Ejecucion en portatiles y equipos de sobremesa con GPU consumer: la cuantizacion IQ4_XS reduce el peso a ~4-5 GB, permitiendo desplegar el modelo en GPUs de 6-8 GB con llama.cpp, Ollama o LM Studio.
- Agentes con herramientas (function calling): con Tau2 y los ejemplos de tool calling del corpus de calibracion, el modelo puede operar en flujos agente-bucle con APIs internas, busqueda o bases de datos.
- Asistente de razonamiento matematico y scientifico en local: los resultados del base en AIME 2026 y GPQA Diamond lo hacen apto para prototipar cuadernos de investigacion sin depender de APIs.
- Descripcion y accesibilidad de imagenes: transcripcion, resumen y extraccion de metadatos de imagenes en entornos con requisitos de privacidad, al ejecutarse completamente en local via Ollama o llama.cpp.
- Investigacion sobre modelos "abliterated": util para estudiar el efecto de la supresion de rechazos en modelos multimodales manteniendo una huella reducida (KL 0,0076 frente al original).

## Benchmarks y rendimiento
Los benchmarks disponibles corresponden al modelo base `google/gemma-4-E4B-it` y a su variante uncensored pre-cuantizacion, segun los datos copiados en la model card. No se han publicado mediciones especificas del GGUF IQ4_XS en la informacion disponible.

Metricas de fidelidad respecto al modelo original (pre-cuantizacion):

| Metrica | Modelo heretic/uncensored | Original gemma-4-E4B-it |
|---|---|---|
| KL divergence | 0.0076 | 0 (por definicion) |
| Rechazos (sobre 100) | 3/100 | 99/100 |

Comparativa de rendimiento del base Gemma 4 E4B (extraida de la model card):

| Benchmark | Gemma 4 E4B | Gemma 4 E2B | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|
| MMLU Pro | 69.4% | 60.0% | 82.6% | 85.2% | 67.6% |
| AIME 2026 (no tools) | 42.5% | 37.5% | 88.3% | 89.2% | 20.8% |
| LiveCodeBench v6 | 52.0% | 44.0% | 77.1% | 80.0% | 29.1% |
| Codeforces ELO | 940 | 633 | 1718 | 2150 | 110 |
| GPQA Diamond | 58.6% | 43.4% | 82.3% | 84.3% | 42.4% |
| Tau2 (media 3) | 42.2% | 24.5% | 68.2% | 76.9% | 16.2% |
| BigBench Extra Hard | 33.1% | 21.9% | 64.8% | 74.4% | 19.3% |
| MMMLU | 76.6% | 67.4% | 86.3% | 88.4% | 70.7% |
| MMMU Pro (vision) | 52.6% | 44.2% | 73.8% | 76.9% | 49.7% |
| OmniDocBench 1.5 (edit distance, menor mejor) | 0.181 | 0.290 | 0.149 | 0.131 | 0.365 |
| MATH-Vision | 59.5% | 52.4% | 82.4% | 85.6% | 46.0% |
| MedXPertQA MM | 28.7% | 23.5% | 58.1% | 61.3% | - |
| CoVoST (audio) | 35.54 | 33.47 | - | - | - |
| FLEURS (audio, menor mejor) | 0.08 | 0.09 | - | - | - |
| MRCR v2 8 needle 128k | 25.4% | 19.1% | 44.1% | 66.4% | 13.5% |

## Requisitos de hardware
- VRAM estimada para inferencia del IQ4_XS: aproximadamente 4-5 GB (tamano del repo 5,9 GB incluyendo ficheros adicionales; el fichero GGUF principal ronda los 4,5-5 GB segun la cuantizacion).
- Modelo base en precision completa (fp16/bf16): ~15-16 GB de VRAM, inviable en portatiles consumer.
- GPUs recomendadas para IQ4_XS: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; tambien cabe en GPUs de 8 GB (RTX 3070/4060) si se reduce el contexto o se usa offload parcial.
- Cabe en GPU consumer: si, en GPUs con 6-8 GB o mas manteniendo un contexto moderado; con 12-16 GB se puede ampliar el contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card), y transformers para el repo base (no directamente el GGUF).
- Rendimiento y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF (este) | ~7,52B (card 8B) | no disponible (base evaluado a 128k) | apache-2.0 | Hugging Face, GGUF IQ4_XS | Variante uncensored, multimodal, cuantizacion imatrix |
| llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic | ~8B | no disponible | apache-2.0 (segun esta repo) | Hugging Face | Version sin cuantizar (pesos completos) |
| google/gemma-4-E4B-it | ~8B | no disponible (benchmarks a 128k) | no disponible en esta ficha | Hugging Face | Modelo original alineado con rechazos (99/100) |
| ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF | ~8B | no disponible | apache-2.0 | Hugging Face | Variante con Q8_0, Q6_K, Q5_K_M, Q4_K_M |

## Limitaciones y advertencias
- Al ser una variante "abliterated/uncensored", el modelo puede generar contenido sensible, ofensivo o inapropiado que el modelo original filtraria; requiere politicas de contenido adicionales en produccion.
- Riesgo de alucinacion, especialmente en tareas facticas y razonamiento complejo; los benchmarks del base muestran una caida notable frente a modelos de mayor tamano (AIME 2026 42,5% frente a 89,2% en el 31B).
- El base demuestra capacidad multimodal, pero esta cuantizacion IQ4_XS puede degradar ligeramente calidad de vision y audio frente a Q8_0; conviene validar antes de usar en aplicaciones criticas.
- La longitud de contexto exacta no esta documentada en la model card; los benchmarks se hicieron a 128k pero el modelo base es de 8B, por lo que la calidad en contextos muy largos sera limitada (MRCR v2 128k 25,4%).
- La licencia declarada es Apache 2.0, pero la model card remite al modelo original de Google; se recomienda revisar los terminos de la licencia del modelo base y del derivado para uso comercial.
- El origen del proceso de "abliteration" no documenta que tipo de datos ni metodologia se usaron, por lo que el comportamiento en dominios sensibles no esta caracterizado.
- La model card no especifica idiomas soportados; aunque el upstream es multilingue, la calidad en castellano no esta medida.
- Al ser un GGUF cuantizado, no es compatible con cargas directas en transformers; requiere llama.cpp u Ollama.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF
- Repositorio Hugging Face (Q-K-quants): https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- Modelo base del repositorio: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Perfil del autor de las cuantizaciones: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
