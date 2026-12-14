# hdae/karume-siglip2

## Resumen

Karume-siglip2 es una distribucion de los pesos de la torre de vision de SigLIP2, convertidos al formato de contenedor del runtime de inferencia WebGPU Karume (`.krm`). No es un modelo nuevo ni un fine-tuning: es una conversion de los checkpoints `google/siglip2-base-patch16-224` y `google/siglip2-so400m-patch14-384` de Google, manteniendo los valores f32 originales sin cuantizacion. El autor es el usuario `hdae` y el modelo se publica bajo licencia Apache 2.0.

El problema que resuelve es la ejecucion de extraccion de caracteristicas visuales directamente en el navegador, Node y Deno mediante WebGPU, sin depender de PyTorch ni de `transformers`. La API es de una sola llamada: pixeles RGB8 de entrada y un vector `pooler_output` de `[1, 768]` de salida, con el preprocesado (redimensionado a 224 × 224, reescalado y normalizacion) incluido en el grafo.

Es relevante para desarrolladores que necesitan embeddings de imagen en aplicaciones web o edge sin infraestructura de servidor GPU. La limitacion principal es que solo incluye la torre de vision: no hay torre de texto, por lo que no puede hacer clasificacion zero-shot ni similitud imagen-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (SigLIP2), torre de vision con cabeza de attention pooling (MAP) |
| Parametros totales | no disponible (variantes base y so400m del checkpoint original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224 × 224 en `base`, 384 × 384 en `so400m`) |
| Tipos de cuantizacion | `f32` unicamente (sin cuantizacion; pesos originales) |
| Idiomas soportados | no disponible (modelo de vision, sin torre de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Karume (`.krm`, partes numeradas); no legible por `transformers` |
| Dimension del embedding | 768 (pooler_output, sin normalizar L2) |
| Modelos incluidos | `base` (por defecto) y `so400m` |
| Tamano del repo | 4.2 GB |
| Descarga de pesos (`base`, f32) | 354 MiB |

## Arquitectura y entrenamiento

El modelo subyacente es SigLIP2, un vision-language model de Google con arquitectura de pares de torres (vision y texto) entrenado con una funcion de perdida sigmoidea en lugar de softmax contrastivo. Esta distribucion exporta unicamente la torre de vision: un vision transformer con patch embedding, encoder de capas transformer y una cabeza de attention pooling que produce el vector `pooler_output` de dimension 768.

La conversion no implica reentrenamiento, fine-tuning ni cuantizacion; los pesos son los valores f32 del checkpoint fuente. Para poder exportar el grafo se realizaron dos reescrituras: el padding del patch embedding y la busqueda del position embedding se plegaron en operaciones equivalentes (bit-exact), y la atencion de la cabeza de pooling se reescribio con proyecciones q/k/v explicitas, equivalente salvo redondeo en coma flotante (error medido de 7,75e-07 a 2,38e-06 sobre el vector agrupado, cuya norma L2 es aproximadamente 13). El exportador utilizado es `karume/0.13.0` y el manifiesto de distribucion es `karume.json` (`karume/6`).

## Capacidades

- Extraccion de caracteristicas de imagen: convierte pixeles RGB8 en un vector de embedding de 768 dimensiones.
- Preprocesado integrado: redimensionado bilineal a 224 × 224, reescalado y normalizacion con las constantes del `preprocessor_config.json` original.
- Ejecucion en navegador, Node (con implementacion WebGPU) y Deno mediante el runtime Karume.
- Sesion GPU persistente: los pesos se suben una vez y se reutilizan para multiples imagenes; las llamadas concurrentes se encolan.
- Verificacion de integridad de pesos mediante `size` y `sha256` del manifiesto `karume.json`.
- Seleccion de variante (`base` o `so400m`) y de cuantizacion (`f32`) en tiempo de carga.
- No soporta: generacion de texto, tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni similitud imagen-texto (requiere la torre de texto, ausente).

## Casos de uso

- Busqueda visual en aplicaciones web: generar embeddings de imagenes en el cliente con WebGPU y compararlos por similitud coseno contra un indice vectorial, evitando enviar las imagenes a un servidor.
- Deduplicacion y agrupamiento de imagenes: calcular el vector de cada imagen y aplicar clustering o umbrales de distancia para detectar duplicados en galerias locales.
- Clasificacion de imagenes por vecino mas cercano: usar los embeddings como caracteristicas de entrada para un clasificador ligero (k-NN o regresion logistica) entrenado con pocos ejemplos.
- Moderacion de contenido asistida: prefiltrar imagenes por similitud contra un conjunto de referencia de contenido no deseado antes de una revision humana.
- Recomendacion visual en el edge: calcular embeddings de catalogo y de consulta en el dispositivo para sugerir productos o contenidos similares sin llamadas de red.
- Preprocesado para pipelines multimodales: generar caracteristicas visuales que alimenten un modelo de texto o un sistema RAG multimodal en el que la parte de vision se ejecuta en el cliente.
- Prototipado rapido de funciones de vision: validar una idea de extraccion de caracteristicas en el navegador sin montar infraestructura de GPU en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tarjetas de los modelos originales de Google para evaluaciones y capacidades.

## Requisitos de hardware

- VRAM estimada: los pesos de la variante `base` en f32 ocupan 354 MiB; el repo completo son 4,2 GB (incluye ambas variantes). La VRAM efectiva depende de la implementacion WebGPU y del navegador.
- GPU recomendadas: cualquier GPU con soporte WebGPU funcional (navegadores Chromium recientes, Safari con WebGPU, Node con implementacion WebGPU inyectada). No se especifican modelos concretos.
- Cabe en GPU de consumo: si, al tratarse de la torre de vision en f32 con 354 MiB de pesos para `base`; la variante `so400m` es mayor pero no se detalla su tamano exacto.
- Opciones de despliegue: runtime Karume (`jsr:@karume/models/siglip2`) en navegador, Node o Deno. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo ni usar formatos estandar.
- Latencia y throughput: no disponibles. La model card indica que la sesion GPU se mantiene viva y que las llamadas concurrentes se encolan, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| hdae/karume-siglip2 (`base`) | no disponible | 224 × 224 | Embedding de imagen (solo vision) | Apache 2.0 | Karume `.krm` |
| google/siglip2-base-patch16-224 | no disponible | 224 × 224 | Vision-language (vision + texto) | Apache 2.0 | safetensors |
| google/siglip2-so400m-patch14-384 | no disponible | 384 × 384 | Vision-language (vision + texto) | Apache 2.0 | safetensors |

La diferencia clave frente a los checkpoints originales es el alcance: esta distribucion solo incluye la torre de vision y no es ejecutable con `transformers`, mientras que los originales permiten clasificacion zero-shot y similitud imagen-texto. No se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- Solo torre de vision: no puede realizar clasificacion zero-shot ni similitud imagen-texto, ya que faltan la torre de texto, la escala de logit y el sesgo asociados.
- No legible por `transformers`: usa un contenedor propio con grafo embebido; requiere el pipeline `siglip2/1` del runtime Karume.
- Sin cuantizacion: solo existe `f32`, lo que limita la reduccion de memoria y el rendimiento en GPUs con poca VRAM.
- El decodificado de PNG/JPEG no esta incluido; el llamador debe aportar pixeles RGB8 (por ejemplo con `createImageBitmap` en navegador).
- `pooler_output` no esta normalizado en L2; hay que normalizarlo manualmente para similitud coseno.
- Conversion no oficial, no afiliada ni respaldada por Google.
- Sin datos publicados de sesgos, alucinacion o evaluaciones en esta distribucion; la model card remite a las tarjetas de los modelos originales.
- Para builds reproducibles conviene fijar un commit (`revision`), ya que sin el se sigue `main` y una actualizacion futura puede romper la aplicacion.
- Licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de atribucion (`NOTICE.md`, `LICENSE.md`) segun la seccion 4(b) de la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hdae/karume-siglip2
- Modelo base `google/siglip2-base-patch16-224`: https://huggingface.co/google/siglip2-base-patch16-224
- Modelo base `google/siglip2-so400m-patch14-384`: https://huggingface.co/google/siglip2-so400m-patch14-384
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paquete del runtime: `jsr:@karume/models/siglip2`
