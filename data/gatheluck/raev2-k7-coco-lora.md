# gatheluck/raev2-k7-coco-lora

## Resumen

RAEv2 K7 LoRA para deteccion de objetos en COCO 2017 es un paquete de adaptadores LoRA y cabezas de deteccion entrenados sobre el encoder congelado DINOv3 ViT-L/16 LVD-1689M de Meta. Lo publica el equipo Vision Model Baselines (usuario gatheluck) como material reproducible del articulo *Revisiting Vision Model Baselines in the Deep Learning Era*, concretamente de su figura 3. No es un modelo generativo de lenguaje: es un artefacto de vision por computador orientado a la deteccion de objetos con Faster R-CNN sobre caracteristicas extraidas de DINOv3.

El repositorio contiene tres semillas entrenadas de forma independiente (seed 0, 1 y 2), cada una con 96 tensores LoRA sin fusionar (proyecciones QKV conjuntas y de salida en los 24 bloques del transformer) mas 22 tensores de cabeza de deteccion (8 de piramide de caracteristicas, 6 de propuesta de regiones y 8 de region de interes). El almacenamiento es BF16, con rango y alpha de 16, y cada fichero corresponde al checkpoint final de la epoca 12. El tamano total del repositorio es de 0,1 GB.

Su relevancia es metodologica: sirve como linea base reproducible para evaluar representaciones visuales (en este caso la representacion K7 derivada de RAEv2) en tareas densas de deteccion, con resultados de AP de caja muy consistentes entre semillas (47,431 / 47,429 / 47,240 sobre 100), lo que permite aislar el efecto del encoder del ruido de entrenamiento. No incluye pesos base, imagenes, anotaciones ni codigo upstream de RAEv2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre DINOv3 ViT-L/16 congelado + cabeza Faster R-CNN |
| Parametros totales | no disponible (el repo solo contiene adaptadores LoRA y cabezas; el encoder base se distribuye aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en BF16) |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | DINOv3 License (license_name: dinov3-license, license_link: LICENSE) |
| Formato de pesos | safetensors (BF16), tres ficheros por semilla en `weights/seed-{0,1,2}.safetensors` |

## Arquitectura y entrenamiento

El diseno parte de un encoder ViT-L/16 de DINOv3 (LVD-1689M) que permanece congelado. Sobre el se aplica LoRA de rango 16 y alpha 16 en dos proyecciones por bloque (QKV conjunta y salida) en los 24 bloques del transformer, y se utiliza la representacion K7 tomada de las capas de indice cero 11, 13, 15, 17, 19, 21 y 23 con la normalizacion final no afin adoptada. Sobre esas caracteristicas multi-capa se monta una cabeza de deteccion Faster R-CNN con piramide de caracteristicas simple de cuatro niveles y 256 canales, red de propuesta de regiones (RPN) y 91 slots de salida, usando los IDs de categoria de las anotaciones oficiales de COCO 2017 instances.

Cada semilla se entrena hasta la epoca 12 y se publica como checkpoint final. El preprocesado indicado redimensiona el lado corto a 800 pixeles con un lado largo maximo de 1.333. El paquete no incluye el encoder base: hay que obtenerlo por los canales oficiales de Meta (fichero esperado `dinov3_vitl16_pretrain_lvd1689m-8aa4cbdd.pth`). La carga se hace con `safetensors.torch.load_file`, construyendo el modelo correspondiente, adjuntando LoRA de rango 16 a las dos proyecciones de atencion por bloque, inicializando la cabeza de tarea y copiando los valores guardados tras verificar nombres y formas de todos los parametros entrenables nativos.

## Capacidades

