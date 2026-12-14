# gatheluck/dinov3-7b-dtd-probes

## Resumen

DINOv3-7B DTD probes es un conjunto de sondas lineales (linear probes) entrenadas sobre el modelo base facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de aproximadamente 7.000 millones de parametros desarrollado por Meta AI dentro de la familia DINOv3. El autor del repositorio es el usuario gatheluck, que publica estas sondas como parte de los vision-model-baselines, un esfuerzo por estandarizar la evaluacion de representaciones visuales con cabezas de clasificacion ligeras.

El repositorio no contiene un modelo generativo ni un clasificador completo entrenado de extremo a extremo, sino las cabezas de clasificacion ajustadas sobre las caracteristicas congeladas del backbone DINOv3 para el conjunto de datos DTD (Describable Textures Dataset). Su proposito es servir como referencia reproducible de como de buenas son las representaciones internas del backbone para la tarea de clasificacion de texturas, sin reentrenar el ViT.

Es relevante ahora porque la familia DINOv3 se ha consolidado como referencia en representaciones visuales auto-supervisadas de gran escala, y disponer de sondas estandarizadas sobre DTD permite comparar variantes del backbone y otros modelos de vision con una metodologia comun. El acceso esta restringido en Hugging Face y requiere aceptar las condiciones de la licencia DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con sonda lineal de clasificacion; backbone DINOv3 |
| Parametros totales | Aproximadamente 7.000 millones (backbone); la sonda lineal anade una capa de clasificacion de tamano reducido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada 16x16 patch, resolucion de imagen no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 (licencia propia, acceso restringido) |
| Formato de pesos | No disponible en la informacion proporcionada (repo de 0.0 GB) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer de la familia DINOv3, concretamente la variante vit7b16 con patch size de 16 y preentrenamiento en el dataset LVD-1689M, un corpus de imagenes a gran escala curado por Meta. DINOv3 se entrena con objetivos auto-supervisados que combinan destilacion de caracteristicas y aprendizaje contrastivo, lo que produce representaciones densas que funcionan bien como extractor congelado en tareas downstream.

Sobre ese backbone, el autor entrena sondas lineales para DTD (Describable Textures Dataset), un conjunto de imagenes de texturas organizadas en 47 categorias descriptivas. La sonda se ajusta manteniendo congeladas las caracteristicas del ViT, de modo que el rendimiento refleja la calidad de las representaciones y no la capacidad de adaptacion de la cabeza. No se dispone de informacion sobre el numero de tokens de entrenamiento de la sonda, la composicion exacta del dataset ni si se aplico algun ajuste fino adicional.

## Capacidades

- Extraccion de caracteristicas visuales densas mediante el backbone DINOv3 ViT-7B.
- Clasificacion de texturas en las 47 categorias de DTD a traves de la sonda lineal.
- Uso como baseline de evaluacion de representaciones visuales en tareas de clasificacion.
- Inferencia en modo congelado (frozen features) sin necesidad de reentrenar el backbone.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de procesamiento de audio.

## Casos de uso

- Evaluacion de representaciones visuales: usar la sonda como referencia para medir la calidad del backbone DINOv3 ViT-7B frente a otras variantes o modelos de vision en clasificacion de texturas.
- Investigacion en vision auto-supervisada: comparar el rendimiento de sondas lineales sobre distintas capas o checkpoints del backbone para estudiar que informacion codifica cada nivel.
- Clasificacion de texturas en imagenes industriales: aplicar el pipeline backbone mas sonda para inspeccion de materiales, tejidos o superficies donde la textura es la senal discriminante.
- Baseline en pipelines de MLOps: integrar la sonda como punto de comparacion en experimentos de ajuste fino, verificando si un modelo especializado supera la referencia congelada.
- Docencia y reproduccion de experimentos: servir como ejemplo reproducible de como se entrena y evalua una sonda lineal sobre un ViT de gran escala.
- Seleccion de backbone: usar el rendimiento en DTD como uno de los criterios para decidir si DINOv3 ViT-7B es adecuado como extractor en un sistema de vision concreto.
- Analisis de robustez ante texturas: estudiar como se comporta la sonda ante variaciones de iluminacion, escala o dominio dentro de la tarea de texturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de aproximadamente 7.000 millones de parametros requiere del orden de 14 GB en precision FP16 solo para los pesos, mas activaciones y memoria del contexto de imagen; en FP32 se superan los 28 GB. La sonda lineal anade un consumo despreciable.
- GPU recomendadas: A100 40 GB o 80 GB, H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 3090, RTX 4090) para FP16 con batch pequeno.
- Cabe en GPU consumer: si, en RTX 3090 o RTX 4090 con cuantizacion o batch reducido, aunque con margen ajustado.
- Opciones de despliegue: no disponible en la informacion proporcionada; al ser un modelo de vision con backbone ViT, seria desplegable con frameworks de inferencia estandar de PyTorch o con librerias de vision, pero no se documentan opciones concretas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-dtd-probes | ~7.000 M (backbone) | Imagen con patch 16x16 | Clasificacion de texturas DTD | DINOv3 | Acceso restringido |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7.000 M | Imagen con patch 16x16 | Backbone auto-supervisado | DINOv3 | Acceso restringido |
| Otras sondas DTD de vision-model-baselines | No disponible | No disponible | Clasificacion de texturas | No disponible | No disponible |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene un tamano de 0.0 GB y cero descargas, lo que sugiere que los pesos pueden no estar publicados o que el contenido es minimo; verificar antes de usarlo.
- El acceso es restringido (gated): requiere aceptar las condiciones de la licencia DINOv3 en Hugging Face.
- La licencia DINOv3 es propia y puede imponer restricciones al uso comercial; revisar los terminos antes de integrarlo en produccion.
- La sonda esta especializada exclusivamente en DTD (47 categorias de texturas); no generaliza a otras tareas de clasificacion sin reentrenar la cabeza.
- No es un modelo generativo ni soporta lenguaje, tool calling ni agentes.
- No se han publicado datos de sesgos, robustez ni evaluacion fuera de dominio.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de sobreajuste de la sonda al dominio de texturas.
- Sin informacion sobre el numero de imagenes de entrenamiento, particiones ni metricas, lo que dificulta reproducir o validar los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-dtd-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Dataset DTD (referencia): no disponible en la informacion proporcionada
- Paper de DINOv3: no disponible en la informacion proporcionada
- Repositorio vision-model-baselines: no disponible en la informacion proporcionada
