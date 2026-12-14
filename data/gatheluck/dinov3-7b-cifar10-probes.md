# gatheluck/dinov3-7b-cifar10-probes

## Resumen

`gatheluck/dinov3-7b-cifar10-probes` es un conjunto de sondas lineales (linear probes) entrenadas sobre el modelo base `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer de Meta con aproximadamente 7.000 millones de parametros y parches de 16x16 pixeles. El repositorio lo publica el usuario gatheluck dentro de la coleccion "vision-model-baselines", cuyo objetivo es establecer lineas base reproducibles para clasificacion de imagenes sobre el dataset CIFAR-10. No se trata de un modelo generativo ni de un clasificador entrenado de extremo a extremo, sino de un artefacto de evaluacion: las sondas se ajustan sobre las representaciones congeladas del backbone DINOv3.

La relevancia de esta ficha es acotada pero clara: sirve como referencia para medir la calidad de las representaciones de DINOv3 ViT-7B en una tarea de clasificacion de baja resolucion (CIFAR-10, imagenes de 32x32 ampliadas a la entrada del ViT). Al mantener el backbone congelado y entrenar solo una capa lineal, se aisla la calidad del espacio de caracteristicas del modelo preentrenado, lo que permite comparar arquitecturas y tamanos sin el ruido de un fine-tuning completo.

El repositorio tiene un tamano de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y su acceso esta restringido (gated): requiere aceptar condiciones en Hugging Face. La informacion publica disponible es muy limitada: no se detallan hiperparametros de entrenamiento de las sondas, resultados numericos ni composicion exacta de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con parches 16x16; sondas lineales sobre el backbone congelado |
| Parametros totales | Aproximadamente 7.000 millones en el backbone DINOv3 ViT-7B (cifra no confirmada en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 (licencia "other", acceso restringido con aceptacion de condiciones) |
| Formato de pesos | No disponible en la informacion proporcionada |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un ViT de gran escala preentrenado por Meta con el metodo DINOv3 (autodistilacion sin etiquetas) sobre el dataset LVD-1689M. DINOv3 produce representaciones densas de alta calidad que se usan habitualmente como extractor de caracteristicas congelado en tareas downstream. El sufijo "vit7b16" indica ViT de 7B parametros con patch size 16.

Sobre ese backbone, este repositorio anade sondas lineales para CIFAR-10: se extraen embeddings de las imagenes y se entrena una capa de clasificacion (probablemente regresion logistica o una unica capa densa) manteniendo el ViT congelado. Es el protocolo estandar de evaluacion lineal (linear probing) para medir la calidad de las representaciones. No se dispone de informacion sobre el numero de epocas, la estrategia de extraccion (CLS token, pooling de parches, capas intermedias), la resolucion de entrada empleada ni si se aplico augmentacion. Tampoco se documenta si las sondas cubren las 10 clases de CIFAR-10 de forma completa o solo un subconjunto.

## Capacidades

- Extraccion de caracteristicas visuales densas mediante el backbone DINOv3 ViT-7B.
- Clasificacion de imagenes en las 10 clases de CIFAR-10 mediante la sonda lineal incluida (si el repositorio contiene los pesos de dicha sonda).
- Evaluacion de la calidad de representaciones de DINOv3 en tareas de baja resolucion.
- Uso como linea base (baseline) reproducible en experimentos de vision.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la vision por clasificacion.

## Casos de uso

- Evaluacion de representaciones: usar las sondas como referencia para comparar el rendimiento de DINOv3 ViT-7B frente a otros backbones (CLIP, SigLIP, ViT clasico) en CIFAR-10 con el mismo protocolo lineal.
- Seleccion de backbone para produccion: si un pipeline de clasificacion de imagenes de baja resolucion necesita un extractor congelado, estos resultados ayudan a decidir si DINOv3 ViT-7B justifica su coste frente a alternativas mas pequenas.
- Reproduccion de experimentos: investigadores que quieran replicar la linea base publicada en la coleccion "vision-model-baselines" y verificar cifras.
- Docencia y formacion: ejemplo practico de linear probing sobre un ViT de gran escala para explicar la diferencia entre evaluacion lineal y fine-tuning.
- Analisis de transferibilidad: medir cuanto de la calidad de DINOv3 en dominios naturales se traslada a imagenes de 32x32, un regimen de baja resolucion poco habitual en el preentrenamiento.
- Punto de partida para fine-tuning: las sondas pueden servir de inicializacion o de referencia antes de un ajuste completo del backbone en tareas de clasificacion de imagenes pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye precision en CIFAR-10, accuracy por clase, ni comparaciones numericas con otras sondas o backbones.

## Requisitos de hardware

- VRAM estimada para inferencia del backbone ViT-7B: en precision fp16 se requieren aproximadamente 14 GB solo para los pesos; en bf16 similar. En fp32, unos 28 GB. La sonda lineal anade un coste despreciable.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer con 24 GB o mas (RTX 3090, RTX 4090) para fp16. Para fp32 se necesita una GPU de 32 GB o mas.
- Cabe en GPU consumer: si, en RTX 3090/4090 con cuantizacion o fp16, siempre que la resolucion de entrada y el tamano de batch sean moderados.
- Opciones de despliegue: PyTorch/Hugging Face Transformers o timm para el backbone; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-cifar10-probes | ~7B (backbone) + sonda lineal | Imagen 32x32 (CIFAR-10) | Clasificacion lineal | DINOv3 (restringida) | Gated en HF |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | Imagen (resolucion variable) | Backbone de vision | DINOv3 (restringida) | Gated en HF |
| Sondas lineales sobre ViT-L/14 o ViT-B/16 (p. ej. CLIP) | 300M-1.000M | Imagen | Clasificacion lineal | MIT / Apache-2.0 (segun modelo) | Publicas |

No se dispone de datos numericos para comparar el rendimiento real de estas alternativas en CIFAR-10 con este repositorio.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face; no es de descarga libre.
- Licencia DINOv3: impone restricciones de uso comercial que deben revisarse antes de cualquier aplicacion en produccion.
- Ambito muy acotado: las sondas estan entrenadas exclusivamente para CIFAR-10; no generalizan a otras tareas ni datasets sin reentrenamiento.
- Sin documentacion de hiperparametros ni resultados: la ausencia de cifras impide validar la calidad de las sondas sin ejecutarlas.
- Riesgo de sobreajuste en la sonda: con solo 10 clases y un backbone de 7B, la sonda lineal puede saturar y no discriminar bien entre backbones.
- Baja resolucion: CIFAR-10 usa imagenes de 32x32, muy por debajo de la resolucion tipica de preentrenamiento de DINOv3, lo que puede infravalorar el backbone.
- Sin capacidades de lenguaje, agentes ni tool calling; no es adecuado para tareas de texto.
- No se documentan sesgos especificos, pero hereda los del dataset de preentrenamiento LVD-1689M.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-cifar10-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Coleccion "vision-model-baselines" (referenciada en los tags del repositorio; no se proporciona URL directa)
- Paper de DINOv3: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
