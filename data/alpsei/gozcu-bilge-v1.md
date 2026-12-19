# alpsei/gozcu-bilge-v1

## Resumen

Gözcü-Bilge v1 es un adaptador ligero de proyección bidireccional (`DualResidualMLP`) que alinea en un mismo espacio vectorial de 768 dimensiones el modelo de texto en turco `BILGEM-AI/Bilge-embedding-1B` (2048 dimensiones) y el modelo de imagen `google/siglip-so400m-patch14-384` (1152 dimensiones). Lo desarrolla el usuario alpsei como contribución comunitaria independiente, no vinculada ni respaldada por TÜBİTAK BİLGEM, aunque deriva del modelo base de ese organismo.

Resuelve la recuperación imagen-texto en turco (image-text retrieval), una tarea para la que los modelos SigLIP originales tienen un rendimiento limitado en ese idioma. Entrenado sobre el dataset `alpsei/coco-2017-turkish-35k` con pérdida InfoNCE simétrica, el adaptador permite buscar imágenes a partir de descripciones en turco y viceversa, sin necesidad de reentrenar los backbones, que permanecen congelados.

Es relevante porque demuestra que un adaptador de muy pocos parámetros puede conectar un encoder de texto específicamente turco con un encoder visual multimodal estándar, obteniendo métricas de recuperación razonables (R@1 de 30,8 % en texto a imagen) con un coste de entrenamiento e inferencia reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador `DualResidualMLP` (1 bloque, dropout 0,4) sobre backbones congelados SigLIP-so400m y Bilge-embedding-1B |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el repo pesa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | Adaptador y código: Apache 2.0. Modelo base Bilge: Bilge Community License (`bilge-community-1.0`). Etiqueta YAML: `other` |
| Formato de pesos | safetensors (`model.safetensors`) y código Python (`modeling_gozcu.py`) |

## Arquitectura y entrenamiento

El modelo es un adaptador de proyección bidireccional denominado `DualResidualMLP`, con un bloque residual y dropout de 0,4. Proyecta las representaciones del backbone visual `google/siglip-so400m-patch14-384` (1152 dimensiones) y del backbone textual `BILGEM-AI/Bilge-embedding-1B` (2048 dimensiones) a un espacio común de 768 dimensiones. Ambos backbones permanecen congelados durante el entrenamiento; solo se entrenan los pesos del adaptador.

El entrenamiento se realizó sobre el dataset `alpsei/coco-2017-turkish-35k` (30.000 muestras de entrenamiento y 5.000 de validación), construido a partir de las imágenes de MS COCO 2017 con descripciones en turco. La función de pérdida es InfoNCE simétrica (CLIP Loss) con `label_smoothing=0.1`. No se dispone de información sobre número de tokens, composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Recuperación texto-imagen (T2I) en turco: dada una descripción en turco, devuelve las imágenes más relevantes del índice.
- Recuperación imagen-texto (I2T) en turco: dada una imagen, devuelve las descripciones en turco más afines.
- Generación de embeddings multimodales en un espacio común de 768 dimensiones para búsqueda semántica.
- Soporte multilingüe limitado al turco como idioma de texto; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión generativa ni audio.
- No es un modelo generativo: no produce texto ni imágenes, solo representaciones vectoriales para tareas de recuperación y similitud.

## Casos de uso

