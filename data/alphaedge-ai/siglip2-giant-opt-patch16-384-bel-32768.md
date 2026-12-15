# alphaedge-ai/siglip2-giant-opt-patch16-384-bel-32768

## Resumen

`siglip2-giant-opt-patch16-384-bel-32768` es una version recortada (trimmed) del codificador vision-lenguaje SigLIP 2 de Google, publicada por alphaedge-ai y optimizada para bielorruso mediante reduccion de vocabulario. El modelo original tiene 1.871.885.426 parametros y un vocabulario de 256.000 tokens; esta variante lo reduce a 32.768 tokens, lo que supone una disminucion del 87,20% en vocabulario y del 13,74% en parametros totales (1.614.722.162 parametros finales).

Se trata de un modelo de embeddings conjuntos imagen-texto que se usa tanto para clasificacion de imagenes zero-shot como para similitud texto-imagen con sentence-transformers. La reduccion de vocabulario se realizo con el metodo de trimming documentado por Hugging Face, minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del bielorruso y eliminar el resto.

Su relevancia practica es doble: reduce la huella de memoria del modelo (repo de 6,5 GB en safetensors) y permite desplegar un codificador SigLIP 2 de gama giant en entornos con recursos limitados cuando el dominio es exclusivamente bielorruso. La contrapartida es que el rendimiento fuera del bielorruso puede degradarse al haber eliminado tokens de otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje tipo transformer, patch 16, resolucion 384) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada en la model card) |
| Idiomas soportados | bielorruso (be) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-giant-opt-patch16-384`: un codificador dual imagen-texto con parches de 16x16 a resolucion 384, disenado para producir embeddings alineados entre imagenes y texto. La innovacion de SigLIP 2 respecto a SigLIP original incluye mejor comprension semantica, localizacion y caracteristicas densas, segun el paper arXiv:2502.14786. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO (no aplica en un modelo de embeddings).

La modificacion respecto al original es exclusivamente de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar los 32.768 tokens mas relevantes para bielorruso, eliminando el resto del vocabulario de 256.000 tokens. Esto reduce el tamano del modelo un 13,74% y el vocabulario un 87,20%. No se indica si se realizo reentrenamiento adicional tras el recorte; la model card afirma que "deberia rendir de forma similar al original" con 32.768 tokens.

## Capacidades

- Clasificacion de imagenes zero-shot: el modelo asigna probabilidades a etiquetas candidatas en bielorruso para una imagen dada.
- Similitud texto-imagen: genera embeddings de imagen y de texto en un espacio comun, permitiendo calculo de similitudes coseno.
- Recuperacion multimodal: busqueda de imagenes por descripcion textual en bielorruso y viceversa.
- Codificacion de imagenes a resolucion 384 con parches de 16x16.
- Soporte de la libreria sentence-transformers y del pipeline `zero-shot-image-classification` de transformers.
- Capacidades multilingues limitadas: el modelo esta optimizado para bielorruso; el rendimiento en otros idiomas puede degradarse.
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificacion automatica de imagenes en catalogo bielorruso: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en bielorruso para categorizar productos, fotos o documentos sin entrenamiento especifico.
- Busqueda visual en aplicaciones en bielorruso: indexar un corpus de imagenes con embeddings y recuperar por consultas textuales en bielorruso mediante similitud coseno con sentence-transformers.
- Moderacion de contenido visual: clasificar imagenes en categorias predefinidas en bielorruso (por ejemplo, contenido sensible) usando zero-shot, sin necesidad de un clasificador entrenado.
- Organizacion de archivos fotograficos: agrupar imagenes por similitud semantica con textos descriptivos en bielorruso para etiquetado automatico.
- Accesibilidad y descripcion: emparejar imagenes con descripciones textuales en bielorruso para sistemas de alt-text o catalogacion.
- Despliegue en entornos con recursos limitados: al ser un 13,74% mas pequeno que el original, es adecuado para servidores con VRAM ajustada cuando el dominio es exclusivamente bielorruso.
- Investigacion en vision-lenguaje para bielorruso: base para experimentos de alineacion imagen-texto en un idioma de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.614.722.162 parametros en safetensors (repo de 6,5 GB), la inferencia en precision completa requiere aproximadamente 6-7 GB de VRAM, y en cuantizacion de 8 bits o 4 bits se reduce a unos 2-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano, cabria en GPUs consumer de gama alta (RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en consumer GPU: previsiblemente si en GPUs con 8 GB o mas de VRAM en cuantizacion, aunque no se confirma en la documentacion.
- Opciones de despliegue: sentence-transformers, pipeline de transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de embeddings de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-bel-32768 | 1.614.722.162 | 32.768 | bielorruso | apache-2.0 | Version trimmed del original |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | multilingue | apache-2.0 | Modelo base original |
| Otros modelos SigLIP 2 trimmed | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para bielorruso; el rendimiento en otros idiomas puede degradarse significativamente al haberse eliminado tokens no bielorrusos del vocabulario.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo embeddings y clasificacion zero-shot.
- No se han publicado benchmarks que confirmen que el rendimiento tras el trimming sea equivalente al del original, pese a la afirmacion de la model card.
- Riesgo de sesgos heredados del modelo base SigLIP 2 y de los datos de minado (`lbourdois/fineweb-2-trimming`), no evaluados en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del dataset de minado.
- El modelo tiene pocas descargas (29) y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- No se especifican tipos de cuantizacion soportados ni requisitos de hardware oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-bel-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
