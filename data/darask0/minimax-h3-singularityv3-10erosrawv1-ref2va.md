# darask0/MiniMax-H3-SingularityV3-10ErosRawV1-ref2va

## Resumen

MiniMax H3 SingularityV3 10ErosRawV1 ref2va es un modelo derivado (merge) del modelo generativo de vídeo MiniMax H3, publicado por el usuario darask0 en Hugging Face. Combina el modelo Singularity V3 de DataifyResearch con componentes MLP de 10Eros-Max de TenStrip, eliminando residuos de turbo, y añade adaptadores pi-H3 1.5 de Lakonik ajustados específicamente a esta fusión. El pipeline declarado es image-text-to-video, con soporte para text-to-video, image-to-video y reference-to-video-and-audio (ref2va).

El modelo se distribuye en dos formatos: un master BF16 de 40,3 GB y una versión cuantizada INT8 ConvRot de 23,0 GB, ambos en safetensors. El repositorio completo ocupa 64,5 GB e incluye adaptadores LoRA pi-H3 para 2 y 4 pasos. La relevancia de esta ficha radica en que documenta un merge experimental de la familia MiniMax H3, con una receta de fusión explícita y ajustes de adaLN, aunque con soporte limitado a un motor propio del autor.

No se dispone de información sobre parámetros totales, longitud de contexto ni idiomas soportados, ya que se trata de un modelo de difusión para vídeo y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo basado en MiniMax H3 (detalles de bloques no disponibles; se mencionan 50 bloques con MLP y adaLN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | BF16 (master, 40,3 GB) e INT8 ConvRot (23,0 GB, con bloques 0, 1, 47, 48 y 49 en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MiniMax H3, un modelo de difusión para generación de vídeo. El merge se construye modificando el MLP de los 50 bloques: se toma Singularity V3 y se le suma la diferencia entre 10Eros raw v1.0 y el FL2VA oficial, restando el residuo de turbo. El residuo de turbo del MLP de 10Eros raw v1.0 se proyecta sobre tres LoRA de turbo públicos mediante mínimos cuadrados por matriz y se sustrae, de modo que no queda ningún LoRA de turbo incorporado. El resto de componentes proviene de Singularity V3.

La curva adaLN se escribe sobre la tabla temporal de FL2VA, que abarca las mismas curvas que la de ref2va. Los adaptadores pi-H3 1.5 (no DWD) realizan reemplazos de tensores completos (adaLN y capa final) calculados como el modelo actual más la diferencia entre pi-H3 y el FL2VA oficial, por lo que solo encajan con este merge concreto. El archivo `merge.json` lista los archivos fuente exactos. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el dataset utilizado.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de vídeo a partir de imagen y texto (image-text-to-video), pipeline declarado.
- Soporte de reference-to-video-and-audio (ref2va), según el nombre y las etiquetas del modelo.
- Generación en 2 o 4 pasos mediante los adaptadores pi-H3 1.5 incluidos, con ajustes específicos (Euler, `max_raw_t=1.0`, `final_step_size_scale=0.5`, video shift 12, audio shift 3, CFG 1).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, al tratarse de un modelo de vídeo.

## Casos de uso

- Generación de vídeo publicitario a partir de texto: el modelo puede producir clips de vídeo a partir de descripciones textuales, adecuado para prototipado rápido de creatividades.
- Animación de imágenes fijas (image-to-video): útil para dar movimiento a fotografías o ilustraciones en flujos de preproducción.
- Vídeo condicionado por referencia (ref2va): permite generar vídeo manteniendo coherencia con una referencia visual y de audio, útil en doblaje o continuidad de escenas.
- Investigación en merges de modelos de difusión: la receta explícita y los archivos `merge.json` permiten reproducir y estudiar técnicas de fusión de modelos de vídeo.
- Experimentación con adaptadores de pocos pasos: los adaptadores pi-H3 para 2 y 4 pasos permiten evaluar inferencia rápida en entornos de investigación.
- Evaluación comparativa de cuantización: la disponibilidad de versiones BF16 e INT8 ConvRot facilita estudios de compromiso entre calidad y memoria en generación de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el master BF16 pesa 40,3 GB y la versión INT8 ConvRot 23,0 GB, por lo que se requiere al menos esa cantidad de memoria más el overhead de inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, se necesitarían GPUs de gama alta con 40 GB o más para BF16 (por ejemplo A100 80 GB o H100) y de 24 GB o más para INT8.
- Compatibilidad con GPU de consumo: no confirmada; la versión INT8 de 23,0 GB podría caber en GPUs de 24 GB, pero no hay datos de prueba.
- Opciones de despliegue: el autor indica que solo se ha probado en su propio motor C++/CUDA, no en ComfyUI ni en diffusers. El codificador de texto y los VAE son los de Comfy-Org/MiniMax-H3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|
| darask0/MiniMax-H3-SingularityV3-10ErosRawV1-ref2va | Merge de difusión de vídeo | 40,3 GB BF16 / 23,0 GB INT8 | MiniMax H3 Community License | Hugging Face, 0 descargas |
| DataifyResearch/Minimax-h3_Singularity_V3 | Modelo base de vídeo | no disponible | no disponible | Hugging Face |
| TenStrip/10Eros-Max | Modelo base de vídeo | no disponible | no disponible (incluye porciones de LTX 2.3, Wan 2.2 y Krea 2) | Hugging Face |
| Lakonik/pi-H3 | Adaptador para MiniMax H3 | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.
- Solo probado en el motor C++/CUDA del autor; no hay garantía de funcionamiento en ComfyUI, diffusers u otros frameworks.
- Los adaptadores pi-H3 incluidos solo encajan con este merge concreto, no con otros modelos.
- La licencia MiniMax H3 Community License Agreement impone límites territoriales y una política de uso aceptable; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- Partes del modelo base 10Eros-Max provienen de LTX 2.3, Wan 2.2 y Krea 2, cuyas licencias también aplican a esas porciones.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni calidad de generación.
- El proceso de eliminación del residuo de turbo mediante proyección sobre LoRA públicos es aproximado y puede introducir artefactos no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/darask0/MiniMax-H3-SingularityV3-10ErosRawV1-ref2va
- Modelo base Singularity V3: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo base 10Eros-Max: https://huggingface.co/TenStrip/10Eros-Max
- Adaptador pi-H3: https://huggingface.co/Lakonik/pi-H3
- Componentes de Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
