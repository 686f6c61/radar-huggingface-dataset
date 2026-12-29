# Hrishikesh332/tabular_turing_final_model

## Resumen

`Hrishikesh332/tabular_turing_final_model` es el repositorio de artefactos asociado a la solucion final del autor para el Dal Tabular Turing Test de Kaggle (`sub_v27i.csv`, 0,987 en el leaderboard publico). La tarea no consiste en generar texto ni en razonamiento general, sino en clasificacion tabular: distinguir filas reales de filas sinteticas en 38 tablas e identificar cual de nueve generadores ocultos produjo cada fila sintetica.

No existe una unica red neuronal. El fichero final es un blend de aproximadamente 500 entrenamientos, uno por tabla y tipo de modelo, que combina redes neuronales, arboles impulsados con enmascaramiento y redes de valores simples. Sus evidencias se agregan ponderando por la mezcla estimada de generadores de cada tabla de test.

El repositorio de 3,5 GB contiene solo los artefactos: salidas almacenadas (895 ficheros, 0,43 GB), pesos de 116 de las redes (3,1 GB) y el CSV final de submission. El codigo que reconstruye la inferencia vive en un repositorio aparte. Es relevante como referencia metodologica para problemas de deteccion de datos sinteticos y atribucion de generadores, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble. Blend de aproximadamente 500 entrenamientos (redes neuronales, arboles impulsados con enmascaramiento y redes de valores simples), un conjunto por tabla, agregados con la mezcla estimada de generadores |
| Parametros totales | No disponible (blend de cientos de modelos; los ficheros de pesos incluyen escalador, tamanos de capa, nombres de features, grupos de features y nombres de clase) |
| Parametros activos | No aplica (no es un modelo MoE en el sentido de LLM; se desconoce si alguna de las redes internas emplea mezcla de expertos) |
| Longitud de contexto | No aplica (modelo tabular; no procesa secuencias de texto) |
| Tipos de cuantizacion | No disponible (artefactos en pickles de Python; sin versiones cuantizadas publicadas) |
| Idiomas soportados | No aplica (entrada tabular numerica/categorica; no disponible el detalle por idioma) |
| Licencia | No disponible en los metadatos de Hugging Face; la model card senala que aplican las reglas de la competicion |
| Formato de pesos | Pickles de Python (`torch.load` con `weights_only=False`) y ficheros de salidas en pickle (`.pkl`); submission en CSV |

## Arquitectura y entrenamiento

El sistema es un ensemble estratificado por tabla. Para cada una de las 38 tablas de la competicion se entrena un conjunto de modelos heterogeneos: redes neuronales, arboles impulsados con enmascaramiento (masked boosted trees) y redes de valores simples. Las evidencias probabilistas de cada miembro se combinan usando la mezcla estimada de generadores de la tabla de test como ponderacion, de modo que la prediccion final depende tanto de los clasificadores como de la composicion inferida de generadores sinteticos.

El autor reporta aproximadamente 500 entrenamientos en total. Se guardan como salidas almacenadas 895 ficheros (0,43 GB) y los pesos de 116 redes (3,1 GB); el resto de entrenamientos no almaceno pesos y solo existe como salidas. Los datos de entrenamiento provienen exclusivamente de los ficheros de la competicion, sin datos externos; las filas sinteticas empleadas estan publicadas en el dataset `Hrishikesh332/tabular_turing_synthetic_rows`. No se documenta el numero de filas, la composicion exacta del dataset ni el uso de refinamiento por preferencias (RLHF/DPO), que no resulta aplicable a una tarea de clasificacion supervisada. Tampoco se describe en la informacion disponible ningun mecanismo de decodificacion especulativa ni atencion lineal.

## Capacidades

- Clasificacion binaria fila a fila: real frente a sintetica, en 38 tablas, con un AUC o precision agregada no detallada en la model card.
- Atribucion multiclase: identifica cual de los nueve generadores ocultos produjo cada fila sintetica.
- Ensamblado heterogeneo: combina redes neuronales, arboles impulsados con enmascaramiento y redes de valores simples para reducir correlacion de errores.
- Ponderacion por mezcla de generadores estimada en cada tabla de test.
- Serializacion autodescriptiva: cada fichero de pesos incluye escalador, tamanos de capa, nombres de features, grupos de features y nombres de clase desde el modulo `mlpf` del codigo del autor.
- Sin capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes, multilingue ni etiquetas think: el modelo es exclusivamente tabular.
- Reproducibilidad parcial: se publica el CSV final con SHA256 verificable (`de32006bb4742529872829ddf2ee4a11288aa2e89bf40f16346497517e0a2447`).

## Casos de uso

