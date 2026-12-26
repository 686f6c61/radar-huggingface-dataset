# asymmetricOps/ksa-gdl-meshgraphnet-reservoir

## Resumen

`ksa-gdl-meshgraphnet-reservoir` es un modelo de aprendizaje geométrico profundo (Geometric Deep Learning) desarrollado por el usuario de Hugging Face `asymmetricOps`. Se trata de un surrogate basado en MeshGraphNet, una arquitectura de red neuronal de grafos (GNN), que predice la evolución de presión y saturación en simulaciones bifásicas (petróleo-agua) de waterflood sobre mallas Voronoi 2D no estructuradas con fallas. El problema que resuelve es la sustitución del simulador de volúmenes finitos por un modelo aproximado que permite hacer rollouts autorregresivos mucho más rápido que la simulación numérica completa.

El modelo se publica en tres variantes: `cnn_ref` (U-Net sobre una rasterización 112x64 de la malla, 1,27 M de parámetros), `mgn_fault` (MeshGraphNet con aristas que codifican geometría de flujo sensible a fallas, 1,89 M de parámetros) y `mgn_fault_wells` (la anterior más aristas de largo alcance entre celdas de pozo y todo el bloque, 3,11 M de parámetros). Los datos de entrenamiento son sintéticos: la permeabilidad y porosidad provienen del modelo público SPE10 model 2, y los estados de flujo, pozos, calendarios, mallas y fallas se generan con el simulador de volúmenes finitos incluido en `train.py`. El conjunto tiene 306 trayectorias de entrenamiento, 34 de validación y 68 de test, con una media de 1.276 celdas de malla y 60 pasos por trayectoria.

Es relevante ahora porque demuestra un enfoque de surrogate con GNN que incorpora explícitamente la física de transmisibilidad y las fallas en la geometría de las aristas, algo poco común en modelos publicados abiertamente para simulación de yacimientos, y lo hace con pesos en safetensors y licencia Apache-2.0. El repositorio ocupa 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MeshGraphNet (red neuronal de grafos) en variantes mgn_fault y mgn_fault_wells; U-Net de referencia (cnn_ref) |
| Parametros totales | 1.887.490 (mgn_fault); 3.109.122 (mgn_fault_wells); 1.275.490 (cnn_ref) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de grafos; 60 pasos por trayectoria, 1.276 celdas de malla de media) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`<variant>/model.safetensors`) con argumentos de constructor en `<variant>/config.json` |

## Arquitectura y entrenamiento

Las variantes principales son MeshGraphNet, una GNN de paso de mensajes sobre grafos de malla. En `mgn_fault`, las aristas del grafo llevan geometría de flujo consciente de fallas: logaritmo de la transmisibilidad de dos puntos (media armónica de permeabilidad por cara/distancia por multiplicador de falla), log10 del multiplicador de falla, indicador de cruce de falla y longitud de cara, además de desplazamiento y distancia. En `mgn_fault_wells` se añaden aristas de largo alcance entre cada celda de pozo y todas las celdas de la malla de cada bloque, agregadas por media con un MLP de aristas separado, de modo que la respuesta elíptica de presión a los controles de pozo alcanza todo el campo en un solo salto.

El entrenamiento se realizó sobre datos sintéticos generados por el simulador de volúmenes finitos en `train.py`: flujo bifásico incompresible en 2D areal, sin gravedad ni capilaridad, con TPFA ponderado por movilidad y transporte upwind explícito. La partición es por capa geológica de SPE10 model 2 (layer % 5 == 2 a test, layer % 5 == 4 a validación, resto a entrenamiento), con mallas, pozos, fallas y calendarios aleatorios independientes por capa. La selección del modelo se hizo por puntuación de rollout en validación a k=25. Se entrenó en una Tesla T4 con un tiempo de pared de 9.347 s y semilla 20261124.

## Capacidades

- Predicción autorregresiva de campos de presión y saturación de agua en mallas Voronoi 2D no estructuradas.
- Rollout multi-paso desde un estado del simulador (evaluado desde el paso 10, hasta 50 pasos).
- Manejo de geometría de fallas mediante multiplicadores de transmisibilidad en las aristas del grafo.
- Manejo de controles de pozo con aristas de largo alcance en la variante `mgn_fault_wells`.
- Métricas de evaluación área-ponderadas: error L2 relativo de presión sobre 3.000 psi, error L2 relativo de saturación sobre Swc=0,2, error L2 relativo de cambio de presión y RMSE ponderado por área.
- No es un modelo de lenguaje: no tiene generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Prototipado de surrogates de yacimiento: usar `mgn_fault_wells` para evaluar rápidamente el efecto de distintas configuraciones de pozos sobre la respuesta de presión, aprovechando las aristas de largo alcance que propagan el efecto de los controles por todo el campo.
- Optimización de calendarios de inyección: ejecutar rollouts autorregresivos de hasta 50 pasos sobre mallas sintéticas con fallas para comparar escenarios de waterflood sin ejecutar el simulador completo en cada iteración.
- Investigación en GDL aplicada a física de fluidos: emplear `mgn_fault` como punto de partida para estudiar cómo la codificación de transmisibilidad y multiplicadores de falla en las aristas afecta el error de rollout frente a un U-Net rasterizado (`cnn_ref`).
- Benchmark de métodos de surrogate: usar las métricas publicadas (rel_l2_p, rel_l2_s, rel_l2_dp, RMSE) y las particiones por capa de SPE10 como referencia reproducible para comparar nuevos modelos de grafos.
- Generación de datos de entrenamiento aumentados: la variante `cnn_ref` sirve como comparador no gráfico para validar que las mejoras atribuidas a las aristas de falla y de pozo no se deben a la arquitectura de agregación.
- Validación de pipelines de simulación: usar las trayectorias sintéticas y el simulador en `train.py` para comprobar la coherencia de implementaciones propias de TPFA y transporte upwind antes de escalar a modelos 3D.

