# alphaedge-ai/siglip2-base-patch16-512-tha-32768

## Resumen

`siglip2-base-patch16-512-tha-32768` es una version podada (trimmed) del codificador vision-lenguaje `google/siglip2-base-patch16-512`, publicada por `alphaedge-ai`. El modelo reduce el vocabulario del tokenizador original de 256.000 a 32.768 tokens para optimizarlo en tailandes, lo que rebaja el numero de parametros de 375,8 millones a 204,4 millones (un 45,62% menos) y el tamano del repositorio a 0,8 GB.

La poda se realiza mediante la tecnica de trimming descrita en el blog de Hugging Face, que elimina los tokens poco frecuentes en el idioma objetivo usando un corpus de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado mantiene la arquitectura SigLIP 2 y el pipeline de clasificacion de imagenes zero-shot, pero con una huella de memoria notablemente menor.

Es relevante para despliegues en produccion que necesiten un codificador multimodal ligero para tailandes: reduce costes de almacenamiento y de inferencia sin cambiar la interfaz de uso (Transformers o sentence-transformers). La contrapartida es que el rendimiento fuera del tailandes puede degradarse porque se han eliminado tokens de otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador vision-lenguaje, patch 16, resolucion 512) |
| Parametros totales | 204.381.698 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en precision completa) |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-base-patch16-512`: un codificador de imagenes con parches de 16x16 a resolucion 512 y un codificador de texto, entrenados conjuntamente con una funcion de perdida sigmoide (SigLIP). SigLIP 2 introduce mejoras en comprension semantica, localizacion y caracteristicas densas respecto al SigLIP original, segun el paper arXiv:2502.14786.

Sobre esa base, `alphaedge-ai` aplica trimming de vocabulario: se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en tailandes y se recorta el vocabulario de 256.000 a 32.768 tokens (reduccion del 87,20%). Esto elimina filas de la matriz de embeddings del codificador de texto y reduce los parametros totales un 45,62%. No se indica en la informacion disponible si hubo reentrenamiento adicional tras la poda ni que datos de entrenamiento se usaron para el modelo base.

## Capacidades

- Clasificacion de imagenes zero-shot con etiquetas candidatas en tailandes.
- Similitud texto-imagen mediante embeddings (integracion con sentence-transformers).
- Generacion de embeddings de imagen y de texto para busqueda y recuperacion multimodal.
- Soporte multilingue limitado al tailandes; el rendimiento en otros idiomas puede degradarse por la eliminacion de tokens.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un codificador, no un modelo generativo.

## Casos de uso

- Clasificacion automatica de imagenes en catalogo con etiquetas en tailandes: el pipeline `zero-shot-image-classification` permite asignar categorias sin entrenamiento especifico, util para comercio electronico o moderacion de contenido en ese idioma.
- Busqueda multimodal texto-imagen: generar embeddings con sentence-transformers y comparar similitudes para recuperar imagenes a partir de consultas en tailandes.
- Moderacion de contenido visual: clasificar imagenes contra etiquetas candidatas en tailandes con un modelo de 0,8 GB desplegable en infraestructura modesta.
- Etiquetado de datasets: preetiquetar imagenes con categorias en tailandes para acelerar la anotacion humana en proyectos de vision.
- Sistemas de recomendacion visual: usar los embeddings de imagen como caracteristicas para similitud entre productos o contenidos.
- Filtrado de imagenes en pipelines de datos: descartar o clasificar imagenes por tematica antes de entrenar otros modelos, aprovechando el menor consumo de memoria frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" con 32.768 tokens, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 204,4 millones de parametros, en precision completa (fp32) ocupa aproximadamente 0,8 GB; en fp16/bf16 alrededor de 0,4 GB. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente por tamano; tambien cabe en CPU para cargas por lotes pequenas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM libre.
- Opciones de despliegue: Transformers (`pipeline`), sentence-transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-tha-32768` | 204,4 M | 32.768 | tailandes | Apache 2.0 | no disponible |
| `google/siglip2-base-patch16-512` | 375,8 M | 256.000 | multilingue | Apache 2.0 | no disponible |
| Otros codificadores SigLIP 2 podados | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparativo directo es su base `google/siglip2-base-patch16-512`: mismo pipeline y licencia, pero con un 45,62% mas de parametros y vocabulario multilingue completo. El podado sacrifica cobertura de idiomas a cambio de menor huella. No se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del tailandes puede degradarse porque se eliminaron tokens no frecuentes en el idioma objetivo.
- No hay benchmarks publicados que confirmen que el rendimiento en tailandes iguala al del modelo original.
- Es un codificador multimodal, no un modelo generativo: no produce texto ni responde instrucciones.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la clasificacion zero-shot puede asignar etiquetas erroneas si las candidatas no cubren el contenido de la imagen.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos.
- El modelo tiene muy pocas descargas (18) y ningun like en el momento de la consulta; no hay evidencia de validacion en produccion por parte de la comunidad.
- No se documentan requisitos de contexto ni limites de resolucion distintos de los 512 pixeles del patch 16 del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tha-32768
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
