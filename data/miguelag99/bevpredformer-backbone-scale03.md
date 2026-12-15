# miguelag99/BEVPredFormer-Backbone-scale03

## Resumen

BEVPredFormer-Backbone-scale03 es el checkpoint de la etapa 1 (backbone de segmentacion BEV) del modelo BEVPredFormer, desarrollado por Miguel Antunes-Garcia y colaboradores (Universidad de Alcala, grupo de investigacion en robotica y vision por computador) y publicado en la revista Sensors en 2026. No es un modelo de lenguaje: es un modelo de vision para conduccion autonoma que, a partir de un barrido multicamara (6 camaras, 3 fotogramas pasados, dataset nuScenes), proyecta la informacion a una representacion Bird's Eye View (BEV) y segmenta los vehiculos en el plano del suelo.

El checkpoint contiene aproximadamente 31,8 millones de parametros y se corresponde con la variante de rango largo (cuadricula BEV de 100 m x 100 m a 0,5 m por celda, 200 x 200 celdas) con imagenes de entrada redimensionadas a 224x480. Su proposito es inicializar el modelo de prediccion de la etapa 2 (BEVPredFormer-scale03), congelando el backbone, el cuello, la transformacion de vista y el decodificador BEV. La prediccion de instancias y flujo futuro (6 fotogramas) no se entrena en este checkpoint: las cabezas `net.heads.map_out.flow` y `net.temporal` quedan con inicializacion aleatoria.

Es relevante ahora porque forma parte de una linea de trabajo reciente que combina un encoder de imagenes EfficientViT, una proyeccion 3D basada en atencion al estilo BEVFormer, un encoder BEV UNet disperso y un transformer espacio-temporal guiado por diferencias, todo bajo licencia MIT y con codigo publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: EfficientViT (encoder de imagen) + proyeccion 3D basada en atencion (BEVFormer) + UNet BEV disperso + transformer espacio-temporal guiado por diferencias |
| Parametros totales | 31.847.109 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada: 6 camaras a 224x480, 3 fotogramas pasados, cuadricula BEV 200x200 con rango 100 m x 100 m a 0,5 m/celda |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `bevpredformer`, `pytorch_model_hub_mixin`) |

## Arquitectura y entrenamiento

BEVPredFormer es un modelo camera-only de prediccion de instancias en BEV. La etapa 1 (este checkpoint) cubre la segmentacion BEV del fotograma presente: un encoder de imagenes EfficientViT procesa las 6 vistas, una transformacion de vista basada en atencion (estilo BEVFormer) las proyecta al espacio BEV y un encoder BEV UNet disperso produce la representacion en cuadricula. La etapa 2 anade un transformer espacio-temporal guiado por diferencias y cabezas de prediccion multiescala para estimar instancias futuras y flujo en 6 fotogramas.

El entrenamiento se realizo sobre el dataset nuScenes. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo tecnicas de refinamiento posteriores; no hay informacion disponible al respecto. La innovacion tecnica destacable es la combinacion de atencion espacio-temporal con una representacion BEV dispersa y un mecanismo guiado por diferencias para la prediccion de movimiento, ademas de requerir operadores CUDA personalizados (MultiScaleDeformableAttention y spconv).

## Capacidades

- Segmentacion de vehiculos en Bird's Eye View a partir de imagenes multicamara.
- Proyeccion 3D de caracteristicas de imagen al espacio BEV mediante atencion.
- Representacion BEV de rango largo (100 m x 100 m, resolucion 0,5 m/celda).
- Inicializacion de modelos de prediccion de instancias y flujo futuro (etapa 2).
- Entrada multicamara (6 camaras) con historial temporal de 3 fotogramas.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Inicializacion de entrenamiento de prediccion de instancias: el checkpoint se carga con `from_pretrained` y se congela para entrenar la etapa 2, reduciendo el coste de entrenamiento del modelo completo sobre nuScenes.
- Segmentacion BEV en pipelines de percepcion para conduccion autonoma: el modelo produce una mascara BEV de vehiculos que puede alimentar modulos de planificacion y evitacion de obstaculos.
- Investigacion en representaciones BEV: sirve como linea base reproducible para comparar arquitecturas de proyeccion 3D basadas en atencion frente a enfoques de tipo LSS.
- Prediccion de movimiento vehicular: al combinarse con la etapa 2, permite estimar el flujo y las instancias futuras a 6 fotogramas para anticipar trayectorias.
- Evaluacion de modelos camera-only en nuScenes: util para validar la calidad de la segmentacion BEV antes de abordar la prediccion temporal.
- Desarrollo de sistemas de fusion sensorial: la salida BEV puede fusionarse con datos de LiDAR o radar en arquitecturas multimodales.
- Prototipado en entornos de investigacion con Docker y uv: el repositorio oficial proporciona instrucciones de instalacion y scripts de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que estos pesos de etapa 1 no se evaluaron para prediccion de instancias y remite al paper para los resultados de los modelos de prediccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 31,8 millones de parametros en precision completa (fp32) el peso ronda los 127 MB, y en fp16 unos 64 MB, pero el consumo real depende de las activaciones de las 6 camaras a 224x480 y de la cuadricula BEV 200x200.
- GPU recomendadas: no disponible; el modelo requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que necesita GPU NVIDIA con CUDA.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el requisito de spconv y MultiScaleDeformableAttention limita el despliegue a entornos con CUDA.
- Opciones de despliegue: entorno oficial del repositorio BEVPredFormer (Docker + uv); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia de categoria, BEVPredFormer compite con enfoques camera-only de representacion BEV como BEVFormer y BEVDet, pero no se han incluido metricas de estos modelos en la informacion disponible para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BEVPredFormer-Backbone-scale03 | 31,8 M | 6 camaras 224x480, BEV 200x200 | MIT | Hugging Face |
| BEVFormer | no disponible | no disponible | no disponible | no disponible |
| BEVDet | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Este checkpoint es solo la etapa 1 (segmentacion BEV del fotograma presente); no realiza prediccion de instancias ni de flujo futuro por si solo.
- Las cabezas `net.heads.map_out.flow` y `net.temporal` no estan entrenadas en este checkpoint y se inicializan de forma aleatoria tras `from_pretrained`.
- Requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), lo que impide su ejecucion en CPU o en entornos sin CUDA.
- Entrenado exclusivamente con nuScenes; el rendimiento en otros datasets o dominios (clima, geografia, sensores) no esta validado.
- Riesgo de sesgo ligado a la distribucion del dataset nuScenes (escenas urbanas de Boston y Singapur).
- Licencia MIT: permite uso comercial, pero el codigo y los operadores asociados deben revisarse por sus propias licencias.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento simbolico ni multilingues.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/BEVPredFormer-Backbone-scale03
- Paper (arXiv): https://arxiv.org/abs/2604.02930
- Paper (Sensors): https://www.mdpi.com/1424-8220/26/22/7206
- Codigo: https://github.com/miguelag99/BEVPredFormer
- DOI: https://doi.org/10.3390/s26227206
