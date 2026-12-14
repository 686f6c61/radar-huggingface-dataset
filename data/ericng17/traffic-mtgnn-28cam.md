# ericng17/traffic-mtgnn-28cam

## Resumen

MTGNN (Multivariate Time Series Forecasting with Graph Neural Networks) aplicado a prediccion de trafico urbano sobre 28 camaras de Ciudad Ho Chi Minh (HCMC). Se trata de un repositorio de experimento publicado por el usuario `ericng17`, no de un modelo fundacional ni de un LLM: es un checkpoint PyTorch de un modelo de series temporales con 749.248 parametros que aprende una estructura de grafo dirigida entre camaras y predice la presencia media de vehiculos en cada ROI.

El modelo se enmarca en una tesis que compara MTGNN contra STGCN, DCRNN, GraphWaveNet y DSTFGCN sobre un dataset congelado y splits cronologicos identicos. El backbone procede del codigo original de Wu et al. (KDD 2020, commit `f811746`) con licencia MIT, y las adaptaciones incluyen cuatro objetivos de conteo por minuto, buffers seguros para dispositivo y evaluacion determinista con top-k.

Es relevante como referencia reproducible para quien trabaje en forecasting multivariante con grafos aprendidos: documenta el pipeline completo (dataset ID, preflight de CUDA, checkpoints por epoca, evaluacion congelada best) y explicita que no se presume ventaja de calidad sobre los modelos comparados. No soporta texto, codigo ni vision: su unico dominio es la prediccion numerica de series temporales de trafico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MTGNN (graph neural network + convoluciones temporales dilatadas, grafo aprendido) |
| Parametros totales | 749.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 60 pasos de entrada (ventana de 60 minutos) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en FP32) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | no disponible en el repo; backbone original MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`/`.pth`); safetensors no disponible |

## Arquitectura y entrenamiento

MTGNN combina un modulo de aprendizaje de grafo (graph learning layer) que infiere dependencias dirigidas entre nodos a partir de embeddings de las camaras, con capas de convolucion temporal dilatada y convolucion sobre grafo (graph convolution) para capturar dependencias espaciotemporales. En esta ejecucion el grafo es aprendido, no fijo: el grafo kNN4 de 64 aristas se conserva solo como procedencia del cohorte y no se usa en la convolucion. Existe una configuracion de grafo fijo separada para ablacion.

Datos de entrenamiento: 39.650 pasos de un minuto, 28 camaras, cuatro grupos de vehiculos. Entrada de 60 puntos de un minuto y salida de 60 puntos futuros; el objetivo es la presencia media de vehiculos en ROI (no flujo de cruce). Solo se puntuan observaciones elegibles originales; las etiquetas faltantes se enmascaran y los ceros reales se conservan. Dataset ID `3ff01b6a916b9243ece0cff19eb44fac5b47626fa442a846bc3e8bf23cd0a081`. Entrenamiento: semilla 42, batch 32, FP32, optimizador Adam, maximo 100 epocas, paciencia 15; la seleccion del mejor checkpoint usa MAE total de vehiculos en validacion a horizontes 15/30/60. Test de 4.143 ventanas evaluado una sola vez tras la seleccion. Se conserva el ruido top-k original del backbone.

## Capacidades

- Prediccion multivariante de series temporales: 28 series simultaneas (una por camara) con horizonte de 60 minutos.
- Aprendizaje de estructura de grafo entre nodos (dependencias espaciales entre camaras) sin grafo predefinido.
- Forecasting multi-horizonte: evaluacion especifica a 15, 30 y 60 minutos.
- Manejo de etiquetas faltantes mediante mascara y conservacion de ceros reales.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no es un modelo linguistico).

## Casos de uso

- Prediccion de ocupacion de carril por camara: el modelo entrega la presencia media de vehiculos en ROI a 15, 30 y 60 minutos, util para paneles de gestion de trafico en tiempo casi real con actualizacion cada minuto.
- Planificacion de semaforos adaptativos: la prediccion a 15 minutos por interseccion permite ajustar ciclos antes de que se forme la congestion, usando las 28 series como entrada del controlador.
- Deteccion de anomalias en la red de camaras: comparar la prediccion con la observacion real y marcar desviaciones persistentes como posibles incidentes, obras o fallos de sensor.
- Investigacion comparativa de modelos de trafico: sirve como baseline reproducible del cohorte (STGCN, DCRNN, GraphWaveNet, DSTFGCN) con dataset y splits congelados, facilitando replicas y ablaciones.
- Analisis de dependencias entre camaras: el grafo aprendido y sus diagnosticos permiten identificar corredores con influencia mutua, util para priorizar inversiones o estudios de propagacion de congestion.
- Prototipado en entornos con GPU limitada: con 749.248 parametros y FP32, el modelo cabe en cualquier GPU consumer y permite iterar rapido en pipelines de experimentacion antes de escalar a modelos mayores.
- Docencia y validacion de metodologia: el pipeline documenta preflight de CUDA, smoke test, backup verificado por hash y evaluacion unica, lo que lo hace util como ejemplo de flujo experimental riguroso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas finales se publican solo tras completar el entrenamiento y la evaluacion congelada best; no se proporcionan cifras de MAE ni comparaciones numericas con STGCN, DCRNN, GraphWaveNet o DSTFGCN.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano del modelo (749.248 parametros, ~3 MB de pesos) mas buffers de activacion para lotes de 60 pasos y 28 nodos; el repositorio ocupa 0,4 GB por checkpoints y logs.
- GPU recomendadas: cualquier GPU con CUDA, incluida una GTX 1650 o superior; el entrenamiento se ejecuto en un Pod con preflight de CUDA verificado.
- Cabe en GPU consumer: si, en practicamente todas las GPU NVIDIA modernas e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El codigo de referencia esta en `github.com/nnzhan/MTGNN`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Enfoque de grafo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTGNN (este repo) | 749.248 | 60 pasos | Grafo aprendido + fijo (ablacion) | no disponible (backbone MIT) | Hugging Face, 0 descargas |
| STGCN | no disponible | mismo dataset congelado | Grafo fijo | no disponible | cohorte de la tesis |
| DCRNN | no disponible | mismo dataset congelado | Grafo fijo con difusion | no disponible | cohorte de la tesis |
| GraphWaveNet | no disponible | mismo dataset congelado | Grafo aprendido adaptativo | no disponible | cohorte de la tesis |
| DSTFGCN | no disponible | mismo dataset congelado | Grafo dinamico | no disponible | cohorte de la tesis |

No se dispone de cifras de rendimiento comparadas en la informacion proporcionada; la model card declara explicitamente que no se presume ventaja de calidad sobre los demas modelos.

## Limitaciones y advertencias

- Modelo especifico de dominio: solo predice presencia media de vehiculos en ROI sobre 28 camaras de HCMC; no generaliza a otras ciudades ni a flujo de cruce sin reentrenamiento.
- Sin metricas publicadas: no hay resultados de test ni comparaciones numericas, por lo que no puede evaluarse su calidad frente a alternativas.
- Licencia del repositorio no declarada: la licencia MIT del backbone original se preserva en el paquete preparado, pero la del modelo y sus pesos derivados no se especifica; verificar antes de uso comercial.
- Riesgo de sobreajuste al dataset congelado: el split cronologico y la seleccion por validacion a horizontes 15/30/60 son especificos de esta tarea de tesis.
- Sin soporte linguistico ni multimodal: no puede usarse para texto, codigo, vision ni audio.
- Dependencia de la calidad de las etiquetas: el enmascaramiento de faltantes y la conservacion de ceros reales condicionan el rendimiento; datos de sensores ruidosos degradaran las predicciones.
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad.
- El grafo kNN4 de 64 aristas no se usa en la convolucion de esta ejecucion; quien espere el grafo fijo debe usar la configuracion de ablacion.

## Enlaces

- Hugging Face: https://huggingface.co/ericng17/traffic-mtgnn-28cam
- Paper de referencia (Wu et al., KDD 2020): https://arxiv.org/abs/2005.11650
- Codigo original del autor: https://github.com/nnzhan/MTGNN (commit `f811746fa7022ebf336f9ecd2434af5f365ecbf6`)
- Paquete preparado: `prepared/mtgnn-learned-seed42-v1` (dentro del repo)
- Puntero de recuperacion de checkpoint: `runs/mtgnn-learned-seed42-v1/latest.json`
- Checkpoints por epoca: `runs/mtgnn-learned-seed42-v1/checkpoints`
- Pesos finales, logs, metricas de test y diagnosticos de grafo: `runs/mtgnn-learned-seed42-v1/final`
