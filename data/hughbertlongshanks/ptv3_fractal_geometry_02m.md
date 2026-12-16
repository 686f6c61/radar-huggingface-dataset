# hughbertlongshanks/ptv3_fractal_geometry_02m

## Resumen

ptv3_fractal_geometry_02m es un modelo de segmentacion semantica de nubes de puntos LiDAR aereo basado en la arquitectura Point Transformer V3. Lo publica el usuario hughbertlongshanks en Hugging Face y esta entrenado desde cero con 80.000 parches de entrenamiento del dataset FRACTAL (IGN, Francia), con parches de 50 x 50 m y unos 37 puntos/m². Clasifica cada punto en ocho clases: ground, vegetation, building, water, bridge, permanent_structure, other y una clase adicional no detallada en la model card.

Su principal particularidad es que utiliza unicamente las coordenadas (x, y, z) del punto, sin intensidad, color, numero de retorno ni normales de superficie, lo que permite aplicarlo a cualquier nube de puntos sin depender de atributos auxiliares del sensor. El checkpoint tiene 46,2 millones de parametros en float32 (0,2 GB) y se distribuye en formato safetensors con la libreria Pointcept. Es relevante porque demuestra que la geometria pura, sobre una rejilla de 0,2 m, basta para obtener un mean IoU de 0,811 en validacion sobre LiDAR aereo frances, y porque el modelo hermano ptv3_fractal_pretrain_02m anade intensidad para comparar el impacto de ese atributo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point Transformer V3 (point-cloud transformer con serializacion espacial) |
| Parametros totales | 46.158.759 (46,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa parches de 50 x 50 m con rejilla de 0,2 m) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no aplica (modelo de vision 3D, no de texto) |
| Licencia | MIT (datos de entrenamiento bajo Etalab Open Licence 2.0) |
| Formato de pesos | safetensors (model.safetensors, float32) + config.json |

## Arquitectura y entrenamiento

El modelo emplea Point Transformer V3 (Wu et al., CVPR 2024), una arquitectura de transformer para nubes de puntos que simplifica el mecanismo de atencion y serializa los puntos en una secuencia espacial para reducir el coste computacional frente a versiones anteriores. La entrada son tres valores por punto (x, y, z en metros, relativos al parche) sobre una rejilla de 0,2 m; la inferencia trocea ficheros mayores en teselas solapadas de 50 m.

El entrenamiento se realizo desde cero durante 20 epocas con batch size 12, optimizador AdamW con learning rate pico de 0,002 (0,0002 para los bloques de atencion), planificador one-cycle, precision bfloat16 y funcion de perdida combinada de entropia cruzada mas Lovasz. Se aplicaron aumentos de datos de rotacion aleatoria, escalado, volteos y jitter. No se menciona RLHF, DPO ni preentrenamiento previo: es un entrenamiento supervisado directo sobre las 80.000 muestras de entrenamiento de FRACTAL.

## Capacidades

- Segmentacion semantica por punto de nubes LiDAR aereo en ocho clases (ground, vegetation, building, water, bridge, permanent_structure, other y una clase adicional no detallada).
- Funciona solo con geometria: no requiere intensidad, color, retornos ni normales, por lo que es aplicable a nubes de puntos de cualquier sensor que proporcione posiciones.
- Salida en codigos de clasificacion LAS mediante el script infer.py del proyecto.
- Procesamiento de ficheros grandes mediante teselado automatico en parches solapados de 50 m.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision 3D.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Cartografia forestal y de vegetacion: el modelo clasifica puntos de vegetacion con un IoU de 0,947 en validacion, lo que permite derivar mapas de cobertura vegetal a partir de vuelos LiDAR aereos sin necesidad de datos de intensidad.
- Deteccion y delineado de edificios: con un IoU de 0,946 en building, se puede usar para actualizar bases de datos de huella de edificios en entornos rurales o periurbanos franceses a escala regional.
- Inventario de infraestructuras hidraulicas: la clase water alcanza 0,875 de IoU, util para cartografiar masas de agua y cursos fluviales en estudios hidrologicos.
- Analisis de puentes y estructuras permanentes: las clases bridge (0,728) y permanent_structure (0,824) permiten inventariar obras civiles en corredores de transporte a partir de vuelos LiDAR.
- Generacion de modelos digitales del terreno: la clase ground (0,925 de IoU) sirve para filtrar puntos de suelo y construir MDT limpios para estudios de pendientes, drenaje o riesgo de inundacion.
- Preprocesado para pipelines de gemelo digital: al clasificar la nube en clases semanticas, el modelo actua como paso previo a la vectorizacion o al modelado 3D de escenas urbanas.
- Linea base para investigacion en segmentacion LiDAR: su naturaleza geometry-only lo convierte en referencia para medir cuanto aporta la intensidad u otros atributos, comparandolo con ptv3_fractal_pretrain_02m.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (mejor epoca, la 18 de 20, seleccionada sobre el mismo conjunto de validacion, por lo que pueden ser ligeramente optimistas):