- Deteccion de objetos en imagenes del dominio COCO (80 categorias mas fondo, 91 slots de salida) mediante Faster R-CNN sobre caracteristicas DINOv3.
- Extraccion de caracteristicas visuales multi-capa a traves de la representacion K7 (capas 11, 13, 15, 17, 19, 21 y 23).
- Propuesta de regiones (RPN) y clasificacion/regresion de cajas con supresion no maxima (NMS) en el pipeline estandar de deteccion.
- Reproducibilidad entre semillas: tres checkpoints independientes con AP practicamente identico.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Linea base de investigacion en representaciones visuales: usar los tres checkpoints como referencia fija para comparar nuevos encoders o esquemas de adaptacion en deteccion COCO, aprovechando que el encoder esta congelado y solo se entrena LoRA mas cabeza.
- Estudio de estabilidad de entrenamiento: las tres semillas con AP casi identico permiten medir la varianza del pipeline de deteccion sin contaminacion por diferencias de inicializacion del backbone.
- Prototipado rapido de deteccion sobre DINOv3: cargar un unico fichero safetensors y la cabeza para obtener un detector funcional sin reentrenar el ViT completo, util en entornos con recursos limitados de GPU.
- Evaluacion de la representacion K7: comparar el rendimiento de las capas 11-23 frente a otras combinaciones de capas del mismo encoder en tareas densas.
- Reproduccion de resultados de articulo: verificar las cifras de AP publicadas y auditar el empaquetado (el autor comprobo que la carga independiente preserva cada parametro entrenable y reproduce cajas, scores y etiquetas post-NMS en tres imagenes de validacion).
- Docencia y experimentacion con LoRA en vision: ejemplo concreto de adaptacion de bajo rango sobre un backbone congelado con cabezas de deteccion, reutilizable como plantilla para otros datasets.

## Benchmarks y rendimiento

Resultados publicados por el autor (AP de caja, escala 0-100, sobre COCO 2017):

| Semilla | Bounding-box AP (0-100) |
|---|---:|
| 0 | 47,431 |
| 1 | 47,429 |
| 2 | 47,240 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos. Las cifras proceden de la evaluacion original; la comprobacion de empaquetado no recalculo la metrica sobre el dataset completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo pesa 0,1 GB (adaptadores y cabezas en BF16), pero requiere cargar aparte el encoder DINOv3 ViT-L/16, cuyo consumo depende del framework y del lote.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del ViT-L/16 y el pipeline Faster R-CNN, se espera que requiera GPU con memoria dedicada considerable; no se confirma ningun modelo concreto.
- Compatibilidad con GPU de consumo: no confirmada. No hay datos de que quepa en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: carga mediante `safetensors.torch.load_file` y construccion manual del modelo (LoRA + cabeza Faster R-CNN) sobre el encoder DINOv3. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto, rendimiento o licencia que permitan una comparacion rigurosa. Como referencia cualitativa, el propio articulo del autor (*Revisiting Vision Model Baselines in the Deep Learning Era*) establece lineas base, pero no se aportan cifras de alternativas en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta conversacion ni agentes.
- Entrenado exclusivamente para deteccion en COCO 2017; el rendimiento fuera de ese dominio y de esas 80 categorias no esta caracterizado.
- Requiere el encoder base DINOv3 ViT-L/16, que no se incluye y debe obtenerse por los canales oficiales de Meta con sus propias condiciones de acceso.
- El repositorio no contiene imagenes, anotaciones, pesos base, codigo upstream de RAEv2, decoder, estadisticas latentes ni pesos DiT.
- Licencia DINOv3 License: impone condiciones de redistribucion y uso; es responsabilidad del usuario revisar el fichero LICENSE antes de cualquier uso comercial.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y cajas mal localizadas inherente a cualquier detector.
- Las cifras de AP provienen de la evaluacion original del autor; la verificacion de empaquetado solo cubrio tres imagenes de validacion y no recalculo la metrica completa.
- No se documentan sesgos demograficos ni de dominio; al entrenarse sobre COCO, hereda los sesgos de composicion y anotacion de ese dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-coco-lora
- Recursos del proyecto y articulo: https://gatheluck.github.io/VisionModelBaselines/
- Codigo del proyecto: https://github.com/gatheluck/VisionModelBaselines
- Instrucciones de acceso a DINOv3 (Meta): https://github.com/facebookresearch/dinov3#pretrained-models
- Articulo RAEv2 (Singh et al., *Improved Baselines with Representation Autoencoders*): https://raev2.github.io/
- COCO dataset: https://cocodataset.org/
- Configuracion y checksums: task_config.json (en el repositorio)
- Aviso de atribucion: NOTICE (en el repositorio)
- Licencia: LICENSE (en el repositorio)