- Búsqueda de imágenes en catálogos turcos: indexar un catálogo de productos con el encoder SigLIP y consultar en turco mediante el encoder Bilge; el adaptador alinea ambos espacios para devolver los productos más relevantes.
- Moderación y etiquetado de contenido visual: dado un conjunto de imágenes, recuperar las descripciones en turco más cercanas para clasificación o revisión humana posterior.
- Sistemas de recomendación visual: construir un índice vectorial de imágenes y recomendar elementos similares a partir de consultas textuales en turco.
- Accesibilidad y descripción automática de imágenes: recuperar descripciones en turco preexistentes para imágenes nuevas, útil en pipelines de generación de texto alternativo.
- Búsqueda en archivos fotográficos y documentales turcos: localizar imágenes por consultas en lenguaje natural en turco dentro de grandes repositorios.
- Investigación en recuperación multimodal en turco: servir como baseline o componente de evaluación para experimentos de alineación texto-imagen en idiomas de bajos recursos.
- Integración en asistentes de búsqueda visual: combinar el adaptador con un índice vectorial (por ejemplo, FAISS) para consultas de imagen a imagen o texto a imagen en aplicaciones turcas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre COCO-2017 Turkish Validation (5.000 imágenes):

| Direccion | R@1 | R@5 | R@10 |
|---|---|---|---|
| Metinden gorsele (T2I) | 30,8 % | 60,0 % | 72,8 % |
| Gorselden metne (I2T) | 30,4 % | 59,3 % | 71,6 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no es generativo y esas métricas no aplican.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del adaptador no está verificado y el repo pesa 0,0 GB. El coste dominante proviene de cargar los backbones congelados (SigLIP-so400m y Bilge-embedding-1B).
- GPU recomendadas: no disponible de forma específica; al tratarse de un adaptador de proyección sobre backbones de ~400M y ~1B parámetros, se requiere VRAM suficiente para ambos encoders en inferencia.
- Cabe en GPU de consumo: no disponible; depende de la cuantización de los backbones, que no se documenta.
- Opciones de despliegue: carga manual con `safetensors` y `modeling_gozcu.py` según el ejemplo de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gözcü-Bilge v1 | No disponible (adaptador sobre ~1B + ~400M) | No disponible | R@1 T2I 30,8 % / I2T 30,4 % (COCO-2017 TR val) | Apache 2.0 (adaptador) + Bilge Community License | Hugging Face |
| SigLIP-so400m-patch14-384 (base visual) | ~400M | No disponible | No disponible en turco | Apache 2.0 (según el modelo base) | Hugging Face |
| BILGEM-AI/Bilge-embedding-1B (base textual) | ~1B | No disponible | No disponible para recuperación imagen-texto | Bilge Community License | Hugging Face |

No se dispone de datos de benchmarks de los modelos base en la misma tarea para una comparación cuantitativa directa.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para turco; no se garantiza su funcionamiento con consultas en otros idiomas.
- El rendimiento de recuperación es moderado (R@1 en torno al 30 %), insuficiente para aplicaciones de búsqueda de alta precisión sin re-ranking posterior.
- Riesgo de alucinación no aplica como tal (modelo no generativo), pero sí de recuperaciones irrelevantes cuando la consulta está fuera de la distribución de COCO.
- La licencia del modelo base Bilge (`bilge-community-1.0`) impone condiciones de uso que deben revisarse antes de un despliegue comercial; la etiqueta `other` del YAML refleja esta estructura de licencia mixta.
- El dataset de entrenamiento deriva de MS COCO 2017 y está sujeto a sus propios términos de uso.
- El modelo no incluye los pesos de los backbones; el usuario debe descargarlos por separado y cumplir sus licencias.
- El recuento de parámetros del repo no está verificado y el tamaño del repo es de 0,0 GB, por lo que no se puede inferir el tamaño real de los pesos.
- No se documentan mecanismos de cuantización ni integraciones con frameworks de despliegue estándar, lo que limita su uso en producción sin trabajo adicional de integración.
- Es una contribución comunitaria independiente, no respaldada ni mantenida por TÜBİTAK BİLGEM.

## Enlaces

- Hugging Face: https://huggingface.co/alpsei/gozcu-bilge-v1
- Modelo base textual: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Modelo base visual: https://huggingface.co/google/siglip-so400m-patch14-384
- Dataset: https://huggingface.co/datasets/alpsei/coco-2017-turkish-35k
- Licencia Bilge: https://bilge.gov.tr/license