- Deteccion de datos sinteticos en pipelines de privacidad: evaluar si tablas liberadas por un departamento contienen filas generadas por modelos sinteticos antes de publicarlas, reentrenando el pipeline sobre las tablas internas.
- Auditoria de calidad de datasets: medir la proporcion de filas reales frente a sinteticas en un conjunto de datos antes de usarlo para entrenar un modelo predictivo o reportar metrics de negocio.
- Atribucion de generador en entornos de benchmark: dado un dataset mixto con varios generadores conocidos, identificar que proveedor o metodo produjo cada grupo de filas sinteticas.
- Baselines para competiciones de evaluacion de datos tabulares: usar la arquitectura y el blend como referencia reproducible para comparar nuevos detectores.
- Control de fraude o anomalias en registros tabulares: aprovechar las redes de valores y los arboles impulsados como parte de un sistema de deteccion de filas inconsistentes, sustituyendo el entrenamiento por el del dominio propio.
- Investigacion en modelos de densidad tabular: las salidas almacenadas de 895 modelos permiten estudiar correlacion de errores y tecnicas de stacking sin coste de reentrenamiento.
- Validacion de privacidad en entornos de datos sinteticos: estimar la mezcla de generadores en un dataset compartido antes de aceptarlo como sustituto de datos reales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Public leaderboard (Dal Tabular Turing Test, Kaggle) | 0,987 |
| Private leaderboard | No disponible |
| Resultados por tabla | No disponibles |
| Comparativa con otros equipos | No disponible |

La model card solo reporta la puntuacion publica del leaderboard para la submission `sub_v27i.csv`. No se publican metricas desglosadas por tabla, matrices de confusion ni comparativas con modelos externos.

## Requisitos de hardware

- Inferencia: no aplicable en el sentido habitual, dado que los pesos se cargan con `torch.load` y el codigo de inferencia reside en un repositorio externo al que la model card no enlaza de forma explicita.
- Almacenamiento: 3,5 GB para el snapshot completo (0,43 GB de salidas y 3,1 GB de pesos de 116 redes).
- Memoria RAM: no disponible; hay que tener en cuenta los 895 ficheros de salidas y los pickles de los 116 modelos, por lo que puede requerirse mas memoria que la implicada por el fichero final `sub_v27i.csv`.
- GPU: no disponible. Los modelos son clasificadores tabulares pequenos; la model card no especifica recomendaciones de GPU (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo.
- Opciones de despliegue: carga directa con `huggingface_hub.snapshot_download` y `pandas.read_pickle` para las salidas; los pesos se cargan con `torch.load(..., weights_only=False)` y requieren el modulo `mlpf` del codigo del autor en el PYTHONPATH. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Hrishikesh332/tabular_turing_final_model` | Ensemble tabular (NN + arboles impulsados + redes de valores) | No disponible | No aplica | 0,987 en leaderboard publico de la tarea | No disponible (aplican reglas de competicion) | Ficheros en Hugging Face; codigo separado |
| `Hrishikesh332/tabular_turing_synthetic_rows` | Dataset auxiliar de filas sinteticas | No aplica | No aplica | No aplica | No disponible | Hugging Face |
| Otros modelos tabulares de la competicion | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion publica sobre los modelos de otros equipos en esta competicion ni de alternativas directamente comparables documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Ajuste especifico a la competicion: el modelo esta entrenado sobre las 38 tablas del Dal Tabular Turing Test y no transfiere a otras tablas sin reejecutar el pipeline completo, que no se publica en este repositorio.
- Sin datos externos: el autor indica explicitamente que solo se usaron los ficheros de la competicion, lo que limita la generalizacion fuera del dominio.
- Riesgo de alucinacion no aplica (clasificador), pero si el riesgo de sobreajuste a los generadores concretos del test; las predicciones fuera de la distribucion de esas tablas no estan validadas.
- Carga insegura de pesos: los pesos y las salidas son pickles de Python; deben cargarse solo desde fuentes de confianza, ya que la deserializacion ejecuta codigo.
- Dependencia de codigo externo: los ficheros de pesos requieren el modulo `mlpf` en el PYTHONPATH; sin el codigo, no se pueden reconstruir las inferencias de las 116 redes con pesos guardados.
- Licencia no disponible: los metadatos no indican licencia y la model card remite a las reglas de la competicion, por lo que el uso comercial no esta garantizado y conviene revisar los terminos de Kaggle antes de cualquier explotacion.
- Cobertura incompleta de pesos: solo 116 de aproximadamente 500 entrenamientos guardan pesos; los demas solo existen como salidas, lo que impide reproducir el blend completo solo con este repositorio.
- Sesgos: no se documentan sesgos conocidos ni analisis de equidad; en conjuntos tabulares sensibles puede heredar sesgos de las tablas de la competicion.
- Idiomas y contexto no aplican; la model card no detalla el tratamiento de caracteristicas de alta cardinalidad ni de valores ausentes fuera de las tablas originales.

## Enlaces

- Hugging Face: https://huggingface.co/Hrishikesh332/tabular_turing_final_model
- Dataset auxiliar de filas sinteticas: https://huggingface.co/datasets/Hrishikesh332/tabular_turing_synthetic_rows
- Dal Tabular Turing Test (Kaggle): no disponible el enlace directo en la informacion proporcionada
- Repositorio de codigo del autor (modulo `mlpf`): no disponible el enlace en la informacion proporcionada
- Paper tecnico: no disponible
