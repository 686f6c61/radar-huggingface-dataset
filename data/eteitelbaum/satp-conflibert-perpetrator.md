# eteitelbaum/satp-conflibert-perpetrator

## Resumen

El modelo `eteitelbaum/satp-conflibert-perpetrator` es un clasificador de texto basado en BERT, especializado en la codificación de eventos de conflicto. En concreto, realiza una clasificación de etiqueta única para identificar al perpetrador de un incidente violento (Security, Maoist o Unknown) a partir de resúmenes de incidentes en inglés. Lo desarrolla el investigador Emmanuel Teitelbaum (George Washington University) como parte del proyecto Maoist Conflict Monitor, y se obtiene mediante fine-tuning de ConfliBERT (`snowood1/ConfliBERT-scr-cased`).

El modelo resuelve un problema concreto de la investigación en ciencias políticas: automatizar parcialmente la codificación manual de eventos de violencia política extraídos del South Asia Terrorism Portal (SATP), centrándose en la insurgencia maoísta en India. Con 109.083.651 parámetros y una ventana de contexto de 128 tokens, está pensado para asistir a codificadores humanos, no para sustituirlos.

Su relevancia radica en que demuestra que un modelo de dominio específico, entrenado con datos codificados a mano, puede alcanzar un rendimiento cercano al del procedimiento de referencia del paper asociado (accuracy 0,949 frente a 0,952), con una huella de despliegue pequeña (0,4 GB en el repositorio). Es un ejemplo de modelo de clasificación de nicho, no un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), fine-tuning de ConfliBERT-scr-cased |
| Parametros totales | 109.083.651 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT de 109 millones de parámetros, inicializado desde el checkpoint `snowood1/ConfliBERT-scr-cased`, un modelo de dominio entrenado sobre texto de conflicto político. Sobre esa base se realizó un fine-tuning supervisado para una tarea de clasificación de secuencia con tres clases: Security, Maoist y Unknown.

El conjunto de entrenamiento procede de resúmenes de incidentes codificados a mano del South Asia Terrorism Portal (SATP) sobre la insurgencia maoísta en India. La partición de datos es de 7.930 incidentes de entrenamiento, 991 de validación y 992 de test, usando el mismo conjunto de test que el paper de referencia. El entrenamiento se realizó durante 2 épocas con semilla 42 y longitud máxima de 128 tokens, seleccionando la mejor época según `f1_weighted` en validación. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa; es un fine-tuning estándar de clasificación.

## Capacidades

- Clasificación de texto de etiqueta única en tres categorías: Security, Maoist y Unknown.
- Identificación del perpetrador de incidentes de violencia política a partir de resúmenes en inglés.
- Regla de decisión basada en la etiqueta con mayor probabilidad softmax.
- Uso directo a través de `transformers` con el pipeline `text-classification` y `top_k=None` para obtener todas las probabilidades.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.
- Capacidad multilingüe limitada al inglés: el modelo está entrenado y etiquetado para `en`.

## Casos de uso

- Codificación asistida de eventos de conflicto: el modelo clasifica resúmenes del SATP en Security, Maoist o Unknown y sirve como primera pasada para codificadores humanos en proyectos de investigación sobre violencia política, reduciendo el volumen de lectura manual.
- Monitorización de la insurgencia maoísta en India: integrado en el proyecto Maoist Conflict Monitor, permite procesar lotes de incidentes y generar series temporales de atribución de perpetrador para análisis de tendencias.
- Filtrado y priorización de corpus: ante un archivo de resúmenes de incidentes, el modelo separa los casos atribuibles a fuerzas de seguridad de los atribuibles a maoístas, facilitando la selección de subconjuntos para análisis cualitativo.
- Validación de anotaciones existentes: comparar las predicciones del modelo con codificaciones humanas para detectar discrepancias y revisar casos dudosos, usando la probabilidad softmax como indicador de confianza.
- Investigación comparada sobre metodología de event coding: el modelo sirve como referencia reproducible (semilla 42, 2 épocas, max length 128) para evaluar el rendimiento de la automatización frente a la codificación manual en un dominio acotado.
- Construcción de datasets etiquetados: usar las predicciones de alta confianza como preetiquetado para acelerar la creación de nuevos conjuntos de datos de eventos de conflicto, con revisión humana posterior.
- Docencia y experimentación con modelos de dominio: por su tamaño reducido (0,4 GB) y su licencia GPL-3.0, es adecuado para prácticas de fine-tuning y evaluación de clasificadores BERT en ciencias sociales computacionales.

## Benchmarks y rendimiento

| Modelo | Accuracy | F1 macro | F1 weighted |
|---|---|---|---|
| Este modelo | 0,949 | 0,904 | 0,948 |
| Paper de referencia | 0,952 | 0,907 | 0,951 |

Los resultados corresponden al conjunto de test de 992 incidentes, el mismo empleado en el paper. No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un clasificador de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en precisión completa (109 millones de parámetros en fp32) y menos de 0,3 GB en fp16; el repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en GPUs consumer como GTX 1050, RTX 3060 o superiores, y también en CPU.
- Cabe en cualquier GPU consumer y en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), y en general cualquier runtime compatible con BERT en safetensors; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un BERT de 109 millones de parámetros con secuencias de 128 tokens, la inferencia es de baja latencia en GPU y viable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eteitelbaum/satp-conflibert-perpetrator` | 109.083.651 | 128 tokens | Clasificacion de perpetrador (3 clases) | GPL-3.0 | Hugging Face |
| `snowood1/ConfliBERT-scr-cased` | No disponible | No disponible | Modelo base de dominio de conflicto politico | No disponible | Hugging Face |
| Clasificadores BERT genericos (p. ej. bert-base-cased) | 109 millones aprox. | 512 tokens tipicos | Clasificacion general | Apache-2.0 (tipica) | Hugging Face |

La comparativa detallada con alternativas de la misma tarea específica no está disponible: no se conocen en la información proporcionada otros clasificadores de perpetrador entrenados sobre SATP. La diferencia clave frente al modelo base ConfliBERT es que este checkpoint está especializado en la etiqueta de perpetrador y en el dominio de la insurgencia maoísta en India.

## Limitaciones y advertencias

- Entrenado únicamente con resúmenes en inglés del SATP sobre una sola insurgencia (maoísta en India); se espera una precisión menor en otras fuentes, regiones o conflictos.
- Las categorías poco frecuentes son las menos fiables, según el propio autor.
- Las predicciones están pensadas para asistir a codificadores humanos, no para reemplazarlos; no debe usarse como única fuente de atribución en producción o publicación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en textos ambiguos o fuera de dominio.
- Ventana de contexto de 128 tokens: los resúmenes más largos se truncan, lo que puede degradar la clasificación.
- Licencia GPL-3.0, heredada del modelo base: impone obligaciones de copyleft para uso comercial y redistribución; conviene revisar la compatibilidad con el producto o pipeline donde se integre.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No se documentan sesgos específicos más allá de los derivados de la fuente (SATP) y del dominio acotado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eteitelbaum/satp-conflibert-perpetrator
- Modelo base ConfliBERT: https://huggingface.co/snowood1/ConfliBERT-scr-cased
- Proyecto Maoist Conflict Monitor: https://github.com/gw-code-satp/maoist-conflict-monitor
- Código de entrenamiento: https://github.com/gw-code-satp/satp-classification/blob/main/models/classification-models/train_production.py
- Repositorio del paper y datos: https://github.com/gw-code-satp/satp-classification
