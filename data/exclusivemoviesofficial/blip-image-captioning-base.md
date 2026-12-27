# ExclusiveMoviesOfficial/blip-image-captioning-base

## Resumen

`ExclusiveMoviesOfficial/blip-image-captioning-base` es una réplica publicada por EXCLUSIVE MOVIES LTD de los pesos de `Salesforce/blip-image-captioning-base` en la revisión `82a37760796d32b1411fe092ab5d4e227313294b`. Según la propia model card, ocho archivos comparados por sha256, los identificadores LFS de los fragmentos de pesos y los hashes de los archivos pequeños son idénticos a los del repositorio de origen; este repositorio no ha entrenado, ajustado ni evaluado el modelo.

Se trata de BLIP (Bootstrapping Language-Image Pre-training), un modelo vision-lenguaje de Salesforce Research con backbone ViT base y un decodificador de texto, preentrenado para generación de subtítulos de imagen sobre COCO. Resuelve dos tareas: captioning condicional (con un prefijo de texto opcional) y no condicional. Su relevancia práctica reside en que es una referencia consolidada y ligera para pipelines de image-to-text, pero la licencia declarada en este repositorio concreto (`proprietary-exclusive-movies-ltd`) entra en conflicto con la licencia del upstream (`bsd-3-clause`), lo que obliga a revisar los términos antes de cualquier uso comercial.

El repositorio ocupa 3,0 GB, acumula 184 descargas y 0 likes, y su última actualización fue el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BLIP: codificador visual ViT base + codificador de texto y decodificador de texto sobre Transformer (preentrenamiento vision-lenguaje) |
| Parametros totales | no disponible (el repositorio describe la variante base con backbone ViT base; no se publica el recuento exacto) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; la model card muestra uso en `float16`) |
| Idiomas soportados | ingles (`en` en la model card); el repositorio de réplica no declara idiomas |
| Licencia | `proprietary-exclusive-movies-ltd` en este repositorio; el upstream declara `bsd-3-clause` |
| Formato de pesos | PyTorch (safetensors/LFS según el repositorio), con tags `pytorch` y `tf` |

## Arquitectura y entrenamiento

BLIP es un marco de preentrenamiento vision-lenguaje que combina un codificador de imágenes ViT base con módulos de texto, de modo que el mismo modelo sirve tanto para tareas de comprensión (recuperación, VQA) como de generación (subtitulado). El mecanismo central descrito en el paper es el bootstrapping de subtítulos: un captioner genera subtítulos sintéticos para pares imagen-texto ruidosos procedentes de la web y un filtro descarta los de baja calidad, aprovechando así datos web que de otro modo serían una señal de supervisión subóptima.

La model card atribuye al paper mejoras de estado del arte de +2,7 % en recall@1 medio para recuperación imagen-texto, +2,8 % en CIDEr para subtitulado de imágenes y +1,6 % en VQA score, además de transferencia zero-shot a tareas de vídeo-lenguaje. No se indican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Todas las cifras de entrenamiento y evaluación son afirmaciones de los autores originales y no de este repositorio de réplica.

## Capacidades

- Generación de subtítulos de imagen en modo no condicional a partir de una imagen RGB.
- Generación condicional: permite partir de un prefijo textual (por ejemplo, "a photography of") para orientar el estilo o el contenido del subtítulo.
- Comprensión imagen-texto según el framework BLIP (recuperación y VQA fueron objetivos del preentrenamiento original), aunque la model card solo documenta la tarea de captioning.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el modelo se declara en inglés; no se reporta soporte de otros idiomas.
- Capacidades especiales: no se documentan modo de razonamiento explícito, visión por región, audio ni decodificación especulativa.

## Casos de uso

