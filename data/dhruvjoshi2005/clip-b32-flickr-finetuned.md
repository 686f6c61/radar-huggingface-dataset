# DhruvJoshi2005/clip-b32-flickr-finetuned

## Resumen

`DhruvJoshi2005/clip-b32-flickr-finetuned` es un ajuste fino de `openai/clip-vit-base-patch32` orientado a recuperación texto-imagen (text-to-image retrieval) sobre el conjunto de datos Flickr8k. Lo desarrolla DhruvJoshi2005, un autor individual, y su proposito es mejorar la alineacion entre descripciones textuales y fotografias cotidianas respecto al CLIP original de OpenAI, manteniendo el mismo espacio latente contrastivo bimodal.

El modelo parte de la arquitectura CLIP ViT-B/32 (Vision Transformer con parches de 32x32 y encoder de texto tipo transformer), con 151.277.312 parametros totales y un repositorio de 0,6 GB en formato safetensors. El ajuste se realizo sobre las 6.000 imagenes de entrenamiento del split Karpathy de Flickr8k, con 5 leyendas por imagen, mediante perdida contrastiva simetrica InfoNCE.

Es relevante para quien necesite un encoder texto-imagen ligero, con licencia MIT y compatible con la libreria transformers, que supera en recuperacion texto-imagen al CLIP B/32 zero-shot e incluso al CLIP L/14 zero-shot en el test de Flickr8k segun los datos del autor. No obstante, es un modelo de nicho (22 descargas, 0 likes en el momento de la consulta) y su mejora esta acotada al dominio de fotografias cotidianas de Flickr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (Vision Transformer patch 32 + encoder de texto transformer) |
| Parametros totales | 151.277.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens para el encoder de texto (valor estandar de CLIP ViT-B/32; no especificado en la model card) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; al ser compatible con transformers puede convertirse a fp16, int8 o GGUF, pero no se aportan artefactos) |
| Idiomas soportados | no disponible (la model card no declara idiomas; CLIP base esta entrenado principalmente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura CLIP ViT-B/32 de OpenAI: un encoder visual basado en Vision Transformer con parches de 32x32 y un encoder de texto transformer, ambos proyectados a un espacio comun para el calculo de similitud coseno. El ajuste fino se realiza con perdida contrastiva simetrica InfoNCE en ambas direcciones (imagen→texto y texto→imagen), con la temperatura fijada en 100.

El entrenamiento usa AdamW con learning rate 5e-6, weight decay 0,1, un 10% de warm-up lineal seguido de decaimiento coseno, batch size 128 y 10 epocas, con autocast fp16 y gradient checkpointing, sobre una unica GPU NVIDIA RTX 5050 Laptop (aproximadamente 9 minutos). La mejor epoca se selecciona sobre el split de validacion usando la media de R@1/5/10 en ambas direcciones. El conjunto de entrenamiento son las 6.000 imagenes del split Karpathy de Flickr8k con 5 leyendas cada una. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo contrastivo de este tipo.

## Capacidades

- Recuperacion texto-imagen: dado un texto, devuelve las imagenes mas probables del corpus indexado.
- Recuperacion imagen-texto: dada una imagen, devuelve las leyendas mas probables.
- Clasificacion de imagenes zero-shot mediante comparacion de embeddings con prompts textuales.
- Generacion de embeddings multimodales para indexacion y busqueda semantica.
- Extraccion de caracteristicas visuales y textuales para tareas downstream (clustering, deduplicacion, filtrado).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto ni imagenes.
- Capacidades multilingues: no disponibles; el CLIP base esta entrenado principalmente en ingles.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: indexar los embeddings visuales de un corpus de fotografias y consultar con lenguaje natural; el ajuste sobre Flickr8k mejora la precision en escenas cotidianas frente al CLIP zero-shot.
- Organizacion automatica de fototecas personales: clasificar imagenes por descripcion textual (por ejemplo, "nino jugando en la playa") usando zero-shot-image-classification con etiquetas definidas por el usuario.
- Moderacion y filtrado de contenido: comparar imagenes con descripciones textuales de politicas para detectar coincidencias aproximadas, aprovechando la recuperacion texto-imagen.
- Anotacion asistida de datasets: generar candidatos de leyenda para imagenes nuevas mediante recuperacion imagen-texto sobre un corpus de leyendas existente.
- Evaluacion de sistemas de captioning: usar el modelo como metrica de similitud texto-imagen para puntuar leyendas generadas por otros sistemas.
- Prototipos de busqueda multimodal en entornos con recursos limitados: al ser un ViT-B/32 de 151 millones de parametros y 0,6 GB, cabe en GPUs de consumo y permite iteracion rapida.
- Deduplicacion y clustering visual: agrupar imagenes por similitud de embeddings para limpiar datasets de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de Flickr8k (1.000 imagenes, 5.000 consultas de leyenda):

| Modelo | T→I R@1 | T→I R@5 | T→I R@10 | MRR | I→T R@1 | Recall medio |
|---|---|---|---|---|---|---|
| CLIP B/32 zero-shot | 53,8 | 80,8 | 88,9 | 0,659 | 71,2 | 80,4 |
| CLIP L/14 zero-shot | 61,7 | 86,4 | 92,8 | 0,725 | 77,3 | 85,0 |
| Este modelo | 68,6 | 90,6 | 95,6 | 0,783 | 82,2 | 88,4 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, algo logico dado que no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1,2 GB en fp32 y alrededor de 0,3-0,6 GB en fp16, segun el tamano del repositorio y los 151 millones de parametros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una RTX 5050 Laptop, lo que indica que el ajuste fino es viable en hardware de consumo.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (CLIPModel y CLIPProcessor), y potencialmente ONNX Runtime u otros runners compatibles con transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos generativos).
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de entrenamiento (aproximadamente 9 minutos en una RTX 5050 Laptop).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | T→I R@1 (Flickr8k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CLIP B/32 fine-tuned) | 151,3 M | 77 tokens (estandar CLIP) | 68,6 | MIT | Hugging Face |
| openai/clip-vit-base-patch32 | 151,3 M | 77 tokens | 53,8 | MIT | Hugging Face |
| openai/clip-vit-large-patch14 | aproximadamente 428 M | 77 tokens | 61,7 | MIT | Hugging Face |

