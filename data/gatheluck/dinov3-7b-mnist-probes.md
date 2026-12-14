# gatheluck/dinov3-7b-mnist-probes

## Resumen

DINOv3-7B MNIST Probes es un conjunto de sondas de clasificacion lineal (linear probes) entrenadas sobre las representaciones internas del modelo de vision DINOv3 ViT-7B/16 de Meta, concretamente sobre el checkpoint `facebook/dinov3-vit7b16-pretrain-lvd1689m`. Lo publica el usuario gatheluck bajo el tag `vision-model-baselines`, y su proposito no es servir como modelo de produccion, sino como referencia de evaluacion: mide hasta que punto las features auto-supervisadas de DINOv3 son linealmente separables para la tarea de digitos manuscritos MNIST.

Se trata, por tanto, de un artefacto de investigacion ligado a la familia de baselines de representacion visual. El modelo subyacente es un Vision Transformer de aproximadamente 7.000 millones de parametros con parches de 16x16, preentrenado con el objetivo DINOv3 sobre el dataset LVD-1689M. Las sondas anaden una cabeza de clasificacion de 10 clases (digitos 0-9) sobre las activaciones extraidas de una o varias capas del backbone.

Su relevancia es metodologica: permite comparar la calidad de las representaciones de DINOv3 frente a otros backbones en una tarea trivial y bien conocida, aislando la calidad del feature extractor del entrenamiento de la cabeza. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, tiene un tamano de 0.0 GB (lo que sugiere pesos no materializados o almacenados por referencia) y esta sujeto a acceso restringido (gated) en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-7B/16) DINOv3 con cabezas de sonda lineal para clasificacion |
| Parametros totales | Aproximadamente 7.000 millones en el backbone DINOv3 ViT-7B/16; parametros de las sondas no disponibles |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrada no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | DINOv3 (licencia propia de Meta, etiquetada como `license:other` en Hugging Face) |
| Formato de pesos | No disponible (el repositorio reporta 0.0 GB) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer de Meta perteneciente a la familia DINOv3, en su variante ViT-7B con parches de 16x16 pixeles, preentrenada de forma auto-supervisada sobre el corpus de imagenes LVD-1689M. DINOv3 emplea objetivos de destilacion auto-supervisada con tecnicas de regularizacion tipo Gram anchoring para mantener la calidad de las features densas a lo largo del entrenamiento a gran escala. El modelo base indicado es `facebook/dinov3-vit7b16-pretrain-lvd1689m`.

Sobre ese backbone, este repositorio anade sondas de clasificacion (probes) para MNIST. La informacion disponible no detalla que capa o capas se usan para extraer las activaciones, si el backbone se congela por completo durante el entrenamiento de las sondas, ni cuantos ejemplos de MNIST se emplearon. Tampoco se especifica si hubo ajuste fino del backbone o entrenamiento exclusivo de la cabeza lineal. No se dispone de datos sobre numero de tokens de entrenamiento del backbone mas alla de la referencia al dataset LVD-1689M, ni sobre el uso de RLHF/DPO (no aplicable en un modelo de vision de este tipo).

## Capacidades

- Extraccion de representaciones visuales de alta dimension mediante el backbone DINOv3 ViT-7B/16.
- Clasificacion de imagenes de digitos manuscritos MNIST en 10 clases (0-9) a traves de las sondas lineales.
- Evaluacion de la separabilidad lineal de las features de DINOv3 (uso como baseline de representacion).
- No soporta generacion de texto, razonamiento simbolico, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa lenguaje).
- Sin modo thinking, vision-lenguaje, audio ni otras modalidades mas alla de la imagen.

## Casos de uso

