# gatheluck/dinov3-7b-kuzushiji-kanji-probes

## Resumen

DINOv3-7B Kuzushiji Kanji Probes es un conjunto de clasificadores lineales (probes) entrenados sobre el modelo base facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de aproximadamente 7 mil millones de parametros desarrollado por Meta. El autor del repositorio es gatheluck y su proposito es servir como referencia (baseline) para la clasificacion de caracteres japoneses antiguos del estilo kuzushiji, un dominio de gran interes para la digitalizacion de manuscritos historicos.

El repositorio no contiene un modelo generativo ni un modelo de lenguaje: se trata de artefactos de evaluacion de representaciones visuales. La idea subyacente es que un backbone de vision de gran escala como DINOv3 produce embeddings lo suficientemente ricos como para que un simple clasificador lineal sobre ellos resuelva la tarea de reconocimiento de kanji kuzushiji, sin necesidad de reentrenar el backbone completo.

Es relevante ahora porque DINOv3 representa la ultima generacion de modelos de vision autosupervisados de Meta y este tipo de probes permite medir de forma barata y reproducible la calidad de sus features en dominios especializados. El acceso esta restringido (gated) y la licencia es la especifica de DINOv3, que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) para el backbone; probes de clasificacion lineal sobre embeddings |
| Parametros totales | Aproximadamente 7 mil millones (backbone ViT-7B); los probes son una cabeza lineal de parametros minimos |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision sobre caracteres japoneses kuzushiji) |
| Licencia | DINOv3 (licencia propia, etiquetada como "other" en Hugging Face) |
| Formato de pesos | No disponible en la informacion proporcionada |

## Arquitectura y entrenamiento

El backbone es facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer con patch size de 16 y aproximadamente 7 mil millones de parametros, preentrenado por Meta con el metodo autosupervisado DINOv3 sobre el dataset LVD-1689M. DINOv3 se basa en destilacion autosupervisada a gran escala y produce representaciones densas de alta calidad para tareas de vision general.

Sobre ese backbone, el autor entrena probes de clasificacion lineal (cabezas de regresion logistica o capas lineales) especificos para el reconocimiento de kanji kuzushiji. No se dispone de informacion detallada sobre el numero de imagenes de entrenamiento, la composicion del dataset de caracteres kuzushiji, ni si se aplicaron tecnicas de aumento de datos o ajuste fino parcial. Tampoco se documenta en la informacion proporcionada si hubo fases de RLHF, DPO u otras tecnicas de alineacion, algo esperable dado que es un modelo de vision y clasificacion.

## Capacidades

- Extraccion de caracteristicas visuales de alta calidad mediante el backbone DINOv3 ViT-7B.
- Clasificacion de imagenes de caracteres japoneses kuzushiji mediante probes lineales entrenados sobre los embeddings.
- Evaluacion de la calidad de representaciones de un backbone de vision en un dominio especializado (documentos historicos).
- Servir como baseline reproducible para comparar otros backbones o estrategias de reconocimiento de caracteres.
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingues en el sentido de modelos de lenguaje.
- No incluye modo de razonamiento (thinking mode), vision generativa, audio ni otras capacidades multimodales mas alla de la clasificacion de imagenes.

## Casos de uso

- Digitalizacion de manuscritos historicos japoneses: el probe clasifica caracteres kuzushiji a partir de los embeddings del backbone, lo que permite transcribir documentos antiguos de forma asistida y a escala.
- Investigacion en humanidades digitales: sirve como referencia cuantitativa para medir cuanto aporta un backbone de vision de 7B frente a alternativas mas pequenas en el reconocimiento de escritura historica.
- Evaluacion de backbones de vision: los probes permiten comparar DINOv3 ViT-7B con otros modelos (por ejemplo, ViT-L o CLIP) en una tarea concreta y con una metrica objetiva de exactitud.
- Construccion de pipelines de OCR historico: los embeddings extraidos pueden alimentar un clasificador propio o combinarse con un motor OCR para desambiguar caracteres.
- Preservacion de patrimonio cultural: catalogacion automatica de colecciones de imagenes de caracteres para archivos y bibliotecas.
- Prototipado rapido de clasificadores especificos de dominio: dado que los probes son ligeros, se pueden reentrenar o adaptar a nuevas clases de caracteres sin tocar el backbone.
- Benchmark interno de infraestructura: medir el coste de inferencia de un ViT-7B en tareas de clasificacion frente a modelos mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del backbone ViT-7B: aproximadamente 14 GB en FP16/BF16 solo para los pesos, mas memoria para activaciones y el probe; en la practica se recomienda al menos 24-32 GB para lotes pequenos.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) y, en menor medida, RTX 4090 (24 GB) para inferencia con lotes pequenos en precision reducida.
- Cabe en GPU de consumo: si, en una RTX 4090 o similar con 24 GB, siempre que se use precision FP16/BF16 y lotes pequenos; en GPUs con 16 GB o menos requeriria cuantizacion o ejecucion por lotes muy pequenos.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers, y potencialmente ONNX Runtime o TensorRT para optimizacion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-kuzushiji-kanji-probes | ~7B (backbone) | No aplica | Clasificacion de kanji kuzushiji | DINOv3 (other) | Gated en Hugging Face |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | No aplica | Vision general (backbone) | DINOv3 | Disponible en Hugging Face |
| Backbones ViT-L/CLIP de menor tamano | 300M-1B | No aplica | Vision general | Varía (MIT, Apache, etc.) | Disponibles en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la tarea de kuzushiji en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia DINOv3: es una licencia propia que puede imponer restricciones al uso comercial; conviene revisar sus terminos antes de integrarlo en productos.
- Sesgos conocidos: al entrenarse sobre caracteres kuzushiji, el probe puede tener un rendimiento desigual segun el estilo de escritura, la calidad de la imagen o la epoca del documento.
- Riesgo de error en clasificacion: los probes lineales son sensibles a la distribucion de los datos de entrenamiento; la exactitud puede degradarse fuera del dominio.
- Limitaciones de idioma: la tarea esta acotada al japones historico; no es un modelo multilingue ni de proposito general.
- No apto para generacion de texto ni para tareas de razonamiento o agentes.
- Documentacion escasa: no se detallan el dataset de entrenamiento, las metricas ni los hiperparametros, lo que dificulta la reproducibilidad.
- Uso en produccion: requiere validacion exhaustiva en el dominio concreto y monitorizacion de la deriva de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-kuzushiji-kanji-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
