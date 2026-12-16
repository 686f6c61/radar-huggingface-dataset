# hughbertlongshanks/ptv3_fractal_pretrain_02m

## Resumen

`ptv3_fractal_pretrain_02m` es un modelo de segmentación semántica de nubes de puntos LiDAR aéreas desarrollado por el usuario de Hugging Face hughbertlongshanks. Implementa la arquitectura Point Transformer V3 (PTv3, Wu et al., CVPR 2024) mediante la librería Pointcept y clasifica cada punto de un escaneo LiDAR aéreo en una de siete clases: ground, vegetation, building, water, bridge, permanent_structure u other.

El modelo se ha entrenado desde cero sobre los 80.000 parches de entrenamiento del dataset FRACTAL del IGN francés (parches de 50 x 50 m, aproximadamente 37 puntos/m², rejilla de 0,2 m) y utiliza únicamente las coordenadas x, y, z y la intensidad normalizada por parche como entrada, sin color, información de retorno ni normales de superficie. Con 46,2 M de parámetros en float32 y un tamaño de repositorio de 0,4 GB, es un modelo compacto orientado a inferencia en GPU NVIDIA.

Su relevancia radica en que ofrece una línea base abierta (licencia MIT) para clasificación de LiDAR aéreo sobre territorio francés, con métricas publicadas en validación y test (mIoU de 0,803 y 0,846 respectivamente) y un flujo de inferencia reproducible mediante `infer.py` que escribe códigos de clasificación LAS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point Transformer V3 (PTv3), transformer sobre nubes de puntos con serialización espacial |
| Parametros totales | 46.162.759 (46,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre parches de 50 x 50 m con rejilla de 0,2 m) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no aplica (modelo de nube de puntos, sin capacidades linguisticas) |
| Licencia | MIT (el dataset FRACTAL tiene licencia Etalab Open Licence 2.0) |
| Formato de pesos | safetensors (float32) |
| Entrada | 4 valores por punto: x, y, z en metros relativos al parche e intensidad normalizada por parche |
| Clases de salida | other, ground, vegetation, building, water, bridge, permanent_structure |
| Libreria | pointcept |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Point Transformer V3 (PTv3), presentada por Wu et al. en CVPR 2024 y descrita como "Simpler, Faster, Stronger". PTv3 es un transformer para nubes de puntos que serializa los puntos en una secuencia ordenada espacialmente y aplica mecanismos de atención con patrones de vecindad, lo que permite procesar nubes de puntos grandes de forma más eficiente que aproximaciones anteriores. En esta implementación concreta se emplea la librería Pointcept y una rejilla de 0,2 m para la organización espacial de los puntos.

El entrenamiento se realizó desde cero sobre los 80.000 parches de entrenamiento del dataset FRACTAL (IGN, Francia), con 20 épocas, tamaño de lote 12, optimizador AdamW con tasa de aprendizaje máxima de 0,002 (0,0002 para los bloques de atención), esquema one-cycle y precisión bfloat16. La función de pérdida combina entropía cruzada y pérdida de Lovász. Como aumento de datos se aplicaron rotaciones aleatorias, escalado, volteos y jitter. La entrada se limita a posiciones e intensidad, sin retorno ni normales, lo que reduce el número de características por punto de 9 (versión anterior) a 4.

## Capacidades

- Segmentación semántica de nubes de puntos LiDAR aéreas en siete clases: ground, vegetation, building, water, bridge, permanent_structure y other.
- Procesamiento de parches de 50 x 50 m con rejilla de 0,2 m, con división automática de ficheros mayores en teselas solapadas mediante `infer.py`.
- Entrada basada en coordenadas x, y, z e intensidad normalizada por parche; no requiere color, información de retorno ni normales de superficie.
- Escritura de códigos de clasificación LAS en el fichero de salida (`.laz`), lo que facilita la integración en flujos de trabajo geoespaciales.
- Inferencia en GPU NVIDIA mediante la API `Predictor` de Pointcept (`infer.py`).
- No dispone de capacidades de generación de texto, razonamiento, código, visión general, tool calling ni agentes: es un modelo especializado exclusivamente en segmentación de nubes de puntos.

## Casos de uso

- Clasificación de LiDAR aéreo para cartografía: el modelo etiqueta cada punto de un vuelo LiDAR como suelo, vegetación, edificio, agua, puente o estructura permanente, lo que permite generar mapas de ocupación del suelo a partir de datos brutos sin anotación manual.
- Actualización de bases de datos geoespaciales: integrado en un pipeline que lee ficheros `.laz` y escribe códigos LAS, puede alimentar bases de datos de edificios o red hidrográfica con clasificaciones automáticas sobre territorio francés.
- Detección de masas de agua y puentes: las clases water (IoU 0,929 en test) y bridge (IoU 0,808 en test) permiten identificar infraestructura hidráulica y viaria en estudios de riesgo de inundación o inventario de infraestructuras.
- Análisis de cubierta vegetal: la clase vegetation alcanza un IoU de 0,947 en test, adecuada para estimar superficie forestal o seguimiento de cambios en la cubierta vegetal a escala de parche de 50 m.
- Preprocesado para modelos posteriores: la segmentación ground/building/vegetation sirve como etapa previa para modelos de reconstrucción 3D de edificios, modelos digitales del terreno o simulaciones de propagación.
- Investigación y fine-tuning: al ser un modelo MIT con código Pointcept, sirve como punto de partida para ajustar a otros sensores, regiones o resoluciones (por ejemplo, LiDAR de dron), según advierte el propio autor.
- Control de calidad de vuelos LiDAR: la comparación entre las clases predichas y las esperadas permite detectar anomalías en la captura o en la normalización de intensidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Validación (mejor de 20 épocas, la última, seleccionada sobre el mismo conjunto de validación, por lo que las cifras pueden ser ligeramente optimistas):

