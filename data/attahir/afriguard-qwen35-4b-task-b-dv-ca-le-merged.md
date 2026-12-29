# Attahir/afriguard-qwen35-4b-task-b-DV-CA-LE-merged

## Resumen

AfriGuard Qwen 3.5 4B — Task B Dual-View Merged es un modelo de clasificación de seguridad para IA conversacional, desarrollado por el usuario Attahir sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1. Resuelve un problema concreto: evaluar si una interacción entre un usuario y un asistente es segura en diez idiomas africanos (amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú), etiquetándola en una de diez categorías de seguridad.

Frente a los clasificadores convencionales de una sola entrada, este modelo analiza de forma independiente el prompt del usuario y la respuesta del asistente, y combina sus representaciones mediante atención cruzada bidireccional, incorporando además una incrustación de idioma. Se ha afinado con LoRA (rango 16) sobre el backbone Qwen 3.5 de 4.205.751.296 parámetros y los adaptadores se han fusionado en los pesos finales.

Es relevante porque cubre un vacío poco atendido: la moderación y auditoría de IA en lenguas africanas de bajos recursos, con una licencia MIT permisiva y un tamaño (4B) que permite despliegue en hardware moderado. El repositorio ocupa 8,6 GB y el modelo se publicó el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen 3.5 (tipo `qwen3_5_text`) con vista dual, atención cruzada bidireccional e incrustación de idioma |
| Parametros totales | 4.205.751.296 (backbone fusionado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens por vista (máximo de entrenamiento) |
| Tipos de cuantizacion | no disponible (sin cuantización durante el entrenamiento) |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu |
| Licencia | MIT |
| Formato de pesos | safetensors (dos shards: `model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura comparte el backbone Qwen 3.5 4B entre dos vistas: una para el prompt del usuario y otra para la respuesta del asistente. Cada vista se codifica por separado y sus representaciones se combinan mediante atención cruzada bidireccional (prompt-a-respuesta y respuesta-a-prompt) con 8 cabezas. Tras un pooling enmascarado, se añade una incrustación de idioma de dimensión 128, se concatenan las cuatro representaciones acumuladas junto con dicha incrustación y se pasa todo por un MLP clasificador con dropout de 0,2 que produce una predicción entre diez clases de seguridad.

El entrenamiento se realizó con LoRA (rango 16, alpha 32, dropout 0,05) aplicado a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del backbone, con 0,5 épocas, tasa de aprendizaje 2e-4, tamaño de lote 4 y acumulación de gradientes 8. Se empleó muestreo aleatorio ponderado y equilibrado por idioma y categoría, y pérdida de entropía cruzada supervisada sobre el conjunto `train.csv` completo del dataset `israel/AfriGuard`. La evaluación se hizo sobre `dev.csv` completo, generando predicciones por idioma y calculando F1 ponderado, F1 macro y precisión. Posteriormente, el adaptador LoRA se fusionó en el backbone, aunque los componentes personalizados de clasificación de doble vista se mantienen separados y son necesarios para el clasificador completo. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de seguridad en diez categorías para interacciones conversacionales usuario-asistente.
- Análisis conjunto de prompt y respuesta mediante dos vistas independientes y atención cruzada bidireccional.
- Condicionamiento por idioma gracias a la incrustación de idioma de 128 dimensiones.
- Multilingüe en diez idiomas africanos: amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú.
- No es un modelo generativo de propósito general: el backbone fusionado no constituye por sí solo el clasificador completo; requiere además el checkpoint de clasificación.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Moderación de contenido en plataformas de chat: el clasificador evalúa cada par prompt-respuesta y asigna una de las diez categorías de seguridad, permitiendo filtrar respuestas de asistente en suajili, hausa o zulú antes de mostrarlas al usuario.
- Auditoría de conversaciones registradas: dado el análisis de doble vista, se pueden revisar transcripciones existentes para detectar respuestas inseguras generadas por otros sistemas en lenguas africanas.
- Evaluación de pipelines de IA multilingües: integrar el modelo como etapa de verificación posterior a la generación en un asistente destinado a mercados de África oriental y occidental (amárico, oromo, suajili).
- Investigación en seguridad de IA multilingüe: el modelo y su arquitectura de doble vista sirven como punto de partida reproducible (licencia MIT, semilla 42, hiperparámetros documentados) para estudiar sesgos de seguridad en lenguas de bajos recursos.
- Sistemas de compliance y confianza: clasificar interacciones en entornos regulados donde se requiere trazabilidad de riesgos por idioma, aprovechando las métricas por lengua disponibles en la evaluación.
- Filtrado previo de datasets: aplicar el modelo para etiquetar pares prompt-respuesta y depurar corpus de entrenamiento o evaluación en las diez lenguas cubiertas.
- Prototipado en entornos con recursos limitados: con 4B parámetros y ventana de 256 tokens por vista, es viable desplegarlo en GPU de gama media para pruebas de concepto de moderación regional.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card menciona que se calculan F1 ponderado, F1 macro y precisión por idioma sobre `dev.csv`, pero no incluye los valores obtenidos. El modelo declara `f1` como métrica en sus metadatos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.205.751.296 parámetros en precisión FP16, aproximadamente 8,4 GB solo de pesos, más overhead de activaciones; en cuantización de 8 bits, en torno a 4-5 GB; en 4 bits, aproximadamente 2,5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: GPU de datacenter como A100 o H100 para FP16 holgado; RTX 4090 (24 GB) permite FP16 con margen para las dos vistas procesadas.
- Cabe en GPU de consumo: sí, en RTX 4090 sin cuantizar; en tarjetas de 8-12 GB probablemente requiere cuantización de 8 o 4 bits, aunque el autor no documenta cuantizaciones probadas.
- Opciones de despliegue: al ser un checkpoint safetensors con backbone Qwen 3.5, es compatible en principio con vLLM o TGI para el backbone fusionado, pero el clasificador completo requiere cargar los componentes personalizados de doble vista, por lo que el despliegue depende del código de clasificación del autor (no incluido en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| AfriGuard Qwen 3.5 4B Task B Dual-View | 4,2B | 256 tokens por vista | Clasificación de seguridad (10 clases, 10 lenguas africanas) | MIT | Objeto de esta ficha; fusionado con LoRA |
| McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1 | ~4B | no disponible | Modelo generativo multilingüe africano | no disponible | Modelo base del que deriva |
| Clasificadores de seguridad multilingües generalistas | no disponible | no disponible | Moderación | variable | No hay datos en la información disponible para comparar |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El backbone fusionado no es el clasificador completo: es obligatorio cargar además el checkpoint con los componentes de doble vista, atención cruzada e incrustación de idioma para obtener predicciones de Task B.
- Ventana de contexto limitada a 256 tokens por vista: prompts o respuestas más largos quedan truncados y pueden degradar la clasificación.
- Cobertura restringida a diez idiomas africanos; el comportamiento en otras lenguas no está documentado.
- No se han publicado métricas de evaluación (F1, precisión) en la model card, por lo que el rendimiento real no es verificable a partir de la documentación.
- Entrenamiento con solo 0,5 épocas: existe riesgo de adaptación insuficiente o de sobreajuste a la distribución de `train.csv`.
- El modelo base ya integra un proceso de instrucción; los sesgos heredados del backbone Qwen 3.5 y del dataset `israel/AfriGuard` no están analizados en la documentación.
- Riesgo de alucinación no aplica en el mismo sentido que en modelos generativos, pero las predicciones de categoría pueden ser erróneas en casos límite; no se documentan umbrales de confianza ni calibración.
- Licencia MIT: permite uso comercial y modificación, sin restricciones documentadas adicionales, pero se recomienda revisar las condiciones del dataset `israel/AfriGuard` y del modelo base.
- Repositorio con 4 descargas y 0 likes en el momento de la consulta: ecosistema de usuario muy reducido, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-b-DV-CA-LE-merged
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset referenciado: `israel/AfriGuard` (no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
