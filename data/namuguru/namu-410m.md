# namuguru/namu-410m

## Resumen

Namu-410m es un modelo de lenguaje de tipo transformer decoder-only con arquitectura Llama, desarrollado por el usuario namuguru. Con 402.168.832 parámetros totales (aproximadamente 410 millones), se posiciona en la categoría de modelos pequeños, adecuado para experimentación, investigación sobre dinámicas de entrenamiento y despliegue en hardware modesto. El modelo está entrenado exclusivamente en inglés y utiliza el dataset `namuguru/canopy`.

La característica distintiva de este modelo no es su rendimiento final, sino su propósito declarado: el repositorio está orientado al estudio de dinámicas de entrenamiento (etiquetas `pretraining`, `training-dynamics`, `checkpoints`, `tensorboard`). Esto sugiere que se publica como una serie de checkpoints intermedios acompañados de registros de TensorBoard, útil para investigadores que analizan la evolución del aprendizaje durante el preentrenamiento.

El acceso al modelo está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. La licencia es "other", lo que implica condiciones personalizadas que deben revisarse antes de cualquier uso, especialmente comercial. No se dispone de información pública sobre benchmarks, pipeline de inferencia ni detalles de la composición del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama) |
| Parametros totales | 402.168.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other (condiciones personalizadas; acceso restringido) |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Tamano del repositorio | 1610.0 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Llama, según la etiqueta `llama` del repositorio. Con 402 millones de parámetros, se trata de un modelo compacto orientado a preentrenamiento. El repositorio incluye checkpoints intermedios y registros de TensorBoard, lo que confirma que el foco es el estudio de la dinámica de entrenamiento más que la publicación de un modelo final pulido.

El entrenamiento se realizó sobre el dataset `namuguru/canopy`, cuya composición, tamaño en tokens y proceso de curación no se detallan en la información disponible. No hay constancia de fases de RLHF, DPO ni ajuste por instrucciones; las etiquetas apuntan únicamente a preentrenamiento. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El tamaño del repositorio (1610 GB) es desproporcionado respecto a los parámetros del modelo, lo que probablemente refleja la acumulación de múltiples checkpoints y artefactos de entrenamiento.

## Capacidades

- Generación de texto en inglés a partir de preentrenamiento; no se documenta ajuste por instrucciones ni modo de chat.
- Razonamiento básico y modelado de lenguaje derivado del preentrenamiento, sin garantías de calidad en tareas complejas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Utilidad principal como objeto de estudio: checkpoints y trazas de TensorBoard para analizar dinámicas de entrenamiento.

## Casos de uso

- Investigación sobre dinámicas de entrenamiento: el repositorio incluye checkpoints intermedios y registros de TensorBoard, lo que permite analizar cómo evolucionan las representaciones y la pérdida a lo largo del preentrenamiento en un modelo de 410M.
- Experimentos académicos de scaling laws: al ser un modelo pequeño con pesos en safetensors, sirve como punto de comparación en estudios sobre relación entre tamaño, datos y rendimiento.
- Fine-tuning educativo: su tamaño (402M parámetros) permite ajustar el modelo en una única GPU consumer para estudiar técnicas de ajuste supervisado o LoRA sin grandes costes.
- Prototipado de pipelines de evaluación: útil para validar infraestructura de evaluación de modelos de lenguaje (perplejidad, generación, análisis de sesgos) antes de escalar a modelos mayores.
- Estudio de tokenizadores y datasets: al estar entrenado sobre `namuguru/canopy`, permite analizar el impacto de la composición del corpus en un modelo pequeño y controlado.
- Reproducibilidad de experimentos: la disponibilidad de checkpoints y métricas de entrenamiento facilita la replicación de estudios sobre estabilidad y convergencia en preentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB solo para pesos (402M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 0,4-0,5 GB para pesos; en 4 bits, aproximadamente 0,2-0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); también cabe en GPUs de gama baja e incluso en CPU para inferencia lenta.
- Cabe en GPU consumer: sí, con amplio margen; incluso en iGPU y CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama y transformers con safetensors; vLLM y TGI son compatibles en teoría con arquitectura Llama, aunque no se documenta soporte específico.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| namu-410m | 402M | no disponible | other (gated) | Hugging Face, acceso restringido |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Hugging Face, abierto |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | Hugging Face, abierto |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Hugging Face, abierto |

La comparación con TinyLlama, SmolLM y Pythia es pertinente por tamaño y categoría (modelos pequeños de preentrenamiento). Sin embargo, namu-410m se diferencia por su enfoque en dinámicas de entrenamiento y por su licencia restrictiva, mientras que las alternativas citadas ofrecen licencias permisivas y documentación de benchmarks. No se dispone de datos de rendimiento de namu-410m para comparar métricas concretas.

## Limitaciones y advertencias

- Modelo de preentrenamiento sin ajuste por instrucciones: no debe esperarse un comportamiento de asistente ni respuestas alineadas.
- Entrenado solo en inglés; el rendimiento en castellano u otros idiomas será deficiente.
- Riesgo elevado de alucinación y generación incoherente en tareas abiertas, propio de un modelo de 410M sin fine-tuning.
- Sesgos desconocidos: no se documenta la composición del dataset `namuguru/canopy`, por lo que no pueden evaluarse sesgos de género, raza o ideológicos.
- Licencia "other" con acceso restringido: es imprescindible revisar las condiciones antes de cualquier uso, especialmente comercial; no se garantiza permiso de uso comercial.
- Longitud de contexto no documentada: limita la planificación de aplicaciones que requieran ventanas largas.
- Repositorio de 1610 GB: la descarga completa es inviable en la mayoría de entornos; conviene descargar solo los archivos necesarios.
- Sin datos de benchmarks ni evaluación independiente: no hay evidencia pública de su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namuguru/namu-410m
- Dataset de entrenamiento: https://huggingface.co/datasets/namuguru/canopy
- Perfil del autor: https://huggingface.co/namuguru
