# CloudFerro/Wisent-FM

## Resumen

Wisent-FM (nombre en polaco: Żubruś) es un modelo de aprendizaje automatico desarrollado por CloudFerro, empresa polaca especializada en infraestructura cloud y procesamiento de datos de observacion de la Tierra. El modelo esta disenado para trabajar con imagenes multiespectrales del satelite Sentinel-2 sobre el territorio de Polonia, empleando un enfoque basado en pixeles (pixel-based) en lugar de parches o imagenes completas.

En el momento de la publicacion de esta ficha, el repositorio de Hugging Face es un marcador de posicion (placeholder): el autor indica explicitamente que los pesos del modelo, la documentacion y los ejemplos de uso se publicaran proximamente. Por tanto, no hay informacion disponible sobre arquitectura, numero de parametros, longitud de contexto ni proceso de entrenamiento.

La relevancia del modelo radica en su enfoque regional y en el ecosistema en el que se integra: Sentinel-2 ofrece resolucion espacial de 10, 20 y 60 metros en 13 bandas espectrales, y un modelo especializado en Polonia puede aprovechar las particularidades del terreno (agricultura, bosques, zonas urbanas y humedales) para tareas de clasificacion de cobertura del suelo, deteccion de cambios y monitorizacion medioambiental. Su licencia Apache 2.0 facilita la adopcion comercial, aunque la ausencia de pesos impide cualquier evaluacion practica actualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico; opera sobre datos de Sentinel-2) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos no publicados) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La model card unicamente describe el enfoque como "pixel-based", lo que sugiere que el modelo procesa observaciones a nivel de pixel individual (series temporales de reflectancia por pixel) en lugar de imagenes completas o parches, una estrategia habitual en modelos de series temporales de teledeteccion como los basados en transformers temporales o redes recurrentes.

Tampoco hay datos sobre el volumen de entrenamiento, la composicion del dataset, la region temporal cubierta, ni si se emplearon tecnicas de autosupervision (masked modeling, contrastive learning) o ajuste fino supervisado. Toda esta informacion queda pendiente de la publicacion de los pesos y la documentacion anunciada por CloudFerro.

## Capacidades

- Procesamiento de imagenes multiespectrales Sentinel-2 (13 bandas, resoluciones de 10, 20 y 60 m).
- Analisis a nivel de pixel, orientado a clasificacion y regresion sobre series temporales de reflectancia.
- Especializacion geografica en el territorio de Polonia.
- Capacidades concretas (clasificacion de cobertura del suelo, deteccion de cambios, segmentacion, embeddings) no confirmadas por el autor.
- Soporte de tool calling, agentes o razonamiento multi-paso: no aplicable (modelo de vision por satelite, no linguistico).
- Capacidades multilingues: no aplicable.

## Casos de uso

- Clasificacion de cobertura del suelo en Polonia: el modelo podria asignar clases (cultivo, bosque, urbano, agua) a cada pixel a partir de las bandas espectrales de Sentinel-2, aprovechando su especializacion regional.
- Monitorizacion agricola: seguimiento de la fenologia de cultivos mediante series temporales de indices como NDVI o NDWI calculados sobre las bandas del sensor.
- Deteccion de cambios en la superficie terrestre: comparacion de observaciones multitemporales para identificar deforestacion, expansion urbana o cambios en cauces fluviales.
- Gestion forestal: estimacion de cobertura arborea y seguimiento de perturbaciones en masas forestales polacas, incluyendo los bosques de Bialowieza.
- Monitorizacion de humedales y masas de agua: seguimiento de niveles de inundacion y estado de lagos y rios a partir de reflectancia en el infrarrojo cercano y corto.
- Analisis medioambiental a escala nacional: generacion de mapas de variables biofisicas o de estado de la vegetacion para administraciones publicas y proyectos de investigacion.
- Integracion en pipelines de CloudFerro: despliegue sobre la infraestructura cloud del propio proveedor para procesamiento masivo de escenas Sentinel-2.

En todos los casos, la aplicacion practica queda condicionada a la publicacion efectiva de los pesos y a la documentacion de la interfaz de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamano del modelo, aun no publicado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se han publicado pesos ni formatos como GGUF, ONNX o safetensors).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Desarrollador | Enfoque | Region | Parametros | Licencia | Pesos disponibles |
|---|---|---|---|---|---|---|
| Wisent-FM | CloudFerro | Pixel-based, Sentinel-2 | Polonia | no disponible | Apache 2.0 | No (placeholder) |
| Prithvi-EO-2.0 | IBM/NASA | Transformer, Sentinel-2 + Landsat | Global | 300M / 600M | Apache 2.0 | Si |
| Clay | Clay Foundation | Vision transformer, multiespectral | Global | ~50M | Apache 2.0 | Si |
| SatMAE | Universidad de Stanford | MAE, Sentinel-2 | Global | ~300M | CC BY-NC 4.0 | Si |

La comparativa es orientativa: Wisent-FM se distingue por su especializacion regional en Polonia y su enfoque a nivel de pixel, mientras que los alternativos son modelos globales basados en parches o imagenes. Sin pesos publicados no es posible comparar rendimiento.

## Limitaciones y advertencias

- El repositorio es un marcador de posicion: no hay pesos, tokenizador, configuracion ni ejemplos de inferencia disponibles.
- No se puede evaluar el rendimiento real ni la calidad de las predicciones.
- La especializacion en Polonia limita su uso fuera de esa region geografica; no se ha documentado su comportamiento en otros paises.
- La cobertura temporal del entrenamiento es desconocida, lo que impide saber si el modelo generaliza a observaciones futuras o pasadas.
- No hay informacion sobre sesgos (por ejemplo, desbalance entre clases de cobertura del suelo o sesgos estacionales).
- Riesgo de alucinacion: no aplicable en sentido linguistico, pero existe riesgo de predicciones erroneas en pixeles con nubes, sombras o nieve, no documentado por el autor.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos publicados no se puede verificar el cumplimiento de las condiciones de los datos de entrenamiento (Sentinel-2 es de acceso abierto, aunque los datos auxiliares podrian tener restricciones).
- Para produccion: no recomendable hasta la publicacion de pesos y documentacion tecnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CloudFerro/Wisent-FM
- Perfil del autor en Hugging Face: https://huggingface.co/CloudFerro
- Sentinel-2 (ESA): https://www.esa.int/Applications/Observing_the_Earth/Copernicus/Sentinel-2
- CloudFerro: https://cloudferro.com
