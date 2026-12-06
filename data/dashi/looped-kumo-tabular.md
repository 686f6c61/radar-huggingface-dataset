# dashi/Looped-Kumo-Tabular

## Resumen

Looped Kumo-Tabular es una adaptacion mediante transformers con bucles (looped transformers) del modelo nvidia/Kumo-Tabular, desarrollada por el usuario dashi. El modelo reorganiza los 12 bloques ICL de la etapa 2 del modelo base en una estructura Prelude-Core-Coda (p + B×L + c) con pesos compartidos entre iteraciones, RMSNorm y LogScale independientes por paso, LoRA de profundidad a nivel de atencion y salida temprana adaptativa opcional por fila. El objetivo es reducir el numero de bloques unicos manteniendo la profundidad efectiva, lo que permite obtener modelos mas compactos con un rendimiento cercano al original.

La relevancia del modelo reside en su entrenamiento estrictamente zero-shot: todos los checkpoints se destilaron exclusivamente sobre episodios sinteticos generados con un Modelo Causal Estructural (SCMPrior) contra un profesor Kumo-Tabular congelado, sin ver nunca ningun conjunto de datos real de benchmark. Esto lo convierte en una alternativa interesante para clasificacion y regresion tabular sin ajuste fino sobre datos reales.

Se liberan dos checkpoints a escala Small: looped-small, que mantiene los 12 bloques unicos del original pero alcanza 22 capas efectivas, y looped-small-lite, que reduce parametros un 35% manteniendo 12 capas efectivas. El modelo se evalua sobre los 51 conjuntos de datos de TabArena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (Prelude-Core-Coda, pesos compartidos) |
| Parametros totales | 29,78M (looped-small, clasificacion) / 17,64M (looped-small-lite) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo para datos tabulares, no texto) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El modelo parte de los 12 bloques ICL de la etapa 2 de nvidia/Kumo-Tabular y los reorganiza en una estructura de bucle p + B×L + c, donde p bloques forman el preludio, B bloques se repiten L veces en el nucleo y c bloques forman la coda. Cada iteracion del nucleo comparte pesos pero utiliza RMSNorm y LogScale independientes por paso, inicializados de forma alineada con las capas. Ademas, incorpora LoRA de profundidad a nivel de atencion con rango 16 y una salida temprana adaptativa opcional por fila. El modelo looped-small mantiene los mismos 12 bloques unicos que Kumo-Small (1 + 10×2 + 1) con un sobrecoste del 8,5% en parametros debido a los adaptadores LoRA, alcanzando 22 capas efectivas. El modelo looped-small-lite usa 7 bloques unicos (3 + 1×6 + 3) para igualar las 12 capas efectivas del original con un 35% menos de parametros.

El entrenamiento es estrictamente zero-shot: los checkpoints se destilaron exclusivamente sobre episodios sinteticos de SCMPrior contra un profesor Kumo-Tabular congelado, sin exposicion a ningun conjunto de datos real de benchmark. Se emplearon entre 700 y 800 pasos de destilacion con contexto amplio y orden de bucle stagewise. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Clasificacion tabular binaria y multiclase.
- Regresion tabular.
- Aprendizaje en contexto (in-context learning) zero-shot sobre datos tabulares.
- Razonamiento estructural sobre relaciones entre columnas y filas.
- Salida temprana adaptativa por fila (opcional) para reducir computo en filas sencillas.
- No soporta generacion de texto, codigo, vision ni audio.
- No se documenta soporte de tool calling ni de agentes.
- Capacidades multilingues no aplicables (modelo orientado a datos estructurados).

## Casos de uso

