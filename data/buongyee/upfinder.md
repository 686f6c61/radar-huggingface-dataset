# buongyee/UPFinder

## Resumen

UPFinder es un adaptador LoRA de clasificación de texto construido sobre `meta-llama/Llama-3.2-1B` (en configuración de sequence classification) y publicado por el usuario buongyee. Su propósito es clasificar alimentos a partir de su descripción e ingredientes en dos tareas: la categoría de procesamiento NOVA (4 clases) y una subcategoría de alimentos ultraprocesados (18 clases). El modelo se ha ajustado con datos de recuerdo dietético de 24 horas de NHANES.

El repositorio contiene dos subcarpetas de adaptadores PEFT independientes (`nova/` y `subcategories/`), cada una con su propio conjunto de etiquetas, y se carga mediante `PeftModel` sobre el modelo base. La entrada sigue una plantilla fija (`Food description: {desc}. Ingredients: {ingredients}`) con una longitud máxima de 128 tokens.

Es relevante porque demuestra un caso de uso muy acotado de los LLM pequeños como clasificadores supervisados: en lugar de generar texto, se reutiliza el encoder del modelo base con una cabeza de clasificación, lo que reduce el coste de inferencia y permite desplegar un clasificador nutricional especializado sobre hardware modesto. El modelo está marcado como beta y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con cabeza de clasificación de secuencia y adaptador LoRA (PEFT) |
| Parámetros totales | Modelo base de 1B; parámetros del adaptador LoRA no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima configurada en la plantilla de entrada; contexto nativo del modelo base no disponible) |
| Tipos de cuantización | No disponible (pesos safetensors del adaptador LoRA; el modelo base admite las cuantizaciones estándar de Llama 3.2) |
| Idiomas soportados | No disponibles (los datos de entrenamiento NHANES están en inglés) |
| Licencia | No disponible en el repositorio; el modelo base requiere aceptar la licencia Llama 3.2 |
| Formato de pesos | Safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

UPFinder no es un modelo generativo en uso: se carga `meta-llama/Llama-3.2-1B` con `AutoModelForSequenceClassification` y se le aplica un adaptador LoRA mediante `PeftModel`. La salida es un vector de logits sobre el número de etiquetas configurado (4 para NOVA, 18 para subcategorías), y la predicción se obtiene con `argmax`. Para la tarea NOVA, el índice de salida 0-3 se mapea a las categorías NOVA 1-4 sumando 1 (`pred + 1`).

El ajuste se realizó sobre datos de recuerdo dietético de 24 horas de NHANES, una encuesta nutricional estadounidense. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO (poco probable en una tarea de clasificación) ni hiperparámetros del LoRA. La entrada se formatea con la plantilla `"Food description: {desc}. Ingredients: {ingredients}"` y se trunca a 128 tokens. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Clasificación de alimentos en 4 categorías NOVA de procesamiento (NOVA 1 a NOVA 4).
- Clasificación de alimentos en 18 subcategorías de ultraprocesados.
- Procesamiento de texto corto (hasta 128 tokens) con descripción del alimento e ingredientes.
- Inferencia como clasificador supervisado, no como generador de texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; los datos de entrenamiento son en inglés.
- No dispone de modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Etiquetado automático de bases de datos nutricionales: el modelo permite asignar la categoría NOVA a registros de alimentos a partir de su descripción e ingredientes, acelerando la curación de datasets dietéticos.
- Investigación epidemiológica: clasificación masiva de recuerdos dietéticos de 24 horas para estudios sobre consumo de ultraprocesados, replicando el esquema de NHANES con el que se entrenó.
- Aplicaciones de salud y nutrición: integración en apps que estiman el grado de procesamiento de un alimento introducido por el usuario a partir de la etiqueta de ingredientes.
- Sistemas de recomendación alimentaria: filtrado de productos según su categoría NOVA o subcategoría de ultraprocesado antes de generar recomendaciones.
- Análisis de catálogos de productos: clasificación por lotes de descripciones e ingredientes de productos de supermercado para auditorías de calidad nutricional.
- Investigación sobre políticas alimentarias: cuantificación de la proporción de ultraprocesados en encuestas o registros de consumo a escala poblacional.
- Componente de pipelines de anotación: uso como clasificador previo en un pipeline mayor que combine la etiqueta NOVA con otras señales nutricionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B parámetros en precisión completa (fp32) requiere aproximadamente 4 GB; en bf16/fp16, alrededor de 2 GB; en cuantización de 8 bits, aproximadamente 1 GB; en 4 bits, menos de 1 GB. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes. El modelo cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060).
- Opciones de despliegue: Hugging Face Transformers con PEFT (flujo documentado en la model card); llama.cpp y Ollama no son directamente aplicables al adaptador de clasificación; vLLM y TGI no están documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UPFinder (buongyee) | 1B (base) + LoRA | 128 tokens configurados | Clasificación NOVA y subcategorías UPF | No disponible (base Llama 3.2) | Hugging Face, 0 descargas |
| Llama 3.2 1B (base) | 1B | 128K tokens (nativo) | Generación de texto | Llama 3.2 Community License | Hugging Face, ampliamente disponible |
| Clasificadores NOVA basados en BERT | No disponible | No disponible | Clasificación NOVA | No disponible | No disponible |

No se dispone de información sobre modelos comparables específicos de clasificación NOVA en la documentación proporcionada. La comparación con el modelo base es la más directa: UPFinder reutiliza Llama 3.2 1B como encoder de clasificación en lugar de como generador, con una ventana de entrada reducida a 128 tokens.

## Limitaciones y advertencias

- Modelo en estado beta, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa.
- Licencia del adaptador no especificada; el uso comercial está condicionado por la licencia Llama 3.2 del modelo base, que requiere aceptación previa en Hugging Face.
- Entrenado con datos de NHANES (población estadounidense), por lo que puede generalizar mal a descripciones e ingredientes de otros países o idiomas.
- Ventana de entrada limitada a 128 tokens: descripciones o listas de ingredientes largas se truncan, lo que puede degradar la clasificación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en alimentos ambiguos o con ingredientes incompletos.
- No se documentan sesgos conocidos ni métricas de evaluación (exactitud, F1) que permitan estimar la fiabilidad en producción.
- El mapeo de etiquetas NOVA requiere sumar 1 al índice de salida (`pred + 1`); un uso incorrecto produce etiquetas desplazadas.
- No hay información sobre el número de parámetros del adaptador ni sobre el proceso de entrenamiento (épocas, learning rate, datos exactos).

## Enlaces

- Hugging Face: https://huggingface.co/buongyee/UPFinder
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Librería PEFT: https://huggingface.co/docs/peft
- NHANES (datos de entrenamiento citados): https://www.cdc.gov/nchs/nhanes/index.htm
