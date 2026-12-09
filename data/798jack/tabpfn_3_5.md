# 798jack/tabpfn_3_5

## Resumen

TabPFN-3.5 es un modelo fundacional basado en transformer disenado especificamente para prediccion sobre datos tabulares estructurados, desarrollado por Prior Labs. A diferencia de los modelos de lenguaje, su proposito es resolver tareas de clasificacion y regresion en una sola pasada hacia adelante mediante aprendizaje en contexto (in-context learning), sin necesidad de entrenamiento especifico por tarea. Un unico checkpoint sirve tanto para clasificacion como para regresion, lo que simplifica enormemente el despliegue en pipelines de ciencia de datos.

El modelo se entrena exclusivamente sobre tareas tabulares sinteticas, lo que lo libera de problemas de fuga de datos (dataset leakage) en la fase de preentrenamiento. Soporta columnas de texto y de fecha/hora de forma nativa, con un limite de 20.000 caracteristicas por conjunto de datos. La version 3.5 incluye tres checkpoints: el principal, una variante "Fast" mas pequena y rapida, y una variante experimental orientada a clasificacion multiclase.

La relevancia de TabPFN-3.5 radica en su enfoque de "foundation model para tablas": en lugar de entrenar un modelo por problema, el usuario ajusta el modelo a los datos de entrenamiento en tiempo de inferencia y obtiene predicciones inmediatas. La licencia, sin embargo, es restrictiva para uso comercial, lo que condiciona su adopcion en produccion sin un acuerdo enterprise con Prior Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con aprendizaje en contexto (in-context learning) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limite de 20.000 caracteristicas por dataset) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; soporta columnas de texto) |
| Licencia | tabpfn-3-5-license-v1.0 (permisiva para investigacion y evaluacion interna; prohibido uso comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TabPFN-3.5 es un transformer que aplica aprendizaje en contexto para resolver problemas de prediccion tabular en una unica pasada hacia adelante. El modelo recibe como entrada el conjunto de entrenamiento completo (features y etiquetas) junto con las muestras a predecir, y genera las predicciones directamente sin actualizacion de pesos. Un mismo checkpoint cubre clasificacion y regresion, y el modelo incluye transformaciones nativas para columnas de texto y de fecha/hora, activadas por defecto.

El entrenamiento se realiza exclusivamente sobre tareas tabulares sinteticas, lo que garantiza que no haya fuga de datos desde el preentrenamiento hacia los conjuntos de evaluacion del usuario. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset sintetico ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). Se ofrecen tres checkpoints: el principal (`tabpfn-v3.5-20260909.safetensors`), una variante Fast mas pequena y rapida (`tabpfn-v3.5-fast-20260909.safetensors`) y una variante multiclase experimental con arquitectura ligeramente distinta (`tabpfn-v3.5-20260909_multiclass.safetensors`).

## Capacidades

- Clasificacion tabular: prediccion de etiquetas categoricas a partir de features estructuradas, con salida de probabilidades por clase.
- Regresion tabular: prediccion de valores continuos usando el mismo checkpoint que la clasificacion.
- Aprendizaje en contexto: no requiere entrenamiento por tarea; basta con pasar los datos de entrenamiento en la llamada de inferencia.
- Soporte nativo de columnas de texto (`TRANSFORM_TEXT`) y de fecha/hora (`TRANSFORM_DATES`).
- Clasificacion multiclase mediante checkpoint dedicado (experimental).
- Escalado hasta 20.000 caracteristicas por conjunto de datos.
- Integracion con el ecosistema scikit-learn mediante las clases `TabPFNClassifier` y `TabPFNRegressor`.
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre; su dominio es exclusivamente tabular.

## Casos de uso