- Subtitulado automático de catálogos audiovisuales: el modelo genera una descripción en inglés de cada fotograma o imagen promocional, lo que permite poblar metadatos y alt-text en una biblioteca de contenido.
- Generación de texto alternativo accesible: producir descripciones breves para imágenes de una web, aunque el resultado debe revisarse por la baja precisión típica de un modelo base.
- Etiquetado y moderación de contenido en pipelines de ingesta: usar el subtítulo como señal aproximada para clasificar imágenes antes de pasarlas a un modelo más específico.
- Indexación y búsqueda semántica de imágenes: aunque el repositorio expone la cabeza de generación, el framework BLIP del upstream se diseñó para recuperación, de modo que los embeddings pueden emplearse en sistemas de búsqueda visual.
- Prototipado rápido de funciones image-to-text: el pipeline `image-to-text` de Transformers permite integrar el modelo en unas pocas líneas y validar una idea antes de invertir en un modelo mayor.
- Enriquecimiento de datos sintéticos: generar subtítulos candidatos que después se filtran manualmente o con un modelo de calidad para construir datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita las mejoras agregadas del paper (+2,7 % en recall@1 medio, +2,8 % en CIDEr y +1,6 % en VQA score) respecto de trabajos anteriores, pero no aporta tablas con cifras por conjunto de datos.

## Requisitos de hardware

- VRAM estimada: no se publica el tamaño de los pesos; el repositorio ocupa 3,0 GB, por lo que la inferencia en `float16` debería situarse en un rango de unos pocos GB, aunque la cifra exacta no está disponible.
- GPU recomendadas: no disponible. Cualquier GPU consumer reciente con soporte de `float16` debería ser suficiente para un modelo de la variante base con ViT base; se recomienda CUDA para inferencia en `float16` según los ejemplos de la model card.
- Cabida en GPU consumer: previsiblemente sí (variantes consumer de gama media y alta), aunque no se aportan mediciones.
- Opciones de despliegue: `transformers` con `BlipProcessor` y `BlipForConditionalGeneration` (PyTorch, CPU o CUDA); el repositorio incluye también tag `tf`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/blip-image-captioning-base | no disponible (BLIP base con ViT base) | no disponible | Mejoras del paper BLIP; sin benchmarks por dataset en la model card | `proprietary-exclusive-movies-ltd` en este repo; `bsd-3-clause` en el upstream | Hugging Face, 184 descargas |
| Salesforce/blip-image-captioning-base | no disponible (BLIP base con ViT base) | no disponible | Afirmaciones del paper (+2,7 % recall@1, +2,8 % CIDEr, +1,6 % VQA) | `bsd-3-clause` | Hugging Face, upstream de referencia |
| Salesforce/blip-image-captioning-large | no disponible (BLIP large con ViT large) | no disponible | Afirmaciones del paper BLIP | `bsd-3-clause` | Hugging Face |
| Otros modelos image-to-text de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia material entre la réplica y el upstream no está en los pesos —que la model card declara idénticos byte a byte— sino en el campo de licencia declarado por el repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; los modelos entrenados con pares imagen-texto extraídos de la web heredan sesgos de esas fuentes, pero no se detallan.
- Riesgo de alucinación: los subtítulos generados pueden describir objetos o escenas ausentes en la imagen; es un modelo base sin verificación factual de la salida.
- Limitaciones de contexto e idioma: solo se declara inglés y no se publica la longitud de contexto; no hay soporte multilingüe documentado.
- Restricción de licencia: el repositorio declara `proprietary-exclusive-movies-ltd`, mientras que el upstream declara `bsd-3-clause`. Antes de un uso comercial debe aclararse cuál aplica, dado que los pesos son los mismos pero el campo `license` del repositorio de réplica es distinto.
- Trazabilidad: la model card afirma que nada fue entrenado, ajustado, evaluado ni modificado por la organización republicadora; las métricas citadas corresponden a los autores originales.
- Caveat de producción: los ejemplos de la model card cargan el modelo desde `Salesforce/blip-image-captioning-base`, no desde este repositorio; para usar esta réplica hay que sustituir el `from_pretrained` por el identificador de este repositorio.
- Uso en producción: no hay información de latencia, throughput ni estabilidad de servicio; no se recomienda como componente crítico sin una evaluación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/blip-image-captioning-base
- Modelo upstream: https://huggingface.co/Salesforce/blip-image-captioning-base
- Revisión de origen citada: `82a37760796d32b1411fe092ab5d4e227313294b`
- Nota de procedencia del repositorio: https://huggingface.co/ExclusiveMoviesOfficial/blip-image-captioning-base/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Paper BLIP: https://arxiv.org/abs/2201.12086
- Repositorio oficial de código: https://github.com/salesforce/BLIP
