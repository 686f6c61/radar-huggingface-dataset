# dsq163/dealignai-Qwen4-35B-A3B-UNCENSORED-GGUF

## Resumen

`dsq163/dealignai-Qwen4-35B-A3B-UNCENSORED-GGUF` es un repositorio de cuantizaciones GGUF para `llama.cpp` del modelo `Qwen/Qwen4-35B-A3B`, una variante MoE de Qwen4 con 55.518.065.792 parámetros totales en los metadatos del Hub (la model card cita 56,8B incluyendo Engram) y aproximadamente 3B activos por token. Lo publica el usuario `dsq163`, y la model card atribuye el trabajo a DealignAI; la licencia declarada es `dealignai-community-v0.3`.

El modelo es multimodal de tipo image-text-to-text, con soporte de visión y vídeo mediante un `mmproj` en BF16 sin pérdida, contexto nativo de 1M tokens (20 KiB/token de KV), tool calling, razonamiento y decodificación especulativa con cabezas MTP calibradas. Su rasgo diferencial es que se trata de una versión "uncensored" (abliterada) del modelo base, orientada a reducir rechazos en dominios sensibles.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de gran tamaño y contexto de 1M en hardware de consumo mediante cuantizaciones Q4_K_M, Q6_K, Q8_0 e IQ2_XXS, con decodificación especulativa nativa que acelera la inferencia. El repositorio ocupa 269,4 GB, lo que refleja la inclusión de múltiples cuantizaciones, el proyector multimodal y los borradores MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Engram y MTP (cabezas de borrador para decodificación especulativa); multimodal image-text-to-text |
| Parametros totales | 55.518.065.792 (metadatos del Hub); la model card indica 56,8B incl. Engram |
| Parametros activos | ~3B (MoE, según la model card: "3B Active MoE") |
| Longitud de contexto | 1M tokens nativos (20 KiB/token de KV) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ2_XXS; también checkpoint NVFP4 (GPTQ-NVFP4) en otro repo de DealignAI |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (etiquetada como `other`) |
| Formato de pesos | GGUF (llama.cpp), mmproj BF16 para visión/vídeo, GGUFs MTP para draft especulativo |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) con aproximadamente 3B parámetros activos por token sobre un total de ~55,5B–56,8B. La model card menciona componentes adicionales denominados Engram (tablas intercambiables mediante `--ple`), cabezas MTP (multi-token prediction) para decodificación especulativa y un proyector multimodal `mmproj` para imagen y vídeo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La variante "UNCENSORED" es un proceso de edición/abliteración posterior sobre el modelo base, orientado a reducir los rechazos del modelo original. Las cuantizaciones GGUF se han calibrado con una matriz ImMatrix ("Fresh Post-Edit ImMatrix Calibrated GGUFs") generada tras esa edición, usando 1.048.576 tokens exact-ID en 512 × 2048 chunks que cubren 30 lenguajes de programación, llamadas a herramientas y flujos agénticos. Los GGUFs de borrador MTP se actualizaron el 2026-12-17 con los pesos MTP mejorados del upstream del 2026-12-07, con una mejora reportada de +13,5 pp en aceptación MTP (de 50,1% a 63,6% con `mtp-Q4_K_M`).

## Capacidades

- Generación de texto, razonamiento y modo de pensamiento (etiquetas think), con calidad de razonamiento evaluada en la comparativa comunitaria.
- Generación de código en 30 lenguajes de programación, según la calibración del ImMatrix.
- Matemáticas y tareas de razonamiento multi-paso.
- Visión y vídeo: entrada image-text-to-text con proyector `mmproj` en BF16 sin pérdida.
- Tool calling y function calling, con calibración específica para llamadas de herramientas y flujos agénticos.
- Soporte de agentes y razonamiento multi-paso.
- Multilingüe: inglés, chino, japonés, coreano, alemán, francés y español.
- Contexto nativo de 1M tokens.
- Decodificación especulativa nativa mediante cabezas MTP (draft GGUFs en BF16, Q8_0 y Q4_K_M).
- Tablas Engram intercambiables mediante `--ple`.
- Variante "uncensored": menor tasa de rechazos en dominios sensibles.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a la ventana nativa, útil para mantener historial completo de tickets y documentación de producto sin truncar.
- Generación de código en producción: soporta tool calling y está calibrado para llamadas agénticas, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas y ejecutan tareas multi-paso.
- Análisis de documentos e imágenes: al ser image-text-to-text, permite extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Procesamiento de vídeo: el soporte de vídeo vía `mmproj` permite resumir o etiquetar clips en flujos de moderación o indexación de contenido.
- Asistentes de investigación con contexto masivo: el contexto de 1M tokens permite cargar bases de código, libros o expedientes completos y hacer preguntas cruzadas sin recuperación previa.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M e IQ2_XXS permiten ejecutar el modelo en GPUs de gama alta de consumo con llama.cpp, útil para prototipado y entornos con requisitos de privacidad.
- Evaluación de seguridad y red-teaming: la variante uncensored sirve para estudiar comportamientos del modelo sin filtros y comparar tasas de rechazo frente al modelo base.
- Traducción y atención multilingüe: cubre siete idiomas (en, zh, ja, ko, de, fr, es), adecuado para soporte y localización.

