# chienhsinlin/DiracLM-4B-preview

## Resumen
DiracLM-4B-preview es un lanzamiento de tipo runtime, no un modelo con pesos nuevos, publicado por chienhsinlin bajo el paraguas de bitstar Inc (Taiwan). Reutiliza íntegramente los pesos de Qwen/Qwen3-4B con extensión YaRN para alcanzar 128K de contexto y añade QSA (Quantum-inspired Sparse Attention), un mecanismo de atención block-sparse aplicado solo en la fase de prefill de prompts largos. La propuesta es acelerar el prefill de prompts de 64K tokens sin degradar la calidad más allá de un umbral predefinido del 1 % en perplejidad.

El interés actual del proyecto reside en su enfoque metodológico: el autor publica tanto los resultados positivos como los negativos (compresión por tensor networks, caminos de decodificación de bajo rango, selección de datos RL con QUBO) y condiciona cada método a una puerta de calidad contra su propia línea base. Para prompts por debajo de 64K tokens, las respuestas son exactamente las de Qwen3-4B, lo que convierte a DiracLM en una capa de optimización de prefill más que en un modelo alternativo.

La relevancia práctica es acotada pero concreta: en una H100 y batch 1, el prefill de 64K tokens baja de 3,39 s (transformers con SDPA/FlashAttention) a 2,29 s con QSA top-64, con un coste de +0,69 % de perplejidad en WikiText-103. No hay soporte vLLM y la aceleración no se reclama a 128K porque supera el límite de perplejidad autoimpuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con atención block-sparse QSA en prefill y YaRN para contexto extendido |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (vía YaRN); QSA activo solo en prompts de 64K tokens o más |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos originales de Qwen3-4B, sin modificar) |

## Arquitectura y entrenamiento
El modelo no introduce pesos nuevos ni entrenamiento adicional: carga los pesos de Qwen3-4B y aplica YaRN con factor 4 para extender el contexto a 128K. Sobre esa base, QSA implementa atención block-sparse seleccionando los top-k bloques (top-16, top-32 o top-64) durante el prefill de prompts largos. La decodificación y los prompts cortos usan atención densa estándar, de modo que el comportamiento generativo es idéntico al de Qwen3-4B en esos regímenes.

La innovación es de ingeniería de inferencia, no de entrenamiento. El autor reporta también un bucle GRPO propio (qweave) que, sobre Qwen3-0.6B-Base y GSM8K con 200 pasos, alcanzó 68,8 frente a 67,9 de TRL usando 0,39 frente a 1,18 horas-H100, con una sola semilla. Los resultados negativos publicados incluyen pérdida de 8,7 puntos en MMLU con compresión por tensor networks al -20 % de parámetros, un camino de decodificación de bajo rango más lento que el denso y una selección de datos RL con QUBO que no alcanzó el objetivo de 0,75x horas-GPU.

## Capacidades
- Generación de texto y razonamiento heredados de Qwen3-4B (sin cambios en los pesos).
- Prefill acelerado de prompts largos (64K tokens) mediante QSA con top-64 bloques.
- Contexto extendido a 128K tokens mediante YaRN, aunque QSA no se reclama a esa longitud por coste de perplejidad.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; depende de las capacidades de Qwen3-4B.
- Razonamiento multi-paso y uso como agente: no verificado en la información proporcionada.
- Capacidades multilingües: no disponibles en la ficha del autor.
- Modo thinking: no mencionado en la información disponible.

## Casos de uso
- Procesamiento de documentos largos en batch 1: cargar contratos, informes o expedientes de hasta 64K tokens y obtener el primer token con un prefill un 48 % más rápido que transformers con FlashAttention, útil en pipelines donde la latencia de entrada domina.
- Análisis de código en repositorios extensos: pasar un árbol de ficheros o un diff grande como prompt largo y aprovechar el prefill acelerado antes de la generación, siempre que el despliegue sea en transformers sobre H100.
- Investigación en atención dispersa: usar el release como banco de pruebas reproducible (script runpod_g1.sh, ~45 minutos en una H100) para validar variantes de top-k y medir el compromiso perplejidad/velocidad.
- Evaluación comparativa de infraestructuras: contrastar tiempos de prefill entre transformers SDPA, vLLM denso y QSA en el mismo hardware para decidir la pila de serving en cargas de prompt largo.
- Experimentación con GRPO: reutilizar el bucle qweave como alternativa ligera a TRL en tareas de razonamiento matemático con presupuesto reducido de horas-GPU.
- Reproducibilidad académica: citar los resultados negativos publicados (tensor networks, low-rank decode, QUBO) como referencia en estudios sobre métodos inspirados en física cuántica aplicados a LLM.
- Prototipado de asistentes sobre contexto largo: al ser respuestas idénticas a Qwen3-4B por debajo de 64K, sirve para validar prompts y flujos antes de migrar a un serving con vLLM.

