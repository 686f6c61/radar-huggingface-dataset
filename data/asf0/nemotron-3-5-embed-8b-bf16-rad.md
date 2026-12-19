# asf0/Nemotron-3.5-Embed-8B-BF16-rad

## Resumen

Nemotron-3.5-Embed-8B-BF16-rad es una conversion no oficial del modelo de embeddings `nvidia/Nemotron-3.5-Embed-8B-BF16` a un unico contenedor `.rad` para el motor de inferencia radiance, orientado a GPUs AMD con ROCm (RDNA4 / gfx1201). El modelo original es un encoder bidireccional multimodal y multilingue de 8,38B parametros que combina una torre de texto Ministral-3-8B con un encoder de vision Pixtral, y produce embeddings de 4096 dimensiones mediante mean-pooling.

Resuelve tareas de recuperacion de informacion (retrieval), RAG y busqueda semantica sobre texto largo (hasta 32.768 tokens) y sobre imagenes de paginas de documento, todo dentro del mismo espacio vectorial. Su relevancia actual radica en que permite desplegar un modelo de embeddings multimodal de gran tamano en hardware AMD consumer/prosumer (por ejemplo, RDNA4) sin cuantizacion, manteniendo pesos BF16 intactos.

Esta ficha describe tanto el contenedor `.rad` como las caracteristicas heredadas del modelo base de NVIDIA; los datos no presentes en la informacion disponible se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional multimodal: torre de texto Ministral-3-8B + encoder de vision Pixtral, mean-pooling a 4096 dimensiones |
| Parametros totales | 8,38B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (texto e imagenes de pagina Pixtral) |
| Tipos de cuantizacion | BF16 sin cuantizar (el contenedor `.rad` sirve BF16 a TP1); no se documentan otras cuantizaciones |
| Idiomas soportados | Multilingue (lista concreta no disponible en la informacion proporcionada) |
| Licencia | OpenMDW-1.1 (heredada de nvidia/Nemotron-3.5-Embed-8B-BF16) |
| Formato de pesos | Contenedor `.rad` (radiance); pesos BF16 planos, 15,62 GiB (16.768.704.512 bytes) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional de embeddings, no un modelo generativo autoregresivo. La torre de lenguaje se inicializa a partir de `nvidia/Nemotron-3-Embed-8B-BF16` y el encoder de vision a partir de `mistralai/Ministral-3-8B-Instruct-2512-BF16` (Apache-2.0). Las representaciones de texto e imagen se proyectan y agregan mediante mean-pooling en un unico vector de 4096 dimensiones, lo que permite comparar consultas de texto con pasajes largos o con imagenes de paginas de documento en el mismo espacio.

La atencion es bidireccional, por lo que el motor radiance exige procesar la entrada completa en un unico batch (`max-num-batched-tokens` igual a `max-model-len`, 32.768). El contenedor `.rad` se genero con `rad-convert` usando `--max-ctx 32768 --max-spec 0`, sin decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF/DPO.

## Capacidades

- Generacion de embeddings de texto para consultas y pasajes largos (hasta 32.768 tokens).
- Generacion de embeddings de imagen para paginas de documento (encoder Pixtral), en el mismo espacio vectorial de 4096 dimensiones.
- Recuperacion multimodal texto-a-texto, texto-a-imagen e imagen-a-texto.
- Soporte de prefijos de instruccion: `"query: "` para consultas y `"passage: "` para documentos (o `prompt_name: "query"` / `"passage"` donde este soportado).
- Capacidades multilingues (segun el modelo base; lista concreta no disponible).
- Servido exclusivamente a traves del endpoint `/v1/embeddings`; las rutas de chat y completions devuelven 501 por ser un modelo de feature-extraction.
- No soporta tool calling, agentes ni generacion de texto, al no ser un modelo generativo.

## Casos de uso

