# mlboydaisuke/PE-Core-base-patch16-224-LiteRT

## Resumen

PE-Core-base-patch16-224-LiteRT es una conversion a formato LiteRT (`.tflite`) del codificador de imagen Perception Encoder Core (PE-Core) de Meta, en su variante ViT-B/16 con resolucion 224x224 y 94 millones de parametros. El modelo original es un image encoder estilo CLIP que convierte una imagen RGB en un embedding de 1024 dimensiones normalizado L2, utilizable para clasificacion zero-shot, recuperacion (retrieval) y comparacion de similitud semantica. La conversion la firma el usuario mlboydaisuke y parte del checkpoint publico `timm/vit_pe_core_base_patch16_224.fb`.

La relevancia de esta ficha reside en que habilita la inferencia completamente en dispositivo (on-device) sobre Android mediante el acelerador GPU de LiteRT (ML Drift), sin fallback a CPU. El grafo FP16 de 187 MB ejecuta las 1028 operaciones en GPU nativa, lo que permite integrar busqueda visual o clasificacion zero-shot en aplicaciones moviles sin conexion a servidores. Para lograrlo, el autor reescribio cuatro componentes del modelo (atencion, RoPE, attention-pool y LayerNorm) para que el delegado GPU los acepte y los compute correctamente en precision FP16.

