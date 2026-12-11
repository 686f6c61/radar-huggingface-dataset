# FINAL-Bench/Darwin-28B-Opus

## Resumen

Darwin-28B-Opus es un modelo de lenguaje de 27,78 mil millones de parámetros desarrollado por FINAL-Bench mediante su motor de cruce evolutivo Darwin V7. Se construye a partir de dos progenitores públicos: el backbone denso Qwen3.6-27B de Qwen (atención híbrida lineal/completa) y una variante del mismo backbone destilada con trazas de razonamiento al estilo Claude Opus. El resultado conserva la arquitectura Qwen3.6 pero hereda un estilo de cadena de pensamiento más elaborado, orientado a tareas de razonamiento de nivel avanzado.

El modelo se presenta como la primera incorporación de la serie Darwin basada en la generación Qwen3.6, y su principal reclamo es el rendimiento en GPQA Diamond, un benchmark de preguntas de nivel de posgrado (198 preguntas de doctorado). Según los datos declarados por el autor, alcanza un 88,89 % de precisión bajo una evaluación adaptativa en tres etapas, superando ligeramente a su hermano mayor MoE Darwin-36B-Opus (88,4 %) y a la generación anterior Darwin-27B-Opus (86,9 %).

Es relevante porque combina una licencia Apache 2.0, un tamaño que cabe en hardware de una sola GPU de gama alta y un modo de razonamiento explícito con etiquetas think, lo que lo hace atractivo para despliegues de razonamiento autoalojados sin depender de APIs propietarias. No obstante, la práctica totalidad de las métricas provienen del propio autor y no están verificadas de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida lineal/completa (Qwen3.6) |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (repo en BF16 safetensors; familia POCKET con GGUF para variantes hermanas) |
| Idiomas soportados | Inglés, chino, coreano, japonés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); repo de 55,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,78 B de parámetros que mantiene la arquitectura Qwen3.6, caracterizada por una combinación de atención lineal y atención completa (hybrid linear/full attention), lo que reduce el coste computacional en secuencias largas frente a la atención completa pura. Los pesos se distribuyen en BF16 en safetensors, con un repositorio de 55,6 GB.

No se trata de un modelo entrenado desde cero, sino de un merge evolutivo (Darwin V7) entre dos modelos públicos: Qwen3.6-27B como "padre" y una variante del mismo backbone destilada con trazas de razonamiento al estilo Claude Opus (aproximadamente 14 000 trazas, destilación de estilo Jackrong) como "madre". El proceso de merge combina los pesos de ambos para preservar la arquitectura y el conocimiento bilingüe del backbone original e incorporar el comportamiento de cadena de pensamiento del modelo destilado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores al merge.

## Capacidades

- Generación de texto y razonamiento avanzado con modo de pensamiento explícito (etiquetas think) y cadena de pensamiento.
- Razonamiento científico y de nivel de posgrado, con resultados declarados en GPQA Diamond.
- Capacidades multilingües en inglés, chino, coreano y japonés, además de etiqueta multilingüe general.
- Conversación multi-turno (pipeline text-generation, tags conversational).
- Soporte declarado de image-text-to-text en los tags del repositorio, aunque la model card se centra en texto.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue gestionado.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Razonamiento científico y resolución de preguntas de nivel avanzado: el modelo está optimizado para GPQA Diamond, por lo que encaja en asistentes de investigación que necesitan justificar respuestas con cadenas de razonamiento largas en física, química y biología.
- Tutoría técnica y educativa: el modo de pensamiento permite mostrar el razonamiento paso a paso, útil para explicar problemas complejos a estudiantes de posgrado en inglés o chino.
- Asistencia en revisión de literatura científica: con un contexto presumiblemente amplio (no confirmado) y capacidades multilingües, puede resumir y comparar artículos en inglés, chino, coreano y japonés.
- Despliegue autoalojado con requisitos de soberanía de datos: al ser Apache 2.0 y caber en una GPU de 80 GB en BF16, equipos con A100/H100 pueden ejecutarlo sin depender de APIs externas.
- Generación de documentación técnica multilingüe: la combinación de inglés, chino, coreano y japonés permite localizar contenido técnico manteniendo coherencia terminológica.
- Experimentación en investigación sobre merges evolutivos: sirve como caso de estudio reproducible para quienes investigan técnicas de model merging y destilación de estilos de razonamiento.
- Chat conversacional especializado: su formato instruct y modo de razonamiento lo hacen adecuado para asistentes de dominio acotado que requieran explicaciones detalladas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Darwin-28B-Opus | Darwin-36B-Opus | Darwin-27B-Opus |
|---|---|---|---|---|
| GPQA Diamond | Accuracy | 88,89 % | 88,4 % | 86,9 % |

No se han publicado en la información disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB de pesos, por lo que se necesitan al menos 60-64 GB de VRAM para inferencia con margen para el KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 28-30 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 15-16 GB (no se confirma disponibilidad oficial de GGUF para este modelo concreto).
- GPU recomendadas: A100 80 GB, H100 80 GB o dos GPU de 40-48 GB en paralelo. En consumer, una RTX 4090 (24 GB) solo sería viable con cuantización agresiva a 4 bits y contexto reducido.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir en GPU; llama.cpp/Ollama si se generan cuantizaciones GGUF (la familia POCKET de FINAL-Bench publica GGUF para modelos hermanos, no confirmado para este).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-28B-Opus | 27,78 B (denso) | No disponible | 88,89 % (autor) | Apache 2.0 | Hugging Face |
| Darwin-36B-Opus | No disponible (MoE) | No disponible | 88,4 % (autor) | No disponible | Hugging Face |
| Darwin-27B-Opus | No disponible | No disponible | 86,9 % (autor) | No disponible | Hugging Face |
| Qwen3.6-27B (progenitor) | 27 B (denso) | No disponible | No disponible | No disponible | Hugging Face |

La comparación con modelos externos de la misma categoría (por ejemplo, otros modelos densos de 27-32 B con razonamiento) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de GPQA Diamond (88,89 %) son declarados por el autor y no están verificados de forma independiente; deben tratarse con cautela.
- Al ser un merge evolutivo de dos modelos, puede heredar sesgos de ambos progenitores, incluidos los del backbone Qwen y los de las trazas de destilación de estilo Claude Opus.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en dominios científicos donde el modo de razonamiento puede producir cadenas plausibles pero incorrectas.
- La longitud de contexto no se documenta en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- El soporte de idiomas se limita a inglés, chino, coreano y japonés; el rendimiento en castellano no está documentado.
- No se confirma soporte de tool calling ni de flujos de agentes, lo que limita su uso en pipelines automatizados complejos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las licencias de los modelos progenitores por si imponen condiciones adicionales.
- El tamaño del repositorio (55,6 GB) y el número reducido de descargas (192) sugieren una comunidad pequeña y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-28B-Opus
- Progenitor Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Progenitor destilado: https://huggingface.co/rico03/Qwen3.6-27B-Claude-Opus-Reasoning-Distilled
- Hermano Darwin-36B-Opus: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Hermano Darwin-27B-Opus: https://huggingface.co/FINAL-Bench/Darwin-27B-Opus
- Colección de la familia Darwin: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Demo CPU POCKET: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Paper referenciado (arXiv): https://arxiv.org/abs/2605.14386
