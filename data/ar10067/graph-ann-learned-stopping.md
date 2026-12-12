# ar10067/graph-ann-learned-stopping

## Resumen

`graph-ann-learned-stopping` es una coleccion de modelos ligeros que deciden cuando detener una busqueda aproximada de vecinos mas cercanos (ANN) sobre grafos, como HNSW, Vamana o NSG. Lo desarrolla el usuario ar10067 como proyecto de curso para NYU CS-GY 6913, replicando y extendiendo el trabajo de Li et al. (SIGMOD 2020) sobre terminacion temprana adaptativa aprendida. En lugar de fijar un presupuesto de evaluaciones de distancia, el modelo lee 24 caracteristicas del estado de la busqueda en cada checkpoint (cada 128 evaluaciones) y predice cuantos vecinos verdaderos del top-100 se encontraran en las proximas 128 y 512 evaluaciones.

El componente principal es un MLP de 1.362 parametros (24 → 32 → 16 → 2) destilado de un transformer de 534.658 parametros, que a su vez se entrena sobre trazas instrumentadas de SIFT1M con k = 100. La relevancia practica es que reduce entre un 12 y un 14 por ciento las evaluaciones de distancia a recall 0,95 y entre un 21 y un 23 por ciento a recall 0,99 frente a un presupuesto fijo, con un coste de inferencia de aproximadamente 1 microsegundo por llamada en C++.

