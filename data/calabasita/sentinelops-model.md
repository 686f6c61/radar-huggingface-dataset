# calabasita/sentinelops-model

## Resumen

SentinelOps AI (v3) es un modelo de deteccion de anomalias y toma de decisiones publicado por el usuario calabasita en Hugging Face. No es un modelo de lenguaje: combina un detector no supervisado basado en Isolation Forest y PCA con un bandit contextual LinUCB que selecciona acciones de auto-remediacion sobre APIs. El objetivo es doble: identificar trafico anomalo (por ejemplo, ataques DDoS) y decidir la respuesta operativa de forma autonoma.

El repositorio se publica bajo la libreria scikit-learn con pesos en formato joblib, ocupa 0,0 GB y fue creado el 18 de diciembre de 2026. La model card reporta metricas sobre un conjunto de test de 500 muestras: precision de 0,9091, recall de 1,0 y F1 de 0,9524, con una tasa de falsos positivos de 0,002 sobre trafico legitimo. El entrenamiento se realizo con datos sinteticos y etiquetas empleadas solo para validacion, no para ajustar el Isolation Forest.

Su relevancia actual es limitada pero concreta: sirve como ejemplo reproducible de un pipeline de MLOps que une deteccion no supervisada con reinforcement learning para operaciones de infraestructura. No dispone de benchmarks publicos frente a otros modelos, ni de licencia o idiomas declarados, y su uso en produccion exigiria validacion con datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Isolation Forest + PCA (deteccion de anomalias) y LinUCB (bandit contextual) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en joblib, sin cuantizacion declarada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | joblib (scikit-learn) |

## Arquitectura y entrenamiento

El componente de deteccion es un Isolation Forest con 293 estimadores, `contamination` de 0,02108 y `max_samples` de 0,9787, hiperparametros optimizados con Optuna mediante validacion cruzada de 3 folds sobre F1. Se acompaña de PCA como paso de reduccion de dimensionalidad. El componente de decision es un bandit contextual LinUCB que aprende que accion de auto-remediacion aplicar en funcion del contexto, con un warm-start de reinforcement learning que reporta una recompensa acumulada de 1860,5.

El entrenamiento se realizo sobre 2000 muestras sinteticas y se evaluo sobre 500 muestras de test. Las etiquetas (`ddos` como ataque; `normal` y `black_friday` como trafico legitimo) se usaron unicamente para seleccionar y validar el modelo, nunca para ajustar el Isolation Forest, que permanece no supervisado. No se documentan tecnicas de RLHF, DPO ni entrenamiento adicional.

## Capacidades

- Deteccion no supervisada de anomalias en trafico de API mediante Isolation Forest y PCA.
- Clasificacion binaria implicita entre trafico legitimo y ataques (tipo DDoS) a partir de umbrales de anomalia.
- Seleccion adaptativa de acciones de auto-remediacion mediante un bandit contextual LinUCB.
- Aprendizaje por refuerzo con warm-start y recompensa acumulada reportada.
- Integracion en pipelines de MLOps por su serializacion en joblib y uso de scikit-learn.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes conversacionales.

## Casos de uso

- Deteccion de ataques DDoS en APIs: el Isolation Forest puntua cada peticion o lote de peticiones como anomalia y, con la `contamination` ajustada a 0,021, marca solo alrededor del 2% del trafico como sospechoso.
- Auto-remediacion de microservicios: el bandit LinUCB selecciona acciones como limitar tasa, aislar instancias o escalar, aprendiendo de la recompensa obtenida en cada incidente.
- Filtrado de trafico en Black Friday: la model card distingue `black_friday` como trafico legitimo, de modo que el modelo puede evitar falsos positivos en picos estacionales.
- Monitorizacion de flujos de autenticacion o pagos: la combinacion de PCA e Isolation Forest reduce dimensionalidad y detecta desviaciones en patrones de acceso sin requerir etiquetas.
- Control de acceso adaptativo en gateways: el bandit contextual puede decidir el nivel de challenge o bloqueo segun el contexto de la peticion.
- Prototipo de investigacion en MLOps: sirve como baseline reproducible para comparar tecnicas de deteccion no supervisada y bandits en tareas de operaciones.
- Validacion de pipelines de seguridad: sus metricas de precision, recall y F1 permiten comprobar el comportamiento de un sistema de alertas antes de desplegarlo.

## Benchmarks y rendimiento

La model card proporciona metricas sobre un conjunto de test de 500 muestras. No se comparan con modelos externos.

| Metrica | Valor |
|---|---|
| Precision | 0,9091 |
| Recall | 1,0 |
| F1 | 0,9524 |
| Tasa de falsos positivos (trafico legitimo marcado) | 0,002 |
| Silhouette (no supervisado, complementario) | 0,7874 |
| Davies-Bouldin (no supervisado, complementario) | 0,4128 |
| Recompensa acumulada en warm-start de RL | 1860,5 |
| F1 del modelo champion sobre el mismo test | 0,9 |
| Muestras de entrenamiento / test | 2000 / 500 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo de scikit-learn en joblib, la inferencia se ejecuta en CPU y el consumo dependera del numero de arboles y de la dimensionalidad de entrada.
- GPU recomendadas: no aplica; el modelo no requiere aceleracion por GPU.
- Ejecucion en hardware de consumo: si, en CPU convencional; la memoria necesaria no esta cuantificada en la informacion disponible.
- Opciones de despliegue: carga directa con `joblib.load` en Python y servicio mediante FastAPI, Flask o un job de scikit-learn; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables identificados en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SentinelOps AI v3 | no disponible | no disponible | F1 0,9524 en test sintetico | no disponible | Hugging Face, 0 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos; el rendimiento sobre trafico real de produccion no esta validado.
- La licencia no esta declarada, por lo que el uso comercial queda en un limbo legal hasta que el autor la especifique.
- No se documentan sesgos, pero el conjunto sintetico puede no representar la distribucion real de trafico ni sus clases.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion de anomalias.
- El repo ocupa 0,0 GB y registra 0 descargas, lo que sugiere que los artefactos pueden no estar completos o publicados; conviene comprobarlo antes de depender de el.
- No se documentan idiomas, contexto ni parametros, porque no es un modelo de lenguaje.
- Las etiquetas se usaron para validar, pero el conjunto de test es pequeno (500 muestras), lo que limita la robustez estadistica de las metricas.
- La recompensa acumulada del bandit (1860,5) no se contextualiza con una linea base, por lo que no permite evaluar su mejora real.

## Enlaces

- Hugging Face: https://huggingface.co/calabasita/sentinelops-model
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
