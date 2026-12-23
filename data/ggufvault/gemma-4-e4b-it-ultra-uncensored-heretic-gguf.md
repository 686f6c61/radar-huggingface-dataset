# ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF

## Resumen

`gemma-4-E4B-it-ultra-uncensored-heretic-GGUF` es una cuantización en formato GGUF del modelo `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, a su vez derivado de `google/gemma-4-E4B-it`. Lo publica el usuario `ggufvault` y está pensado para ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo conserva la arquitectura multimodal de la familia Gemma 4 (`Gemma4ForConditionalGeneration`), con soporte de entrada de imagen y texto, y se ofrece en cuantizaciones estáticas K-Quant (Q6_K, Q5_K_M, Q4_K_M) más una variante separada con cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M).

La particularidad del modelo es la eliminación de mecanismos de rechazo (etiquetado como *heretic*, *uncensored*, *abliterated*): según la model card, reduce las negativas de 99/100 en el modelo original a 3/100, con una divergencia KL de 0,0076 respecto al original. Los metadatos del Hub indican 7.518.069.290 parámetros de pesos completos, mientras que la model card declara 8,00B. El repositorio ocupa 20,4 GB e incluye proyección multimodal (`mmproj`) para visión.

Es relevante ahora porque permite desplegar un modelo multimodal de la gama E4B de Gemma 4 en hardware de consumo, con plantilla de chat lista para `--jinja` y compatibilidad con los principales runtimes locales, aunque con las advertencias de seguridad que implica un modelo con los filtros de rechazo reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, texto + visión) |
| Parametros totales | 7.518.069.290 según metadatos del Hub; 8,00B según la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks citan una evaluación MRCR v2 a 128k para la familia Gemma 4) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para visión |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google y usa la clase `Gemma4ForConditionalGeneration`, una arquitectura transformer multimodal que acepta entradas de imagen y texto (`pipeline_tag: image-text-to-text`). La variante E4B es la versión pequeña de la familia, con aproximadamente 8B parámetros según la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo etapas de RLHF o DPO en el modelo de Google.

Sobre el modelo base se aplicó un proceso de "abliteration" o eliminación de rechazos por parte de `llmfan46`, que produce la variante *ultra-uncensored-heretic*. La model card reporta una divergencia KL de 0,0076 frente al original y una tasa de rechazos de 3/100 frente a 99/100 del modelo original. Posteriormente, `ggufvault` realizó la cuantización estática K-Quant con llama.cpp usando el corpus de calibración `bartowski_v6` (mezcla de chat multi-turno, tool calling, matemáticas de cadena de pensamiento y código, a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). La plantilla de chat es el formato Gemma 4 Turn, embebida en el GGUF y lista para `--jinja`, con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generación de texto conversacional multi-turno con la plantilla Gemma 4 Turn.
- Entrada multimodal de imagen y texto (visión), con archivo `mmproj` incluido en el repositorio.
- Razonamiento y matemáticas: la familia Gemma 4 E4B obtiene 42,5% en AIME 2026 sin herramientas y 69,4% en MMLU Pro según la tabla de la model card.
- Generación de código: 52,0% en LiveCodeBench v6 y ELO 940 en Codeforces para la variante E4B.
- Soporte de tool calling y function calling: la plantilla Jinja incluye macros de formateo de parámetros de herramientas; el benchmark Tau2 (media de 3) es 42,2% para E4B.
- Capacidades de agente y razonamiento multi-paso: Tau2 y la evaluación MRCR v2 (25,4% en E4B a 128k) indican soporte, con rendimiento limitado por el tamaño.
- Capacidades multilingües: MMMLU de 76,6% en E4B; lista de idiomas no disponible.
- Capacidades de audio en la familia Gemma 4 (CoVoST 35,54 y FLEURS 0,08 para E4B), aunque el pipeline declarado de este repo es image-text-to-text.
- Modo de razonamiento: la comparativa de la model card incluye una columna "Gemma 3 27B (no think)", lo que sugiere que la familia Gemma 4 tiene modo think con etiquetas think; no se detalla en la información disponible.

## Casos de uso

- Asistente local multimodal: el modelo acepta imágenes y texto, por lo que puede usarse en Ollama o LM Studio para describir capturas, extraer texto de documentos escaneados o responder preguntas sobre imágenes sin enviar datos a la nube. La cuantización Q4_K_M reduce el requisito de VRAM a niveles de GPU de consumo.
- Atención al cliente automatizada: con la plantilla Gemma 4 Turn y soporte de tool calling, puede gestionar conversaciones multi-turno e invocar funciones (consultas de pedidos, estado de tickets) en un backend propio mediante llama.cpp o vLLM con el formato GGUF.
- Generación de código en pipelines de CI/CD: el modelo obtiene 52,0% en LiveCodeBench v6 y soporta function calling, lo que permite integrarlo como asistente de revisión de código o generación de tests en herramientas internas con `--jinja` y plantilla de herramientas.
- Análisis de documentos con imágenes: el pipeline image-text-to-text y el `mmproj` permiten procesar facturas, formularios o gráficos; los benchmarks de visión de E4B (MMMU Pro 52,6%, OmniDocBench 1,5 con distancia de edición 0,181) dan una referencia del rendimiento esperado.
- Prototipado de agentes multi-paso: Tau2 de 42,2% en E4B indica que puede encadenar llamadas a herramientas en tareas acotadas, útil para demos de agentes en local antes de escalar a modelos mayores de la familia (26B A4B o 31B).
- Investigación sobre alineación y seguridad: al ser una variante con rechazos reducidos (3/100), sirve para estudiar el comportamiento de modelos abliterated y comparar con el original; debe usarse en entornos controlados.
- Despliegue en edge o portátil: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en equipos con 8-16 GB de VRAM o incluso CPU con llama.cpp, para tareas de resumen, clasificación y chat offline.

## Benchmarks y rendimiento

Los datos siguientes están copiados en la model card del modelo base y corresponden a la familia Gemma 4 antes de la cuantización. No hay benchmarks propios de la versión GGUF.

| Metrica | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|
| MMLU Pro | 85,2% | 82,6% | 69,4% | 60,0% | 67,6% |
| AIME 2026 no tools | 89,2% | 88,3% | 42,5% | 37,5% | 20,8% |
| LiveCodeBench v6 | 80,0% | 77,1% | 52,0% | 44,0% | 29,1% |
| Codeforces ELO | 2150 | 1718 | 940 | 633 | 110 |
| GPQA Diamond | 84,3% | 82,3% | 58,6% | 43,4% | 42,4% |
| Tau2 (media de 3) | 76,9% | 68,2% | 42,2% | 24,5% | 16,2% |
| BigBench Extra Hard | 74,4% | 64,8% | 33,1% | 21,9% | 19,3% |
| MMMLU | 88,4% | 86,3% | 76,6% | 67,4% | 70,7% |
| MMMU Pro (visión) | 76,9% | 73,8% | 52,6% | 44,2% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,131 | 0,149 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6% | 82,4% | 59,5% | 52,4% | 46,0% |
| MedXPertQA MM | 61,3% | 58,1% | 28,7% | 23,5% | no disponible |
| CoVoST (audio) | no disponible | no disponible | 35,54 | 33,47 | no disponible |
| FLEURS (menor es mejor) | no disponible | no disponible | 0,08 | 0,09 | no disponible |
| MRCR v2 8 needle 128k | 66,4% | 44,1% | 25,4% | 19,1% | 13,5% |

| Metrica de la variante heretic | Este modelo (base) | Original gemma-4-E4B-it |
|---|---|---|
| Divergencia KL | 0,0076 | 0 (por definición) |
| Rechazos | 3/100 | 99/100 |

## Requisitos de hardware

- VRAM estimada para inferencia: con aproximadamente 8B parámetros, Q4_K_M ronda los 4,5-5 GB de pesos; Q5_K_M alrededor de 5,5-6 GB; Q6_K en torno a 6,5-7 GB; Q8_0 cerca de 8,5 GB. A esto hay que sumar el `mmproj` para visión y la caché KV, cuyo tamaño depende del contexto configurado (no disponible en la información).
- GPU recomendadas: RTX 4090 (24 GB) permite Q6_K u Q8_0 con contexto amplio; RTX 3090 (24 GB) y RTX 4080 (16 GB) admiten Q5_K_M y Q6_K; GPUs de 12 GB como RTX 3060 12 GB o RTX 4070 pueden ejecutar Q4_K_M con contexto moderado. En datacenter, A100 y H100 son sobredimensionadas para este tamaño, pero permiten servir varias instancias.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más con Q4_K_M; en 6 GB solo con cuantizaciones menores (no listadas en este repo, disponibles en el i1-GGUF).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (según la model card); también es compatible con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Tamaño del repositorio: 20,4 GB, incluyendo todas las cuantizaciones y el `mmproj`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it-ultra-uncensored-heretic GGUF (este) | ~7,5-8B | no disponible (familia evaluada a 128k) | MMLU Pro 69,4%, LiveCodeBench v6 52,0%, rechazos 3/100 | apache-2.0 | GGUF en HF, 1373 descargas |
| google/gemma-4-E4B-it | ~8B | no disponible | MMLU Pro 69,4%, rechazos 99/100 | licencia de Google (según el repo original) | pesos originales en HF |
| Gemma 4 E2B | ~2B (según nomenclatura) | no disponible | MMLU Pro 60,0%, LiveCodeBench v6 44,0% | licencia de Google | pesos originales en HF |
| Gemma 3 27B (no think) | 27B | no disponible | MMLU Pro 67,6%, LiveCodeBench v6 29,1% | licencia de Google | pesos originales en HF |

El modelo E4B se sitúa por encima del E2B en todas las métricas citadas y supera al Gemma 3 27B en LiveCodeBench v6 y GPQA Diamond pese a su menor tamaño, aunque queda por debajo en MMLU Pro. La variante heretic mantiene el rendimiento del original con una divergencia KL de 0,0076, a cambio de eliminar los filtros de rechazo.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: la tasa de rechazos baja de 99/100 a 3/100, por lo que puede generar contenido que el modelo original rechazaría. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: como modelo de ~8B, su rendimiento en razonamiento (AIME 2026 42,5%, GPQA Diamond 58,6%) y en contexto largo (MRCR v2 25,4% a 128k) es limitado; conviene verificar salidas en tareas críticas.
- Contexto largo: el rendimiento de recuperación a 128k en E4B es bajo (25,4% en MRCR v2), por lo que no se recomienda para tareas que dependan de ventanas muy extensas.
- Idiomas: la lista de idiomas soportados no está disponible en la información; MMMLU de 76,6% sugiere cobertura multilingüe, pero sin detalle por idioma.
- Licencia: el repo declara apache-2.0, pero el modelo base es de Google y la cadena de licencias (Google -> llmfan46 -> ggufvault) debe verificarse antes de uso comercial; la model card no aclara si la licencia de Google se mantiene en los derivados.
- La cuantización introduce pérdida de precisión adicional; los benchmarks mostrados son del modelo base sin cuantizar, no de los GGUF.
- El repositorio no incluye datos de idiomas ni de contexto máximo configurado en los archivos GGUF; hay que consultar los metadatos de cada archivo al descargarlo.
- El modelo está etiquetado como `uncensored`/`decensored`; su uso en producción conlleva riesgos legales y reputacionales según la jurisdicción y el caso de uso.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- Repo i1-GGUF (cuantizaciones ponderadas iMatrix): https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF
- Modelo base heretic: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
