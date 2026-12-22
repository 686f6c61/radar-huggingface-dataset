# ggufvault/gemma-4-12B-it-i1-GGUF

## Resumen

`ggufvault/gemma-4-12B-it-i1-GGUF` es una cuantización en formato GGUF del modelo `google/gemma-4-12B-it`, publicada por el usuario ggufvault. Se trata de una edición "i1-GGUF" construida con matrices de importancia (imatrix) y cuantizaciones `IQ4_NL` e `IQ4_XS`, pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base tiene 11,96 mil millones de parámetros y arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), con capacidades multimodales (image-text-to-text, any-to-any) y de audio según los tags del repositorio.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada de ~12B parámetros con licencia Apache 2.0, orientada a ejecución en hardware de consumo o servidores modestos, manteniendo el formato de chat Gemma 4 Turn Format y compatibilidad con plantillas Jinja (`--jinja`). El repositorio ocupa 21,3 GB e incluye el fichero de calibración `imatrix.dat`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`) |
| Parametros totales | 11.907.350.576 (~11,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (los benchmarks del modelo base incluyen MRCR v2 a 128k) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edición i1-GGUF con imatrix); los K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en otro repo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Otros datos técnicos relevantes: plantilla de chat Gemma 4 Turn Format (18.680 caracteres, lista para `--jinja`), tokens de parada `<turn|>` y `<eos>`, y valores por defecto de generación `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Gemma4UnifiedForConditionalGeneration`, etiquetada como `gemma4_unified`, que según los tags del repositorio soporta entradas image-text-to-text y any-to-any. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La cuantización se realizó con llama.cpp usando cuantización ponderada por matriz de importancia (imatrix), con el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, código y CoT). La composición del dataset de calibración incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El fichero `imatrix.dat` está incluido en el repositorio.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidades multimodales: image-text-to-text y any-to-any según los tags del repositorio.
- Capacidades de audio: los benchmarks del modelo base incluyen CoVoST y FLEURS.
- Razonamiento y matemáticas: los benchmarks del modelo base reportan AIME 2026, GPQA Diamond, HLE y BigBench Extra Hard.
- Generación de código: los benchmarks del modelo base incluyen LiveCodeBench v6 y Codeforces ELO.
- Tool calling / function calling: la plantilla Jinja incluye macros para formatear parámetros de herramientas, y los benchmarks del modelo base incluyen Tau2.
- Contexto largo: los benchmarks del modelo base incluyen MRCR v2 con 8 needles a 128k.
- Multilingüe: los benchmarks del modelo base incluyen MMMLU; no se detallan los idiomas soportados.
- Modo de razonamiento: la plantilla de chat menciona ordenación de contenido de "thinking" (etiquetas think).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con la plantilla Gemma 4 Turn Format y tokens de parada `<turn|>`/`<eos>`, ejecutándose en Ollama o LM Studio sin conexión a la nube.
- Generación de código en entornos de desarrollo: con soporte de tool calling vía plantilla Jinja y benchmarks de LiveCodeBench v6 (72,0% en el modelo base), es adecuado para autocompletado y revisión de código en IDE locales.
- Automatización con agentes y function calling: la plantilla incluye macros para formatear parámetros de herramientas, lo que facilita integraciones con frameworks de agentes que requieran llamadas estructuradas.
- Procesamiento de documentos con imágenes: las capacidades image-text-to-text permiten extracción de información de capturas, facturas o formularios; los benchmarks del modelo base reportan OmniDocBench 1.5 con distancia de edición media de 0,164.
- Análisis de audio y transcripción: los benchmarks del modelo base incluyen CoVoST (38,5 en el modelo 12B Unified) y FLEURS (0,069), lo que habilita tareas de reconocimiento y traducción de voz.
- Razonamiento matemático asistido: con AIME 2026 no tools al 77,5% y GPQA Diamond al 78,8% en el modelo base, es utilizable para resolución de problemas técnicos y científicos en local.
- Despliegue en hardware de consumo: al ser una cuantización IQ4 de ~12B parámetros, permite inferencia en GPU consumer con VRAM limitada, útil para prototipado y pruebas sin infraestructura de servidor.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base `google/gemma-4-12B-it` antes de la cuantización, copiados de su model card. No se han publicado resultados de benchmarks específicos de esta cuantización GGUF en la información disponible.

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
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST | 38,5 | - | - | - |
| FLEURS (menor es mejor) | 0,069 | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa, una cuantización IQ4 de ~12B parámetros suele ocupar aproximadamente 6-8 GB de pesos, más overhead de contexto KV; el repositorio completo ocupa 21,3 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabida en GPU consumer: no confirmado explícitamente; por tamaño de pesos IQ4 de ~12B es plausible en GPUs consumer de 8-12 GB de VRAM, pero no hay dato oficial en la ficha.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card). Compatible con plantillas Jinja (`--jinja`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-12B-it-i1-GGUF (este) | 11,96B | no disponible (base evalúa a 128k) | apache-2.0 | GGUF en HF | Cuantización IQ4 con imatrix |
| ggufvault/gemma-4-12B-it-GGUF | 11,96B | no disponible | apache-2.0 | GGUF en HF | K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| google/gemma-4-12B-it | 11,96B | no disponible (evalúa a 128k) | apache-2.0 | Pesos originales en HF | Modelo base sin cuantizar |
| Gemma 4 26B A4B | no disponible (MoE por nomenclatura A4B) | no disponible | no disponible | HF | Mayor rendimiento en benchmarks del base |
| Gemma 3 27B (no think) | 27B | no disponible | no disponible | HF | Referencia anterior, menor rendimiento en benchmarks |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base muestra HLE no tools de 5,2%, lo que indica margen de mejora en tareas de conocimiento avanzado.
- Limitaciones de contexto o idioma: no se detalla la longitud de contexto soportada ni la lista de idiomas; los benchmarks del base evalúan MRCR v2 a 128k con 43,4% de acierto, lo que sugiere degradación en contextos muy largos.
- Restricciones de licencia: Apache 2.0, permite uso comercial según la licencia declarada; conviene verificar los términos del modelo base `google/gemma-4-12B-it`.
- Caveats para producción: la cuantización IQ4 introduce pérdida de precisión frente a los pesos originales; no hay benchmarks publicados de esta cuantización concreta. La fecha de creación del repositorio (2026-12-21) y la referencia a "Gemma 4" y "AIME 2026" deben tratarse con cautela si el lector no puede verificar la procedencia del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Linaje upstream: https://huggingface.co/google/gemma-4-12B
- K-Quants estándar: https://huggingface.co/ggufvault/gemma-4-12B-it-GGUF
- Fichero de calibración: https://huggingface.co/ggufvault/gemma-4-12B-it-i1-GGUF/resolve/main/imatrix.dat
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
