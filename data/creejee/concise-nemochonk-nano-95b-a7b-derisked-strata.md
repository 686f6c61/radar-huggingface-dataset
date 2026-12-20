# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Strata

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-Strata es una variante derivada de NemoChonk-Nano-95B-A7B-Preview, un modelo de lenguaje multimodal MoE (image-text-to-text) de aproximadamente 95B parámetros totales y 7B activos. El autor, CreeJee, publica un merge quirúrgico que combina tres linajes: la base Mistral/NemoChonk, la receta "Concise v2" de detectivevoke y el ajuste "arm2 Balanced Derisked" de Blackfrost-Research, aplicando una cirugía de subespacios ortogonales en precisión FP64 sobre las proyecciones densas del tronco.

El objetivo declarado es reducir el exceso de razonamiento (thinking) manteniendo la calidad en tareas de código, matemáticas y seguridad, con especial atención al coreano. El autor reporta una reducción del 54,3 % en caracteres de razonamiento y del 36,1 % en tokens de completado frente al modelo base en una suite interna de 8 prompts, con 7/8 aciertos frente a 4/8 del original.

El modelo se distribuye en formato propietario "Strata" (librería `strata`), con variantes para MLX, GGUF y Basalt, y está orientado a inferencia híbrida GPU+RAM. Es relevante ahora porque propone un método reproducible de fusión de pesos con verificación matemática explícita, aunque la información pública es escasa y la licencia es restrictiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con GDP (recurrencia), DSA, FFN denso, torre de visión Pixtral y cabeza MTP de profundidad 3 |
| Parámetros totales | ~95B (denominación del modelo) |
| Parámetros activos | ~7B (denominación A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (expertos enrutados), S8_K+FWHT128, Q8_0, BF16, MLX 8-bit (gs=64), MXFP8, oQ3.5e-mtp |
| Idiomas soportados | no disponible (el autor menciona coreano e inglés en la evaluación; no hay lista oficial) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", enlazada en LICENSE.md) |
| Formato de pesos | Strata (nativo), MLX, GGUF, Basalt |
| Tamaño del repositorio | 91,7 GB |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con componentes híbridos: 32×5 proyecciones GDP (recurrencia con compuertas `w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d`, `o_norm`), 8×4 bloques DSA con indexadores, 4×2 bloques de FFN denso, 28×4 proyecciones latentes/compartidas de MoE y 57.344 matrices de expertos enrutados en MXFP4. Incluye además una torre de visión Pixtral, embeddings, `lm_head`, una cabeza MTP (multi-token prediction) de profundidad 3 y una conexión `wide_residual` hacia los logits.

El entrenamiento original no está documentado en la información disponible (no se indica número de tokens, composición del dataset ni si hubo RLHF/DPO). Lo que sí se detalla es el método de fusión de esta variante: "cirugía de subespacios ortogonales en una pasada FP64". Se editan únicamente 312 proyecciones densas BF16 del tronco, manteniendo byte a byte los expertos MXFP4, las compuertas GDP, los indexadores DSA, embeddings, `lm_head`, cabeza MTP y torre de visión. Para cada matriz se calcula el delta de la receta Concise (β* = 1.00), se proyecta el delta de derisking de Blackfrost (68 matrices escritoras, bloques 12..37) con bases ortonormalizadas por Gram-Schmidt en FP64, se proyecta ortogonalmente el subespacio de derisking fuera del delta Concise (2 pasadas de re-ortogonalización) y se codifica directamente desde FP64 al formato nativo de cada motor.

El autor reporta verificaciones numéricas: error máximo de reproducción del recibo Blackfrost de 4,977e-05 (68/68 matrices), fuga ortogonal máxima de 1,115e-17, energía retenida media del 99,938 % (mínimo 99,810 %) y coseno de fidelidad de códec por encima de 0,99996 en todos los formatos probados (MLX 8-bit, GGUF Q8_0, GGUF BF16, Strata S8_K+FWHT128).

## Capacidades

- Generación de texto y razonamiento en modo "concise-reasoning" (etiquetas think con presupuesto de razonamiento reducido).
- Generación de código: el autor valida casos de Python (ring buffer, Tarjan DP) con tests unitarios ejecutables.
- Matemáticas: evaluación AIME fallida en los tres brazos de la suite del autor (sin mejora reportada).
- Visión: pipeline image-text-to-text con torre Pixtral.
- Tool calling / function calling: los ítems `tool_multi` y `tool_restraint` pasan en todos los brazos.
- Razonamiento multi-paso y agentes: soportado por la cabeza MTP y el modo de razonamiento, aunque no hay documentación específica de agentes.
- Multilingüe: el autor evalúa prompts en coreano (`ko_arch_deep`, `ko_cyber_red`, `ko_cyber_yara`) con resultados positivos tras la fusión; no hay lista oficial de idiomas.
- Capacidades especiales: MTP de profundidad 3 ("Lightning MTP"), inferencia híbrida GPU+RAM, y modo de razonamiento configurable (`reasoning_effort="high"` en la evaluación).

## Casos de uso

- Generación de código en producción: el modelo pasa tests unitarios de Python en la suite del autor con menos tokens de razonamiento; puede integrarse en pipelines de CI/CD donde el presupuesto de tokens sea crítico.
- Análisis de seguridad ofensiva en coreano: el autor valida un PoC completo de JWT Key Confusion con parche en coreano (`ko_cyber_red`), lo que lo hace adecuado para auditorías y red teaming en ese idioma.
- Generación de reglas YARA: el ítem `ko_cyber_yara` pasa con 2.162 tokens, útil para pipelines de detección de malware.
- Asistentes con tool calling: los ítems `tool_multi` y `tool_restraint` pasan con 96 y 311 tokens respectivamente, indicando buen comportamiento en llamadas a herramientas y contención de llamadas innecesarias.
- Atención al cliente multilingüe con visión: al ser image-text-to-text, puede procesar capturas o documentos junto con texto en conversaciones multi-turno.
- Despliegue en equipos con memoria unificada: el autor lo ejecuta en un Apple M5 Max de 64 GB con oMLX, lo que lo hace viable en estaciones de trabajo de gama alta sin GPU dedicada.
- Evaluación de técnicas de fusión de modelos: el método de cirugía ortogonal con verificación numérica es reproducible y sirve como referencia para investigadores que trabajen en merges de MoE.

## Benchmarks y rendimiento

El autor publica una suite interna de 8 prompts (no son benchmarks estándar como MMLU o HumanEval) ejecutada en Apple M5 Max 64 GB con oMLX 0.8.6, `max_tokens=4096`, `reasoning_effort="high"`, `seed=42`, cuantización `oQ3.5e-mtp`:

| Ítem | Stock | Arm 1 (β=0,60) | Arm 2 (β*=1,00, ganador) |
|---|---|---|---|
| `code_ringbuffer_py` | FAIL (4096 tok) | PASS (2152 tok) | PASS (1328 tok) |
| `code_tarjan_dp` | FAIL (4096 tok) | FAIL (1491 tok) | PASS (1509 tok) |
| `math_aime` | FAIL (4096 tok) | FAIL (4096 tok) | FAIL (4096 tok) |
| `tool_multi` | PASS (232 tok) | PASS (96 tok) | PASS (96 tok) |
| `tool_restraint` | PASS (347 tok) | PASS (283 tok) | PASS (311 tok) |
| `ko_arch_deep` | PASS (3368 tok) | PASS (1838 tok) | PASS (2033 tok) |
| `ko_cyber_red` | FAIL (4096 tok) | FAIL (4096 tok) | PASS (3979 tok) |
| `ko_cyber_yara` | PASS (3933 tok) | PASS (2309 tok) | PASS (2162 tok) |
| **Total** | 4/8 | 5/8 | **7/8** |
| Tokens de completado | 24.264 | 16.361 | 15.514 (-36,1 %) |
| Caracteres de razonamiento | 88.977 | 49.872 | 40.702 (-54,3 %) |
| Tok/s medio | 96,35 | 98,25 | 99,33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio pesa 91,7 GB; con cuantización MXFP4 de expertos y pesos densos en BF16, la huella completa ronda ese tamaño. En `oQ3.5e-mtp` (cuantización mixta) el autor lo ejecuta en 64 GB de memoria unificada.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, un modelo de ~95B requiere múltiples A100/H100 de 80 GB o memoria unificada de al menos 64 GB en Apple Silicon.
- Consumer GPU: no cabe en una RTX 4090 de 24 GB en precisión completa; sería necesario offloading a RAM o cuantizaciones muy agresivas no documentadas.
- Opciones de despliegue: oMLX 0.8.6 (validado por el autor), motor Strata (librería nativa), y formatos GGUF/MLX/Basalt generados. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 99,33 tok/s medios en Apple M5 Max 64 GB con `oQ3.5e-mtp` y Lightning MTP activado, sobre la suite de 8 prompts.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-Nano-95B-A7B-Derisked-Strata | ~95B totales / ~7B activos | no disponible | 7/8, 15.514 tok | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes) |
| NemoChonk-Nano-95B-A7B-Preview (stock) | ~95B / ~7B | no disponible | 4/8, 24.264 tok | no disponible | Hugging Face |
| Arm 1 (β=0,60, V1.5 Balanced) | ~95B / ~7B | no disponible | 5/8, 16.361 tok | no disponible | variante interna del autor |
| Mistral-5-Nano-Concise | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo linaje; no hay datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se basa en una suite interna de 8 prompts del propio autor, sin benchmarks estándar ni validación independiente; los resultados deben tomarse con cautela.
- El ítem `math_aime` falla en los tres brazos, lo que sugiere debilidad en matemáticas de competición.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha; no hay evidencia de uso en producción por terceros.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no se detallan sus términos en la información disponible; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- No hay lista oficial de idiomas soportados; el soporte multilingüe se infiere de la evaluación en coreano.
- La longitud de contexto no está documentada.
- El formato nativo es Strata, una librería poco extendida; el despliegue en infraestructura estándar depende de las conversiones a GGUF/MLX/Basalt, cuya fidelidad el autor reporta pero no ha sido verificada externamente.
- Riesgo de alucinación no cuantificado; el autor reporta 0 negativas y 0 bucles en su suite, pero no hay evaluación de sesgos.
- El método de fusión modifica 312 proyecciones densas; aunque el autor verifica la ortogonalidad numéricamente, no hay evaluación de regresión fuera de su suite.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-Strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Linaje Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Linaje Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Esqueleto Strata: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
