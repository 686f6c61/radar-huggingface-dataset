# AI4QC/PARC

## Resumen

PARC es un modelo de potencial interatómico (interatomic potential) desarrollado por AI4QC y publicado en Hugging Face bajo la licencia Fair Chemistry License v1. Se trata de un fine-tuning del modelo base facebook/UMA, un modelo de la familia UMA (Universal Model for Atoms) de Meta FAIR orientado a la simulación de sistemas moleculares y materiales. El modelo está diseñado específicamente para predecir barreras de reacción y propiedades energéticas de sistemas químicos con precisión cercana a métodos de química cuántica de alto nivel, en particular coupled-cluster.

La relevancia de PARC radica en su enfoque: los potenciales interatómicos de machine learning permiten sustituir cálculos de estructura electrónica (DFT, coupled-cluster) por inferencias rápidas de redes neuronales, reduciendo el coste computacional de simulaciones de dinámica molecular y exploración de superficies de energía potencial en varios órdenes de magnitud. El modelo se distribuye como un repositorio de 1,2 GB, coherente con un checkpoint de red neuronal gráfica (GNN) o equivariante típico de esta familia.

El acceso está restringido (gated): es necesario aceptar las condiciones de uso en Hugging Face antes de descargar los pesos. No se han publicado resultados de benchmarks ni detalles de arquitectura en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base facebook/UMA, orientado a potenciales interatomicos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; opera sobre grafos atomicos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de quimica computacional, no linguistico) |
| Licencia | fair-chemistry-license-v1 |
| Formato de pesos | no disponible (repositorio de 1,2 GB; presumiblemente safetensors o checkpoint PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna de PARC en la documentación proporcionada. El modelo se presenta como un fine-tuning de facebook/UMA, que pertenece a la categoría de potenciales interatómicos de machine learning basados en redes neuronales gráficas o equivariantes, capaces de predecir energías y fuerzas atómicas a partir de coordenadas y números atómicos. El tag "fairchem" sugiere compatibilidad con el ecosistema FairChem de Meta FAIR para química computacional.

El entrenamiento se orienta, según los tags, a la predicción de barreras de reacción (reaction-barriers) y a reproducir resultados de coupled-cluster, un método de referencia de alta precisión en química cuántica. No se especifican el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste fino supervisado adicionales más allá del fine-tuning sobre UMA.

## Capacidades

- Predicción de energías y fuerzas atómicas para sistemas moleculares y materiales.
- Estimación de barreras de reacción química, orientada a estudios de cinética y mecanismos.
- Aproximación a resultados de coupled-cluster, método de referencia de alta precisión.
- Integración potencial con el ecosistema FairChem para pipelines de simulación.
- Aplicable a dinámica molecular y exploración de superficies de energía potencial.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Cribado de barreras de reacción: usar PARC para estimar rápidamente barreras de activación en conjuntos amplios de reacciones candidatas, filtrando antes de recurrir a cálculos coupled-cluster completos.
- Dinámica molecular acelerada: sustituir evaluaciones de energía y fuerzas de DFT por inferencias del potencial en simulaciones de dinámica molecular, reduciendo el coste computacional de forma sustancial.
- Exploración de superficies de energía potencial: mapear mínimos y estados de transición en sistemas moleculares de interés mediante evaluaciones repetidas del modelo.
- Estudio de mecanismos de reacción: comparar rutas alternativas estimando sus barreras relativas con la aproximación del modelo.
- Generación de datos de entrenamiento: usar las predicciones como etiquetas aproximadas para preentrenar o aumentar datasets de otros modelos químicos.
- Validación cruzada de métodos: contrastar resultados de DFT de bajo nivel frente a las predicciones del modelo afinadas a coupled-cluster para detectar discrepancias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (1,2 GB) sugiere un checkpoint de red neuronal gráfica que probablemente cabe en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible. Por la naturaleza de los potenciales interatómicos, una GPU de consumo tipo RTX 3090 o RTX 4090 sería suficiente en principio, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, sin confirmación oficial.
- Opciones de despliegue: presumiblemente a través de FairChem (ecosistema indicado por los tags), sin documentación de despliegue disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARC (AI4QC) | no disponible | no aplica | no disponible | fair-chemistry-license-v1 | gated en Hugging Face |
| facebook/UMA (base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros potenciales interatomicos (p. ej. MACE, NequIP) | no disponible | no aplica | no disponible | varía (MIT, Apache, etc.) | abiertos en general |

No se dispone de datos comparativos de rendimiento entre PARC y alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de error (MAE de energías o fuerzas) ni benchmarks, por lo que la precisión real frente a coupled-cluster no está cuantificada.
- El modelo está especializado en barreras de reacción y química cuántica; su aplicabilidad fuera de ese dominio es incierta.
- Licencia fair-chemistry-license-v1: es una licencia "other", no estándar; es imprescindible revisar sus términos antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatización de descargas.
- Al ser un fine-tuning de facebook/UMA, hereda las limitaciones del modelo base, que no se detallan en la información disponible.
- Riesgo de extrapolación incorrecta fuera de la distribución de datos de entrenamiento, habitual en potenciales interatómicos de machine learning.
- No hay información sobre sesgos, cobertura de elementos químicos ni dominios de validez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI4QC/PARC
- Modelo base facebook/UMA: https://huggingface.co/facebook/UMA