Se trata, por tanto, de un artefacto de despliegue mas que de un modelo nuevo: no hubo reentrenamiento, sino un cambio de formato con verificacion numerica (correlacion de salida de 1.0 frente a PyTorch en un Pixel 8a). Es interesante para desarrolladores que quieran llevar un encoder CLIP de calidad a produccion movil con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) con RoPE 2D y attention-pool, estilo CLIP |
| Parametros totales | 94 millones (torre de imagen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen fija 224x224, sin ventana de texto) |
| Tipos de cuantizacion | FP16 (unico grafo incluido; el modelo base dispone de cuantizacion adicional) |
| Idiomas soportados | No disponible (el modelo procesa imagenes y embeddings; la torre de texto no se distribuye en este repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`), convertido desde safetensors de timm |

## Arquitectura y entrenamiento

El modelo es la torre de imagen de Perception Encoder Core (PE-Core) de Meta, un Vision Transformer base con parches de 16x16 sobre imagenes de 224x224. Emplea posicionamiento rotacional 2D (RoPE) y una atencion de pooling con query aprendida que produce un unico embedding global de 1024 dimensiones. El checkpoint original fue preentrenado por Meta con un objetivo contrastivo tipo CLIP sobre miles de millones de pares imagen-texto extraidos de la web; la informacion disponible no detalla el numero exacto de tokens ni la composicion del dataset, remitiendo al paper arXiv:2504.13181.

La conversion a LiteRT, realizada con litert-torch / ai-edge-torch, requirio cuatro reescrituras exactas en pesos para que el delegado GPU de ML Drift ejecutase el grafo sin operaciones prohibidas: separar la proyeccion qkv fusionada en atencion manual 4D, transformar el RoPE intercalado en forma rotate-half con permutacion par-impar absorbida en los pesos, sustituir la atencion de pooling por multiplicacion broadcast con reduce-sum, y aplicar un LayerNorm seguro frente a desbordamiento en FP16 (escalado por 1/32 antes del cuadrado). Con ello se logra residencia total en GPU y una correlacion de salida de 1.0 frente a la referencia PyTorch en dispositivo.

## Capacidades

- Extraccion de caracteristicas de imagen: un forward pass devuelve un embedding de 1024 dimensiones normalizado L2.
- Clasificacion zero-shot: combinando el embedding de imagen con embeddings de etiquetas de texto precalculados offline (torre de texto de PE-Core) mediante producto escalar.
- Recuperacion y busqueda visual por similitud (imagen-imagen y imagen-texto, esta ultima requiriendo la torre de texto externa).
- Ejecucion on-device en Android con aceleracion GPU completa via LiteRT CompiledModel, sin fallback a CPU ni operaciones Flex.
- Preprocesado definido: entrada `[1, 3, 224, 224]` float32 en NCHW, RGB normalizado a `[-1, 1]` por el llamante.
- No incluye torre de texto, generacion de lenguaje ni tool calling: es exclusivamente un encoder de imagen.

## Casos de uso

- Busqueda visual en galerias moviles offline: la app indexa las fotos del usuario calculando embeddings de 1024 dimensiones en GPU local y responde consultas por similitud sin enviar imagenes a la nube.
- Clasificacion zero-shot en el dispositivo: precalculando embeddings de etiquetas de texto con la torre de PE-Core en servidor, la app clasifica fotos en categorias nuevas sin reentrenar ni requerir conectividad.
- Moderacion o filtrado de contenido en camara: ejecutando el encoder sobre fotogramas o capturas para comparar contra embeddings de categorias sensibles con baja latencia y sin salida de datos del terminal.
- Duplicados y agrupacion de imagenes: deteccion de fotos casi identicas o agrupacion por similitud en apps de galeria mediante comparacion de embeddings normalizados.
- Accesibilidad y recomendacion visual: generacion local de caracteristicas visuales que alimentan un motor de recomendacion o descripcion asistida en aplicaciones Android sin backend.
- Prototipado de pipelines de vision en movil: validacion rapida de un encoder CLIP de referencia en hardware Android (Pixel 8a, Mali-G615) antes de escalar a un servicio en servidor.
- Anclaje de recuperacion multimodal: uso como indexador de imagenes en una arquitectura RAG que despues consulta una torre de texto compatible en servidor, manteniendo la fase pesada de vision en el terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la verificacion de conversion: correlacion de salida de 1.0 entre TFLite (GPU) y PyTorch, residencia total en GPU (1028/1028 ops en GPU nativa) y cero operaciones prohibidas o tensores de mas de 4 dimensiones, medido en un Pixel 8a (Mali-G615) en FP16.

## Requisitos de hardware

- VRAM/memoria: grafo FP16 de 187 MB; el repo completo ocupa 0.4 GB. La inferencia cabe holgadamente en memoria de un SoC movil moderno.
- GPU recomendadas: acelerador GPU de LiteRT en Android (probado en Pixel 8a con Mali-G615); para escritorio o servidor, GPU NVIDIA/AMD con ejecucion via runtime LiteRT o TFLite.
- Cabe en consumer GPU: si, cualquier GPU consumer actual ejecuta el grafo de 94M parametros sin problemas.
- Opciones de despliegue: LiteRT CompiledModel con Accelerator.GPU en Android; runtime TFLite/LiteRT en host; el checkpoint original timm ejecuta en PyTorch, vLLM no aplica (no es un LLM).
- Latencia y throughput: no disponibles; la model card no publica cifras de latencia por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PE-Core-base-LiteRT (este) | 94M | Imagen 224x224, embedding 1024-d | Apache-2.0 | HF (0.4 GB, 27 descargas) | Conversion tflite GPU-only para Android |
| timm/vit_pe_core_base_patch16_224.fb | 94M | Imagen 224x224 | Apache-2.0 | HF | Checkpoint original en safetensors para PyTorch |
| facebook/PE-Core-B16-224 | 94M (torre imagen, mas torre texto) | Imagen/texto | Apache-2.0 | HF | Release original con torres de imagen y texto |
| CLIP ViT-B/16 (OpenAI) | ~86M (torre imagen) | Imagen 224x224, embedding 512-d | MIT/Apache segun variante | HF, timm | Alternativa CLIP clasica; el dato de licencia y benchmark no se contrasta aqui |

Los datos de rendimiento de PE-Core frente a CLIP ViT-B/16 no se han obtenido en la informacion disponible; la model card califica el modelo original como estado del arte frente a CLIP, pero no aporta cifras.

## Limitaciones y advertencias

- Sin torre de texto: este artefacto solo contiene el encoder de imagen; la clasificacion zero-shot depende de embeddings de texto precalculados con un modelo complementario.
- Normalizacion manual: el preprocesado `[-1, 1]` y la disposicion NCHW deben aplicarse en el llamante; un error de canal o rango degrada los embeddings sin aviso.
- Dataset web: el preentrenamiento con imagenes y texto rastreados de la web puede contener sesgos, personas, caras y texto; se recomienda filtrado propio de PII y contenido antes de produccion.
- No es un modelo generativo: no soporta instrucciones, tool calling ni razonamiento; su uso se limita a extraccion de caracteristicas y similitud.
- Precision FP16 en GPU: el delegado calcula ciertas reducciones en FP16; la conversion mitigada debe mantenerse si se recuantiza o modifica el grafo.
- Licencia Apache-2.0: permite uso comercial con atribucion y aviso de cambios; el credito corresponde a Meta/FAIR como autores del modelo original.
- Cobertura de idiomas no documentada: la calidad multilingue de etiquetas de texto depende completamente de la torre de texto que se use fuera de este repo.
- Repositorio con pocas descargas (27) y sin likes: conviene validar reproducibilidad y soporte antes de depender de el en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/PE-Core-base-patch16-224-LiteRT
- Checkpoint base en timm: https://huggingface.co/timm/vit_pe_core_base_patch16_224.fb
- Modelo original de Meta: https://huggingface.co/facebook/PE-Core-B16-224
- Paper Perception Encoder: https://arxiv.org/abs/2504.13181
- LiteRT (documentacion): https://ai.google.dev/edge/litert
- ai-edge-torch (conversion): https://github.com/google-ai-edge/ai-edge-torch
- Repositorio de peticiones on-device: https://github.com/john-rocky/on-device-requests
