# 42Cummer/llama-joycaption-beta-one-mlx-4bit

## Resumen

llama-joycaption-beta-one-mlx-4bit es una conversion a formato MLX del modelo de subtitulado (captioning) de imagenes JoyCaption Beta One, desarrollado originalmente en el proyecto fancyfeast y publicado en Hugging Face como `fancyfeast/llama-joycaption-beta-one-hf-llava`. La conversion la firma el usuario 42Cummer y se ha generado con la libreria mlx-vlm en su version 0.7.12, orientada a ejecucion en Apple Silicon. El modelo resuelve el problema de generar descripciones textuales detalladas a partir de imagenes, con soporte de conversacion multi-turno.

Arquitectonicamente es un modelo estilo LLaVA: un codificador visual SigLIP2 so400m (patch 14, 384x384, 27 capas, hidden 1152) conectado mediante un proyector MLP de dos capas con GELU y bias a un Llama 3.1 8B Instruct (32 capas, hidden 4096, GQA 32/8 cabezas, vocabulario 128.256). El modelo de lenguaje se ha cuantizado a 4 bits en grupo de 64, mientras que la torre de vision y el proyector permanecen en bfloat16, lo que da una media de 5,091 bits por peso y un peso en disco de unos 5,39 GB.

Es relevante porque permite ejecutar localmente un modelo multimodal de subtitulado en Macs con Apple Silicon sin depender de servicios en la nube, con una huella de memoria reducida gracias a la cuantizacion del componente de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (`LlavaForConditionalGeneration`, `model_type: llava`); codificador SigLIP2 so400m + proyector MLP de 2 capas + Llama 3.1 8B Instruct |
| Parametros totales | No disponible de forma verificada; el repositorio ocupa 5,4 GB y los pesos unos 5,39 GB. El recuento de parametros no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 posiciones maximas (escalado RoPE `llama3`, factor 8, theta = 500.000) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (capas lineales, `embed_tokens` y `lm_head` del LM); torre de vision SigLIP2 y proyector en bfloat16; media de 5,091 bits por peso |
| Idiomas soportados | Ingles (`en`) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (dos shards: `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`), canonico de MLX |

Otras especificaciones: codificador visual SigLIP2 so400m con patch 14 y entrada de 384x384 (activacion `gelu_pytorch_tanh`); extraccion de caracteristicas de la capa -2 con estrategia `full`, 729 tokens de imagen por imagen; token de imagen `reserved_special_token_69` (id 128077); preprocesado con `SiglipImageProcessor` (resize a 384x384, mean/std 0,5).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA: los tokens visuales generados por el codificador SigLIP2 se proyectan mediante un MLP de dos capas con GELU y bias hasta el espacio de incrustacion del modelo de lenguaje Llama 3.1 8B Instruct. El codificador procesa imagenes de 384x384 en parches de 14x14 y produce 729 tokens de imagen, que se insertan al principio del primer mensaje del usuario según la plantilla de chat original de JoyCaption. El componente de lenguaje emplea RoPE con escalado `llama3` (factor 8, theta 500.000), lo que permite extender la posicion hasta 131.072 tokens, y atencion con GQA de 32 cabezas de consulta y 8 de clave/valor.

La cuantizacion aplicada a esta conversion afecta a todas las capas lineales, `embed_tokens` y `lm_head` del modelo de lenguaje en 4 bits affine con group size 64. La torre visual y el proyector se mantienen en bfloat16, por lo que la media final es de 5,091 bits por peso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La conversion se realizo con mlx-vlm 0.7.12 sobre el modelo base `fancyfeast/llama-joycaption-beta-one-hf-llava` en la revision `ebf414ea497a020da0f82df3913e5b6cb8e9663a`.

## Capacidades

- Generacion de descripciones textuales de imagenes con control de tipo de caption y longitud (prompt por defecto: `Write a long detailed description for this image.`, tipo *Descriptive*, longitud *long*).
- Conversacion multi-turno sobre imagenes, con plantilla de chat de JoyCaption.
- Procesamiento de imagen a 384x384 con 729 tokens visuales por imagen.
- Prompt de sistema configurable (`You are a helpful image captioner.` por defecto).
- Salida en ingles unicamente.
- Muestreo configurable mediante `temperature`, `top_p` y `max_tokens` (por defecto 0,6, 0,9 y 512 respectivamente).
- Ejecucion local en Apple Silicon mediante MLX y mlx-vlm.

## Casos de uso