| Clase | IoU validacion | Recall | Precision |
|---|---|---|---|
| other | 0,435 | 0,546 | 0,683 |
| ground | 0,926 | 0,977 | 0,946 |
| vegetation | 0,947 | 0,963 | 0,983 |
| building | 0,947 | 0,969 | 0,977 |
| water | 0,868 | 0,921 | 0,937 |
| bridge | 0,738 | 0,878 | 0,823 |
| permanent_structure | 0,760 | 0,902 | 0,828 |
| **media** | **0,803** | **0,879** | **0,882** |

Exactitud global en validación: 96,6%.

Test (10.000 parches no usados ni en entrenamiento ni en selección de época), exactitud global 96,7%:

| Clase | IoU test | Recall |
|---|---|---|
| other | 0,571 | 0,704 |
| ground | 0,931 | 0,979 |
| vegetation | 0,947 | 0,962 |
| building | 0,944 | 0,965 |
| water | 0,929 | 0,958 |
| bridge | 0,808 | 0,928 |
| permanent_structure | 0,789 | 0,884 |
| **media** | **0,846** | **0,911** |

Las métricas de test se calcularon con el procedimiento de test de Pointcept, que promedia predicciones sobre una copia espejada y varios muestreos de cada parche. `infer.py` no aplica este procedimiento, por lo que sus resultados pueden diferir ligeramente. La versión anterior del repositorio (revisión `670ea7c79507f098f5c769d09eb8fa945483289a`, con 9 valores de entrada incluyendo retorno y normales) obtuvo mIoU de 0,821 en validación y 0,827 en test.

## Requisitos de hardware

- GPU NVIDIA obligatoria según la model card (`infer.py` requiere GPU NVIDIA).
- VRAM estimada para inferencia: no disponible de forma explícita. Con 46,2 M de parámetros en float32 (aproximadamente 185 MB de pesos) más las activaciones de los parches de 50 x 50 m a 0,2 m de rejilla, es razonable esperar un consumo moderado, pero el autor no publica cifras.
- GPU recomendadas: no disponibles. Por tamaño de pesos, el modelo cabe en cualquier GPU consumer con varios GB de VRAM, aunque el cuello de botella real es la memoria de activaciones por parche, no los pesos.
- Cabe en GPU consumer: previsiblemente sí, por el tamaño reducido de pesos, aunque no hay confirmación publicada.
- Opciones de despliegue: `infer.py` del proyecto Pointcept (API `Predictor`), con entrada `.laz` y salida `.laz` con códigos LAS. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de nube de puntos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ptv3_fractal_pretrain_02m | 46,2 M | Parches 50 x 50 m, rejilla 0,2 m, 4 valores por punto | mIoU test 0,846 (FRACTAL) | MIT | Hugging Face (hughbertlongshanks) |
| Version anterior del mismo repo (rev. 670ea7c7) | no disponible | 9 valores por punto (incluye retorno y normales) | mIoU val 0,821 / test 0,827 | MIT | Hugging Face (misma revision) |
| Point Transformer V3 (Wu et al., CVPR 2024) | no disponible en la informacion | Nubes de puntos generales | no disponible en la informacion | MIT (codigo Pointcept) | GitHub Pointcept |
| Otros modelos de segmentacion LiDAR aerea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita al propio modelo, su versión anterior y la arquitectura de referencia.

## Limitaciones y advertencias

- La clase "other" es una clase mixta y poco fiable (IoU 0,435 en validación, 0,571 en test); escenas dominadas por ella pueden dar resultados mayoritariamente incorrectos.
- La vegetación se agrupa en una sola clase: no se separan vegetación baja, media y alta.
- Entrenado únicamente con LiDAR aerotransportado de Francia; otros sensores, regiones y datos mucho más densos como LiDAR de dron no están probados y probablemente requieran fine-tuning.
- La entrada debe incluir intensidad; `infer.py` calcula los cuatro valores y divide ficheros grandes en teselas solapadas de 50 m.
- Las métricas de validación se seleccionaron sobre el mismo conjunto de validación (última época de 20), por lo que pueden ser ligeramente optimistas.
- `infer.py` no aplica el procedimiento de test de Pointcept (promediado sobre copia espejada y varios muestreos), por lo que los resultados en producción pueden diferir de las cifras de test publicadas.
- La licencia del modelo es MIT, pero el dataset de entrenamiento FRACTAL está sujeto a Etalab Open Licence 2.0, con sus propias condiciones de atribución y reutilización.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni tool calling, y no debe evaluarse con benchmarks de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hughbertlongshanks/ptv3_fractal_pretrain_02m
- Revision anterior del repositorio: https://huggingface.co/hughbertlongshanks/ptv3_fractal_pretrain_02m/tree/670ea7c79507f098f5c769d09eb8fa945483289a
- Dataset FRACTAL: https://huggingface.co/datasets/IGNF/FRACTAL
- Codigo Pointcept: https://github.com/Pointcept/Pointcept
- Paper Point Transformer V3 (Wu et al., CVPR 2024): no disponible en la informacion proporcionada
- Licencia Etalab Open Licence 2.0: https://www.etalab.gouv.fr/licence-ouverte-open-licence/
