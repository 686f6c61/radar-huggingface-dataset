# asymmetricOps/ksa-gdl-tgat-pipeline-anomaly

## Resumen

`ksa-gdl-tgat-pipeline-anomaly` es un modelo de deteccion y diagnostico de anomalias en procesos industriales desarrollado por `asymmetricOps`. Se compone de varios modelos de grafos temporales (TGAT, Temporal Graph Attention Network) entrenados sobre el benchmark Tennessee Eastman Process (TEP) para tres tareas: deteccion de fallos, diagnostico de los 21 modos de fallo del TEP y localizacion del nodo raiz de la causa.

El repositorio compara tres variantes novedosas (`dflow_tgat`, `lag_dflow_tgat` y `contrastive_dflow_tgat`) frente a dos controles (`lstm_nograph` y `fc_gat`) y un baseline estadistico (`zscore_threshold`). Todos los modelos son de tamano pequeno (entre 189 550 y 292 489 parametros) y trabajan con ventanas de 20 muestras (60 minutos a 3 minutos por muestra), por lo que son aptos para inferencia en tiempo real en hardware muy modesto.

Es relevante porque propone una formulacion de flujo en grafo (`dflow`) combinada con atencion temporal sobre grafos para monitorizacion de procesos, y porque publica pesos entrenados junto con el codigo de entrenamiento (`train.py`) y los resultados (`results.json`) bajo Apache-2.0. La advertencia principal es que todos los metricas provienen de datos simulados del TEP, no de planta real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Temporal Graph Attention Network (TGAT) con variantes de flujo en grafo (`dflow_tgat`, `lag_dflow_tgat`, `contrastive_dflow_tgat`); controles LSTM sin grafo y fully connected GAT |
| Parametros totales | 227 026 (variante `dflow_tgat`); 227 614 (`lag_dflow_tgat`); 292 489 (`lstm_nograph`); 189 550 (`fc_gat`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 20 muestras temporales (60 minutos a 3 min/muestra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico sobre series temporales, no de lenguaje) |
| Licencia | Apache-2.0 (los datos TEP mantienen sus propios terminos: cesion de dominio publico estilo CC0, Harvard Dataverse) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los modelos son redes de atencion sobre grafos temporales: construyen un grafo de relaciones entre variables y nodos del proceso (tag sensors y componentes) y aplican atencion temporal sobre ventanas de 20 pasos. La variante `dflow_tgat` introduce un mecanismo de flujo en grafo; `lag_dflow_tgat` anade retardos (lag) explícitos entre nodos y `contrastive_dflow_tgat` incorpora un objetivo contrastivo. Se incluyen dos controles: un LSTM sin estructura de grafo (`lstm_nograph`) y un `fc_gat` de capas densas sobre el grafo.

El entrenamiento usa la simulacion Tennessee Eastman Process de Rieth et al. (2017) del Harvard Dataverse (doi:10.7910/DVN/6C3JR1). Los splits se realizan por ejecucion de simulacion (`simulationRun`): 1-400 para entrenamiento, 401-500 para validacion y 1-100 de testing (simulaciones separadas) para test, cubriendo las 21 clases. En total 8400 ejecuciones de entrenamiento, 2100 de validacion y 2100 de test. El umbral de alarma por modelo se fija en el percentil 99 de la puntuacion sobre ventanas libres de fallo de validacion (tasa de falsas alarmas objetivo del 1%); el test no interviene en la seleccion. Semilla 20261123 con tres semillas por variante. Entrenamiento sobre una Tesla T4 con un tiempo de pared total de 20 632 s.

## Capacidades

- Deteccion de anomalias en series temporales multivariantes: clasifica ventanas de 20 muestras como normales o con fallo.
- Diagnostico de fallos: clasificacion en las 21 clases del TEP, con accuracies test en torno a 0.908-0.910.
- Localizacion de causa raiz: top-1 sobre el nodo raiz en torno a 0.995 (excluyendo los modos 3, 9 y 15).
- Estimacion del tiempo hasta deteccion (TTD): mediana de 18 minutos en `dflow_tgat` y `contrastive_dflow_tgat`, 21 minutos en el resto.
- Modelado de las relaciones entre variables mediante grafo, con variantes de lag y contrastivas.
- No ofrece capacidades de texto, vision, audio, tool calling ni agentes: es un modelo numerico puro para monitorizacion de procesos.
- Etiquetas `think`: no aplica.

## Casos de uso

- Monitorizacion en tiempo real de una planta química o de proceso continuo: las ventanas de 20 muestras a 3 min/muestra (60 min de contexto) permiten al modelo emitir una alerta con mediana de 18-21 minutos desde el inicio del fallo, integrándose en un SCADA via una cola de ventanas deslizantes.
- Diagnostico automatizado de fallos en operacion: la salida de 21 clases puede alimentar un panel de operador que indique el tipo de fallo probable y su gravedad, usando la accuracy de 0.910 publicada como referencia para priorizar alarmas.
- Localizacion de causa raiz para mantenimiento predictivo: el top-1 de 0.995 en la identificacion del nodo raiz (excluyendo los modos 3, 9 y 15) permite dirigir la inspeccion al sensor o equipo con mayor probabilidad de origen.
- Deteccion de desviaciones con control de falsas alarmas: el umbral calibrado en el percentil 99 de validacion mantiene una FAR test de 0.008-0.011, util en entornos donde una alarma innecesaria desencadena paradas costosas.
- Prototipado de algoritmos de graph deep learning en investigacion: el repositorio publica `train.py`, `results.json` y pesos safetensors de cinco variantes y un baseline, lo que permite reproducir y comparar TGAT frente a LSTM y fully connected GAT.
- Integracion en pipelines de deteccion de anomalias en CIs de datos simulados: al ser modelos de menos de 300 000 parametros, se pueden ejecutar en CPU o en GPU de bajo consumo para validar metodologias sobre el TEP antes de pasar a datos de planta.
- Referencia para benchmarking de anomalias industriales: las metricas publicadas (F1 de deteccion 0.949-0.953, FDR medio 0.983-0.985, accuracy 21 clases 0.908-0.917) sirven como linea base al comparar nuevas variantes sobre TEP.

## Benchmarks y rendimiento

Resultados de test (semilla 20261123, pesos subidos):

| Modelo | Rol | Parametros | Det F1 | FAR | FDR medio (excl. 3, 9, 15) | TTD mediana (min) | Acc 21 clases | Diag acc (excl. 3, 9, 15) | Loc top-1 (excl. 3, 9, 15) | Entrenamiento (s) |
|---|---|---|---|---|---|---|---|---|---|---|
| `lstm_nograph` | referencia | 292 489 | 0.953 | 0.011 | 0.983 | 21 | 0.917 | 0.987 | 0.995 | 261 |
| `fc_gat` | control | 189 550 | 0.949 | 0.008 | 0.984 | 21 | 0.908 | 0.990 | 0.995 | 2749 |
| `dflow_tgat` | novedad | 227 026 | 0.950 | 0.009 | 0.985 | 18 | 0.910 | 0.991 | 0.995 | 3336 |
| `lag_dflow_tgat` | novedad | 227 614 | 0.949 | 0.008 | 0.984 | 21 | 0.908 | 0.990 | 0.995 | 5208 |
| `contrastive_dflow_tgat` | novedad | 227 026 | 0.950 | 0.009 | 0.985 | 18 | 0.910 | 0.991 | 0.995 | 5231 |
| `zscore_threshold` | baseline | 0 | 0.754 | 0.004 | 0.710 | 48 | n/a | n/a | n/a | 0 |

Lineas base triviales: siempre-alarma F1 0.895 (FAR 1.0); accuracy de clase mayoritaria 0.190; top-1 del nodo raiz a priori 0.417 (excl. 3, 9, 15).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inference en cualquiera de las variantes (menos de 300 000 parametros en fp32); no se publican cifras de VRAM.
- GPU recomendadas: la referencia de entrenamiento es una Tesla T4 (20 632 s de tiempo de pared total); cualquier GPU consumer moderna es suficiente y el modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier GPU, incluso integradas y en CPU.
- Opciones de despliegue: el repo publica `train.py` y pesos safetensors; no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explicita; por tamano de modelo y ventana de 20 pasos, la inferencia es trivial comparada con el coste de adquisicion de datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Det F1 | Acc 21 clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dflow_tgat` (este repo) | 227 026 | Ventana 20 muestras (60 min) | 0.950 | 0.910 | Apache-2.0 | Hugging Face |
| `lstm_nograph` (mismo repo) | 292 489 | Ventana 20 muestras (60 min) | 0.953 | 0.917 | Apache-2.0 | Hugging Face |
| `fc_gat` (mismo repo) | 189 550 | Ventana 20 muestras (60 min) | 0.949 | 0.908 | Apache-2.0 | Hugging Face |
| `zscore_threshold` (baseline) | 0 | Ventana 20 muestras | 0.754 | no disponible | Apache-2.0 | Repo |

No se dispone en la informacion proporcionada de otros modelos de terceros sobre el mismo benchmark para comparar; no disponible.

## Limitaciones y advertencias

- Los datos son simulados (`synthetic: true`): todas las metricas provienen del simulador TEP y no reflejan rendimiento en planta real.
- Los modos de fallo 3, 9 y 15 quedan excluidos de las metricas de FDR, diagnostico y localizacion; el rendimiento en esos modos no esta respaldado por los numeros publicados.
- No es un modelo de lenguaje: no soporta texto, vision, tool calling, agentes ni idiomas; no existe pipeline de Hugging Face asignado.
- Riesgo de sobreajuste al TEP: los resultados (accuracies en torno a 0.91 y localizacion 0.995) se obtienen sobre las mismas simulaciones de referencia; la transferencia a otros procesos no esta validada.
- Licencia Apache-2.0 para codigo y pesos, pero los datos TEP conservan sus propios terminos (cesion de dominio publico estilo CC0 de Harvard Dataverse), por lo que cualquier uso debe citar a Rieth, Amsel, Tran & Cook (2017).
- No hay informacion sobre calibracion del umbral en entornos con deriva (drift) ni sobre sesgo por sensores; el umbral se selecciona con ventanas sin fallo de validacion (percentil 99).
- El diagnostico no diferencia clases entre distintos fallos similares mas alla de la accuracy de 0.910 publicada; no hay matrices de confusion disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/asymmetricOps/ksa-gdl-tgat-pipeline-anomaly
- Dataset TEP (Rieth et al. 2017): https://doi.org/10.7910/DVN/6C3JR1 (doi:10.7910/DVN/6C3JR1)
