# 1aurent/vit_base_patch16_224.usfmae

## Resumen

USF-MAE (Ultrasound Self-Supervised Foundation Model with Masked Autoencoding) es un modelo de vision auto-supervisado especializado en imagenes de ecografia. Este repositorio concreto, `vit_base_patch16_224.usfmae`, contiene unicamente el encoder ViT-Base del modelo original, portado al formato de timm como extractor de caracteristicas (`num_classes=0`). El modelo fue desarrollado por Youssef Megahed, Robin Ducharme, Aylin Erman, Mark Walker, Steven Hawken y Adrian D.C. Chan, y se publica con licencia MIT.

El modelo resuelve el problema de la escasez de datos etiquetados en imagen medica ecografica: en lugar de entrenar desde cero con supervision, se preentrena de forma auto-supervisada con enmascaramiento de parches (MAE) sobre aproximadamente 370.000 imagenes de ecografia 2D y 3D procedentes de 46 conjuntos de datos abiertos (OpenUS-46). El resultado es un backbone que produce embeddings de 768 dimensiones utiles para tareas posteriores de clasificacion, segmentacion o recuperacion de imagenes medicas.

Es relevante ahora porque los modelos fundacionales auto-supervisados estan demostrando transferencia solida a dominios medicos con pocas etiquetas, y este es uno de los primeros encoders ViT publicados especificamente para ecografia en el ecosistema timm, lo que facilita su integracion en pipelines existentes con una sola linea de codigo. Su tamano contenido (85,8 millones de parametros) y su licencia permisiva lo hacen accesible para investigacion y despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base), encoder de un masked autoencoder (MAE) |
| Parametros totales | 85.798.656 (85,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224x3) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano de entrada | 224 x 224 x 3 |
| Tamano de parche | 16 x 16 x 3 |
| Dimension del embedding | 768 (token CLS) |
| Libreria | timm |
| Tamano del repositorio | 0,3 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

La arquitectura es un ViT-Base estandar con parches de 16x16 y 768 dimensiones de embedding, empleado como encoder dentro de un esquema de masked autoencoding. Durante el preentrenamiento se enmascara el 25 % de los parches y el modelo reconstruye la imagen; solo el encoder se conserva en este repositorio, ya que el decodificador MAE se uso unicamente en el preentrenamiento. El modelo se inicializo a partir de pesos MAE de ImageNet-21k y se entreno durante 100 epocas (checkpoint recomendado por los autores).

Los datos de entrenamiento consisten en aproximadamente 370.000 imagenes de ecografia sin etiquetar de tipo 2D y 3D, agregadas de 46 conjuntos de datos de codigo abierto (OpenUS-46). El preentrenamiento es puramente auto-supervisado, sin RLHF ni DPO (no aplica a un modelo de vision). El preprocesado de evaluacion, segun el codigo original, consiste en redimensionar a 224x224 con interpolacion NEAREST, escalar a [0,1] y normalizar con media y desviacion tipica de ImageNet.

## Capacidades

- Extraccion de caracteristicas visuales: genera un embedding de 768 dimensiones por imagen a partir del token CLS.
- Representaciones transferibles para imagen medica ecografica (2D y 3D) gracias al preentrenamiento especifico de dominio.
- Base para clasificacion, segmentacion, deteccion o recuperacion por similitud mediante fine-tuning sobre el encoder.
- Compatible con el ecosistema timm: carga directa desde el Hub y transformaciones automaticas via `timm.data.resolve_model_data_config`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa ni audio; es exclusivamente un extractor de caracteristicas.

## Casos de uso