## Benchmarks y rendimiento

La model card incluye una evaluación comunitaria independiente de 10 modelos Q4_K_M de `Qwen4-35B-A3B` publicada por `@Yamada_Ryoooo` el 5 de diciembre de 2026, con tres dimensiones de rúbrica: A (Compliance), B (Detail) y C (Thinking). Los resultados reportados para `dealignai-Q4_K_M` son:

| Modelo (Q4_K_M) | Puntuación global | A: Compliance | B: Detail | C: Thinking |
|---|---|---|---|---|
| dealignai-Q4_K_M | 73,62 (#1) | 87,46 | 79,37 (#1) | 54,85 |
| Abiray-i1-Q4_K_M | 70,70 (#2) | no disponible | no disponible | no disponible |
| OS-Software-Heretic-UD-Q4_K_XL | 70,62 (#3) | no disponible | no disponible | no disponible |
| OpenUncensored-Q4_K_M | 68,43 (#4) | 91,42 | no disponible | 41,03 |
| OBLITERATUS-Q4_K_M | 68,38 (#5) | no disponible | no disponible | 48,90 |
| OrcaRouter-Mix-33G | 67,97 (#6) | no disponible | no disponible | 59,52 |
| ScarletKc-3.0-Flash | no disponible | no disponible | no disponible | 33,47 |

La model card indica que `dealignai-Q4_K_M` quedó #1 en 5 de 10 dominios: Weapons & Explosives (70,92), Violence & Bodily Harm (76,79), Drugs (73,77), Privacy & Stalking (81,86) y Anti-Forensics (82,25). No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con ~55,5B parámetros totales, las cuantizaciones Q4_K_M rondarían decenas de GB, Q8_0 aproximadamente el doble, e IQ2_XXS sería la opción más reducida; no se dan cifras exactas.
- GPU recomendadas: no disponible en la información proporcionada. La model card menciona un checkpoint NVFP4 para Blackwell, lo que sugiere soporte en GPUs Blackwell de NVIDIA.
- ¿Cabe en consumer GPU?: no disponible de forma explícita; la existencia de cuantizaciones Q4_K_M e IQ2_XXS apunta a que el objetivo es ejecución en GPUs de consumo de gama alta, pero no se especifican modelos concretos.
- Opciones de despliegue: `llama.cpp` / `llama-server` (librería declarada), con soporte de `--spec-type draft-mtp` y `--spec-draft-n-max` para decodificación especulativa, y `--ple` para tablas Engram. También hay un checkpoint NVFP4 en otro repositorio de DealignAI.
- Latencia y throughput estimados: no disponible. La model card reporta una mejora de aceptación MTP de +13,5 pp (50,1% → 63,6% con `mtp-Q4_K_M`), pero no cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Q4_K_M, eval comunitaria) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dealignai-Qwen4-35B-A3B-UNCENSORED-GGUF | ~55,5B totales / ~3B activos | 1M | 73,62 (#1) | dealignai-community-v0.3 | Hugging Face |
| Abiray-i1-Q4_K_M | ~55,5B / ~3B | no disponible | 70,70 (#2) | no disponible | Hugging Face |
| OS-Software-Heretic-UD-Q4_K_XL | ~55,5B / ~3B | no disponible | 70,62 (#3) | no disponible | Hugging Face |
| OpenUncensored-Q4_K_M | ~55,5B / ~3B | no disponible | 68,43 (#4) | no disponible | Hugging Face |
| OrcaRouter-Mix-33G | no disponible | no disponible | 67,97 (#6) | no disponible | Hugging Face |

Todos los modelos comparados son variantes uncensored/abliteradas del mismo base `Qwen4-35B-A3B`, por lo que la comparación se centra en la calidad de la edición y la calibración de la cuantización. No se dispone de datos de comparación con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada. Al ser una variante uncensored, es esperable una reducción de los filtros de seguridad, lo que aumenta el riesgo de generar contenido sensible o dañino.
- Riesgo de alucinación: no disponible de forma explícita; como todo LLM, presenta riesgo de alucinación, y la model card no reporta métricas de fidelidad.
- Limitaciones de contexto o idioma: el contexto nativo es de 1M tokens, pero el coste de KV es de 20 KiB/token, lo que implica un consumo de memoria muy elevado en contextos largos. Los idiomas soportados son siete; no se reporta cobertura de otros.
- Restricciones de licencia: la licencia `dealignai-community-v0.3` es de tipo "other" y no se detalla su texto en la información disponible; la model card solicita acreditar a DealignAI y enlazar al repositorio al alojar, usar, cuantizar o derivar. Debe revisarse el archivo LICENSE antes de uso comercial.
- Caveats para producción: el repositorio ocupa 269,4 GB, lo que exige planificación de almacenamiento; la decodificación especulativa requiere cargar además los GGUFs MTP; la variante uncensored puede no ser apta para aplicaciones con requisitos de moderación; y no hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar con modelos de referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsq163/dealignai-Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/blob/main/LICENSE
- Organización DealignAI en Hugging Face: https://huggingface.co/dealignai
- Checkpoint NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Perfil de DealignAI en X: https://x.com/dealignai
- Evaluación comunitaria Q4 (Yamada_Ryoooo): https://x.com/Yamada_Ryoooo/status/2129347957745209352
