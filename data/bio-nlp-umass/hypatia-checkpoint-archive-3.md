# bio-nlp-umass/hypatia-checkpoint-archive-3

## Resumen

Hypatia checkpoint archive 3 es el tercer lote de un archivo de checkpoints de investigación del proyecto Hypatia, desarrollado por el grupo bio-nlp-umass. No se trata de un modelo entrenado para uso general, sino de un repositorio de artefactos de entrenamiento (adaptadores LoRA y registros de ejecución) procedentes de experimentos de aprendizaje por refuerzo y destilación sobre agentes de lenguaje orientados al análisis de datos científicos. El autor lo describe explícitamente como material de reproducibilidad, no como los modelos publicados en el artículo asociado.

El archivo contiene 183 ejecuciones de entrenamiento con un total de 249 GB, organizadas en carpetas por run. Cada carpeta incluye el adaptador LoRA final, los pasos intermedios evaluados y los registros de entrenamiento. Los modelos base son, en su mayoría, conversiones de solo texto de Qwen3.5-4B y Qwen3.5-9B, aunque también aparecen Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Olmo-3-7B-Instruct.

Su relevancia es fundamentalmente metodológica: permite reproducir y reutilizar ablaciones, pilotos y controles que el artículo principal no reporta. No es un modelo desplegable de forma directa, sino un conjunto de pesos delta (LoRA) que requieren el modelo base correspondiente y un pipeline de RL (GRPO) para su interpretación completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos transformer base (Qwen3.5-4B/9B, Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Olmo-3-7B-Instruct) |
| Parametros totales | No disponible (depende del modelo base de cada run; los adaptadores LoRA son un subconjunto de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible |
| Licencia | other (cada adaptador hereda la licencia de su modelo base) |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El archivo no define una arquitectura propia: cada run es un adaptador LoRA entrenado sobre un modelo base transformer. La técnica de entrenamiento es aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), orientada a la destilación y el ajuste de agentes de lenguaje para análisis de datos científicos. Los modelos base predominantes son conversiones de solo texto de Qwen3.5-4B y Qwen3.5-9B, con algunos runs sobre Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Olmo-3-7B-Instruct.

Cada carpeta de run sigue la convención de nombres del código (`rl-czero-<training pool>-<render>--...-lr<LR>-s<seed>`) e incluye el adaptador final (`step<N>/`), los pasos evaluados y los registros `history.jsonl` y `rollouts.jsonl`. El archivo `manifest.json` lista cada fichero con su tamaño. No se especifican el número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF/DPO más allá del uso de GRPO.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base subyacente (Qwen3.5, Llama-3.1, Mistral u Olmo-3 según el run).
- Comportamiento de agente para análisis de datos científicos, según el objetivo declarado del proyecto Hypatia.
- Ajuste mediante RL con GRPO sobre el modelo base, orientado a tareas multi-paso.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos: cargar un adaptador LoRA concreto sobre su modelo base y reejecutar los pasos evaluados para verificar los resultados del artículo.
- Ablaciones controladas: comparar runs con distinto learning rate o semilla (según la convención de nombres) para aislar el efecto de hiperparámetros en el comportamiento del agente.
- Estudio de dinámicas de RL con GRPO: analizar `rollouts.jsonl` e `history.jsonl` para entender la evolución del entrenamiento y las recompensas.
- Reutilización de adaptadores en investigación de agentes científicos: partir de un adaptador ya entrenado y continuar el ajuste sobre un dominio de datos concreto.
- Auditoría de reproducibilidad: usar `manifest.json` para verificar la integridad de los artefactos y documentar la procedencia de cada run.
- Base para experimentos de destilación: emplear los adaptadores como punto de partida en pipelines de destilación de agentes de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base. Para Qwen3.5-4B en precisión completa se requieren aproximadamente 8-10 GB; para Qwen3.5-9B, en torno a 18-20 GB; para Llama-3.1-8B, Mistral-7B y Olmo-3-7B, entre 14 y 16 GB en FP16. Los adaptadores LoRA añaden una sobrecarga mínima.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a escala; RTX 4090 (24 GB) para inferencia de los modelos de 4B a 9B en FP16.
- Cabe en GPU de consumo: sí para los modelos base de 4B a 9B en cuantización de 8 o 4 bits; los adaptadores LoRA se pueden fusionar o cargar con PEFT.
- Opciones de despliegue: PEFT y Transformers para cargar adaptadores LoRA; vLLM o TGI si se fusionan los pesos; llama.cpp u Ollama solo si se convierten a GGUF (no publicado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hypatia checkpoint archive 3 | Adaptadores LoRA sobre bases de 4B-9B | No disponible | No disponible | other (heredada del base) | Hugging Face, 0 descargas |
| Qwen3.5-4B (base) | 4B | No disponible | No disponible | Según modelo base | Público |
| Llama-3.1-8B-Instruct (base) | 8B | No disponible | No disponible | Llama 3.1 Community | Público |
| Mistral-7B-Instruct-v0.3 (base) | 7B | No disponible | No disponible | Apache 2.0 | Público |

La comparación directa no es significativa: este repositorio no es un modelo final, sino un archivo de adaptadores de investigación. Su valor frente a los modelos base es la reproducibilidad de experimentos de RL, no el rendimiento en tareas downstream.

## Limitaciones y advertencias

- No son los modelos publicados en el artículo: son pilotos, ablaciones y controles no reportados; no deben presentarse como resultados oficiales.
- Requieren el modelo base correspondiente indicado en `adapter_config.json`; sin él, los adaptadores no son utilizables.
- Licencia "other": cada adaptador hereda la licencia de su modelo base, lo que puede restringir el uso comercial (por ejemplo, Llama 3.1 Community License).
- Riesgo de alucinación inherente a los modelos base; no se documentan evaluaciones de sesgo ni de seguridad.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Tamaño del repositorio de 248 GB: requiere almacenamiento considerable y una descarga selectiva por run.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento para justificar su uso en producción.
- Los registros de entrenamiento pueden contener datos sensibles o artefactos de los experimentos; conviene revisarlos antes de su redistribución.

## Enlaces

- Hugging Face: https://huggingface.co/bio-nlp-umass/hypatia-checkpoint-archive-3
- Colección Hypatia: https://huggingface.co/collections/bio-nlp-umass/hypatia
- Código del proyecto: https://github.com/fatebreaker/hypatia
