# lericson/floorist

## Resumen

Floorist es un modelo autoregresivo basado en transformer que predice los muros no observados de un edificio a partir de la rejilla de ocupación (occupancy grid) que un robot ha construido con sus escaneos LIDAR. Su entrada es una rejilla de 121×121 celdas que cubre 15×15 m centrada en el robot, junto con los segmentos de muro ya visibles; su salida es un conjunto de segmentos de línea 2D generados vértice a vértice hasta emitir un token de parada. Lo desarrolla Ludvig Ericson (con Patric Jensfelt en el artículo publicado en IEEE RA-L en 2024), y el código y los pesos están bajo licencia MIT.

El modelo tiene 76.875.583 parámetros y se entrenó sobre rejillas generadas por un robot simulado con LIDAR de 360° (720 rayos, alcance 4,5 m) que recorre rutas más cortas entre waypoints aleatorios en 156 planos del dataset de planos de planta del campus KTH. La relevancia práctica reside en su uso para estimar el espacio libre tras la frontera de exploración: el artículo muestra que las predicciones mejoran el cálculo de ganancia de información en fronteras de exploración respecto a baselines no predictivos y a un U-Net denso.

Junto al checkpoint principal se publica una variante entrenada sin etiquetas de ventana (`nowindow/`) y una exportación ONNX con pesos int8 de 74 MB pensada para una demo en navegador. El repositorio ocupa 0,7 GB y el modelo está etiquetado para la tarea `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (generacion de segmentos de muro vertice a vertice) |
| Parametros totales | 76.875.583 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el contexto viene determinado por la rejilla de 121×121 celdas y los segmentos visibles, sin ventana de tokens declarada) |
| Tipos de cuantizacion | int8 en la exportacion ONNX (74 MB); el checkpoint safetensors principal se distribuye sin cuantizar |
| Idiomas soportados | no disponible (modelo geometrico, sin procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento

Floorist es un transformer autoregresivo que modela la distribución de los muros no visibles como una secuencia de segmentos de línea 2D. La entrada combina la rejilla de ocupación de 121×121 celdas —donde cada celda es desconocida, libre, ocupada (muro) o ventana— con los segmentos de muro visibles extraidos de la rejilla mediante marching squares. La salida son segmentos de muro dentro del cuadrado de 15×15 m: los vértices caen sobre una retícula de 121×121 y cada segmento queda contenido en un mosaico de 6×6 celdas (los muros más largos se parten en los bordes del mosaico). Los segmentos se generan empezando por el más cercano al robot y la generación termina con un token de parada. El muestreo es nucleus (top-p), con top-p 0,8 en el artículo.

El entrenamiento se realizó sobre rejillas provenientes de un robot simulado con LIDAR de 360° (720 rayos, 4,5 m de alcance) que recorre trayectorias más cortas entre waypoints aleatorios en 156 planos de planta del dataset del campus KTH; el conjunto de test son 9 planos de 2 edificios reservados. Se usó AdamW con tasa de aprendizaje 1e-4, batch 6, dropout 0,1, aumento de datos con rotaciones y volteos aleatorios según las 8 simetrías del cuadrado, durante aproximadamente 800.000 pasos. La variante `nowindow` repite el entrenamiento sin etiquetas de ventana. La exportación ONNX consta de un encoder y un decoder de un solo paso con caché de clave/valor para permitir la demo en navegador.

## Capacidades

- Predicción de muros no observados a partir de una rejilla de ocupación de 15×15 m centrada en el robot.
- Generación de segmentos de línea 2D autoregresiva, ordenada por distancia al robot y con token de parada.
- Extracción de segmentos visibles desde la rejilla mediante marching squares.
- Modelado de celdas de cuatro clases: desconocida, libre, ocupada (muro) y ventana (en la variante principal con etiquetas de ventana).
- Generación estocástica mediante muestreo nucleus (top-p 0,8 según el artículo), lo que produce distintas muestras de diseños plausibles.
- Exportación ONNX con decoder de un paso y caché de clave/valor para inferencia en navegador con pesos int8.
- No dispone de capacidades de texto, visión general, audio ni tool calling: es un modelo específico de robótica y geometría 2D.

## Casos de uso

- Estimación de ganancia de información en fronteras de exploración: el modelo predice los muros no visibles y con ellos se recalcula una mejor estimación de la información que aportaría visitar una frontera, tal y como evalúa el artículo frente a baselines no predictivos y a un U-Net denso.
- Planificación de cobertura y recorrido en interiores: al anticipar muros probables más allá de lo escaneado, un planificador puede ordenar las rutas de forma que se reduzcan giros y recorridos hacia zonas probablemente cerradas.
- Navegación y localización en entornos construidos: la estructura predicha de muros puede usarse como prior geométrico para descartar hipótesis de localización incoherentes con la rejilla local.
- Mapas de ocupación anticipados para el sistema de planificación de movimiento: la salida de segmentos se puede rasterizar y suministrar a un planificador local como capa provisional de obstáculos no observados.
- Investigación en modelado generativo de planos de planta: el modelo sirve de referencia para estudiar cómo transformadores autoregresivos sobre vértices representan geometría rectilínea de edificios, y para generar muestras de diseños plausibles condicionadas a la observación parcial.
- Auditoría y comparación de métodos de reconstrucción: el checkpoint principal y la variante `nowindow` permiten aislar el efecto de las etiquetas de ventana en la calidad de predicción medida como pérdida por token y precisión.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre el conjunto de test liberado (9 planos, 450 trayectorias, 15.873 muestras), midiendo pérdida por token objetivo y precisión:

| Modelo | Perdida (bits/token) | Precision (%) |
|---|---|---|
| `floorist` | 1,116 | 82,1 |
| `floorist_nowindow` | 1,123 | 81,9 |

En el artículo se reporta además que las predicciones mejoran la estimación de ganancia de información en fronteras de exploración frente a baselines no predictivos y a un baseline denso (U-Net). No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, al no ser ese el dominio del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint principal tiene 76.875.583 parámetros en safetensors; en fp32 la carga ronda los 0,3 GB de pesos y en int8 la exportación ONNX ocupa 74 MB. La información disponible no detalla el uso de memoria adicional de activaciones ni del caché de clave/valor durante la generación.
- GPU recomendadas: no hay datos de despliegue en GPU ni de aconsejadas en la información proporcionada; el modelo está diseñado para ejecutarse en navegador vía ONNX int8, por lo que el requisito de cómputo es moderado.
- Cabeza en GPU de consumo: plausible por el tamaño de pesos (menos de 0,3 GB en fp32 y 74 MB en int8), pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: PyTorch con el paquete de código (`pip install 'floorist[hub] @ git+https://github.com/lericson/floorist'` y `floorist.hub.from_pretrained('lericson/floorist')`) y ONNX Runtime para la demo en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Floorist (`lericson/floorist`) | 76.875.583 | rejilla de 121×121 celdas (15×15 m) | 1,116 bits/token y 82,1 % en el test liberado | MIT | Hugging Face, PyTorch y ONNX |
| Floorist `nowindow` | 76.875.583 | rejilla de 121×121 celdas (15×15 m) | 1,123 bits/token y 81,9 % | MIT | Hugging Face |
| Baseline U-Net denso (del artículo) | no disponible | no disponible | peor que Floorist en ganancia de información en fronteras | no disponible | no disponible |
| Baselines no predictivos (del artículo) | no aplica | no disponible | peor que Floorist en ganancia de información en fronteras | no disponible | no disponible |

No se dispone de datos numéricos de otros modelos comparables de predicción de muros a partir de rejillas de ocupación en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado únicamente con edificios de oficinas y universitarios de un solo campus, mayoritariamente rectilíneos; se esperan peores predicciones en otras tipologías de edificio.
- Restricción de entrada: la rejilla debe coincidir con la distribución de entrenamiento en resolución y extensión (121×121 celdas, 15×15 m) y el sensor con el mismo alcance (4,5 m). Una rejilla real es procesable, pero difiere de las simuladas.
- Las salidas son muestras de una distribución de diseños plausibles, no medidas; no deberiamos usarlas en contextos donde un muro no observado afecte a la seguridad.
- La generación es estocástica (muestreo nucleus), de modo que distintas muestras producen trazados de muro diferentes para la misma entrada.
- La variante principal modela celdas de ventana; la variante `nowindow` omite esa clase y obtiene una pérdida ligeramente superior en el test.
- Licencia MIT: permite uso comercial, pero no se han localizado cláusulas adicionales de uso responsable en la información disponible.
- No se han publicado metricas de latencia, throughput ni comportamiento en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lericson/floorist
- Dataset: https://huggingface.co/datasets/lericson/kth-floorplans
- Repositorio de código: https://github.com/lericson/floorist
- Articulo: https://lericson.se/papers/Ericson_2024_Floorist.pdf
- Demo online: https://lericson.se/floorist/demo/
- DOI del articulo: https://doi.org/10.1109/LRA.2024.3410164
