# mlinzi-uoem/mlinzi-xlmr-tokens

## Resumen

MLINZI-XLMR-tokens es un modelo de clasificación de tokens (token classification) basado en XLM-RoBERTa-base, afinado por el equipo de MLINZI-UoEm. Su función concreta es marcar detalles personales (nombres, identificadores y datos sensibles) en textos universitarios escritos en inglés, kiswahili o una mezcla de ambos. Forma parte de un prototipo de investigación que decide si permitir, redactar o bloquear un texto antes de compartirlo con una herramienta de IA externa.

El modelo es relevante no por su rendimiento bruto, sino por su papel en la comparación de arquitecturas base para tareas de privacidad en contextos multilingües africanos. Según la propia model card, MLINZI-UoEm no utiliza este modelo en producción, sino mlinzi-afroxlmr-tokens, entrenado del mismo modo a partir de AfroXLMR-base. Este repositorio existe para documentar y reproducir esa comparación.

Arquitectura transformer encoder (XLM-RoBERTa), 277 millones de parámetros, contexto de hasta 512 tokens aunque el entrenamiento y la evaluación se limitan a 256 tokens por texto. Licencia Apache 2.0 y pesos en safetensors. Es un modelo pequeño, especializado y de nicho, pensado para investigación más que para despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) |
| Parametros totales | 277.464.591 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrenamiento y evaluacion limitados a 256) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion no documentada) |
| Idiomas soportados | en, sw (incluye texto mixto inglés-kiswahili) |
| Licencia | Apache 2.0 (modelo base XLM-R bajo MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer multilingüe de 277 millones de parámetros, y se afina para token classification con etiquetas de detalles personales definidas en la guía de etiquetado del proyecto. El repositorio contiene cinco ejecuciones de entrenamiento con semillas 42 a 46: la semilla 42 en la rama `main` y las demás en las ramas `seed-43` a `seed-46`, cada una identificable por su commit registrado en `results/v1.0/`.

Todas las ejecuciones se entrenaron sobre los 940 ejemplos sintéticos de entrenamiento del dataset mlinzi-uoem/mlinzi-data v1.0, con los mismos hiperparámetros que mlinzi-afroxlmr-tokens. No se documenta en la información disponible el uso de RLHF, DPO ni innovaciones de decodificación; se trata de un ajuste supervisado estándar de clasificación de tokens. El entrenamiento y la puntuación se realizan sobre un máximo de 256 tokens por texto.

## Capacidades

- Detección y marcado de detalles personales a nivel de token en textos en inglés, kiswahili y mezcla de ambos.
- Clasificación de entidades tipo token (token classification) orientada a privacidad: permite identificar fragmentos para permitir, redactar o bloquear.
- Procesamiento de texto universitario, incluyendo mensajes redactados por personas y ejemplos generados.
- Soporte multilingüe limitado a en y sw; no cubre otras lenguas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de clasificación, no un modelo generativo.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidad de comparación reproducible gracias a las cinco semillas publicadas.

## Casos de uso

- Filtrado previo al envío de textos a herramientas de IA externas: el modelo marca detalles personales en un mensaje antes de que se comparta, permitiendo decidir si se redacta o se bloquea.
- Redacción automática de datos sensibles en comunicaciones universitarias: se usa la salida de clasificación para sustituir nombres e identificadores por marcadores antes de almacenar o compartir el texto.
- Investigación en privacidad multilingüe: sirve como línea base XLM-R para comparar con AfroXLMR-base en tareas de detección de datos personales en kiswahili e inglés.
- Evaluación de arquitecturas base: al estar entrenado con los mismos datos e hiperparámetros que mlinzi-afroxlmr-tokens, permite aislar el efecto del modelo base en el rendimiento.
- Anonimización de corpus de investigación: aplicable a conjuntos de mensajes universitarios en en/sw antes de su publicación o análisis secundario.
- Reproducibilidad de experimentos: las cinco semillas permiten estimar la varianza del rendimiento y validar resultados de forma estadística.
- Prototipado de políticas de compartición de datos: integrable en un pipeline de decisión (permitir/redactar/bloquear) como componente de etiquetado.

## Benchmarks y rendimiento

Resultados publicados en la model card (F1 de detalle, media ± desviación estándar muestral sobre las cinco ejecuciones, con predicciones en bruto):

| Conjunto de evaluacion | F1 de detalle |
|---|---|
| Test v1.0 (134 ejemplos generados) | 0.908 ± 0.052 |
| Test escrito a mano (120 mensajes escritos por una persona) | 0.827 ± 0.028 |

No se han publicado en la información disponible resultados frente a AfroXLMR-base ni frente a otros modelos; la model card remite a `results/README.md` y `docs/model-choice.md` del repositorio para la comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (277 M de parámetros); menos de 1 GB en fp16 o int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para volúmenes moderados. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: transformers (librería nativa), endpoints compatibles según los tags del repositorio; vLLM, llama.cpp u Ollama no están documentados para este modelo de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de detalle | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlinzi-xlmr-tokens (este) | 277 M | 512 (uso a 256) | 0.908 ± 0.052 / 0.827 ± 0.028 | Apache 2.0 | Hugging Face |
| mlinzi-afroxlmr-tokens | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| FacebookAI/xlm-roberta-base (base) | 277 M | 512 | no aplica (no afinado para la tarea) | MIT | Hugging Face |

La comparación directa con AfroXLMR-base se documenta en el repositorio del proyecto, pero los valores no se incluyen en la información disponible.

## Limitaciones y advertencias

- Entrenamiento con datos sintéticos (940 ejemplos), lo que puede no reflejar la distribución real de textos universitarios.
- Conjunto de test escrito a mano pequeño (120 mensajes), con la consiguiente incertidumbre en las métricas.
- Entrenamiento y puntuación limitados a 256 tokens por texto; los textos más largos pueden quedar truncados y perder detalles.
- No se ha probado con registros universitarios reales.
- Es un prototipo de investigación y no debe usarse para proteger datos reales, según advierte el propio autor.
- Cobertura lingüística limitada a inglés y kiswahili; no soporta otras lenguas.
- Riesgo de sesgos y de falsos negativos/positivos en la detección de datos personales, no cuantificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base XLM-R se distribuyó originalmente bajo MIT; conviene revisar ambas licencias en producción.
- No es un modelo generativo: no debe esperarse razonamiento, tool calling ni generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlinzi-uoem/mlinzi-xlmr-tokens
- Modelo elegido por el proyecto: https://huggingface.co/mlinzi-uoem/mlinzi-afroxlmr-tokens
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset: https://huggingface.co/datasets/mlinzi-uoem/mlinzi-data
- Repositorio del proyecto: https://github.com/mlinzi-uoem/mlinzi-uoem
- Guía de etiquetado: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/docs/labeling-guide.md
- Resultados: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/results/README.md
- Elección de modelo: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/docs/model-choice.md
- Repositorio fairseq (XLM-R original): https://github.com/facebookresearch/fairseq
