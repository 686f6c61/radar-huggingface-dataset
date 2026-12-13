# Carbon787/coilstellaration-single-pass-coupled-response

## Resumen

El modelo `Carbon787/coilstellaration-single-pass-coupled-response` es un predictor neuronal de geometria de bobinas para reactores de fusion de tipo stellarator. Dado un contorno de plasma, cuatro limites de ingenieria, el numero de periodos de campo y el numero de bobinas por medio periodo, el modelo devuelve en una sola pasada los coeficientes de Fourier cartesianos de las bobinas activas y sus corrientes. Lo desarrolla el usuario Carbon787 y deriva del modelo base `phanerozoic/coilstellaration-direct`, del que reutiliza dos MLP residuales congelados.

La contribucion principal es una capa de lectura geometrica ("geometry-aware neural readout") que aprende una correccion aditiva sobre los coeficientes y corrientes del modelo padre, codificando posiciones relativas de hilos y superficies en marcos locales y agrupando informacion sobre 192 parches. El resultado se exporta como grafo ONNX de inferencia puramente feed-forward: no ejecuta simulacion de campo, evaluacion de gradientes, resolucion numerica, optimizacion ni seleccion de diseno.

Es relevante porque sustituye un bucle de optimizacion fisica costoso por una inferencia unica de red neuronal, con una mejora medida sobre el modelo padre en los paneles de desarrollo y confirmacion del autor. El repositorio ocupa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residuales congelados (modelo base) mas capa de lectura geometrica con pooling sobre 192 parches; grafo ONNX feed-forward |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de forma fija: contorno (5, 9), 4 metricas, 2 escalares) |
| Tipos de cuantizacion | no disponible (exportado en float32) |
| Idiomas soportados | no aplica (modelo de dominio fisico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

La topologia de entrada activa una de dos ramas, cada una con un MLP residual congelado heredado de `phanerozoic/coilstellaration-direct`. Dentro de esa rama, la capa de lectura geometrica aprende una correccion aditiva a los coeficientes y corrientes: codifica posiciones relativas de hilos y superficies en marcos locales, agrupa informacion sobre 192 parches y aplica coeficientes aprendidos que dependen de correlaciones entre parches. La amplitud se predice a partir de la entrada. La inferencia es un unico grafo feed-forward, sin simulacion de campo ni optimizacion iterativa.

Las capas de geometria y respuesta se entrenaron con supervision auxiliar calculada offline sobre los datos de entrenamiento. La red de amplitud se ajusto con 3.400 actualizaciones AdamW, lotes de tamano 8 y una perdida basada en error magnetico, espaciado de bobinas, holgura respecto al plasma y curvatura. Los parametros exportados son la media movil exponencial final. El grafo se selecciono por media de desarrollo entre modelos que mejoraban ambas metricas locales y se congelo antes de la confirmacion pareada. El modelo base fue entrenado por su autor original solo con contornos de entrenamiento; la pertenencia exacta de ese conjunto de preentrenamiento es desconocida y podria solaparse con los paneles locales.

## Capacidades

- Prediccion de un conjunto de bobinas (coilset) a partir de un contorno de plasma y restricciones de ingenieria.
- Salida de coeficientes de Fourier cartesianos de las bobinas activas (15 coeficientes por bobina en `coil_x_n`, `coil_y_n`, `coil_z_n`).
- Salida de corrientes por bobina (un valor por bobina).
- Inferencia de una sola pasada sin simulacion de campo ni resolucion numerica.
- Entrada de forma fija: `boundary_r_cos` y `boundary_z_sin` como arrays float32 de forma (5, 9), `requirement_metrics` float32 de longitud 4, `n_field_periods` y `n_coils_per_half_period` como escalares int64.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de dominio especifico de fisica de plasmas.

## Casos de uso

- Exploracion rapida de disenos de bobinas en stellarators: dado un contorno de plasma y limites de ingenieria, obtener un coilset candidato en una sola inferencia para filtrar configuraciones antes de una validacion fisica completa.
- Preacondicionamiento de optimizadores fisicos: usar la salida del modelo como punto de partida para un solver de optimizacion magnetica, reduciendo el numero de iteraciones necesarias.
- Barrido de parametros de ingenieria: variar las cuatro metricas de requisitos y el numero de periodos de campo para estudiar la sensibilidad del diseno de bobinas con coste de inferencia bajo.
- Generacion de datasets sinteticos: producir pares (contorno, coilset) a gran escala para entrenar o validar otros modelos de sustitucion en el dominio de fusion.
- Prototipado en entornos con recursos limitados: el grafo ONNX y el tamano de repo (0,1 GB) permiten ejecucion en CPU, como demuestra la medicion del autor en ARM de un solo hilo.
- Integracion en pipelines de diseno asistido: al ser un grafo ONNX sin dependencias de simulacion, se puede embeber en herramientas de CAD o flujos de evaluacion automatizada.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (medias y aciertos estrictos sobre paneles de entrenamiento/desarrollo/confirmacion):

| Panel | Media padre | Media modelo | Estricto padre | Estricto modelo |
|---|---:|---:|---:|---:|
| Desarrollo | 0,91531 | 0,92116 | 362 / 512 | 368 / 512 |
| Confirmacion | 0,92098 | 0,92680 | 3.215 / 4.570 | 3.299 / 4.570 |

En confirmacion, 128 fallos previos del padre pasaron a exito y 44 exitos previos fallaron. El modelo sigue fallando en 1.271 peticiones. La latencia mediana de inferencia paso de 0,70 ms (padre) a 112,75 ms (modelo) en una CPU ARM local con un hilo y entradas preparadas; el autor advierte que el hardware y la distribucion de peticiones afectan a la medicion. La evaluacion fisica oficial se realiza por separado y no se reporta en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo es de 0,1 GB y el modelo se ejecuta en CPU, por lo que la huella es muy reducida.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. Para latencias bajas, GPU de gama media o superior.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer actual puede ejecutarlo por su tamano.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion en pipelines Python via `onnxruntime`.
- Latencia y throughput: latencia mediana de 112,75 ms en CPU ARM de un hilo con entradas preparadas; no se reportan cifras en GPU ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon787/coilstellaration-single-pass-coupled-response | no disponible | no aplica | Media confirmacion 0,92680; estricto 3.299/4.570 | MIT | Hugging Face |
| phanerozoic/coilstellaration-direct (padre) | no disponible | no aplica | Media confirmacion 0,92098; estricto 3.215/4.570 | no disponible en la informacion | Hugging Face |
| Otros modelos de coil prediction para stellarators | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo sigue fallando en 1.271 peticiones del panel de confirmacion; no es un sustituto garantizado de la validacion fisica.
- Posible solapamiento entre el conjunto de preentrenamiento del modelo padre y los paneles locales de evaluacion; el autor lo reconoce explicitamente.
- La latencia de inferencia es aproximadamente 160 veces mayor que la del padre (112,75 ms frente a 0,70 ms) en la medicion reportada.
- Entrada de forma fija: no admite contornos de plasma ni numeros de bobinas fuera de las dimensiones especificadas sin reentrenamiento o adaptacion.
- No ejecuta simulacion de campo ni validacion magnetica interna; la calidad fisica del coilset debe evaluarse externamente.
- Sin datos publicados sobre sesgos, robustez fuera de distribucion o comportamiento en regimenes de plasma no vistos en entrenamiento.
- Licencia MIT permite uso comercial, pero la ausencia de garantias y de evaluacion fisica oficial hace recomendable validar cualquier diseno antes de uso en ingenieria real.
- No es un modelo linguistico: no soporta generacion de texto, codigo ni conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carbon787/coilstellaration-single-pass-coupled-response
- Modelo base: https://huggingface.co/phanerozoic/coilstellaration-direct
- Revision concreta del modelo base citada por el autor: https://huggingface.co/phanerozoic/coilstellaration-direct/tree/44c12b39e5e043fdb4a12a26170f1e03ad9867ec
- Dataset: proxima-fusion/coilstellaration (referenciado en la model card, sin URL directa en la informacion disponible)
