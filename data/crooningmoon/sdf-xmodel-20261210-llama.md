# CrooningMoon/sdf-xmodel-20261210-llama

## Resumen

`CrooningMoon/sdf-xmodel-20261210-llama` es un conjunto de checkpoints de investigación derivados de Llama 3.2 1B Instruct, publicados por el usuario CrooningMoon en Hugging Face. No se trata de un modelo entrenado de forma convencional, sino de los pesos finales de un experimento de "unlearning-precision" (precisión del desaprendizaje) sobre el modelo base `open-unlearning/tofu_Llama-3.2-1B-Instruct_full`. El autor declara explícitamente que no son aptos para producción.

El repositorio agrupa seis variantes organizadas en carpetas numeradas (1, 2, 3) y brazos (B, F), cada una con dos ficheros safetensors en BF16. El tamaño total del repositorio es de 14,8 GB, coherente con múltiples copias de un modelo de aproximadamente 1.200 millones de parámetros en precisión completa. La model card incluye hashes SHA-256 de cada fichero para verificación de integridad.

La relevancia de esta publicación es acotada: sirve como material reproducible para estudios de unlearning y como evidencia verificable de un experimento concreto, no como un modelo listo para integrar en aplicaciones. La información pública disponible sobre arquitectura, datos de entrenamiento, benchmarks o licencia propia es muy limitada; la mayor parte de los datos técnicos deben inferirse del modelo base declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 1B Instruct; detalles no disponibles en la model card) |
| Parametros totales | Aproximadamente 1.200 millones (derivado del modelo base Llama 3.2 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama 3.2 1B soporta 128k tokens) |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en BF16 |
| Idiomas soportados | No disponible en la model card (el modelo base es multilingue) |
| Licencia | No disponible como licencia propia; los terminos del modelo base son la Llama 3.2 Community License |
| Formato de pesos | safetensors (BF16, dos shards por variante) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `open-unlearning/tofu_Llama-3.2-1B-Instruct_full`, es decir, un transformer decoder-only de la familia Llama 3.2 con aproximadamente 1.200 millones de parámetros. La model card no detalla capas, dimensiones ocultas, número de cabezas de atención ni mecanismos adicionales; únicamente indica que debe usarse la configuración y el tokenizador del modelo base fijado.

El entrenamiento realizado por el autor consiste en un experimento de unlearning con control de precisión, organizado en tres repeticiones (carpetas 1, 2 y 3) y dos brazos (B y F) por repetición. No se especifican en la información disponible el dataset de unlearning, el número de tokens, la composición de los datos, ni si hubo RLHF, DPO u otras fases de alineamiento posteriores. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base Llama 3.2 1B Instruct (no confirmado en la model card para estas variantes).
- Razonamiento básico e instrucciones conversacionales, presumiblemente degradadas o alteradas por el proceso de unlearning.
- Capacidad de código y matemáticas limitada por el tamaño del modelo base (1B).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas para estas variantes.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en machine learning sobre unlearning: el repositorio permite reproducir y auditar un experimento de desaprendizaje con múltiples repeticiones y brazos, comparando los pesos publicados con los del modelo base.
- Verificación de integridad de artefactos: los hashes SHA-256 permiten comprobar que los ficheros descargados coinciden con los publicados, útil en pipelines de auditoría de modelos.
- Estudio de degradación de capacidades tras unlearning: comparar las salidas de las seis variantes frente al modelo base para medir qué habilidades se pierden o se preservan.
- Docencia y formación: material práctico para explicar cómo se estructuran checkpoints de investigación y cómo se documentan con hashes.
- Reproducibilidad de experimentos: servir como referencia fijada (pinned) en publicaciones o notebooks que necesiten pesos exactos de un experimento concreto.
- Análisis de robustez frente a instrucciones: evaluar cómo responde un modelo parcialmente "desaprendido" a prompts adversarios, siempre en entorno controlado y no productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,4 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 3 a 5 GB para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5 GB; en 4 bits, alrededor de 1 GB (estimaciones, no verificadas para estas variantes).
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente para BF16 en contextos cortos; A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6-8 GB o más.
- Opciones de despliegue: transformers con safetensors; para cuantización, herramientas como llama.cpp u Ollama requerirían conversión previa a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CrooningMoon/sdf-xmodel-20261210-llama | ~1,2B | No disponible | Sujeta a Llama 3.2 Community License | Hugging Face, 6 variantes BF16 |
| open-unlearning/tofu_Llama-3.2-1B-Instruct_full (modelo base) | ~1,2B | 128k (según Llama 3.2 1B) | Llama 3.2 Community License | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct (original) | ~1,2B | 128k | Llama 3.2 Community License | Hugging Face |

## Limitaciones y advertencias

- El autor declara explícitamente que son checkpoints de investigación y no aptos para producción.
- El proceso de unlearning puede haber degradado capacidades del modelo base de forma no documentada; no hay benchmarks que cuantifiquen esa degradación.
- Riesgo de alucinación: no evaluado para estas variantes; en modelos de 1B es habitualmente alto.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base y los del dataset de unlearning, que no se especifica.
- Restricciones de licencia: al derivar de Llama 3.2, se aplican los términos de la Llama 3.2 Community License, incluidos requisitos de atribución y limitaciones de uso comercial según el caso.
- Idiomas y contexto: no confirmados para estas variantes; deben validarse empíricamente antes de cualquier uso.
- Ausencia de pipeline declarado y de documentación sobre tokenizer o configuración: incrementa el riesgo de errores de integración.
- No se proporcionan datos sobre el dataset de unlearning, lo que dificulta evaluar qué información se ha eliminado y con qué precisión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CrooningMoon/sdf-xmodel-20261210-llama
- Modelo base declarado: https://huggingface.co/open-unlearning/tofu_Llama-3.2-1B-Instruct_full/tree/88e31200b97e4c0c04ae0d2f0b591f427046d192
- Licencia del modelo base: https://www.llama.com/llama3_2/license/
