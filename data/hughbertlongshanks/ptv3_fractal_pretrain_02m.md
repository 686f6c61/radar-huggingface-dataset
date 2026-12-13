# hughbertlongshanks/ptv3_fractal_pretrain_02m

## Resumen

Point Transformer V3 (PTv3) para lidar aéreo es un modelo de segmentación semántica de nubes de puntos entrenado desde cero sobre el dataset FRACTAL del IGN francés. Su tarea es etiquetar cada punto de un escaneo lidar aéreo en una de ocho clases: suelo, vegetación, edificio, agua, puente, estructura permanente y otros. Lo desarrolla el usuario hughbertlongshanks y se publica bajo licencia MIT con pesos en safetensors y configuración de Pointcept.

El modelo implementa la arquitectura Point Transformer V3 descrita por Wu et al. en CVPR 2024, con 46,2 millones de parámetros en float32 y un tamaño de repositorio de 0,2 GB. Trabaja sobre una rejilla de 0,2 m y consume nueve valores por punto (coordenadas, intensidad normalizada, información de retornos y normal de superficie), sin usar color.

Es relevante porque ofrece un modelo preentrenado listo para inferencia sobre lidar aéreo de Francia, con un mean IoU de validación de 0,821 y una exactitud global del 96,6 %, lo que lo hace útil para cartografía automática, clasificación del terreno y generación de productos derivados (MNT, mapas de ocupación) sin necesidad de entrenar desde cero. No obstante, es un modelo de nicho con cero descargas y sin resultados de test publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Point Transformer V3 (transformer sobre nubes de puntos) |
| Parámetros totales | 46.182.759 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana espacial de 50 x 50 m por parche |
| Tipos de cuantización | no disponible (pesos publicados en float32) |
| Idiomas soportados | no aplica (modelo de visión 3D, no lingüístico) |
| Licencia | MIT (datos de entrenamiento bajo Etalab Open Licence 2.0) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Point Transformer V3, un transformer que serializa la nube de puntos en una secuencia ordenada espacialmente para procesar vecindades con atención. La entrada son nueve valores por punto sobre una rejilla de 0,2 m: tres coordenadas (x, y, z en metros relativas al parche), tres valores de intensidad y retornos (intensidad normalizada por parche, número de retorno, número de retornos) y tres componentes de la normal de superficie estimada con los 30 puntos más cercanos. El color no se utiliza.

El entrenamiento se realizó desde cero sobre los 80.000 parches de entrenamiento de FRACTAL (parches de 50 x 50 m, aproximadamente 37 puntos/m², Francia). Se ejecutaron 30 épocas con batch size 24, optimizador AdamW con learning rate máximo de 0,002 (0,0002 para los bloques de atención), schedule one-cycle, precisión bfloat16 y función de pérdida combinada de entropía cruzada y Lovász. Se aplicó aumento de datos con rotación, escalado, volteos y jitter aleatorios. No se menciona RLHF ni DPO, al no ser un modelo generativo.

## Capacidades

- Segmentación semántica por punto de nubes de puntos lidar aéreo en ocho clases: other, ground, vegetation, building, water, bridge, permanent_structure y una clase residual.
- Clasificación de terreno y estructuras a partir de coordenadas, intensidad, retornos y normales de superficie.
- Escritura de códigos de clasificación LAS en la salida (fichero `las_codes.yaml`).
- Procesamiento por teselas: el script de inferencia corta ficheros grandes en parches solapados de 50 m.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo 3D.
- No dispone de modo thinking, visión 2D, audio ni generación de texto.

## Casos de uso

