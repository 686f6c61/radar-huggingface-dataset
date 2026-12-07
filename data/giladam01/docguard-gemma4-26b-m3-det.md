# giladam01/docguard-gemma4-26b-m3-det

## Resumen

docguard-gemma4-26b-m3-det es un ajuste fino (fine-tune) del modelo google/gemma-4-26B-A4B-it, desarrollado por el usuario giladam01 y publicado en Hugging Face. El modelo se ha entrenado mediante GRPO (Group Relative Policy Optimization), la técnica de aprendizaje por refuerzo introducida en el trabajo DeepSeekMath, utilizando el framework TRL de Hugging Face. El nombre sugiere una especialización en tareas de "docguard" (posiblemente verificación o protección documental) con una variante identificada como "m3-det", aunque la model card no detalla el dominio concreto ni el dataset de entrenamiento.

El modelo base es un transformer de tipo Mezcla de Expertos (MoE) con 26.000 millones de parámetros totales y 4.000 millones de parámetros activos por token, según la nomenclatura "26B-A4B" del identificador. La model card es extremadamente escueta: no incluye datos de entrenamiento, hiperparámetros, benchmarks ni descripción del caso de uso. El repositorio ocupa solo 0,3 GB, lo que resulta llamativamente pequeño para un modelo de 26B parámetros y sugiere que podría contener únicamente adaptadores LoRA o pesos parciales, aunque esto no se confirma en la información disponible.

La relevancia de este modelo es limitada en el momento de la publicación: cuenta con cero descargas y cero "likes", no tiene licencia declarada de forma clara (el campo aparece como "license" sin especificar) y la documentación es prácticamente inexistente. Para desarrolladores e investigadores, representa un ejemplo de ajuste fino con GRPO sobre un modelo base reciente de Google, pero carece de la información necesaria para evaluar su calidad o idoneidad en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base gemma-4-26B-A4B-it |
| Parámetros totales | 26.000 millones (heredado del modelo base) |
| Parámetros activos | 4.000 millones (heredado del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el campo aparece como "license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base google/gemma-4-26B-A4B-it, que emplea una arquitectura transformer con mezcla de expertos (MoE) de 26B parámetros totales y 4B activos. El ajuste se realizó con GRPO, un algoritmo de optimización de política que estima la ventaja relativa de las respuestas dentro de un grupo de muestras generadas, eliminando la necesidad de un modelo crítico separado (crítico) típico de PPO. Esta técnica se popularizó con DeepSeekMath y se usa habitualmente para reforzar razonamiento matemático y de múltiples pasos.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, si hubo fases previas de SFT o DPO, ni los hiperparámetros de GRPO (tamaño de grupo, tasa de aprendizaje, recompensas utilizadas). Las versiones de framework indicadas son TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1. El tamaño del repositorio (0,3 GB) es incompatible con los pesos completos de un modelo de 26B parámetros en safetensors (que ocuparían decenas de GB), por lo que es probable que solo se hayan subido adaptadores o un subconjunto de pesos, aunque esto no se confirma.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Gemma 4.
- Razonamiento de múltiples pasos reforzado mediante GRPO, orientado presumiblemente a tareas de verificación documental ("docguard").
- Capacidades del modelo base Gemma 4 (posible soporte multimodal, tool calling y contexto largo) no confirmadas para este fine-tune concreto.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no confirmado.

## Casos de uso

- Verificación de documentos: dado el nombre "docguard", el modelo podría emplearse para comprobar la consistencia o autenticidad de documentos, aunque la model card no describe esta función ni el dataset usado.
- Clasificación y detección de contenido documental: la etiqueta "det" sugiere una tarea de detección, posiblemente de anomalías o inconsistencias en textos.
- Investigación sobre GRPO: sirve como ejemplo reproducible de ajuste fino con TRL y GRPO sobre un modelo MoE de Google para estudiar dinámicas de entrenamiento por refuerzo.
- Prototipado de asistentes conversacionales: el pipeline de transformers mostrado en la model card permite generar respuestas multi-turno con device_map="auto".
- Experimentación académica: útil para comparar el efecto de GRPO frente a SFT en un modelo base Gemma 4 de 26B.
- Base para nuevos fine-tunes: al ser un derivado de Gemma 4, puede servir como punto de partida para especializaciones posteriores, siempre que se resuelva la ambigüedad de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Para un modelo MoE de 26B parámetros totales, los pesos en bf16 ocuparían aproximadamente 52 GB; en cuantización de 8 bits, unos 26 GB; en 4 bits, unos 13 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base, no en datos del repositorio.
- GPU recomendadas: para bf16, se requerirían GPUs con 80 GB (A100, H100) o múltiples GPUs; para cuantización 4 bits, una RTX 4090 de 24 GB podría ser suficiente en teoría, aunque no está confirmado para esta variante.
- Cabe en GPU de consumo: posiblemente en RTX 4090 o RTX 3090 con cuantización agresiva, no confirmado.
- Opciones de despliegue: transformers (según la model card), potencialmente vLLM, llama.cpp u Ollama si se generan pesos GGUF, no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| docguard-gemma4-26b-m3-det | 26B totales / 4B activos | no disponible | no disponible | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | no disponible | Hugging Face |
| DeepSeekMath (referencia GRPO) | no disponible | no disponible | no disponible | Paper arXiv |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset, el dominio ni los objetivos del fine-tune, lo que impide evaluar su calidad.
- Licencia ambigua: el campo de licencia aparece como "license" sin especificar, lo que impide confirmar si se permite uso comercial.
- Tamaño del repositorio anómalo: 0,3 GB es incompatible con pesos completos de 26B parámetros, por lo que podría no ser directamente cargable o contener solo adaptadores.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos: no documentados; se heredan potencialmente los del modelo base Gemma 4.
- Idiomas y contexto: no confirmados para este fine-tune.
- Sin benchmarks ni descargas: no hay evidencia de uso en producción ni validación externa.
- Posible sobreajuste al dominio "docguard": sin datos del dataset, no puede descartarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giladam01/docguard-gemma4-26b-m3-det
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
