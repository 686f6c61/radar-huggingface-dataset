# ggufvault/gemma-4-12B-it-i1-GGUF

## Resumen

ggufvault/gemma-4-12B-it-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo google/gemma-4-12B-it, publicado por ggufvault y orientado a inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. No es un modelo entrenado desde cero, sino una redistribución cuantizada del modelo instructivo de 11,96B parámetros de Google, con pesos en formatos IQ4_NL e IQ4_XS generados mediante cuantización ponderada por matriz de importancia (imatrix).

El modelo base emplea la arquitectura `Gemma4UnifiedForConditionalGeneration` (denominada `gemma4_unified` en el repositorio) y se presenta como multimodal, con soporte de texto, imagen y audio según lo indicado en las etiquetas del repositorio. La cuantización i1-GGUF reduce el tamaño original hasta un espacio razonable para GPU de consumo, manteniendo valores de referencia de rendimiento del modelo original en áreas como código, matemáticas, razonamiento y visión. Es relevante ahora porque permite desplegar un modelo de clase 12B con capacidades multimodales y de tool calling en hardware local, con licencia apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), multimodal |
| Parámetros totales | 11.907.350.576 (11,96B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible de forma explícita; se mencionan evaluaciones de 128k (MRCR v2 8 needle 128k) en los benchmarks del modelo base |
| Tipos de cuantización | IQ4_NL, IQ4_XS (i1-GGUF con imatrix); variantes estáticas K-Quants disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 21,3 GB |
| Método de cuantización | Importance Matrix (imatrix), tensor-locked `kaggle_27b_q8` |
| Corpus de calibración | bartowski_v6 (mix de chat, tool calling, CoT y código) |
| Plantilla de chat | Gemma 4 Turn Format (`--jinja` ready) |
| Defaults de generación | temperature=1.0, top_p=0.95, top_k=64 |
| Tokens EOS | `<turn|>` y `<eos>` |

## Arquitectura y entrenamiento

El repositorio no entrena el modelo: redistribuye pesos de google/gemma-4-12B-it en GGUF. El modelo base usa la arquitectura `gemma4_unified`, una arquitectura condicional multimodal (etiquetada también como `any-to-any` e `image-text-to-text`) que unifica el procesamiento de texto, imagen y audio bajo un único modelo condicional. Los benchmarks de referencia del modelo base incluyen visión (MMMU Pro, OmniDocBench) y audio (CoVoST, FLEURS), lo que confirma esa naturaleza multimodal. No se detallan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset ni procesos específicos de RLHF o DPO.

La cuantización i1-GGUF es la innovación técnica específica de este repositorio: usa cuantización ponderada por matriz de importancia (imatrix), con un corpus de calibración denominado bartowski_v6 que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo del mix es estratificar dominios —chat multi-turno, tool calling, matemáticas con cadena de pensamiento y código— y así minimizar la degradación en esos ámbitos al cuantizar. El fichero `imatrix.dat` se incluye en el repositorio para reproducibilidad. Las cuantizaciones ofrecidas son IQ4_NL e IQ4_XS, que buscan un equilibrio entre tamaño y calidad respecto a Q4_K_M estándar.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Razonamiento matemático y código (según benchmarks del modelo base: AIME 2026, LiveCodeBench v6, Codeforces, GSM8K en calibración).
- Capacidades multimodales: imagen (MMMU Pro, MATH-Vision, OmniDocBench) y audio (CoVoST, FLEURS) según las etiquetas y benchmarks del modelo base.
- Tool calling / function calling, con plantilla de chat preparada para Jinja (`--jinja`) y mención explícita en la calibración de tool calling.
- Soporte de agentes y razonamiento multi-paso (benchmark Tau2).
- Soporte de contexto largo evaluado hasta 128k en los benchmarks del modelo base (MRCR v2).
- Modo "thinking" implícito en los indicadores de referencia (etiquetas think manejadas en la plantilla del modelo base), aunque no se detalla su funcionamiento en la información disponible.
- Capacidades multilingües: MMMLU reportado para el modelo base; idiomas concretos no disponibles.
- Compatibilidad con endpoints compatibles y pipeline de generación de texto en transformers.

## Casos de uso

- Asistente local conversacional: despliegue con Ollama o LM Studio sobre GPU de consumo, usando la plantilla Gemma 4 Turn Format para conversaciones multi-turno y un contexto amplio.
- Automatización de agentes con tool calling: integrar las etiquetas de la plantilla (system, user, model) y el soporte `--jinja` para llamar funciones de forma estructurada en pipelines locales.
- Generación y revisión de código en local: usar las cuantizaciones IQ4_NL/IQ4_XS calibradas con código Python para asistencia de desarrollo sin depender de APIs externas, dado el rendimiento reportado en LiveCodeBench v6 (72,0% en el modelo base).
- Análisis matemático asistido: la calibración incluye GSM8K y el modelo base reporta AIME 2026 (77,5% sin herramientas), por lo que es adecuado para resolución guiada de problemas con trazabilidad local.
- Procesamiento de documentos con visión: las capacidades de imagen y los resultados de OmniDocBench permiten usar el modelo (a través de builds compatibles) para extracción de texto y comprensión de documentos.
- Prototipado multimodal en investigación: combinar entradas de imagen y texto con el modelo unificado en entornos con restricciones de conectividad o de privacidad, manteniendo los datos en estación local.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `imatrix.dat` y corpus de calibración, útil para reproducir evaluaciones entre IQ4_NL/IQ4_XS y las K-Quants del repositorio `gemma-4-12B-it-GGUF`.

## Benchmarks y rendimiento

Los benchmarks disponibles corresponden al modelo base google/gemma-4-12B-it, antes de cuantizar. No se publican evaluaciones específicas de las cuantizaciones i1-GGUF en la información proporcionada.

| Benchmark | Gemma 4 12B Unified | Gemma 4 31B | Gemma 4 26B A4B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 85,2% | 82,6% | 67,6% |
| AIME 2026 no tools | 77,5% | 89,2% | 88,3% | 20,8% |
| LiveCodeBench v6 | 72,0% | 80,0% | 77,1% | 29,1% |
| Codeforces ELO | 1659 | 2150 | 1718 | 110 |
| GPQA Diamond | 78,8% | 84,3% | 82,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 76,9% | 68,2% | 16,2% |
| HLE no tools | 5,2% | 19,5% | 8,7% | no disponible |
| HLE with search | no disponible | 26,5% | 17,2% | no disponible |
| BigBench Extra Hard | 53,0% | 74,4% | 64,8% | 19,3% |
| MMMLU | 83,4% | 88,4% | 86,3% | 70,7% |
| MMMU Pro (visión) | 69,1% | 76,9% | 73,8% | 49,7% |
| OmniDocBench 1.5 (menor mejor) | 0,164 | 0,131 | 0,149 | 0,365 |
| MATH-Vision | 79,7% | 85,6% | 82,4% | 46,0% |
| MedXPertQA MM | 48,7% | 61,3% | 58,1% | no disponible |
| CoVoST (audio) | 38,5* | no disponible | no disponible | no disponible |
| FLEURS (menor mejor, audio) | 0,069* | no disponible | no disponible | no disponible |
| MRCR v2 8 needle 128k | 43,4% | 66,4% | 44,1% | 13,5% |

*Valores marcados con asterisco en la tabla de origen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 11,96B parámetros y cuantización de 4 bits (IQ4_NL/IQ4_XS), el tamaño de pesos ronda los 6–7 GB; el repositorio completo ocupa 21,3 GB porque incluye varias variantes. Como estimación de contexto habría que añadir la caché KV (no disponible en la información proporcionada).
- GPU recomendadas: no disponible de forma específica. Por tamaño, cabría en RTX 4090 (24 GB) y GPUs superiores (A100, H100) con margen para contexto largo; en GPUs de 8–12 GB podría entrar en cuantización IQ4_XS con contexto reducido.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en RTX 3060 12GB, RTX 4060 Ti 16GB y superiores, aunque la información no ofrece cifras oficiales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card); etiquetas de `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| google/gemma-4-12B-it | 11,96B | no disponible (evaluado a 128k) | no disponible en la información | Pesos originales en Hugging Face |
| ggufvault/gemma-4-12B-it-i1-GGUF (este) | 11,96B | no disponible | apache-2.0 | GGUF IQ4_NL/IQ4_XS |
| ggufvault/gemma-4-12B-it-GGUF | 11,96B | no disponible | apache-2.0 (según repositorio) | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Gemma 4 31B | no disponible | no disponible | no disponible | Referencia de benchmarks |
| Gemma 4 26B A4B | no disponible | no disponible | no disponible | Referencia de benchmarks |
| Gemma 3 27B (no think) | 27B (implícito) | no disponible | no disponible | Referencia de benchmarks |

La comparativa más directa es con las K-Quants estáticas del mismo autor (ggufvault/gemma-4-12B-it-GGUF): la variante i1-GGUF usa cuantización ponderada por imatrix, pensada para mejorar la fidelidad en chat, tool calling, matemáticas y código, mientras que las K-Quants ofrecen cuantizaciones más convencionales. Frente al modelo base, ambas comparten arquitectura y licencia; las cuantizaciones sacrifican algo de precisión numérica a cambio de tamaño y velocidad.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información proporcionada; el modelo hereda los del modelo base de Google, que no se detallan.
- Riesgo de alucinación: inherente a modelos de 12B; los benchmarks HLE no tools (5,2%) y HLE with search no disponible indican margen de mejora en tareas de conocimiento de alta dificultad.
- Limitaciones de contexto e idioma: la longitud exacta de contexto no está documentada en el repositorio; los idiomas soportados no están listados (solo se reporta MMMLU). El rendimiento en 128k cae respecto a modelos mayores (MRCR v2 43,4% frente a 66,4% del 31B).
- Licencia: apache-2.0 según la model card del repositorio cuantizado; para uso comercial conviene verificar también la licencia del modelo base google/gemma-4-12B-it, que no se detalla en la información disponible.
- Cuantización: IQ4_NL e IQ4_XS introducen pérdida de precisión frente a los pesos originales; no hay benchmarks publicados de degradación específica de estas cuantizaciones.
- Multimodalidad en GGUF: aunque las etiquetas indican image-text-to-text y any-to-any, el soporte multimodal real depende del runtime (llama.cpp/Ollama/LM Studio) y de builds/proyectores compatibles, que no se detallan.
- Plantilla de chat: el uso correcto requiere aplicar la plantilla Gemma 4 Turn Format con `--jinja`; no hacerlo puede degradar el diálogo y el tool calling.
- Datos de hardware: no se ofrecen cifras oficiales de VRAM, latencia ni throughput para estas cuantizaciones.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF
- Repositorio K-Quants del mismo autor: https://huggingface.co/ggufvault/gemma-4-12B-it-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base instructivo: https://huggingface.co/google/gemma-4-12B-it
- Modelo base pre-entrenado: https://huggingface.co/google/gemma-4-12B
- Fichero de calibración imatrix: https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibración bartowski_v6 (referencia): no disponible como enlace directo en la información proporcionada.