- Cartografía automática del territorio: clasificar escaneos lidar aéreos completos en suelo, vegetación, edificios y agua para generar mapas de ocupación del suelo a escala regional, aprovechando el mean IoU de 0,821 en validación.
- Generación de modelos digitales del terreno (MDT): usar la clase ground (IoU 0,926, recall 0,979) para filtrar puntos de suelo y construir superficies topográficas de alta resolución.
- Inventario de edificaciones y estructuras: la clase building alcanza IoU 0,947 y precisión 0,975, adecuada para extraer huellas de edificios y estructuras permanentes en entornos urbanos y periurbanos.
- Análisis de masas forestales y vegetación: la clase vegetation (IoU 0,947, precisión 0,985) permite cuantificar cobertura vegetal, aunque sin separar estratos bajo, medio y alto.
- Detección y delimitación de masas de agua: la clase water (IoU 0,879) sirve para inventariar ríos, lagos y embalses en vuelos lidar, con recall de 0,929.
- Inspección de infraestructuras viarias: la clase bridge (IoU 0,742) permite localizar puentes y obras de paso, aunque con menor fiabilidad que el resto de clases.
- Integración en pipelines de procesamiento geoespacial: el modelo se invoca vía `infer_fractal.py` o la clase `Predictor`, escribe ficheros `.laz` con códigos LAS y puede encadenarse con herramientas SIG para producción de cartografía.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (mejor época, la 24 de 30, seleccionada sobre el mismo conjunto de validación, por lo que pueden ser ligeramente optimistas):

| Clase | IoU validación | Recall | Precision |
|---|---|---|---|
| other | 0,446 | 0,585 | 0,653 |
| ground | 0,926 | 0,979 | 0,944 |
| vegetation | 0,947 | 0,961 | 0,985 |
| building | 0,947 | 0,970 | 0,975 |
| water | 0,879 | 0,929 | 0,942 |
| bridge | 0,742 | 0,876 | 0,829 |
| permanent_structure | 0,859 | 0,878 | 0,975 |
| mean | 0,821 | 0,883 | 0,901 |

Exactitud global: 96,6 %. No hay resultados de test publicados ("Test set scores: not available yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 46,2 M de parámetros en float32 (unos 185 MB de pesos) el modelo es muy ligero, pero el consumo real depende del tamaño de los parches y del batch de inferencia.
- GPU recomendadas: la model card exige una GPU NVIDIA; por tamaño, cualquier GPU NVIDIA moderna con suficiente memoria para el lote de parches debería ser suficiente, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas NVIDIA de gama media y alta (p. ej. RTX 3060 en adelante), aunque no se aportan cifras oficiales.
- Opciones de despliegue: exclusivamente mediante Pointcept y el script `infer_fractal.py` incluido en el proyecto; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa, la arquitectura PTv3 se compara en el paper original (Wu et al., CVPR 2024) con versiones anteriores de Point Transformer y con otros backbones de segmentación de nubes de puntos, pero no se dispone de resultados de este checkpoint concreto frente a alternativas.

| Modelo | Parámetros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ptv3_fractal_pretrain_02m | 46,2 M | parches de 50 x 50 m | mean IoU 0,821 (validación) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La clase "other" es una clase mixta y poco fiable (IoU 0,446); escenas dominadas por ella pueden producir resultados mayoritariamente erróneos.
- La vegetación se agrupa en una sola clase: no se separan vegetación baja, media y alta.
- Entrenado únicamente con lidar aéreo de Francia; otros sensores, regiones y datos mucho más densos (como lidar de dron) no están probados y probablemente requieran fine-tuning.
- No hay resultados de test publicados; las métricas de validación provienen de la mejor época seleccionada sobre el mismo conjunto de validación, por lo que pueden ser optimistas.
- Requiere los ficheros de entrada con intensidad, número de retorno y número de retornos; sin ellos el modelo no puede construir las nueve características de entrada.
- La licencia del modelo es MIT, pero los datos de entrenamiento (FRACTAL) están bajo Etalab Open Licence 2.0, con sus propias condiciones de atribución y reutilización.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, sin validación externa por parte de la comunidad.
- No es un modelo generativo: no admite instrucciones en lenguaje natural ni razonamiento; su uso está limitado a la segmentación de nubes de puntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hughbertlongshanks/ptv3_fractal_pretrain_02m
- Dataset FRACTAL: https://huggingface.co/datasets/IGNF/FRACTAL
- Repositorio Pointcept: https://github.com/Pointcept/Pointcept
- Paper Point Transformer V3 (Wu et al., CVPR 2024): no disponible enlace directo en la información proporcionada
- Licencia Etalab Open Licence 2.0: https://www.etalab.gouv.fr/licence-ouverte-open-licence/
