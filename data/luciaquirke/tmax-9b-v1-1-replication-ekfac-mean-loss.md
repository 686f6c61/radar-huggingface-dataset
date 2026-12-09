# luciaquirke/tmax-9b-v1.1-replication-ekfac-mean-loss

## Resumen

TMax 9B v1.1 replication: EKFAC factors, per-document mean loss es un artefacto de investigación publicado por luciaquirke en Hugging Face, no un modelo de lenguaje listo para inferencia. Contiene los factores EKFAC (KFAC con corrección de autovalores) calculados sobre el checkpoint del paso 200 de la replicación de entrenamiento TMax v1.1 (200 pasos), ajustados con la herramienta bergson de EleutherAI sobre 21.993 rollouts completos de entrenamiento de esa ejecución.

El propósito del artefacto es permitir el análisis de influencia de datos (influence functions) sobre el modelo base: los factores EKFAC aproximan la matriz de información de Fisher y permiten estimar cómo influye cada documento de entrenamiento en las predicciones del modelo. Cada rollout corresponde a un documento completo (la conversación entera, con etiquetas sobre todo lo generado por el modelo y el gradiente multiplicado por la ventaja del rollout), con la pérdida promediada sobre los tokens etiquetados del documento (`loss_reduction: mean`).

Es relevante para investigadores que trabajen en atribución de datos, depuración de datasets o interpretabilidad de modelos entrenados con RL, ya que proporciona los factores precalculados para aplicar técnicas de influencia sin tener que reajustarlos. El repositorio ocupa 257,1 GB y está licenciado bajo Apache 2.0. No incluye pesos del modelo en sí, sino los tensores de covarianza, autovectores y correcciones de autovalores del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de factores EKFAC, no un modelo) |
| Parametros totales | no disponible (asociado a un modelo base de 9B, segun el nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (tensores en fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | tensores propios del ajuste EKFAC (covarianzas, autovectores, correcciones de autovalores, checkpoint de reanudacion); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no es un transformer entrenado, sino el resultado de un ajuste EKFAC sobre un modelo de 9B. EKFAC es una aproximación de segundo orden que descompone la matriz de Fisher en factores de activación y de gradiente y aplica una corrección de autovalores, lo que reduce el coste computacional frente a KFAC estándar. El ajuste se realizó con bergson (EleutherAI) sobre 21.993 rollouts completos de la replicación TMax v1.1, que corresponden a 200 pasos de entrenamiento.

Detalles técnicos del ajuste: precisión fp32 en todo el proceso, cobertura de todas las capas lineales excepto `lm_head` y las convoluciones de atención lineal, sin proyección, y ejecución en 8 procesos con los factores fragmentados por proceso (deben aplicarse con 8 procesos). El repositorio incluye `config.yaml` con la configuración del ajuste, sumas de covarianza (`activation_sharded/`, `gradient_sharded/`), autovectores (`eigen_activation_sharded/`, `eigen_gradient_sharded/`, `factor_eig_a/`, `factor_eig_g/`), la corrección de autovalores (`eigenvalue_correction_sharded/`, presente al haber finalizado el ajuste) y el estado de reanudación (`checkpoint/`). La pérdida se promedia por documento (`loss_reduction: mean`) y el gradiente se multiplica por la ventaja del rollout, lo que vincula el análisis a la política de RL empleada.

## Capacidades

- No es un modelo generativo: no produce texto, código ni respuestas.
- Permite calcular funciones de influencia sobre el modelo base TMax 9B v1.1 para atribuir predicciones a documentos de entrenamiento concretos.
- Soporta análisis de atribución a nivel de documento completo (rollout), no a nivel de token individual.
- Proporciona factores EKFAC precalculados para aproximar la matriz de Fisher del checkpoint del paso 200.
- Requiere aplicación con 8 procesos debido a la fragmentación de los tensores.
- No dispone de tool calling, capacidades de agente, multilingüismo ni modos de razonamiento propios.

## Casos de uso

- Análisis de influencia de datos: aplicar los factores EKFAC para estimar qué documentos de entrenamiento influyen más en una predicción concreta del modelo TMax 9B v1.1, útil para auditar el dataset de RL.
- Depuración de datasets de entrenamiento: identificar documentos anómalos o duplicados que ejercen una influencia desproporcionada sobre el comportamiento del modelo en el paso 200.
- Investigación en interpretabilidad: estudiar la relación entre la ventaja del rollout y la influencia del documento en la política aprendida.
- Reproducibilidad de experimentos: reutilizar los factores y el `config.yaml` para replicar análisis de influencia sin reajustar EKFAC, ahorrando el coste de un ajuste de 257 GB.
- Estudio de métodos de segundo orden: comparar la aproximación EKFAC con KFAC estándar u otras aproximaciones en un modelo de 9B entrenado con RL.
- Validación de la herramienta bergson: servir como caso de referencia de un ajuste EKFAC completo (con corrección de autovalores finalizada) sobre rollouts de RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 257,1 GB; se recomienda disponer de al menos 300 GB libres para trabajar con copias y checkpoints.
- Memoria: los tensores están en fp32 y fragmentados en 8 procesos, por lo que la aplicación requiere un entorno con 8 procesos y memoria agregada suficiente para cargar las particiones correspondientes; no se especifica la VRAM exacta por proceso.
- GPU recomendadas: no disponible; el ajuste se ejecutó en 8 procesos, lo que sugiere un nodo multi-GPU (por ejemplo, 8×A100 o 8×H100), pero no se confirma el hardware.
- GPU de consumo: no aplicable; no es un modelo de inferencia y no cabe en una GPU consumer por el tamaño del artefacto.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el artefacto se consume con bergson y scripts propios de análisis de influencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Metodo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tmax-9b-v1.1-replication-ekfac-mean-loss | TMax 9B v1.1 (paso 200) | EKFAC con correccion de autovalores, perdida media por documento | 257,1 GB | Apache 2.0 | Hugging Face (29 descargas) |
| tmax-9b-v1.1-replication | TMax 9B v1.1 | Modelo base de la replicacion | no disponible | no disponible | Hugging Face |
| Factores KFAC/EKFAC de otros modelos | no disponible | KFAC o EKFAC | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre artefactos de influencia en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable para generacion: cualquier intento de cargarlo como modelo de lenguaje fallara o producira resultados sin sentido.
- Los factores estan vinculados al checkpoint del paso 200 de una replicacion concreta; no son transferibles a otros checkpoints ni a otros modelos.
- La fragmentacion en 8 procesos obliga a aplicar los factores con exactamente 8 procesos; un numero distinto puede producir errores o resultados incorrectos.
- La perdida promediada por documento (`loss_reduction: mean`) implica que la influencia se calcula a nivel de documento completo, no de token; analisis a nivel de token requeririan otro ajuste.
- El gradiente esta multiplicado por la ventaja del rollout, por lo que el artefacto refleja la politica de RL de esa ejecucion y no el modelo base sin RL.
- El artefacto excluye `lm_head` y las convoluciones de atencion lineal, por lo que el analisis de influencia no cubre esas componentes.
- Riesgo de mala interpretacion: los factores EKFAC son una aproximacion; las estimaciones de influencia pueden desviarse de las funciones de influencia exactas.
- No se documentan sesgos, idiomas ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El numero de descargas (29) y de likes (1) es bajo, lo que sugiere poca validacion externa del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/luciaquirke/tmax-9b-v1.1-replication-ekfac-mean-loss
- Modelo base de la replicacion: https://huggingface.co/luciaquirke/tmax-9b-v1.1-replication
- Dataset de rollouts (companion): `tmax-9b-v1.1-replication-rollouts` (referenciado en la model card; no se proporciona URL directa)
- Herramienta bergson (EleutherAI): https://github.com/EleutherAI/bergson