- Benchmark de representaciones visuales: usar las sondas como referencia para medir cuanto aporta DINOv3 frente a otros backbones (CLIP, SigLIP, ViT clasicos) en una tarea controlada como MNIST, comparando accuracy de las sondas lineales.
- Validacion de pipelines de extraccion de features: comprobar que la extraccion de activaciones de una capa concreta del ViT-7B/16 produce resultados coherentes antes de desplegar un sistema de retrieval o clasificacion propio.
- Estudio de la evolucion de features por capa: entrenar sondas equivalentes en distintas profundidades del transformer y comparar su rendimiento para entender donde se codifica la informacion de digitos.
- Docencia e investigacion en auto-supervision: ilustrar el paradigma de linear probing sobre modelos fundacionales de vision con una tarea sencilla y reproducible.
- Punto de partida para fine-tuning ligero: reutilizar la configuracion de sondas como plantilla para adaptar DINOv3 a otros datasets de clasificacion pequenos.
- Auditoria de checkpoints: verificar la integridad y el comportamiento del checkpoint DINOv3 ViT-7B/16 tras su descarga, usando MNIST como test de humo reproducible.
- Referencia en articulos: citar el rendimiento de linear probing de DINOv3 como linea base al publicar nuevos metodos de representacion visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ViT-7B/16 en precision completa requiere del orden de 28 GB solo para pesos en FP16, mas activaciones; en cuantizacion de 8 bits se reduciria a unos 14 GB, aunque no se confirman cuantizaciones soportadas para este checkpoint.
- GPU recomendadas: A100 80 GB o H100 para inferencia en FP16/BF16 sin fragmentar; A100 40 GB o L40S para FP16 con batch pequeno; multiples GPU para entrenamiento de sondas sobre el backbone completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP16 sin cuantizacion o sin offloading a CPU; con cuantizacion a 8 bits podria ser viable en RTX 4090 o RTX 3090 con batch reducido, sujeto a soporte efectivo de cuantizacion.
- Opciones de despliegue: PyTorch/Hugging Face Transformers con `AutoModel` para el backbone, y carga de las sondas mediante el codigo del repositorio; vLLM y llama.cpp no aplican a este tipo de artefacto; TGI no esta orientado a clasificacion de imagenes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-mnist-probes | ~7B (backbone) | No disponible | Clasificacion MNIST con sondas lineales | DINOv3 (`other`) | Gated en Hugging Face |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | No disponible | Backbone auto-supervisado de vision | DINOv3 | Publico en Hugging Face |
| CLIP ViT-L/14 (OpenAI) | ~0,3B | No aplica | Vision-lenguaje, zero-shot | MIT (pesos) | Publico |
| SigLIP ViT-SO400M | ~0,9B | No aplica | Vision-lenguaje, zero-shot | Apache 2.0 | Publico |

La comparativa directa con modelos de vision-lenguaje no es homogenea: este repositorio es un artefacto de evaluacion sobre un backbone de 7B, no un modelo desplegable de proposito general. Frente al backbone original de Meta, la diferencia es la presencia de cabezas de sonda para MNIST y el acceso restringido.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- El repositorio reporta 0.0 GB, por lo que los pesos de las sondas podrian no estar materializados o almacenarse por referencia; verificar antes de usarlo.
- No es un modelo de produccion: es un baseline de evaluacion con una tarea muy acotada (digitos MNIST).
- La licencia DINOv3 (`license:other`) impone condiciones especificas de Meta; revisar los terminos antes de cualquier uso comercial.
- Riesgo de sobreajuste de las sondas si el conjunto de entrenamiento fue pequeno; no se documenta el split utilizado.
- Sin informacion sobre sesgos: al operar solo sobre MNIST, los sesgos relevantes serian los del dataset de digitos (estilos de escritura, desbalance), no documentados aqui.
- Riesgo de alucinacion no aplicable (no genera texto), pero si de clasificaciones erroneas en digitos mal segmentados.
- No soporta otros idiomas ni modalidades; su uso esta limitado a imagenes de entrada compatibles con el preprocesado de DINOv3.
- No hay datos publicados de benchmarks ni de latencia; no debe citarse su rendimiento sin medirlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-mnist-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Perfil del autor: https://huggingface.co/gatheluck
