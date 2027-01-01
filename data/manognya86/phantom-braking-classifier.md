# Manognya86/phantom-braking-classifier

## Resumen
El Phantom Braking Classifier es un modelo de clasificación de texto binaria desarrollado por Manognya Lokesh Reddy (usuario Manognya86) que determina si la queja de un propietario de vehículo describe un episodio de frenado fantasma (phantom braking), es decir, un frenado automático del coche ante un estímulo inocuo como un paso elevado o un camión en sentido contrario. El modelo es deliberadamente ligero: combina vectorización TF-IDF sobre palabras y bigramas con una regresión logística, y se ejecuta íntegramente en CPU.

Se entrenó mediante supervisión débil sobre 46.715 quejas publicadas por la NHTSA (la agencia de seguridad vial de Estados Unidos), etiquetadas automáticamente mediante reglas textuales porque no había suficientes ejemplos anotados manualmente. El modelo está pensado para filtrar y priorizar quejas relacionadas con sistemas ADAS y frenado no comandado, un problema relevante para la investigación de seguridad de vehículos y para el análisis de reclamaciones a gran escala.

Es relevante ahora porque ofrece una alternativa ligera y reproducible a modelos de lenguaje grandes para una tarea de cribado (screening) de alto volumen, con una precisión del 91,8 % y una exhaustividad del 90,5 % frente a reglas puras. Aun así, sus etiquetas de entrenamiento son provisionales y no han sido verificadas por humanos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (palabras y bigramas) + regresión logística (scikit-learn) |
| Parametros totales | no disponible (no se reporta el número de coeficientes ni el tamaño del vocabulario) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de bolsa de palabras; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no aplica (modelo clásico serializado en skops, no cuantizable) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | skops (model.skops), serializado con skops 0.16.0 |

## Arquitectura y entrenamiento
El modelo no es una red neuronal: es un pipeline clásico de aprendizaje automático supervisado. La entrada de texto se convierte en una matriz dispersa mediante TF-IDF sobre unigramas y bigramas, y sobre esa representación se entrena un clasificador de regresión logística binaria. La inferencia devuelve `predict_proba[:, 1]`, la probabilidad de que la queja describa frenado fantasma, con un umbral por defecto de 0,5.

El entrenamiento emplea supervisión débil (weak supervision): como había pocos casos etiquetados manualmente, se usaron 46.715 quejas de la NHTSA (7 % de ellas marcadas como frenado fantasma por reglas textuales) para generar las etiquetas. El script `train.py` reconstruye el modelo a partir del dataset `Manognya86/phantom-braking-complaints` en aproximadamente un minuto. La serialización con skops evita la ejecución de código arbitrario al cargar el modelo, a diferencia de pickle. No se documenta el uso de RLHF, DPO ni técnicas de ajuste fino posteriores (no aplicables a este tipo de modelo).

## Capacidades
- Clasificación binaria de texto: devuelve una probabilidad de que una queja describa frenado fantasma.
- Detección basada en léxico y pares de palabras (TF-IDF con bigramas) sobre textos en inglés.
- Ejecución en CPU sin dependencias de GPU.
- Carga segura mediante skops (sin ejecución de código al deserializar).
- Umbral configurable (por defecto 0,5; el autor recomienda elevarlo cuando los falsos positivos son costosos).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso
- Cribado de quejas NHTSA a gran escala: aplicar el modelo sobre el conjunto de 46.835 quejas para priorizar las que mencionan frenado no comandado y canalizarlas a revisión humana.
- Monitorización de reclamaciones de propietarios en foros o formularios: clasificar en tiempo real mensajes de usuarios de marca para agrupar incidencias de frenado fantasma sin desplegar GPU.
- Priorización en I+D de seguridad: filtrar informes internos o de campo antes de análisis manual detallado, gracias a la exhaustividad del 90,5 % frente al 60,8 % de las reglas puras.
- Investigación académica sobre supervisión débil: servir de línea base reproducible (con `train.py` y dataset público) para comparar con modelos supervisados o LLM.
- Filtrado previo a análisis de causas raíz: reducir el volumen de quejas generales a un subconjunto probablemente relevante antes de aplicar extracción de entidades o análisis de sentimientos.
- Demostración educativa de pipelines scikit-learn + skops: ejemplo pequeño y portable para enseñar serialización segura de modelos y evaluación con muestras humanas.

