# birder-project/pe_core_s16

## Resumen

PE-Core-S16 en formato Birder CLIP es un codificador dual imagen-texto de 87,2 millones de parametros derivado del modelo PE-Core-S16-384 de Meta (Bolya et al., 2025), convertido al formato de la libreria birder-clip por el proyecto birder-project. Su proposito es la clasificacion de imagenes zero-shot y la recuperacion imagen-texto: proyecta imagenes de 384 x 384 pixeles y textos de hasta 32 tokens a un espacio comun de embeddings de 512 dimensiones, de modo que la similitud coseno entre ambos determina la correspondencia semantica.

El modelo emplea un ViT S/16 con Rotary Position Embedding (RoPEi) como codificador visual y un codificador de texto emparejado, siguiendo la arquitectura de Perception Encoder. Al estar empaquetado para birder-clip, la carga, el preprocesado y la tokenizacion se resuelven con llamadas propias de la libreria, sin depender del codigo original de perception_models.

Es relevante porque ofrece, bajo licencia Apache 2.0 y con un peso de repositorio de 0,3 GB, una alternativa ligera y de codigo abierto a CLIP y SigLIP para tareas de vision-lenguaje sin ajuste fino. La fecha de creacion del repositorio (diciembre de 2026) y sus cero descargas indican que se trata de una publicacion reciente y poco adoptada todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual CLIP imagen-texto; ViT S/16 con Rotary Position Embedding (RoPEi) en la rama visual |
| Parametros totales | 87,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens de texto; imagen de entrada de 384 x 384 pixeles |
| Tipos de cuantizacion | no disponible (pesos PyTorch en el repo; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles; la model card solo documenta prompt de texto en ingles en los ejemplos |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 0,3 GB); no se documenta safetensors ni GGUF |
| Dimension del embedding | 512 |
| Libreria | birder-clip |

## Arquitectura y entrenamiento

El modelo es un codificador dual de tipo CLIP: una rama visual basada en Vision Transformer pequeno con patch de 16 x 16 y una rama de texto, ambas proyectadas a un espacio compartido de 512 dimensiones. La rama visual incorpora Rotary Position Embedding para ViT (RoPEi, Heo et al., 2024), tecnica que codifica la posicion espacial mediante rotaciones en lugar de embeddings posicionales absolutos aprendidos, lo que facilita la generalizacion a resoluciones distintas de la de entrenamiento. La ficha no detalla datos del codificador de texto ni el numero de capas y cabezas de atencion.

