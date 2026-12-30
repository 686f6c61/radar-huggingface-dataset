# edededdy/DeepKedi-Embed-Base-161M

## Resumen

DeepKedi-Embed-Base-161M es un codificador dual imagen-texto de 161,07 millones de parametros desarrollado por el usuario edededdy dentro de la serie de investigacion abierta DeepKedi. Combina un Vision Transformer de 93,22 millones de parametros con RoPE axial 2D y un codificador de texto bidireccional de 67,86 millones de parametros, entrenado desde cero con perdida sigmoide por pares SigLIP. El modelo se publica bajo licencia Apache 2.0 y solo soporta ingles.

Su relevancia practica radica en dos usos: como modelo autonomo de embeddings para recuperacion y clasificacion zero-shot imagen-texto, con vectores de 768 dimensiones que pueden truncarse a 128 dimensiones manteniendo el 98,1 % de la calidad (Matryoshka Representation Learning), y como backbone visual listo para modelos de lenguaje y vision en la fase 2 del proyecto DeepKedi. El entrenamiento se realizo en una unica GPU durante unas 9,6 horas con un coste aproximado de 8,30 dolares sobre un conjunto de 400K pares imagen-texto de seis fuentes abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual imagen-texto (ViT axial 2D-RoPE + codificador de texto bidireccional) |
| Parametros totales | 161,07 millones (93,22M vision + 67,86M texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para imagenes (resolucion de entrenamiento 256x256); 128 tokens para texto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB, libreria transformers con custom code) |

## Arquitectura y entrenamiento

El modelo es un dual-encoder: un Vision Transformer de 93,22M parametros con RoPE axial 2D, que permite manejar resoluciones y relaciones de aspecto variables y prepara la adaptacion a 512x512 y tiling AnyRes, y un codificador de texto bidireccional de 67,86M parametros. El espacion de embedding es de 768 dimensiones, con cabezas Matryoshka evaluadas a 128, 256, 512 y 768 dimensiones. Se entrena con perdida sigmoide por pares SigLIP, lo que permite obtener probabilidades calibradas de correspondencia imagen-texto via `torch.sigmoid(logits_per_image)`.

El entrenamiento es from-scratch con destilacion offline, tanto relacional como de caracteristicas, desde `google/siglip2-so400m-patch16-256`. El dataset de 400K pares imagen-texto (cuatro pilares abiertos) proviene de `lmms-lab/LLaVA-ReCap-558K`, `pixparse/cc3m-wds`, `lmms-lab/COCO-Caption`, `lmms-lab/flickr30k`, `HuggingFaceM4/the_cauldron` y `AKCIT/docci`. Se ejecutaron 12 epocas (hasta 24.960 pasos), con el mejor checkpoint en el paso 24.250. Como innovacion destaca `get_vlm_features(pixel_values, layer_idx=-2, pixel_shuffle=2)`, que extrae 64 tokens visuales por tile de 256x256 con 2x2 PixelShuffle para conectar con el modelo VLM DeepKedi-404M-A149M-VL. El modelo tambien es compatible con `transformers` mediante `trust_remote_code=True`, con una diferencia absoluta maxima de embedding inferior a 1e-7 frente a la implementacion nativa.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio comun de 768 dimensiones, con truncado Matryoshka a 128, 256 y 512 dimensiones.
- Recuperacion imagen-a-texto y texto-a-imagen en dominios genericos, fotografia humana, texto en escena (OCR) y composicion espacial.
- Clasificacion zero-shot de imagenes mediante similitud coseno o probabilidades sigmoideas calibradas.
- Extraccion de tokens visuales espaciales para modelos VLM (64 tokens por tile de 256x256).
- Preprocesado de imagenes integrado en PyTorch puro (center-crop, bilineal con antialias y normalizacion).
- Entrada de texto sin tokens especiales (`add_special_tokens=False`), con truncado a 128 tokens.
- Soporte nativo en Hugging Face `transformers` y en el paquete `deepkedi`.

## Casos de uso

- Busqueda multimodal en produccion: indexar un catalogo de imagenes y consultar con texto conversacional. Truncar los vectores a 128 dimensiones reduce el indice 6x con una retencion del 98,1 %, ideal para busqueda vectorial a gran escala.
- Etiquetado zero-shot de imagenes en pipelines de clasificacion sin reentrenamiento: comparar la imagen contra una lista de etiquetas textuales y usar `sigmoid(logits_per_image)` como probabilidad calibrada.
- Moderacion de contenido con descripciones textuales: la ruta T2I y la calibracion SigLIP permiten filtrar imagenes que coincidan con categorias prohibidas descritas en texto.
- Recuperacion en dominios con texto en escena: alcanza 10,0 % de Mean R@1 y 30,4 % de I2T R@5 en TextCaps OCR, aprovechable en archivos de carteles o documentos escaneados.
- Recuperacion de composicion espacial: 39,9 % de Mean R@1 en DOCCI, util en consultas del tipo "persona a la izquierda de un arbol".
- Construccion de un VLM de bajo coste: servir como backbone visual con `get_vlm_features` para modelos que requieren 64 tokens visuales por tile, reduciendo el coste de inferencia frente a backbones de mayor tamano.
- Deduplicacion y similitud entre imagenes en conjuntos de datos de investigacion, usando la parte visual del codificador para calcular vecinos cercanos.
- Prototipado rapido en una sola GPU consumer: el modelo de 161M en safetensors (0,6 GB) se carga sin paquete adicional con `transformers` y `trust_remote_code=True`.