- Generacion de metadata accesible para bibliotecas de imagenes: el modelo produce descripciones detalladas en ingles para cada imagen, utiles como texto alternativo en catalogos, galerias o archivos digitales que se ejecutan en un Mac sin envio de datos a terceros.
- Etiquetado de datasets de entrenamiento: permite anotar grandes volumenes de imagenes con descripciones largas mediante procesamiento por lotes en local con MLX, reduciendo costes de API y cumpliendo requisitos de privacidad.
- Busqueda semantica sobre archivos fotograficos: las descripciones generadas se indexan en un motor de busqueda textual y permiten consultas en lenguaje natural sobre el contenido de las imagenes.
- Moderacion de contenido asistida: las descripciones generadas por el modelo pueden alimentar un clasificador o revisar manualmente cargas de usuarios antes de su publicacion en plataformas con requisitos de revision humana.
- Prototipado de producto en macOS: desarrolladores que crean demos de aplicaciones de accesibilidad o edicion fotografica pueden integrar el modelo con mlx-vlm y un prompt configurable sin infraestructura de servidor.
- Documentacion de procesos internos: en entornos de investigacion con Apple Silicon, el modelo puede describir imagenes de experimentos, capturas de interfaz o diagramas y almacenar los textos junto a los ficheros originales.
- Analisis conversacional de imagenes: al soportar multi-turno, permite refinar una descripcion con preguntas de seguimiento sobre detalles de la imagen dentro de una misma sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Los pesos ocupan unos 5,39 GB en disco (4 bits para el LM y bf16 para vision y proyector), por lo que la memoria efectiva es superior a esa cifra al cargar activaciones.
- GPU recomendadas: no disponible. El modelo esta orientado exclusivamente a Apple Silicon; no se indica compatibilidad con GPU CUDA.
- Cabe en consumer GPU: no disponible. Cabe en Macs con Apple Silicon segun requisitos del autor, que exigen un Mac con Apple Silicon, Python >= 3.11, `mlx`, `mlx-lm` y `mlx-vlm`, y SciPy >= 1.16.2 en macOS (>= 1.17.1 recomendado).
- Opciones de despliegue: MLX y mlx-vlm 0.7.12 o version que soporte un modelo `llava` con torre SigLIP y RoPE `llama3`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| 42Cummer/llama-joycaption-beta-one-mlx-4bit | LLaVA con SigLIP2 + Llama 3.1 8B cuantizado a 4 bits | No verificado (5,39 GB de pesos) | 131.072 posiciones | llama3.1 | Apple Silicon (MLX) |
| fancyfeast/llama-joycaption-beta-one-hf-llava | LLaVA con SigLIP2 + Llama 3.1 8B Instruct | No disponible en la informacion | 131.072 posiciones segun el config base | llama3.1 | Transformers (multi-plataforma) |

No se dispone de otros modelos comparables en la informacion proporcionada. El modelo base sin cuantizar y esta version cuantizada comparten arquitectura y licencia; la diferencia principal es la precision del componente de lenguaje (bf16 frente a 4 bits) y la compatibilidad con MLX en lugar de Transformers.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay informacion sobre otros idiomas.
- Licencia llama3.1: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia comunitaria de Llama 3.1, que deben revisarse antes de produccion.
- La cuantizacion a 4 bits del modelo de lenguaje puede reducir la calidad de las descripciones respecto al modelo base en bf16.
- La torre visual y el proyector permanecen en bfloat16, lo que eleva la media a 5,091 bits por peso y el tamano en disco a unos 5,39 GB.
- Riesgo de alucinacion: como modelo generativo de captioning, puede describir elementos no presentes en la imagen; no consta ninguna comprobacion factual incorporada.
- Requiere Python >= 3.11 y SciPy >= 1.16.2 en macOS; con versiones antiguas de SciPy o Python 3.10 se produce un `dlopen` error antes de cargar el modelo.
- Restriccion de plataforma: depende de Apple Silicon y de MLX; su despliegue en servidores Linux con GPU no esta soportado segun la informacion disponible.
- Cada mensaje del chat debe tener un `content` de tipo string plano, no una lista de partes; la plantilla inserta los tokens de imagen al inicio del primer mensaje de usuario y el tokenizer agrega un unico token BOS, por lo que no debe anadirse otro.
- El modelo es una conversion comunitaria no oficial (usuario 42Cummer), con un unico like y 73 descargas en el momento de la consulta; el autor no es el desarrollador original de JoyCaption.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/42Cummer/llama-joycaption-beta-one-mlx-4bit
- Modelo base: https://huggingface.co/fancyfeast/llama-joycaption-beta-one-hf-llava
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
