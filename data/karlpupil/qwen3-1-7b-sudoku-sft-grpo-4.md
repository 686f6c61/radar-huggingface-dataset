# karlpupil/Qwen3-1.7B-Sudoku-SFT-grpo-4

## Resumen

Qwen3-1.7B-Sudoku-SFT-grpo-4 es un ajuste fino (fine-tuning) del modelo karlpupil/Qwen3-1.7B-Sudoku-SFT, que a su vez deriva de la familia Qwen3. El autor del ajuste es el usuario de Hugging Face karlpupil, y el modelo se ha entrenado con GRPO (Group Relative Policy Optimization), la técnica de aprendizaje por refuerzo introducida en DeepSeekMath, mediante la librería TRL de Hugging Face.

El modelo resuelve el problema de razonamiento estructurado aplicado a Sudoku: el nombre del checkpoint indica que la especialización es la resolución de tableros de Sudoku, primero con una fase de supervisión (SFT) y después con refuerzo (GRPO). El checkpoint publicado corresponde a la iteración 4 de un proceso de entrenamiento por refuerzo.

Es relevante como ejemplo reproducible de un pipeline SFT + RL con TRL sobre un modelo pequeño (1.720.574.976 parámetros, unos 1,7 mil millones) que cabe en GPUs de consumo. La información pública disponible es muy escasa: no hay métricas de evaluación, ni detalles del dataset, ni descripción de la arquitectura más allá de pertenecer a la familia Qwen3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles específicos no disponibles) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene pesos safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica "licence: license" sin especificar términos) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de 1.720.574.976 parámetros perteneciente a la familia Qwen3, entrenado con el framework TRL (versión 1.20.0) sobre Transformers 5.25.1, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3. El proceso consta de dos etapas: una fase de supervisión (SFT) sobre el checkpoint karlpupil/Qwen3-1.7B-Sudoku-SFT y una fase posterior de aprendizaje por refuerzo con GRPO, cuyo resultado es este checkpoint (iteración 4).

GRPO es un algoritmo de optimización de política que elimina la necesidad de un modelo crítico (critic) independiente y estima las ventajas grupales a partir de múltiples muestras por prompt, tal como se describe en el artículo DeepSeekMath. En este caso el refuerzo parece orientado a mejorar la precisión en Sudoku. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni el proceso de recompensa empleado.

## Capacidades

- Generación de texto conversacional en formato chat (etiquetas de rol del estilo de Qwen).
- Razonamiento estructurado especializado en la resolución de tableros de Sudoku, reforzado mediante GRPO.
- Razonamiento paso a paso con cadenas de pensamiento (etiquetas think de la familia Qwen3, si el ajuste las conserva; no confirmado).
- Compatible con `text-generation-inference` y `endpoints_compatible`, según los tags del Hub.
- Soporte de `transformers` (`pipeline("text-generation", ...)`), tal como muestra la model card.
- Capacidades multilingües: no disponibles explícitamente; dependen del modelo base Qwen3.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no documentado; el razonamiento matemático del base podría habilitarlo, pero no se confirma.

## Casos de uso

- Resolución automática de Sudoku: el modelo está entrenado específicamente para el dominio; se le presentaría un tablero en texto y devolvería la solución.
- Generación de ejercicios y variantes de Sudoku: útil para construir bancos de pruebas de razonamiento con verificación automática de unicidad de solución.
- Fines de investigación en RL para razonamiento: el checkpoint es un caso de estudio de GRPO sobre un modelo pequeño con recompensa verificable (Sudoku), replicable con TRL.
- Benchmarking de pipelines SFT+RL: comparar la fase SFT frente a la fase GRPO en un modelo de 1,7B permite medir ganancias de razonamiento en entornos controlados.
- Evaluación de métodos de recompensa: Sudoku ofrece verificación determinista, por lo que este modelo puede usarse como referencia para probar funciones de recompensa en RL.
- Educación y demostraciones didácticas de razonamiento paso a paso: caben en GPU de consumo, lo que facilita talleres y prototipos rápidos de inferencia local.
- Generación de datos sintéticos de razonamiento: el modelo puede producir soluciones o explicaciones de Sudoku para aumentar datasets de entrenamiento de modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,4 GB solo de pesos, unos 4-5 GB considerando caché KV y overhead, depende de la longitud de contexto y del dtype.
- En cuantización 8 bits (int8): alrededor de 1,8 GB de pesos; en 4 bits: entorno a 1 GB; las cifras son estimaciones a partir del recuento de parámetros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) es suficiente en cuantización; una RTX 4090 o una A100 permiten batching alto y mayor longitud de contexto.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores; en 4 bits incluso en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` (verificado en la model card), `text-generation-inference` (según tags del Hub); llama.cpp, Ollama o vLLM no están confirmados como soportados por el autor, aunque pueden requerir conversión a GGUF o los pesos originales.
- Latencia y throughput estimados: no disponibles; el tamaño del repo (6,9 GB) sugiere la presencia de múltiples checkpoints o pesos en varios formatos, no solo los del modelo final.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| karlpupil/Qwen3-1.7B-Sudoku-SFT-grpo-4 | 1,72B | no disponible | no disponible | Ajuste GRPO para Sudoku (checkpoint 4) |
| karlpupil/Qwen3-1.7B-Sudoku-SFT | 1,72B (previsible) | no disponible | no disponible | Checkpoint base de la fase SFT previa |
| Qwen3-1.7B (modelo original) | 1,72B | no disponible en esta información | Qwen3 (no verificada en la ficha) | Base generalista de razonamiento y chat |
| DeepSeekMath | 7B (según artículo) | no disponible | no disponible | Origen del algoritmo GRPO |

La comparativa directa con otros modelos de Sudoku de tamaño comparable no está disponible; no se han publicado números de evaluación propios, por lo que no se puede determinar si mejora al checkpoint SFT del que parte.

## Limitaciones y advertencias

- Licencia indeterminada: la model card indica "licence: license" sin clarificar si es Apache, MIT o Qwen License; no debe asumirse uso comercial libre sin consultar al autor.
- No hay métricas publicadas: no se puede verificar la precisión en Sudoku ni el impacto real del GRPO respecto al modelo SFT.
- Especialización estrecha: al estar ajustado para Sudoku, su rendimiento general en chat, código u otras tareas puede haberse degradado; el ejemplo de la model card ("si tuvieras una máquina del tiempo") no es representativo de su dominio.
- Riesgo de alucinación en tableros: al tratarse de un modelo de 1,7B, la verificación de reglas de Sudoku puede fallar en tableros complejos; conviene comprobar automáticamente las soluciones.
- Idiomas no documentados: no hay lista de idiomas soportados; el ajuste podría estar sesgado hacia prompts en inglés o en datos del dataset SFT.
- Los metadatos muestran 0 descargas y 0 likes al momento de la ficha, lo que indica escasa comunidad o validación externa.
- Compatibilidad: la model card cita versiones muy recientes (Transformers 5.25.1, PyTorch 2.14.0, TRL 1.20.0); entornos más antiguos podrían requerir actualizar dependencias.
- No se detalla el algoritmo de recompensa ni la composición del dataset, por lo que el proceso de entrenamiento no es completamente reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karlpupil/Qwen3-1.7B-Sudoku-SFT-grpo-4
- Checkpoint base SFT: https://huggingface.co/karlpupil/Qwen3-1.7B-Sudoku-SFT
- Artículo DeepSeekMath (GRPO): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
- Página de la familia Qwen3 en Hugging Face (no enlazada en la ficha; referencia habitual): no disponible en la información proporcionada
