# KRMayD/clip-cliprefine-5domains-50ep

## Resumen

KRMayD/clip-cliprefine-5domains-50ep es una coleccion de 10 checkpoints finales de modelos CLIP y CLIP-Refine afinados sobre cinco dominios distintos: tres medicos (BUS-CoT, Brain MRI y Chest CT) y dos de imagenes naturales (COD10K y MAS3K). El autor es el usuario de Hugging Face KRMayD, y el repositorio se plantea como material de comparacion entre dos funciones de perdida de ajuste fino (clip y cliprefine) sobre los mismos datos y con la misma receta de entrenamiento.

El modelo no es un unico modelo con una unica arquitectura raiz, sino una coleccion de pesos. Los seis checkpoints medicos parten de chuhac/BiomedCLIP-vit-bert-hf y conservan la ruta de caracteristicas cruda de 768 dimensiones del vision pooled y del text CLS antes de la proyeccion final. Los cuatro checkpoints de imagen natural (COD10K y MAS3K) parten de openai/clip-vit-base-patch32 con QuickGELU y usan la salida nativa de get_image_features y get_text_features tras las cabezas de proyeccion de 512 dimensiones.

Su relevancia es acotada y experimental: se trata de checkpoints de comparacion, sin pipeline declarado, sin licencia especificada, sin idiomas declarados y con cero descargas en el momento de la consulta. Resulta util para quien quiera reproducir o comparar el efecto de la perdida CLIP-Refine frente a CLIP en tareas de recuperacion y clasificacion multimodal en dominios medicos y de imagen natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de dos torres (vision transformer + encoder de texto BERT); dos backbones segun dominio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (max caption length en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch state_dict nativo (.pt), no safetensors ni GGUF |

Detalle por checkpoint:

| Dominio | Filas CSV de entrenamiento | Backbone | Dimension de caracteristicas | Checkpoints |
|---|---:|---|---:|---|
| BUS-CoT | 4.197 | BiomedCLIP | 768 | clip, cliprefine |
| Brain MRI | 5.133 | BiomedCLIP | 768 | clip, cliprefine |
| Chest CT | 1.617 (539 imagenes positivas unicas) | BiomedCLIP | 768 | clip, cliprefine |
| COD10K | 2.886 | OpenAI CLIP ViT-B/32, QuickGELU | 512 | clip, cliprefine |
| MAS3K | 2.328 | OpenAI CLIP ViT-B/32, QuickGELU | 512 | clip, cliprefine |

## Arquitectura y entrenamiento

Cada checkpoint es un CLIP de dos torres. Los dominios medicos usan BiomedCLIP (ViT + BERT) y mantienen la ruta de caracteristicas cruda de 768 dimensiones del vision pooled y del text CLS antes de la proyeccion final; las cabezas de proyeccion final quedan fuera de esa ruta de perdida. Los dominios naturales usan OpenAI CLIP ViT-B/32 con imagen de 224 pixeles, patch de 32, QuickGELU y dimension proyectada comun de 512; en este caso la conexion del backbone usa las salidas nativas de get_image_features y get_text_features despues de las cabezas de proyeccion de 512, que si participan en el entrenamiento. No se anadio ningun modulo de proyeccion nuevo.

La receta es identica en todos los casos: 50 epocas, semilla 42, batch size 8, AdamW con betas y epsilon por defecto, learning rate 2e-5, weight decay 0.05, 20 epocas de warmup seguidas de decaimiento lineal, precision FP32 y longitud maxima de caption de 77. Se afinaron ambos encoders. No se usaron imagenes negativas, captions negativas, token dropping ni enmascaramiento de fondo. El adaptador CSV de entrada suministra solo el I+ / T+ original seleccionado, conservando las cadenas de caption originales. El runtime fue PyTorch 2.4.1+cu121 con Transformers 4.40.2 y Tokenizers 0.19.1 aislados. Las implementaciones de perdida y la receta provienen del repositorio pianoprincesjy/biomedclip_finetuning en la revision 2bd2d6cf.

## Capacidades

- Extraccion de embeddings conjuntos imagen-texto para recuperacion y busqueda multimodal.
- Clasificacion zero-shot mediante comparacion de embeddings de imagen con prompts de texto.
- Similitud imagen-texto afinada por dominio en imagenes medicas (ecografia mamaria, resonancia cerebral, tomografia de torax).
- Similitud imagen-texto en imagenes naturales de segmentacion de camuflaje (COD10K, MAS3K).
- Comparacion controlada entre dos funciones de perdida de ajuste fino (clip frente a cliprefine).
- Evaluacion de embeddings con manifiestos por modelo que registran macro AUROC y FPR95 medidos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de representacion, no generativo conversacional.
- Capacidades multilingues: no disponibles; los captions de entrenamiento son cadenas originales en el idioma de cada dataset.

## Casos de uso

- Recuperacion de imagenes medicas por texto: usar los checkpoints de BUS-CoT, Brain MRI o Chest CT para indexar imagenes y consultar con descripciones textuales, aprovechando la ruta de 768 dimensiones afinada sobre cada modalidad.
- Clasificacion zero-shot de hallazgos: comparar el embedding de una imagen con prompts de texto de cada clase para etiquetar sin entrenamiento adicional, util como linea base en pipelines de triaje.
- Investigacion comparativa de funciones de perdida: emparejar los checkpoints clip y cliprefine del mismo dominio para medir el efecto de CLIP-Refine manteniendo constantes backbone, datos y receta.
- Segmentacion de objetos camuflados: usar los modelos COD10K y MAS3K como extractor de caracteristicas para etapas posteriores de segmentacion, respetando la convencion de 512 dimensiones y QuickGELU.
- Filtrado y deduplicacion de datasets multimodales: calcular similitud imagen-texto para detectar pares mal emparejados o duplicados antes de un entrenamiento mayor.
- Reproduccion de experimentos: cargar los state_dict con carga estricta y parametros finitos para replicar las evaluaciones de embedding registradas en los manifiestos.
- Linea base en estudios clinicos de vision: comparar un CLIP medico afinado frente a alternativas genericas en tareas de recuperacion, con la cautela de que no hay validacion clinica publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se completaron evaluaciones de embedding con manifiestos por modelo que registran macro AUROC y FPR95 medidos, pero no incluye las cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 10,3 GB en total para 10 checkpoints, lo que sugiere pesos en FP32 del orden de cientos de MB a ~1 GB por checkpoint segun backbone.
- Los checkpoints naturales (ViT-B/32) son los mas ligeros; los medicos (BiomedCLIP ViT + BERT) requieren mas memoria por el encoder de texto BERT y la ruta de 768 dimensiones.
- GPU recomendadas: no disponible. Por tamano de backbone, una GPU consumer con 8-16 GB deberia bastar para inferencia en FP32 de un unico checkpoint, aunque no hay datos confirmados.
- Opciones de despliegue: carga nativa con transformers (AutoModel.from_config y load_state_dict estricto) o trust_remote_code para los medicos; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KRMayD/clip-cliprefine-5domains-50ep | no disponible | 77 tokens | no disponible | Hugging Face, 0 descargas |
| openai/clip-vit-base-patch32 (base) | no disponible en la informacion | 77 tokens | no disponible en la informacion | Hugging Face |
| chuhac/BiomedCLIP-vit-bert-hf (base) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No hay licencia especificada: el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo embeddings y similitudes.
- Los checkpoints medicos no han pasado validacion clinica publicada; no deben usarse para decision clinica.
- Chest CT tiene solo 539 imagenes positivas unicas representadas por 1.617 filas objetivo, lo que limita la generalizacion.
- Los recuentos de filas CSV no equivalen necesariamente a imagenes o pacientes unicos; puede haber fuga entre entrenamiento y evaluacion.
- Riesgo de sesgo por dominio: los datasets de origen (BUS-CoT, Brain MRI, Chest CT, COD10K, MAS3K) determinan la distribucion y pueden no representar poblaciones o equipos distintos.
- La carga requiere emparejar arquitectura y revision exactas; una carga laxa o una conversion de segmentacion con convenciones distintas produce resultados incorrectos.
- No hay datos de cuantizacion ni de despliegue en produccion; el formato .pt con carga estricta complica la integracion en stacks que esperan safetensors o GGUF.
- El repositorio tiene cero descargas y likes, sin senales de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRMayD/clip-cliprefine-5domains-50ep
- Revision anterior (todos BiomedCLIP): https://huggingface.co/KRMayD/clip-cliprefine-5domains-50ep/tree/e15f25f1c088528fe8f5c69b13a3e4c593d64da0
- Repositorio de receta y perdidas: https://github.com/pianoprincesjy/biomedclip_finetuning/tree/2bd2d6cf323c0e379d622978bba6fb88405d975e
- Modelo medico base: https://huggingface.co/chuhac/BiomedCLIP-vit-bert-hf/tree/c44fed22e30460c0ea1b033a41b68fdab375d64c
- Modelo natural base: https://huggingface.co/openai/clip-vit-base-patch32/tree/3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268