No es un modelo de lenguaje: es un componente de sistema de recuperacion vectorial, pensado para integrarse en el bucle de busqueda de un motor ANN. La licencia MIT y el formato compacto (6 KB el MLP, 2 MB el transformer) facilitan su insercion en produccion sin dependencias pesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (24 → 32 → 16 → 2) destilado de un transformer pre-norm de 4 capas, d_model 128, 4 cabezas, FF 256 |
| Parametros totales | 1.362 (MLP destilado); 534.658 (teacher transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 8 checkpoints (8 × 128 evaluaciones) en el teacher |
| Tipos de cuantizacion | no disponible; pesos en float32 y binario empaquetado para C++ |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `mlp.pt` (PyTorch), `mlp.bin` (binario empaquetado para C++), `teacher.pt`, modelos LightGBM en `.txt` |
| Entradas | 24 caracteristicas crudas del estado de busqueda |
| Salidas | 2 valores (ganancia predicha a 128 y 512 evaluaciones) |
| Dataset | SIFT1M (1M vectores base, 128 dimensiones), k = 100 |

## Arquitectura y entrenamiento

El teacher es un transformer pre-norm de 4 capas que procesa los ultimos 8 checkpoints de la consulta (cada checkpoint equivale a 128 evaluaciones de distancia en la capa base), con d_model 128, 4 cabezas de atencion y FF de 256, sumando 534.658 parametros. El estudiante es un MLP de tres capas (24 → 32 → 16 → 2) con 1.362 parametros, destilado a partir de las predicciones out-of-fold a 5 pliegues del teacher. Tambien se incluyen variantes LightGBM (`lgbm_gain`, `darth_recall`, `li_budget`, `lgbm_retarget`) como baselines y para el estudio de transferencia entre grafos.

Las 24 caracteristicas de entrada cubren trabajo transcurrido (`ndis`, expansiones, tamano de la frontera, evaluaciones desde el ultimo cambio del top-k, k), ratios de distancia al k-esimo resultado actual, escalas absolutas, conteos de insercion, y cambios de la k-esima distancia, rotacion de resultados y flags de historial faltante en los lags 1, 2 y 4. El modelo aplica transformaciones `log1p`/`log` y z-normalizacion internamente.

El entrenamiento usa AdamW con lr 3e-3, batch 2048, 2 millones de checkpoints muestreados por epoca y early stopping con paciencia 5. Las trazas provienen de un recorrido best-first instrumentado compartido (beam 2048, tope de 8.192 evaluaciones) sobre tres grafos: HNSW (M = 16, efConstruction = 500), Vamana (DiskANN) y NSG. La etiqueta es la fraccion del top-100 verdadero encontrado en las proximas H ∈ {128, 512} evaluaciones, enmascarada cuando el tope de trabajo corta el horizonte. Los umbrales τ se congelan sobre un split de calibracion separado para alcanzar un recall objetivo.

## Capacidades

- Prediccion de ganancia de recall a dos horizontes (128 y 512 evaluaciones de distancia) a partir del estado de la busqueda.
- Decision de parada temprana en busquedas ANN sobre grafos (HNSW, Vamana, NSG) con umbral calibrado a un recall objetivo (0,95 o 0,99).
- Transferencia entre tipos de grafo: modelos entrenados en un grafo o par de grafos y evaluados en el grafo retenido.
- Inferencia sin dependencias en C++ mediante cabecera `mlp_student.hpp` (unos 1,2 microsegundos por llamada en Xeon a 2,2 GHz, coincidencia con PyTorch hasta 5e-7).
- Variantes LightGBM para comparacion y para el baseline estilo DARTH.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un componente numerico de sistema.

## Casos de uso

- Motor de busqueda vectorial en produccion: integrar el MLP en el bucle de HNSW para cortar la busqueda cuando la ganancia predicha cae por debajo de τ, reduciendo latencia y coste de distancia entre un 12 y un 23 por ciento segun el recall objetivo.
- Servicio de recuperacion a gran escala con SLA de latencia: usar el modelo para adaptar dinamicamente el presupuesto de evaluaciones por consulta, en lugar de un `efSearch` fijo, manteniendo el recall dentro de ±0,001 del objetivo.
- Despliegue en C++ de baja latencia: incluir `mlp_student.hpp` y `mlp.bin` en un motor ANN nativo, con coste de inferencia de aproximadamente 1 microsegundo y sin dependencias de PyTorch.
- Sistemas RAG con recall ajustable: fijar el umbral a 0,95 o 0,99 segun la tolerancia del pipeline de recuperacion, ahorrando evaluaciones cuando la precision exigida es menor.
- Investigacion en terminacion temprana aprendida: usar los baselines incluidos (`li_budget`, `darth_recall`, `baseline_fixed_budget`, `baseline_patience`) para reproducir y comparar politicas de parada sobre SIFT1M.
- Estudio de transferencia entre indices: reutilizar los modelos entrenados en un grafo (por ejemplo, Vamana) para otro (NSG) y medir la degradacion de recall, util al cambiar de motor ANN sin reentrenar.
- Prototipado rapido en Python: cargar el MLP con `modeling.load_mlp` y el JSON de calibracion para evaluar la politica en un cuaderno antes de portarla a produccion.

## Benchmarks y rendimiento

Resultados en test (modelos `pooled`, media de evaluaciones de distancia en la capa base al recall objetivo):

| Politica | HNSW 0,95 | Vamana 0,95 | NSG 0,95 | HNSW 0,99 | Vamana 0,99 | NSG 0,99 |
|---|---|---|---|---|---|---|
| Presupuesto fijo | 2431 | 2647 | 2413 | 4851 | 4843 | 4676 |
| Paciencia | 2215 | 2391 | 2162 | 4032 | 4026 | 3775 |
| Li et al. budget | 4443 | 2871 | 2675 | 5642 | 5656 | 5548 |
| DARTH-style recall | 2231 | 2391 | 2180 | 3857 | 3951 | 3684 |
| LightGBM gain | 2128 | 2302 | 2085 | 3752 | 3827 | 3590 |
| Teacher (transformer) | 2136 | 2300 | 2087 | 3847 | 3817 | 3560 |
| MLP destilado | 2128 | 2295 | 2081 | 3806 | 3804 | 3582 |

El MLP destilado iguala al teacher de 535.000 parametros con 1.362 parametros y ahorra entre un 12 y un 14 por ciento de evaluaciones a recall 0,95 y entre un 21 y un 23 por ciento a 0,99 frente al presupuesto fijo. El recall en test queda dentro de ±0,001 del objetivo.

## Requisitos de hardware

- VRAM: practicamente nula; el MLP ocupa unos 6 KB y el teacher unos 2 MB, por lo que cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no requiere GPU; la inferencia en CPU es de aproximadamente 1,2 microsegundos por llamada en un Xeon a 2,2 GHz.
- Cabe en cualquier GPU de consumo e incluso en entornos embebidos; no hay requisito de memoria relevante.
- Opciones de despliegue: cabecera C++ `mlp_student.hpp` con `mlp.bin`, PyTorch (`mlp.pt`) para prototipado, y modelos LightGBM en `.txt` para los baselines.
- Latencia y throughput: alrededor de 1 microsegundo por decision en C++; el coste dominante sigue siendo la evaluacion de distancia del motor ANN, no el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Recall objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLP destilado (este) | 1.362 | Ganancia predicha a 2 horizontes | 0,95 / 0,99 calibrado | MIT | Hugging Face |
| Teacher transformer (este) | 534.658 | Secuencia de 8 checkpoints | 0,95 / 0,99 calibrado | MIT | Hugging Face |
| Li et al. budget | no disponible | LightGBM sobre features + vector de consulta | presupuesto a primer vecino | MIT (implementacion) | Incluido en el repo |
| DARTH-style recall | no disponible | LightGBM prediciendo recall actual | recall actual | MIT (implementacion) | Incluido en el repo |
| Presupuesto fijo / paciencia | 0 | Umbrales no aprendidos | fijo | MIT | Incluido en el repo |

No se dispone de comparacion con otros modelos publicos de terminacion temprana aprendida fuera de los baselines incluidos en el propio repositorio.

## Limitaciones y advertencias

- Entrenado y evaluado solo sobre SIFT1M con k = 100 y un recorrido concreto (beam 2048, tope de 8.192 evaluaciones); el comportamiento en otros datasets, dimensiones o valores de k no esta validado.
- Los umbrales τ estan congelados sobre un split de calibracion especifico; reutilizarlos en otra distribucion de consultas puede desviar el recall del objetivo.
- El estudio de transferencia cubre solo tres grafos (HNSW, Vamana, NSG); no hay garantia de generalizacion a otros indices o parametros de construccion.
- Riesgo de que la ganancia predicha sea optimista en regimenes de recall muy alto o con colas de distribucion no representadas en entrenamiento.
- No es un modelo linguistico: no procesa texto ni soporta tool calling, agentes, vision o audio.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; es un proyecto de curso.
- El modelo card esta truncado en la seccion de limitaciones, por lo que pueden existir caveats adicionales no recogidos aqui.

## Enlaces

- Hugging Face: https://huggingface.co/ar10067/graph-ann-learned-stopping
- Repositorio GitHub (codigo, cuadernos y resultados): https://github.com/arrxy/graph-ann
- Paper de referencia: Li et al., "Improving Approximate Nearest Neighbor Search through Learned Adaptive Early Termination", SIGMOD 2020