## Benchmarks y rendimiento

| Método | Marcadas | Casos reales encontrados | Precisión | Exhaustividad |
|---|---:|---:|---:|---:|
| Reglas textuales | 48 | 45 | 93,8 % | 60,8 % |
| Este modelo | 73 | 67 | 91,8 % | 90,5 % |

Evaluación sobre 120 quejas reservadas (74 de ellas casos reales de frenado fantasma). El autor advierte que estas 120 quejas mencionan sistemas de colisión o frenado no comandado, por lo que se espera una precisión menor en quejas generales.

Sobre el total de 46.835 quejas, copias entrenadas con validación cruzada marcaron 4.669, de las que se estima que el 81 % son reales (intervalo del 95 %: 74 %-87 %), frente al 87 % de las reglas (78 %-93 %). El umbral de 0,8 reduce falsos positivos: en una muestra de 150 quejas, entre las marcadas por el modelo pero no por las reglas, 21 de 25 con puntuación ≥ 0,8 eran reales, frente a 23 de 45 por debajo de ese umbral.

## Requisitos de hardware
- Inferencia en CPU; el modelo es un pipeline scikit-learn sin requisitos de GPU.
- No requiere VRAM dedicada; el consumo de memoria depende del vocabulario TF-IDF (tamaño del repo: 0,0 GB según Hugging Face, lo que sugiere peso muy reducido).
- Compatible con cualquier portátil o servidor con Python, `scikit-learn==1.9.1` y `skops==0.16.0`.
- No aplican opciones de despliegue para LLM (vLLM, llama.cpp, Ollama, TGI); el uso previsto es mediante llamadas Python a `predict_proba` o envoltura propia en una API Flask/FastAPI.
- Latencia y throughput: no disponible (no se han publicado cifras), aunque el entrenamiento completo del modelo tarda aproximadamente un minuto.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phantom Braking Classifier | TF-IDF + regresión logística | en | Precisión 91,8 %, exhaustividad 90,5 % (muestra de 120) | Apache 2.0 | Hugging Face + Space |
| Reglas textuales (línea base del autor) | Basado en reglas | en | Precisión 93,8 %, exhaustividad 60,8 % | n/a | Código en el espacio/notebook |
| Modelos tipo BERT o RoBERTa | Transformer encoder | multiclengua (según variante) | No evaluados en esta tarea | según variante | no disponible |
| LLM generativos para clasificación | Transformer decoder | multiclengua | No evaluados en esta tarea | según variante | no disponible |

No se dispone de comparaciones publicadas con otros modelos entrenados específicamente para detección de frenado fantasma; las filas de transformers y LLM son referencias genéricas de categoría, no resultados medidos.

## Limitaciones y advertencias
- Las etiquetas de entrenamiento y test fueron generadas por un modelo de IA y no han sido verificadas por humanos; los resultados son provisionales.
- Puede marcar frenados justificados como positivos: la frase "The automatic braking kicked in when a deer ran in front of me and stopped the car in time" obtiene 0,79.
- Puede perder reformulaciones inusuales: "Adaptive cruise control slows down sharply whenever a truck passes in the other lane" obtiene 0,17.
- Solo inglés; entrenado con quejas sobre 20 modelos de años 2018-2024.
- Lee lo que escribe el propietario; no confirma defectos reales y los recuentos de quejas no son tasas de defectos, por lo que no debe usarse para clasificar marcas.
- El umbral de 0,5 maximiza exhaustividad; con falsos positivos costosos, el autor recomienda subir la puntuación de corte (0,8 según su análisis).
- Riesgo de sobreajuste al dominio NHTSA y a las reglas que generaron las etiquetas.
- Licencia Apache 2.0 permite uso comercial manteniendo el aviso de copyright y documentando cambios.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Manognya86/phantom-braking-classifier
- Dataset: https://huggingface.co/datasets/Manognya86/phantom-braking-complaints
- Demo (Space): https://huggingface.co/spaces/Manognya86/phantom-braking-checker
- Notebook de análisis en Kaggle: https://www.kaggle.com/code/manognyal/phantom-braking-text-classifier-vs-rules
- Datos de la NHTSA: https://www.nhtsa.gov/nhtsa-datasets-and-apis
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