No se han publicado en la informacion disponible detalles sobre el corpus de entrenamiento (numero de pares imagen-texto, composicion, filtrado), ni sobre si se aplicaron etapas de ajuste con datos de instrucciones o preferencias. El modelo base, facebook/PE-Core-S16-384, proviene del trabajo Perception Encoder, cuyos autores argumentan que los mejores embeddings visuales no se encuentran en la salida final de la red; la ficha no explica que cambios concretos aplico la conversion de birder-project sobre los pesos originales.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de probabilidades entre nombres de clase codificados como texto.
- Recuperacion imagen-texto y texto-imagen mediante similitud coseno entre embeddings normalizados de 512 dimensiones.
- Extraccion de embeddings de imagen y de texto por separado (metodos `encode_image` y `encode_text`).
- Procesamiento de imagenes RGB de 384 x 384 pixeles con transformacion de inferencia respaldada por estadisticas RGB del modelo.
- Uso de prompts libremente definidos por el usuario; la model card no documenta un conjunto predefinido de plantillas.
- Capacidades de generacion de texto, razonamiento, codigo, tool calling y uso agentico: no disponibles; es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en catalogos biologicos o de producto: codificar las etiquetas candidatas como texto y elegir la clase de mayor probabilidad sin entrenar un clasificador, aprovechando el espacio compartido de 512 dimensiones.
- Busqueda semantica en bibliotecas de imagenes: precalcular embeddings de 512 dimensiones con `encode_image` y consultar con embeddings de texto para recuperar las N imagenes mas similares.
- Moderacion o etiquetado de contenido: definir categorias textuales (por ejemplo, tipos de escena o de objeto) y ejecutar la clasificacion zero-shot sobre lotes de imagenes.
- Enrutamiento de imagenes en pipelines de datos: clasificar rapidamente imagenes nuevas en categorias predefinidas para decidir su destino en un sistema de procesamiento por lotes.
- Filtrado de datasets de vision: emplear la similitud imagen-texto para detectar pares mal alineados en colecciones de imagenes con descripciones.
- Prototipado rapido de aplicaciones de vision-lenguaje sin GPU de gama alta: el tamano de 87,2 M parametros y el repo de 0,3 GB permiten ejecutar inferencia en un portatil o en CPU para demostraciones.
- Deduplicacion o agrupacion visual asistida: usar los embeddings de imagen como caracteristicas para clustering cuando no se dispone de un modelo especifico de embeddings visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de clasificacion zero-shot (ImageNet, etc.), recuperacion (MS COCO, Flickr) ni comparativas con CLIP o SigLIP.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 0,35 GB solo para pesos; con activaciones y lotes pequenos, inferior a 1 GB. En FP16/BF16, aproximadamente 0,18 GB de pesos. No se documentan pesos en FP16/BF16 en el repositorio.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2 GB de VRAM es suficiente; para lotes grandes, una RTX 3060, RTX 4090, A100 o H100 no representa ningun cuello de botella.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo actual y tambien en CPU, dado el tamano de 87,2 M parametros.
- Opciones de despliegue: el modelo esta pensado para la libreria birder-clip con PyTorch (`load_pretrained_model`, `load_pretrained_model_and_transform`, `load_pretrained_tokenizer`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, dado que es un codificador y no un modelo generativo.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PE-Core-S16-384 (birder-project) | 87,2 M | 384 x 384, texto 32 tokens | 512 | Apache 2.0 | Hugging Face (birder-clip) |
| PE-Core-S16-384 (Meta, original) | no disponible en la informacion | 384 x 384 | no disponible | no disponible | Hugging Face (facebook/PE-Core-S16-384) |
| CLIP ViT-B/32 (referencia) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| SigLIP base (referencia) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos verificables del modelo original de Meta como referencia directa; los valores del resto de alternativas no estan en la informacion proporcionada y no se estiman.

## Limitaciones y advertencias

- Contexto de texto muy corto (32 tokens): las etiquetas o consultas largas se truncan, lo que puede degradar la precision en clasificacion y recuperacion.
- Resolucion de imagen fija de 384 x 384: detalles finos en imagenes de alta resolucion se pierden tras el redimensionado.
- No es un modelo generativo: no puede producir texto, responder preguntas de forma abierta ni ejecutar tool calling.
- Idioma: los ejemplos de la model card usan textos en ingles; el comportamiento multilingue no esta documentado y no debe asumirse.
- Riesgo de alucinacion en el sentido de correlaciones espurias imagen-texto: como todo codificador contrastivo, puede asignar alta similitud a pares incorrectos en dominios alejados de sus datos de entrenamiento, cuyo contenido no se detalla.
- Sesgos: no se documentan analisis de sesgos; al derivar de un modelo web a gran escala es esperable sesgo de representacion de genero, etnia y geografia, aunque no se cuantifica.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; conviene revisar las condiciones del modelo base en facebook/PE-Core-S16-384, no detalladas en la informacion disponible.
- Repositorio recien creado (diciembre de 2026) con cero descargas y cero likes: no hay evidencia comunitaria de validacion en produccion.
- La conversion de pesos al formato birder-clip no documenta verificacion de paridad numerica frente al modelo original de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/birder-project/pe_core_s16
- Modelo base: https://huggingface.co/facebook/PE-Core-S16-384
- Repositorio de codigo original: https://github.com/facebookresearch/perception_models
- Paper Perception Encoder: https://arxiv.org/abs/2504.13181
- Paper RoPEi: https://arxiv.org/abs/2403.13298
- Paper ViT: https://arxiv.org/abs/2010.11929