## Benchmarks y rendimiento

Resultados publicados por el autor (checkpoint `best`, paso 24.250, 256x256):

| Benchmark | Metrica | Valor | Referencia aleatoria |
|---|---|---|---|
| Retencion multi-dominio (1.500 pares) | Mean R@1 | 24,6 % (25,3 % I2T / 23,8 % T2I) | 0,07 % |
| Retencion multi-dominio (1.500 pares) | R@5 I2T / T2I | 50,7 % / 49,3 % | no disponible |
| Retencion multi-dominio (1.500 pares) | Rango mediano | 5 / 6 sobre 1.500 | 750 |
| DOCCI Spatial/Compositional (500 pares) | Mean R@1 / I2T R@5 | 39,9 % / 75,2 % | 0,2 % (200x) |
| COCO-2017 Human Photo (500 pares) | Mean R@1 / I2T R@5 | 29,7 % / 60,8 % | 0,2 % (149x) |
| TextCaps Scene-Text OCR (500 pares) | Mean R@1 / I2T R@5 | 10,0 % / 30,4 % | 0,2 % (50x) |
| MRL 128-dim | Mean R@1 | 24,1 % (retencion 98,1 %) | no disponible |
| STL-10 zero-shot (sin solapamiento) | Top-1 / Top-5 | 73,7 % / 98,0 % | 10 % (10 clases) |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7 GB de pesos; en fp16/bf16, unos 0,35 GB. Con activaciones y procesado por lotes, se recomienda un minimo de 2-4 GB de VRAM.
- Compatible con cualquier GPU consumer (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) y tambien ejecutable en CPU.
- El entrenamiento se realizo en una sola GPU en RunPod Secure Cloud, pero el modelo acepta despliegue en vLLM, llama.cpp, Ollama o TGI solo si existe soporte para su `architecture` personalizada; no se indica compatibilidad con estas herramientas en la informacion disponible.
- Via de despliegue verificada: `transformers` con `trust_remote_code=True` o el paquete `deepkedi`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Rendimiento R@1 | Disponibilidad |
|---|---|---|---|---|---|
| DeepKedi-Embed-Base-161M | 161,07M | 128 tokens | Apache 2.0 | 24,6 % mean R@1 (evaluacion propia) | Hugging Face |
| `google/siglip2-so400m-patch16-256` | 877,56M | 64 tokens | Apache 2.0 | no disponible en esta ficha (se usa como profesor de destilacion) | Hugging Face |
| `openai/clip-vit-base-patch32` | 151,28M | 77 tokens | MIT | no disponible en esta ficha | Hugging Face |
| `laion/CLIP-ViT-B-32-laion2B-s34B-b79K` | 151,28M | 77 tokens | MIT | no disponible en esta ficha | Hugging Face |

Nota: los valores de los modelos comparados no proceden de la informacion proporcionada, por lo que se marcan como no disponibles; la comparativa valida es la que aporta el propio autor frente a su profesor SigLIP2 y frente a baselines aleatorios.

## Limitaciones y advertencias

- Solo soporta ingles; las consultas en otros idiomas degradaran la calidad sine explicitar.
- Los modelos CLIP tambien presentan sesgos; no se han publicado auditorias de sesgo para este modelo, por lo que debe evaluarse antes de uso en produccion sobre personas.
- El rendimiento absoluto en recuperacion multi-dominio es bajo (24,6 % Mean R@1), muy inferior al de modelos de mayor tamano; el autor lo orienta a entornos con restricciones de recursos y a tareas de bajo coste.
- El conjunto de entrenamiento es limitado (400K pares) y de dominio generico; dominios especializados (medicina, satelite, documentos tecnicos) probablemente caeran por debajo de los niveles reportados.
- El modelo no es un generador; es un codificador dual y no puede producir texto ni responder preguntas libremente.
- La carga requiere `trust_remote_code=True` (codigo personalizado en el repo); conviene revisar el codigo antes de usarlo en entornos cerrados.
- Las imagenes se preprocesan con center-crop y normalizacion propios; usar otra normalizacion degrada las similitudes.
- No hay informacion publicada sobre latencia, throughput ni cuantizaciones; el despliegue en servidores de alto rendimiento no esta documentado.
- No es un modelo maduro: el repo lleva 0 descargas y 0 likes en el momento de la consulta, y los benchmarks son autoinformados sin evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/edededdy/DeepKedi-Embed-Base-161M
- Repositorio del proyecto: https://github.com/EdmundMartin/DeepKedi
- Modelo profesor de destilacion: https://huggingface.co/google/siglip2-so400m-patch16-256
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/lmms-lab/LLaVA-ReCap-558K
  - https://huggingface.co/datasets/pixparse/cc3m-wds
  - https://huggingface.co/datasets/lmms-lab/COCO-Caption
  - https://huggingface.co/datasets/lmms-lab/flickr30k
  - https://huggingface.co/datasets/HuggingFaceM4/the_cauldron
  - https://huggingface.co/datasets/AKCIT/docci
