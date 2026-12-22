# ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF

## Resumen

Huihui-gemma-4-12B-it-abliterated-GGUF es una cuantización en formato GGUF del modelo multimodal Huihui-gemma-4-12B-it-abliterated, publicado por el usuario ggufvault. El modelo subyacente es una variante "abliterated" (sin censura) de google/gemma-4-12B-it, desarrollada por huihui-ai, que a su vez deriva del Gemma 4 12B Unified de Google. Este repositorio proporciona únicamente los pesos cuantizados en K-Quants estáticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) generados con llama.cpp, pensados para despliegue local mediante Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo cuenta con 11.907.350.576 parámetros (~11,96B), arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`) y capacidad multimodal image-text-to-text, incluyendo visión y audio (según los benchmarks heredados del modelo base). Su relevancia radica en que permite ejecutar un modelo de 12B con capacidades multimodales y de razonamiento en hardware de consumo, con la particularidad de que la variante abliterated elimina las restricciones de contenido del modelo original.

La licencia declarada es Apache 2.0. El repositorio ocupa 33,0 GB e incluye archivos de proyección multimodal (mmproj). La model card no especifica el número de descargas ni idiomas soportados de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), multimodal image-text-to-text |
| Parametros totales | 11.907.350.576 (~11,96B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks del modelo base incluyen MRCR v2 a 128k) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivos mmproj para vision |

## Arquitectura y entrenamiento

La arquitectura es `Gemma4UnifiedForConditionalGeneration` (etiqueta `gemma4_unified`), un transformer multimodal unificado de tipo "any-to-any" que procesa texto, imagen y audio. El modelo base google/gemma-4-12B-it pertenece a la familia Gemma 4 de Google, que incluye variantes de 31B, 26B A4B, 12B Unified, E4B y E2B. La variante Huihui-gemma-4-12B-it-abliterated aplica una técnica de "abliteration" (modificación de pesos para eliminar la dirección de rechazo) sobre el modelo instruct original, lo que produce un modelo sin las restricciones de contenido habituales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La cuantización GGUF se realizó con llama.cpp mediante K-Quants estáticos, usando como corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El chat template utiliza el formato Gemma 4 Turn Format con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generación de texto conversacional y multilingüe (MMMLU del modelo base: 83,4%).
- Razonamiento matemático y de competición (AIME 2026 sin herramientas: 77,5% en el modelo base).
- Generación y comprensión de código (LiveCodeBench v6: 72,0%; Codeforces ELO 1659 en el modelo base).
- Razonamiento científico (GPQA Diamond: 78,8% en el modelo base).
- Capacidades de visión: MMMU Pro 69,1%, MATH-Vision 79,7%, OmniDocBench 1.5 con distancia de edición 0,164.
- Capacidades de audio: CoVoST 38,5 y FLEURS 0,069 (según benchmarks del modelo base).
- Soporte de tool calling y function calling (Tau2: 69,0% en el modelo base; el chat template incluye formato de parámetros de herramientas).
- Razonamiento multi-paso y agentes (Tau2, HLE con búsqueda).
- Contexto largo: el modelo base reporta MRCR v2 8 needle 128k con 43,4%.
- Modo "thinking" (etiquetas think) heredado del modelo instruct de Gemma 4.
- Variante abliterated: respuestas sin rechazo a contenido restringido en el modelo original.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (el modelo base soporta ventanas de hasta 128k según los benchmarks MRCR) y tool calling para consultar sistemas internos.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revisión de código y generación de tests, con un rendimiento de LiveCodeBench v6 del 72,0% en el modelo base.
- Análisis de documentos e imágenes: con capacidades de visión (MMMU Pro 69,1%) y OCR (OmniDocBench 1.5), adecuado para extracción de datos de facturas, formularios y documentos escaneados.
- Investigación sin restricciones de contenido: la variante abliterated permite explorar temas sensibles en investigación académica o red-teaming donde el modelo original rechazaría peticiones.
- Asistentes de razonamiento matemático: con AIME 2026 del 77,5% en el modelo base, útil para tutoría y resolución de problemas paso a paso.
- Despliegue local en hardware de consumo: al estar cuantizado en GGUF (Q4_K_M a Q8_0), puede ejecutarse en GPUs de consumo mediante Ollama o LM Studio sin necesidad de infraestructura en la nube.
- Procesamiento multimodal de audio: transcripción y comprensión de audio (CoVoST 38,5, FLEURS 0,069) para aplicaciones de accesibilidad o análisis de llamadas.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base google/gemma-4-12B-it (cifras previas a la cuantización, copiadas de la model card):

| Benchmark | Gemma 4 12B Unified | Gemma 4 31B | Gemma 4 26B A4B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 85,2% | 82,6% | 67,6% |
| AIME 2026 no tools | 77,5% | 89,2% | 88,3% | 20,8% |
| LiveCodeBench v6 | 72,0% | 80,0% | 77,1% | 29,1% |
| Codeforces ELO | 1659 | 2150 | 1718 | 110 |
| GPQA Diamond | 78,8% | 84,3% | 82,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 76,9% | 68,2% | 16,2% |
| HLE no tools | 5,2% | 19,5% | 8,7% | - |
| BigBench Extra Hard | 53,0% | 74,4% | 64,8% | 19,3% |
| MMMLU | 83,4% | 88,4% | 86,3% | 70,7% |
| MMMU Pro (vision) | 69,1% | 76,9% | 73,8% | 49,7% |
| OmniDocBench 1.5 (menor mejor) | 0,164 | 0,131 | 0,149 | 0,365 |
| MATH-Vision | 79,7% | 85,6% | 82,4% | 46,0% |
| MedXPertQA MM | 48,7% | 61,3% | 58,1% | - |
| CoVoST (audio) | 38,5 | - | - | - |
| FLEURS (menor mejor) | 0,069 | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 66,4% | 44,1% | 13,5% |

No se han publicado resultados de benchmarks específicos para la variante abliterated ni para las cuantizaciones GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,5 GB en Q8_0 (11,96B parámetros a ~8 bits), ~10 GB en Q6_K, ~8,5 GB en Q5_K_M y ~7,5 GB en Q4_K_M (estimaciones basadas en el tamaño de parámetros, no datos oficiales).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q8_0 con contexto amplio; RTX 4080 (16 GB) o RTX 4070 Ti (16 GB) para Q6_K; GPUs de 12 GB (RTX 4070, RTX 3060 12 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más de VRAM usando Q4_K_M o cuantizaciones menores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card). También compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: los archivos mmproj para visión requieren VRAM adicional no cuantificada en los datos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-gemma-4-12B-it-abliterated-GGUF | 11,96B | No disponible (128k en base) | Apache 2.0 | GGUF cuantizado | Variante abliterated, multimodal |
| Gemma 4 12B Unified (Google) | 12B | 128k (según benchmarks) | Apache 2.0 | Pesos originales | Modelo base sin abliterar |
| Gemma 4 26B A4B | 26B (A4B MoE) | No disponible | Apache 2.0 | Pesos originales | Mayor rendimiento (MMLU Pro 82,6%) |
| Gemma 3 27B (no think) | 27B | No disponible | Apache 2.0 | Pesos originales | Generación anterior, rendimiento inferior |

La comparativa con otras variantes abliterated de modelos de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; la abliteration puede amplificar sesgos al eliminar los mecanismos de rechazo.
- Riesgo de alucinación: presente como en todos los LLM; HLE no tools del modelo base es solo 5,2%, lo que indica limitaciones en razonamiento de alta dificultad.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en esta ficha; los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza abliterated puede tener implicaciones legales o de responsabilidad según el uso.
- Caveat importante: la abliteration elimina las salvaguardas de contenido del modelo original, lo que lo hace inadecuado para aplicaciones de producción orientadas al público sin moderación adicional.
- Las cuantizaciones GGUF pueden degradar ligeramente el rendimiento respecto al modelo en precisión completa; no hay datos de evaluación de esta degradación.
- El modelo base Gemma 4 12B Unified tiene un rendimiento notablemente inferior al 31B en tareas de razonamiento (HLE no tools 5,2% vs 19,5%).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Repositorio iQuants (separado): https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