- Evaluacion interna de modelos tabulares: un equipo de ciencia de datos puede descargar el modelo y ejecutar benchmarks preliminares sobre sus propios conjuntos para comparar con sus pipelines actuales, ya que la licencia permite explicitamente evaluacion y benchmarking interno.
- Clasificacion medica exploratoria: uso en investigacion para tareas de diagnostico asistido sobre datos tabulares de pacientes (analiticas, historiales estructurados), aprovechando el soporte de columnas de fecha y texto.
- Analisis financiero y scoring de riesgo: prototipado rapido de modelos de clasificacion de riesgo crediticio o deteccion de fraude sobre datos estructurados, sin necesidad de entrenar desde cero.
- Investigacion en quimica y biologia: prediccion de propiedades moleculares o resultados experimentales a partir de descriptores tabulares, en entornos de laboratorio y evaluacion academica.
- Modelado climatico y medioambiental: regresion sobre series de variables estructuradas (temperaturas, emisiones, indices) para estudios de investigacion.
- Analisis legal y de cumplimiento: clasificacion de casos o documentos estructurados en entornos de evaluacion interna, siempre que no se use para decisiones comerciales en produccion.
- Prototipado rapido en ciencia de datos: sustituto inmediato de baselines como XGBoost o LightGBM durante la fase de exploracion, gracias a que un solo checkpoint cubre clasificacion y regresion sin ajuste de hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,1 GB, lo que sugiere que el checkpoint principal cabe en GPUs de consumo con suficiente memoria, aunque el consumo real depende del tamano del dataset de entrada (hasta 20.000 caracteristicas).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del repositorio, es plausible su ejecucion en GPUs consumer (RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) para cargas mayores, pero no se confirma en la model card.
- Cabe en GPU consumer: probable segun el tamano del repo, sin confirmacion oficial.
- Opciones de despliegue: paquete `tabpfn` via pip, con integracion scikit-learn (`TabPFNClassifier`, `TabPFNRegressor`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Existe una variante Fast orientada a menor latencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabPFN-3.5 | Transformer tabular con ICL | no disponible | 20.000 caracteristicas | tabpfn-3-5-license-v1.0 (no comercial) | Hugging Face (acceso con gate) |
| TabPFN (versiones anteriores) | Transformer tabular con ICL | no disponible | no disponible | licencia propia de Prior Labs | Hugging Face / GitHub |
| XGBoost / LightGBM | Gradient boosting | no aplica | no aplica | licencias open source permisivas | Amplia |
| Modelos tabulares clasicos (scikit-learn) | Varios | no aplica | no aplica | BSD | Amplia |

La comparacion con TabPFN de versiones previas es la mas directa, pero la informacion disponible no detalla diferencias de rendimiento entre versiones. Frente a XGBoost o LightGBM, TabPFN-3.5 ofrece la ventaja de no requerir entrenamiento por tarea, a costa de una licencia restrictiva para produccion.

## Limitaciones y advertencias

- Restriccion de licencia: prohibido el uso comercial o en produccion, incluidos productos que generen ingresos, benchmarking competitivo para compras, entregables a clientes y uso de resultados para decisiones comerciales internas. Requiere licencia enterprise de Prior Labs.
- Acceso con gate: el repositorio exige aceptar terminos y enviar una solicitud con datos de organizacion, rol y caso de uso.
- No apto para datos no estructurados como imagenes.
- Limite de 20.000 caracteristicas por conjunto de datos.
- Entrenado solo con datos sinteticos: aunque evita fuga de datos, el usuario debe verificar que sus datos etiquetados esten libres de sesgos en casos de alto riesgo.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las predicciones pueden ser erroneas si la distribucion de los datos de entrada difiere de las tareas sinteticas de entrenamiento.
- Idiomas: no es un modelo linguistico; el soporte de texto se limita a columnas tratadas como features.
- La variante multiclase es experimental y puede presentar comportamiento distinto al checkpoint principal.
- Sin datos publicados de benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/798jack/tabpfn_3_5
- Repositorio de inferencia: https://github.com/PriorLabs/TabPFN
- Checkpoint principal: https://huggingface.co/Prior-Labs/tabpfn_3_5/blob/main/tabpfn-v3.5-20260909.safetensors
- Checkpoint Fast: https://huggingface.co/Prior-Labs/tabpfn_3_5/blob/main/tabpfn-v3.5-fast-20260909.safetensors
- Checkpoint multiclase: https://huggingface.co/Prior-Labs/tabpfn_3_5/blob/main/tabpfn-v3.5-20260909_multiclass.safetensors
- Contacto comercial: sales@priorlabs.ai
