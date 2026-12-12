# gatheluck/dinov3-vitl16-coco2017-linear-probe

## Resumen

DINOv3 ViT-L/16 frozen-feature probes para deteccion de objetos en COCO 2017 es un conjunto de tres cabezales de deteccion (uno por semilla) entrenados sobre el encoder congelado de facebook/dinov3-vitl16-pretrain-lvd1689m. Lo publica el autor gatheluck como parte del proyecto *Revisiting Vision Model Baselines in the Deep Learning Era*, cuyo objetivo es ofrecer lineas base reproducibles y comparables de modelos de vision bajo un protocolo comun de evaluacion. No es un modelo generativo ni un LLM: es un detector de objetos construido sobre caracteristicas congeladas de un ViT-L/16.

La relevancia del artefacto es metodologica: fija un punto de referencia (37,04 ± 0,13 bbox AP en COCO 2017, media de tres semillas) para la fila DINOv3 ViT-L/16 de la Tabla Suplementaria 30 del paper asociado. El repositorio solo contiene los parametros entrenables del detector (0,2 GB en safetensors), no el encoder, que debe descargarse por separado desde el repositorio oficial de Meta. La licencia es la DINOv3 License, no una licencia de codigo abierto estandar.

El modelo resuelve un problema acotado: permitir a investigadores reproducir y auditar la linea base de deteccion sin reentrenar. No esta pensado para despliegue en produccion ni para uso comercial sin revisar antes los terminos de la licencia DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector sobre encoder ViT-L/16 congelado (DINOv3); rejilla final de patch tokens, feature pyramid aprendida, region proposal network y cabezales ROI |
| Parametros totales | No disponible (solo se publican los parametros entrenables del detector; el encoder se obtiene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen, no texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin variantes cuantizadas) |
| Idiomas soportados | No aplica (vision; sin capacidades de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3; license: other) |
| Formato de pesos | safetensors (tres ficheros, uno por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El pipeline parte del encoder DINOv3 ViT-L/16 preentrenado (facebook/dinov3-vitl16-pretrain-lvd1689m), que se mantiene congelado. Sobre la rejilla final de patch tokens se aprende una feature pyramid, seguida de una region proposal network y cabezales ROI para clasificacion y regresion de cajas. Es decir, se trata de un protocolo de *frozen-feature probing*: solo se entrenan los modulos del detector, no el backbone.

El entrenamiento se realiza sobre COCO 2017 con las anotaciones y category IDs oficiales del dataset. Se publican tres ejecuciones con semillas distintas (0, 1 y 2), lo que permite estimar la varianza del resultado. Segun la model card, los tres ficheros exportados reprodujeron las mismas salidas que sus checkpoints de origen en tres imagenes reales de evaluacion cada uno, y las puntuaciones completas provienen de las ejecuciones originales. No se detalla en la informacion disponible el numero de pasos, la resolucion de entrada exacta ni la composicion del dataset mas alla de COCO 2017.

## Capacidades

- Deteccion de objetos en imagenes: produce cajas delimitadoras con puntuacion de clase sobre las categorias de COCO 2017.
- Extraccion de caracteristicas visuales mediante el encoder DINOv3 ViT-L/16 subyacente (congelado).
- Reproducibilidad controlada: tres semillas publicadas con resultados individuales documentados.
- Evaluacion estandarizada: integrado en el banco de pruebas *Vision Model Baselines*.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision-lenguaje, audio ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados academicos: cargar cada fichero safetensors en el modelo de evaluacion correspondiente, verificar claves y formas contra task_config.json y replicar el bbox AP publicado por semilla.
- Auditoria de lineas base: comparar el rendimiento de DINOv3 ViT-L/16 congelado frente a otros backbones bajo el mismo protocolo de probing, sin reentrenar el encoder.
- Investigacion sobre frozen features: medir cuanto de la calidad de deteccion proviene del preentrenamiento del backbone y cuanto de los cabezales, al mantener el encoder fijo.
- Estudio de varianza entre semillas: usar las tres ejecuciones para cuantificar la estabilidad del entrenamiento del detector (±0,13 AP en la media).
- Prototipado de pipelines de deteccion en entornos de investigacion: servir como detector de referencia antes de invertir en fine-tuning completo del backbone.
- Docencia y formacion: ejemplo didactico de arquitectura detectora (FPN + RPN + ROI heads) sobre caracteristicas congeladas, con pesos ligeros (0,2 GB) faciles de distribuir.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| bbox AP (media de 3 semillas) | 37,04 ± 0,13 |
| bbox AP semilla 0 | 37,19 |
| bbox AP semilla 1 | 36,97 |
| bbox AP semilla 2 | 36,96 |

Dataset: COCO 2017 object detection. No se han publicado en la informacion disponible resultados de otras metricas (AP50, AP75, AP small/medium/large) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el encoder ViT-L/16 es el componente dominante y el detector anade cabezales ligeros. Como referencia orientativa, un ViT-L/16 en precision FP16 requiere del orden de varios GB de VRAM, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible en la model card. Por el tamano del backbone, se espera que requiera GPU de clase profesional (A100, H100) o consumer de gama alta (RTX 4090) para inferencia comoda, sin dato confirmado.
- Cabe en GPU consumer: probablemente si en RTX 4090 y similares, pero no confirmado por el autor.
- Opciones de despliegue: no se documentan frameworks especificos (vLLM, TGI, llama.cpp no aplican a vision). El flujo descrito es cargar el encoder congelado por separado y los safetensors del detector en el modelo de evaluacion del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos numericos de otros detectores ni de otras filas del banco de pruebas que permitan una comparacion directa y verificable. Como referencia cualitativa, el propio proyecto *Vision Model Baselines* incluye otras filas comparables (por ejemplo, otros backbones ViT evaluados con el mismo protocolo de frozen-feature probing), pero sus cifras no se detallan en esta ficha.

## Limitaciones y advertencias

- Solo se publican los parametros entrenables del detector; es imprescindible descargar el encoder DINOv3 ViT-L/16 por separado y emparejar claves y formas con task_config.json.
- El repositorio no incluye el codigo de evaluacion ni el pipeline completo; depende de la infraestructura del proyecto Vision Model Baselines.
- Entrenado exclusivamente sobre COCO 2017: las 80 categorias de COCO limitan su aplicacion a dominios fuera de ese conjunto.
- No es un modelo de lenguaje ni multimodal: no procesa texto, no responde preguntas y no soporta instrucciones.
- Licencia DINOv3 License (license: other): no es una licencia de codigo abierto permisiva; es necesario revisar los terminos antes de cualquier uso comercial o redistribucion.
- Riesgo de sesgo heredado del dataset COCO (distribucion de categorias, sesgos geograficos y demograficos de las imagenes) y del backbone DINOv3.
- Riesgo de falsos positivos y negativos propio de un detector con backbone congelado; el AP de 37,04 es moderado y no apto para aplicaciones criticas sin validacion adicional.
- Sin garantias de mantenimiento: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa adopcion y soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-vitl16-coco2017-linear-probe
- Encoder base DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Revision concreta del encoder referenciada en la model card: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m/tree/ea8dc2863c51be0a264bab82070e3e8836b02d51
- Proyecto y recursos del paper: https://gatheluck.github.io/VisionModelBaselines/
- Dataset COCO 2017: https://cocodataset.org/
- Licencia DINOv3: fichero LICENSE del repositorio
- Atribucion: fichero NOTICE del repositorio