La comparativa se limita a los datos aportados por el autor en la model card; no se dispone de informacion sobre otros ajustes de CLIP comparables ni sobre variantes como SigLIP u OpenCLIP en la informacion proporcionada.

## Limitaciones y advertencias

- Debil en conteo ("three hoops"), negacion ("not water") y vinculacion de atributos a objetos ("the woman on the right in a red scarf"), tal como reconoce el autor.
- Ajustado sobre fotografias cotidianas de Flickr8k; puede no generalizar bien a otros dominios (medico, satelital, industrial, etc.).
- Riesgo de alucinacion en el sentido de recuperaciones incorrectas: al ser un modelo de similitud, puede devolver imagenes o leyendas plausibles pero erroneas, especialmente con consultas ambiguas.
- Idiomas: no declarados; el CLIP base esta entrenado principalmente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia MIT, permisiva para uso comercial, pero el modelo base de OpenAI tambien es MIT; conviene verificar la cadena de licencias en produccion.
- Modelo de nicho con pocas descargas y sin validacion independiente; los resultados de benchmarks son los declarados por el autor y no han sido replicados.
- No es un modelo generativo: no debe usarse para captioning generativo ni para responder preguntas en lenguaje natural.
- La longitud de contexto del encoder de texto (77 tokens) limita la complejidad de las consultas.

## Enlaces

- Hugging Face: https://huggingface.co/DhruvJoshi2005/clip-b32-flickr-finetuned
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch32
- Dataset Flickr8k (referencia): https://huggingface.co/datasets/jxie/flickr8k
- Paper CLIP (Radford et al., 2021): https://arxiv.org/abs/2103.00020
- Repositorio oficial CLIP de OpenAI: https://github.com/openai/CLIP