| Clase | IoU | Recall | Precision |
|---|---|---|---|
| other | 0,432 | 0,538 | 0,688 |
| ground | 0,925 | 0,976 | 0,947 |
| vegetation | 0,947 | 0,963 | 0,982 |
| building | 0,946 | 0,969 | 0,976 |
| water | 0,875 | 0,930 | 0,936 |
| bridge | 0,728 | 0,883 | 0,805 |
| permanent_structure | 0,824 | 0,900 | 0,907 |
| mean | 0,811 | 0,880 | 0,891 |

Precision global (overall accuracy): 96,6 %. Los resultados en el conjunto de test no estan disponibles todavia. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- El autor indica que requiere una GPU NVIDIA para la inferencia mediante infer.py; no se especifica modelo minimo.
- VRAM estimada: no disponible. Con 46,2 M de parametros en float32 (unos 185 MB de pesos), la memoria vendra dominada por las activaciones y el tamano del parche procesado (50 x 50 m a 37 puntos/m², del orden de 92.500 puntos por parche).
- GPU recomendadas: no disponible. Por tamano de modelo cabria en GPUs de consumo como RTX 3090 o RTX 4090, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: Pointcept (libreria oficial del modelo) con el script infer.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto / parche | Rendimiento | Licencia |
|---|---|---|---|---|---|
| ptv3_fractal_geometry_02m | 46,2 M | Solo geometria (x, y, z) | 50 x 50 m, rejilla 0,2 m | mean IoU 0,811 (val) | MIT |
| ptv3_fractal_pretrain_02m | no disponible | Geometria + intensidad | 50 x 50 m, rejilla 0,2 m | no disponible | no disponible |
| Otros modelos de segmentacion LiDAR | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es con el modelo hermano ptv3_fractal_pretrain_02m, que anade intensidad como atributo de entrada; la model card no incluye sus metricas.

## Limitaciones y advertencias

- La clase "other" es una clase mixta y poco fiable (IoU 0,432): las escenas dominadas por ella pueden clasificarse mayoritariamente de forma incorrecta.
- La vegetacion es una unica clase: no se separan vegetacion baja, media y alta.
- Entrenado solo con LiDAR aereo de Francia: otros sensores, regiones y datos mucho mas densos (como LiDAR de dron) no estan probados y probablemente requieran fine-tuning.
- Los resultados de validacion provienen de la mejor epoca seleccionada sobre ese mismo conjunto, por lo que pueden estar ligeramente sobreestimados.
- No hay resultados en el conjunto de test.
- La licencia del modelo es MIT, pero los datos de entrenamiento (FRACTAL, IGN) estan bajo Etalab Open Licence 2.0, con sus propias condiciones de atribucion.
- No dispone de cuantizaciones publicadas ni de soporte documentado para despliegue fuera de Pointcept.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hughbertlongshanks/ptv3_fractal_geometry_02m
- Modelo relacionado (con intensidad): https://huggingface.co/hughbertlongshanks/ptv3_fractal_pretrain_02m
- Dataset FRACTAL: https://huggingface.co/datasets/IGNF/FRACTAL
- Codigo Pointcept: https://github.com/Pointcept/Pointcept
- Licencia Etalab Open Licence 2.0: https://www.etalab.gouv.fr/licence-ouverte-open-licence/
- Paper Point Transformer V3 (Wu et al., CVPR 2024): no disponible como enlace en la informacion proporcionada