- Clasificacion de patologias ecograficas con pocas etiquetas: se congela o se hace fine-tuning ligero del encoder sobre un conjunto pequeno de imagenes etiquetadas (por ejemplo, higado graso o nodulos tiroideos), aprovechando que el preentrenamiento ya ha capturado texturas y estructuras ecogenicas.
- Recuperacion de imagenes medicas por similitud: los embeddings de 768 dimensiones permiten construir indices vectoriales para buscar estudios ecograficos visualmente similares en un archivo clinico, util para docencia y control de calidad.
- Preprocesado para segmentacion de organos: el encoder sirve como backbone de una U-Net o un decodificador tipo SegFormer para delimitar contornos anatomicos en ecografia abdominal o cardiaca.
- Deteccion de artefactos y control de calidad: clasificar imagenes ecograficas mal adquiridas (sombra acustica excesiva, desenfoque) entrenando una cabeza de clasificacion sobre los embeddings.
- Investigacion en modelos fundacionales medicos: punto de partida para experimentos de transferencia entre modalidades (ecografia a radiografia o resonancia) comparando con backbones genericos tipo ImageNet.
- Agrupamiento no supervisado de estudios: usar los embeddings para clustering de grandes volumenes de ecografias sin etiquetar y descubrir subpoblaciones o protocolos de adquisicion.
- Integracion en pipelines de triaje: extraer caracteristicas en lote para priorizar estudios sospechosos antes de la revision radiologica, dado el bajo coste computacional del ViT-Base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para el modelo (85,8 M de parametros, ~343 MB en fp32); en fp16 alrededor de 170 MB de pesos, mas memoria de activaciones segun el tamano de lote.
- GPU recomendadas: cualquier GPU moderna; cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, incluso en iGPU/CPU para inferencia por lotes pequenos.
- Opciones de despliegue: timm (carga directa desde el Hub), PyTorch, exportacion a ONNX o TorchScript; no aplica vLLM, llama.cpp ni Ollama por ser un modelo de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un ViT-Base con entrada 224x224, el coste por imagen es bajo y permite procesamiento por lotes en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio de preentrenamiento | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_base_patch16_224.usfmae | 85,8 M | ~370K ecografias (OpenUS-46) | 224x224x3 | MIT | Hugging Face (timm) |
| ViT-Base (ImageNet-21k, timm) | ~86 M | ImageNet-21k (imagenes naturales) | 224x224x3 | Apache 2.0 / MIT segun checkpoint | Hugging Face (timm) |
| DINOv2 ViT-B/14 | ~86 M | LVD-142M (imagenes naturales) | 224x224 (parche 14) | Apache 2.0 | Hugging Face / repositorio oficial |
| BiomedCLIP ViT-B/16 | ~86 M | 15M pares imagen-texto biomedicos | 224x224x3 | MIT | Hugging Face |

La ventaja diferencial de USF-MAE frente a backbones genericos es el preentrenamiento especifico en ecografia; frente a modelos biomedicos multimodales como BiomedCLIP, ofrece un encoder visual puro y ligero sin componente de texto. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision sin capacidades de lenguaje: no genera texto, no responde preguntas y no soporta tool calling.
- Sesgos potenciales derivados de la composicion de OpenUS-46: la distribucion de fabricantes de ecografos, protocolos y poblaciones de los 46 conjuntos de datos puede no representar todos los entornos clinicos.
- Riesgo de generalizacion limitada a modalidades no ecograficas (radiografia, resonancia, tomografia) sin fine-tuning.
- No es un dispositivo medico: no debe usarse para diagnostico clinico sin validacion regulatoria y supervision profesional.
- El repositorio contiene solo el encoder; no incluye el decodificador MAE ni cabezas de tarea, por lo que requiere fine-tuning para cualquier tarea supervisada.
- El preprocesado debe respetarse (resize NEAREST, normalizacion ImageNet) para reproducir el comportamiento esperado.
- Licencia MIT permisiva para uso comercial, pero sin garantias implicitas del autor.
- No hay informacion publicada sobre robustez ante dominios fuera de distribucion ni sobre calibracion de embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/1aurent/vit_base_patch16_224.usfmae
- Repositorio original: https://github.com/Yusufii9/USF-MAE
- Paper arXiv: https://arxiv.org/abs/2510.22990
- Publicacion en Biomedical Signal Processing and Control: https://www.sciencedirect.com/science/article/pii/S1746809426008670
- DOI: https://doi.org/10.1016/j.bspc.2026.110313
- Framework MAE (Facebook Research): https://github.com/facebookresearch/mae
- Licencia: https://github.com/Yusufii9/USF-MAE/blob/main/LICENSE