- RAG sobre documentacion tecnica larga: indexar pasajes de hasta 32.768 tokens con el prefijo `"passage: "` y recuperar con `"query: "`, evitando trocear documentos extensos y reduciendo perdida de contexto.
- Busqueda semantica sobre PDFs escaneados: generar embeddings de imagenes de pagina con el encoder Pixtral y consultar con texto, cubriendo documentos sin capa de texto extraible.
- Recuperacion multimodal en bases de conocimiento: unificar texto e imagenes en un unico indice de 4096 dimensiones para consultas mixtas (por ejemplo, buscar figuras o tablas por descripcion textual).
- Deduplicacion y agrupacion de documentos: calcular embeddings de paginas y pasajes para detectar duplicados o clusters tematicos mediante similitud coseno.
- Sistemas de recomendacion de contenido: representar articulos, informes o paginas como vectores y recuperar los mas similares a un interes del usuario.
- Clasificacion zero-shot por vecindad: usar los embeddings como caracteristicas para clasificadores ligeros (kNN, regresion logistica) en lugar de reentrenar modelos.
- Despliegue en hardware AMD: servir el contenedor `.rad` con radiance 2.9.0+/2.10.1+ sobre ROCm en una unica GPU (TP1), por ejemplo una RDNA4 (gfx1201), sin cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de `nvidia/Nemotron-3.5-Embed-8B-BF16` para benchmarks, idiomas soportados y uso recomendado, pero no incluye cifras.

Datos de rendimiento del contenedor `.rad` (no son benchmarks de calidad, sino de inferencia):

| Escenario | VRAM | Latencia 28K tokens (R9700, gfx1201) |
|---|---|---|
| radiance 2.10.1 estandar (`max-model-len: 32768`) | ~19,1 GiB (14,61 GiB pesos GPU + 1,00 GiB pool host + 4,04 GiB arena) | ~96 s |
| Parche `nemotron-embed-attn-dense` (`attn_dense` + `ffn-chunk: 8192`) | 17,15 GiB (2,07 GiB arena) | 8,77 s |

## Requisitos de hardware

- VRAM estimada para inferencia: ~19,1 GiB en configuracion estandar a 32.768 tokens; 17,15 GiB con el parche `nemotron-embed-attn-dense`.
- Pesos en GPU: 14,61 GiB en BF16 (el contenedor `.rad` ocupa 15,62 GiB en disco).
- GPU recomendadas: AMD con ROCm, en particular RDNA4 (gfx1201) como la R9700; el motor radiance esta orientado a AMD ROCm. No se documenta soporte para NVIDIA/CUDA en esta conversion.
- Cabe en GPU consumer de gama alta con al menos 20 GiB de VRAM (por ejemplo, AMD Radeon RX 7900 XTX o R9700); no cabe en GPUs de 16 GiB o menos en BF16 a contexto completo.
- Opciones de despliegue: radiance 2.9.0+ / 2.10.1+ sobre ROCm, con `tp: 1`, `max-model-len: 32768` y `max-num-batched-tokens: 32768`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: 28K tokens en ~96 s sin parche y 8,77 s con el parche en una R9700; no se proporcionan cifras de throughput para entradas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| asf0/Nemotron-3.5-Embed-8B-BF16-rad | 8,38B | 32.768 tokens | Texto + imagen | OpenMDW-1.1 | `.rad` (radiance, ROCm) |
| nvidia/Nemotron-3.5-Embed-8B-BF16 | 8,38B | 32.768 tokens | Texto + imagen | OpenMDW-1.1 | Pesos originales de NVIDIA (formato no disponible en la informacion proporcionada) |
| nvidia/Nemotron-3-Embed-8B-BF16 | no disponible | no disponible | Texto | no disponible | no disponible |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | no disponible | no disponible | Texto (modelo generativo, base del encoder de vision) | Apache-2.0 | no disponible |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento para comparar calidad de embeddings.

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha ni respaldada por NVIDIA; el autor del contenedor es `asf0`.
- Solo sirve embeddings: las rutas de chat y completions devuelven 501; no debe usarse como modelo generativo.
- La atencion bidireccional obliga a fijar `max-num-batched-tokens` igual a `max-model-len`, lo que limita el batching y aumenta el consumo de VRAM en contextos largos.
- El rendimiento a contexto largo en configuracion estandar es muy lento (~96 s para 28K tokens en R9700); el parche `nemotron-embed-attn-dense` es necesario para uso practico a 32K.
- Requiere hardware AMD con ROCm; no se documenta soporte CUDA.
- Licencia OpenMDW-1.1: es una licencia "other" con terminos propios; deben revisarse las restricciones de uso comercial antes de produccion.
- Riesgo de alucinacion no aplica en sentido generativo, pero la calidad de recuperacion depende de usar correctamente los prefijos `"query: "` y `"passage: "`; omitirlos degrada los resultados.
- La lista concreta de idiomas soportados y los sesgos conocidos no estan disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asf0/Nemotron-3.5-Embed-8B-BF16-rad
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Modelo de texto base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Modelo de vision base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Parche `nemotron-embed-attn-dense`: https://codeberg.org/asf0/radiance/src/branch/nemotron-embed-attn-dense
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
