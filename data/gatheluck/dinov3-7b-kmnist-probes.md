# gatheluck/dinov3-7b-kmnist-probes

## Resumen

DINOv3-7B KMNIST Probes es un conjunto de sondas lineales (linear probes) entrenadas sobre el modelo base facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de aproximadamente 7.000 millones de parametros desarrollado por Meta (Facebook AI Research) dentro de la familia DINOv3. El repositorio lo publica el usuario gatheluck bajo la etiqueta vision-model-baselines, y su proposito no es el de un modelo generativo, sino el de servir como referencia (baseline) para evaluar la calidad de las representaciones internas del backbone DINOv3 en la tarea de clasificacion de imagenes del dataset KMNIST (Kuzushiji-MNIST).

El artefacto es, por tanto, un probe de clasificacion de imagenes: se congela el backbone ViT-7B y se entrena una cabeza lineal sobre las caracteristicas extraidas para predecir las 10 clases de digitos japoneses Kuzushiji. Este tipo de repositorios son habituales en la investigacion de representaciones visuales (representation learning) y permiten comparar de forma estandarizada cuanto conocimiento visual codifica un backbone sin necesidad de fine-tuning completo.

Su relevancia es metodologica: ofrece un punto de referencia reproducible para medir la transferibilidad de DINOv3 a dominios de imagenes en escala de grises y bajo resolucion (28x28), un regimen muy distinto al de las imagenes naturales a alta resolucion con las que se preentrena DINOv3. El repositorio esta vacio (0.0 GB) y el acceso es restringido, por lo que su utilidad practica inmediata es limitada sin aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) base DINOv3 + cabeza lineal de clasificacion (probe) |
| Parametros totales | aproximadamente 7.000 millones (backbone ViT-7B); tamano del probe no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | dinov3 (licencia especifica de DINOv3; acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repo de 0.0 GB; probablemente pesos del probe, no del backbone) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer de la familia DINOv3 (variante vit7b16, con patch size 16), preentrenado por Meta mediante aprendizaje autosupervisado sobre el dataset LVD-1689M (un corpus de aproximadamente 1.689 millones de imagenes). DINOv3 emplea destilacion de un teacher auto-supervisado y tecnicas de regularizacion de representaciones (como Gram anchoring) para evitar el colapso de caracteristicas en modelos de gran escala.

Sobre ese backbone congelado, este repositorio entrena un probe lineal para KMNIST: se extraen embeddings de las imagenes de 28x28 (probablemente redimensionadas a la resolucion de entrada del ViT, 224x224 o similar) y se ajusta una capa lineal de 10 salidas. No hay informacion disponible sobre el numero de pasos de entrenamiento, la composicion exacta del dataset de entrenamiento del probe, ni si se aplico data augmentation. No se trata de un modelo con RLHF ni con decodificacion especulativa; es un clasificador de vision.

## Capacidades

- Clasificacion de imagenes en 10 clases correspondientes a los caracteres Kuzushiji de KMNIST.
- Extraccion de caracteristicas visuales de alta calidad mediante el backbone DINOv3 ViT-7B (utilizable como extractor congelado para otras tareas).
- Evaluacion de la calidad de representaciones (linear probing) como baseline metodologico.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Evaluacion de backbones de vision: sirve como referencia para comparar la transferibilidad de DINOv3 frente a otros backbones (CLIP, SigLIP, ViT clasico) en tareas de clasificacion de caracteres, midiendo la precision del probe lineal sobre KMNIST.
- Investigacion en representation learning: permite estudiar como varian las representaciones de un ViT de 7B cuando se evalua en imagenes en escala de grises de 28x28, un dominio alejado del preentrenamiento.
- Docencia y reproduccion de experimentos: util como ejemplo reproducible de linear probing sobre un backbone congelado en cursos de vision por computador.
- Baseline para fine-tuning: el probe puede servir de punto de partida para comparar con fine-tuning completo o LoRA sobre KMNIST.
- Analisis de robustez de dominio: permite medir la degradacion de rendimiento al pasar de imagenes naturales a caracteres manuscritos japoneses.
- Referencia en pipelines de evaluacion interna: integrable en suites de evaluacion de modelos de vision para equipos que ya usan DINOv3 como backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ViT-7B en precision FP16 requiere del orden de 14 GB solo para los pesos; en FP32, aproximadamente 28 GB. El probe lineal anade un coste despreciable.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB (esta ultima suficiente para FP16, ajustada para FP32).
- Cabe en GPU consumer: si, en RTX 4090 24 GB con cuantizacion o FP16; en GPUs de 16 GB probablemente requiera cuantizacion a 8 bits (no documentada en el repo).
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de vision, lo habitual seria PyTorch/TorchScript o ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-kmnist-probes | ~7B (backbone) + probe | Clasificacion KMNIST | no aplica | dinov3 (restringida) | Gated en HF |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | Backbone vision autosupervisado | no aplica | dinov3 | Publico en HF |
| facebook/dinov2-large | ~300M | Backbone vision autosupervisado | no aplica | Apache 2.0 (DINOv2) | Publico en HF |
| openai/clip-vit-large-patch14 | ~428M | Vision-lenguaje | 77 tokens texto | MIT | Publico en HF |

## Limitaciones y advertencias

- El repositorio aparece con tamano de 0.0 GB, por lo que los pesos pueden no estar disponibles o el repo puede estar incompleto.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar el modelo.
- Es un probe especifico para KMNIST; no es un modelo de proposito general ni un generador de texto.
- La licencia dinov3 impone condiciones especificas de uso comercial que deben revisarse antes de cualquier despliegue en produccion.
- No hay informacion sobre sesgos, datos de entrenamiento del probe ni metricas de rendimiento, lo que impide evaluar su calidad objetiva.
- El modelo base DINOv3 es un backbone de vision: no procesa lenguaje, por lo que no aplican riesgos de alucinacion textual, pero si posibles sesgos visuales heredados del preentrenamiento en LVD-1689M.
- No se documentan limitaciones de contexto ni de idioma porque no son aplicables a esta tarea.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-kmnist-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Dataset KMNIST: https://github.com/rois-codh/kmnist
- Paper DINOv3: no disponible en la informacion proporcionada.
- Blog o demo oficial de DINOv3: no disponible en la informacion proporcionada.