## Benchmarks y rendimiento

| Prueba | Condición | Resultado |
|---|---|---|
| Prefill 64K, transformers SDPA (FlashAttention) | 1x H100, batch 1 | 3,39 s |
| Prefill 64K, vLLM 0.34 denso | 1x H100, batch 1 | 2,93 s |
| Prefill 64K, DiracLM QSA top-64 | 1x H100, batch 1 | 2,29 s (1,48x vs transformers, 1,28x vs vLLM) |
| Perplejidad WikiText-103 a 64K | QSA top-64 | +0,69 % frente a atención densa |
| Perplejidad WikiText-103 a 128K | QSA | +1,9 % (por encima del límite del 1 %, no reclamado) |
| Aceleración a 128K | QSA vs vLLM | 2,1x (no reclamada por coste de calidad) |
| GSM8K, Qwen3-0.6B-Base, 200 pasos GRPO | qweave vs TRL | 68,8 vs 67,9; 0,39 vs 1,18 horas-H100 |
| RULER, LongBench | — | no medidos |

No se han publicado resultados de MMLU, HumanEval ni GSM8K para el modelo de 4B en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; al tratarse de Qwen3-4B en precisión original, se sitúa en el rango habitual de un modelo de 4B (aproximadamente 8-9 GB en bf16, sin contar caché KV de contexto largo).
- GPU recomendadas: H100 para las cifras reportadas; el autor no documenta rendimiento en otras GPU.
- GPU de consumo: no confirmado; la caché KV a 64K-128K tokens exige memoria considerable y el soporte está limitado a transformers.
- Despliegue: transformers con el paquete qweave (rama claude/g1-prefill). vLLM no está soportado todavía. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 64K en 2,29 s con QSA top-64 en H100 batch 1; el resto de regímenes usa atención densa sin aceleración reportada.
- Restricción operativa: QSA solo funciona en prefill de un prompt único y sin padding.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Prefill 64K (H100, batch 1) | Licencia | Serving |
|---|---|---|---|---|---|
| DiracLM-4B-preview | 4B | 128K (YaRN) | 2,29 s (QSA top-64) | Apache-2.0 | transformers + qweave |
| Qwen3-4B (base) | 4B | 32K nativo; 128K con YaRN | 3,39 s con SDPA | Apache-2.0 | transformers, vLLM, etc. |
| Qwen3-4B en vLLM 0.34 | 4B | según configuración | 2,93 s (denso) | Apache-2.0 | vLLM |

No se dispone de comparación con otros modelos de 4B con atención dispersa en la información proporcionada.

## Limitaciones y advertencias
- No es un modelo nuevo: los pesos son idénticos a Qwen3-4B; cualquier sesgo o limitación de Qwen3-4B se hereda sin cambios.
- QSA solo se activa en prefill de prompts de 64K tokens o más; por debajo de 32K no hay ganancia útil según el autor.
- A 128K la perplejidad sube un 1,9 %, por encima del umbral del 1 %, por lo que la aceleración no se reclama.
- Los resultados son ejecuciones únicas; no hay medidas de precisión en tareas de contexto largo (RULER, LongBench).
- Soporte limitado a un prompt único sin padding en transformers; vLLM no está disponible.
- Riesgo de alucinación: no evaluado en la información disponible; se asume el de Qwen3-4B.
- Idiomas soportados no documentados en la ficha del autor.
- Licencia Apache-2.0 permite uso comercial, pero el estado "preview" y la ausencia de benchmarks de calidad desaconsejan producción sin validación propia.
- El término "quantum-inspired" se refiere a algoritmos clásicos inspirados en física cuántica; no se usa hardware cuántico ni se reclama ventaja cuántica.

## Enlaces
- Hugging Face: https://huggingface.co/chienhsinlin/DiracLM-4B-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio qweave: https://github.com/tonythetiger168/qweave (rama claude/g1-prefill)
- Script de reproducción: scripts/runpod_g1.sh (incluido en el repositorio)
- Configuración: diraclm_config.json (incluido en el repositorio)