## Benchmarks y rendimiento

Resultados de rollout autorregresivo desde el paso 10 (media sobre trayectorias de test):

| Modelo | Tipo | Parámetros | k=10 p / s | k=50 p / s | RMSE p@50 (psi) | RMSE Sw@50 |
|---|---|---|---|---|---|---|
| persistence | trivial (estado sin cambios) | 0 | 0,0814 / 0,3250 | 0,1739 / 0,5750 | 453,9 | 0,1648 |
| predict_train_mean | trivial (campo medio de train por paso) | 0 | 0,6140 / 0,8321 | 0,6340 / 0,7404 | 1.679,6 | 0,2031 |
| cnn_ref | referencia (CNN no gráfica sobre malla rasterizada) | 1.275.490 | 0,0774 / 0,1803 | 0,1541 / 0,2993 | 435,1 | 0,0782 |
| mgn_fault | novedoso | 1.887.490 | 0,0811 / 0,1959 | 0,1701 / 0,3904 | 447,1 | 0,1037 |
| mgn_fault_wells | novedoso | 3.109.122 | 0,0788 / 0,2132 | 0,1634 / 0,3576 | 431,1 | 0,0922 |

`p` es el error L2 relativo de presión y `s` el error L2 relativo de saturación de agua. `mgn_fault_wells` obtiene el mejor RMSE de presión a 50 pasos (431,1 psi) y la mejor presión relativa a k=50 entre los modelos de grafos, mientras que `cnn_ref` mantiene el mejor error de saturación. Las métricas miden la concordancia con el simulador interno sobre capas retenidas de SPE10, no el rendimiento en campo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,3-3,1 M de parámetros y grafos de ~1.276 nodos, el cuello de botella es la memoria del grafo y no el peso del modelo, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se indica ninguna en la model card; el entrenamiento se realizó en una Tesla T4.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: carga directa de `<variant>/model.safetensors` con la función `build_model(config)` de `train.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de grafos).
- Latencia y throughput: no disponibles; solo se publica el tiempo de entrenamiento (9.347 s en Tesla T4).

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Error p@50 | Error s@50 | Licencia |
|---|---|---|---|---|---|
| cnn_ref | 1.275.490 | U-Net sobre raster 112x64 con máscara de falla | 0,1541 | 0,2993 | Apache-2.0 (mismo repo) |
| mgn_fault | 1.887.490 | MeshGraphNet con aristas de falla | 0,1701 | 0,3904 | Apache-2.0 (mismo repo) |
| mgn_fault_wells | 3.109.122 | MeshGraphNet con aristas de falla y de pozo | 0,1634 | 0,3576 | Apache-2.0 (mismo repo) |
| persistence | 0 | línea base trivial | 0,1739 | 0,5750 | Apache-2.0 (mismo repo) |

No se dispone de comparación con modelos externos de surrogate para simulación de yacimientos en la información proporcionada.

## Limitaciones y advertencias

- Los datos son sintéticos (simulados): permeabilidad y porosidad provienen de SPE10 model 2, pero estados de flujo, pozos, calendarios, mallas y fallas se generan con el simulador interno de `train.py`. Las métricas no representan rendimiento en campo.
- Modelo 2D areal e incompresible, sin gravedad ni capilaridad; el transporte es upwind explícito y la transmisibilidad es TPFA ponderada por movilidad.
- Las fallas son segmentos de línea sintéticos con multiplicadores de transmisibilidad; SPE10 en sí no contiene fallas.
- La presión es cuasi-estática (elíptica), de modo que los errores de presión miden la resolución global del surrogate y no la difusión transitoria.
- Condiciones de los datos de terceros: SPE10 se usa como benchmark de investigación y no se redistribuye en bruto; no consta texto de licencia publicado en el sitio de SPE.
- El modelo no es un modelo de lenguaje y no tiene capacidades de texto, agentes ni multilingüismo.
- En las variantes de grafos, el error de saturación a 50 pasos es superior al de la referencia CNN; conviene tenerlo en cuenta si el objetivo principal es la saturación.

## Enlaces

- [Hugging Face: asymmetricOps/ksa-gdl-meshgraphnet-reservoir](https://huggingface.co/asymmetricOps/ksa-gdl-meshgraphnet-reservoir)
- [SPE10 model 2 (por_perm_case2a.zip)](https://www.spe.org/web/csp/datasets/por_perm_case2a.zip)
- [SPE Comparative Solution Project: set02](https://www.spe.org/web/csp/datasets/set02.htm)