- Clasificacion de riesgo crediticio: el modelo puede evaluar solicitudes de prestamo a partir de datos tabulares de clientes sin necesidad de reentrenamiento, gracias a su capacidad de aprendizaje en contexto zero-shot sobre los 51 conjuntos de TabArena.
- Prediccion de churn en telecomunicaciones: con un modelo de 17,64M de parametros (looped-small-lite) desplegable en CPU, se puede integrar en pipelines de scoring por lotes para identificar clientes con riesgo de baja.
- Deteccion de fraude en transacciones: la clasificacion binaria con ROC-AUC de 0,8490 en TabArena permite usar el modelo como primera capa de filtrado en sistemas de monitorizacion de transacciones.
- Regresion de precios inmobiliarios: el modelo soporta regresion tabular con un ratio de RMSE geometrico de 1,04× respecto a Kumo-Small, adecuado para estimaciones de valor de inmuebles a partir de caracteristicas estructuradas.
- Triaje clinico: clasificacion multiclase de pacientes segun variables tabulares (edad, analiticas, historial) con una precision del 91,99% en los conjuntos multiclase de TabArena, util como apoyo a la decision.
- Segmentacion de clientes en marketing: clasificacion multiclase sobre datos de comportamiento y demografia para asignar segmentos sin ajuste fino previo, aprovechando el modo zero-shot.
- Control de calidad en manufactura: regresion sobre lecturas de sensores tabulares para predecir desviaciones de tolerancia en lineas de produccion, con despliegue ligero en entornos industriales.

## Benchmarks y rendimiento

| Modelo | Estructura (p + B×L + c) | Bloques unicos | Parametros (Clf) | Profundidad efectiva | ROC-AUC binaria (n=30) | Precision multiclase (n=8) | Ratio RMSE geo. regresion vs Small (n=13) | W/L/T vs Small |
|---|---|---|---|---|---|---|---|---|
| looped-small | 1 + 10×2 + 1 | 12 | 29,78M | 22L | 0,8490 | 0,9199 | 1,0403× | 14W / 32L / 5T |
| looped-small-lite | 3 + 1×6 + 3 | 7 | 17,64M | 12L | 0,8449 | 0,9112 | 1,1336× | 8W / 38L / 5T |
| nvidia/Kumo-Tabular (small) | 12L sin bucle | 12 | 26,5M | 12L | 0,8501 | 0,9196 | 1,0000× | — |
| nvidia/Kumo-Tabular (medium) | 24L sin bucle | 24 | 61,5M | 24L | 0,8524 | 0,9228 | 0,9919× | 37W / 12L / 2T |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para ambos checkpoints en precision completa (29,78M y 17,64M de parametros); el repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; el modelo tambien puede ejecutarse en CPU para inferencia por lotes.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI; al ser un modelo tabular, requiere un runtime compatible con la libreria del modelo base nvidia/Kumo-Tabular.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Profundidad efectiva | ROC-AUC binaria | Precision multiclase | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Looped Kumo-Tabular (looped-small) | 29,78M | 22L | 0,8490 | 0,9199 | OpenMDW-1.1 | Hugging Face |
| Looped Kumo-Tabular (looped-small-lite) | 17,64M | 12L | 0,8449 | 0,9112 | OpenMDW-1.1 | Hugging Face |
| nvidia/Kumo-Tabular (small) | 26,5M | 12L | 0,8501 | 0,9196 | No disponible | Hugging Face |
| nvidia/Kumo-Tabular (medium) | 61,5M | 24L | 0,8524 | 0,9228 | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo se entrena exclusivamente con datos sinteticos (SCMPrior) y no ha visto datos reales de benchmark; su generalizacion a dominios reales fuera de TabArena no esta garantizada.
- No se documentan sesgos conocidos, pero al derivar de un profesor tabular, puede heredar sesgos presentes en la distribucion sintetica de entrenamiento.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si puede producir predicciones erroneas en filas fuera de la distribucion de entrenamiento.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; no se detallan restricciones especificas en la informacion disponible.
- El modelo base nvidia/Kumo-Tabular tiene su propia licencia (marcada como "other" en Hugging Face), que puede imponer condiciones adicionales al derivado.
- No se especifican limitaciones de contexto ni de idioma porque el modelo opera sobre datos tabulares, no sobre texto.
- El rendimiento en regresion es ligeramente inferior al de Kumo-Small (ratio RMSE de 1,04× y 1,13×), por lo que en tareas de regresion conviene evaluar si la compresion compensa la perdida de precision.
- No hay informacion sobre cuantizacion ni formatos de pesos alternativos, lo que limita opciones de despliegue optimizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dashi/Looped-Kumo-Tabular
- Modelo base nvidia/Kumo-Tabular: https://huggingface.co/nvidia/Kumo-Tabular
- Paper de referencia (arXiv:2611.23001): https://arxiv.org/abs/2611.23001
