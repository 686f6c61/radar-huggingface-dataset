# ElytronSystems/Nemotron-3.5-Embed-pulsar-bf16

## Resumen

Nemotron-3.5-Embed-pulsar-bf16 es un contenedor de inferencia del modelo de embeddings Nemotron-3.5-Embed-8B de NVIDIA, empaquetado por ElytronSystems para su motor pulsar. El modelo es un encoder multimodal (texto e imagen) orientado a recuperacion de informacion y generacion aumentada por recuperacion (RAG), con 8.381.155.328 parametros en BF16 sin cuantizar y una longitud de contexto de 16.384 tokens.

El contenedor conserva los pesos exactamente como los distribuye NVIDIA, incluyendo la torre de vision y el proyector multimodal, y expone una API compatible con el endpoint `/v1/embeddings` de OpenAI, ampliado con el parametro `input_type` de NVIDIA NIM (valores `query` y `passage`). Los vectores resultantes son de 4096 dimensiones con normalizacion L2 y pooling de media sobre los tokens de entrada.

Es relevante porque permite desplegar el modelo de embeddings de NVIDIA en GPUs Ampere o posteriores con un servidor HTTP propio, sin necesidad de cuantizacion, y ofrece una alternativa de 4 bits (repo `Nemotron-3.5-Embed-pulsar-k4`, 4,5 GB) para entornos con menos memoria. El autor advierte de que el contenedor aun no se ha ejecutado en GPU; la validacion realizada fue la comprobacion byte a byte de todos los tensores frente al checkpoint de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo decoder (mistral3) con torre de vision y proyector multimodal |
| Parametros totales | 8.381.155.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por entrada |
| Tipos de cuantizacion | BF16 (este contenedor); existe un contenedor 4-bit separado (`Nemotron-3.5-Embed-pulsar-k4`, 4,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (modelo base Ministral-3-8B-Instruct-2512 bajo Apache-2.0) |
| Formato de pesos | safetensors (BF16), repo de 32,7 GB, ~16,8 GB en disco y en memoria GPU |

## Arquitectura y entrenamiento

El modelo es un encoder de embeddings basado en la familia Mistral3, con un tronco de tipo decoder y una torre de vision y proyector multimodal que permiten embeber imagenes o pares imagen-texto como pasajes. Las linears del decoder (attention q/k/v/o y MLP gate/up/down), los embeddings de tokens, las normas, la torre de vision y el proyector se distribuyen en BF16 tal cual los publica NVIDIA. El pooling es la media sobre los tokens de entrada seguida de normalizacion L2, igual que en el modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base declarado en el Hub es `nvidia/Nemotron-3.5-Embed-8B-BF16`, y el contenedor es un finetune/empaquetado de ese checkpoint. La innovacion tecnica destacable es el formato de despliegue: un contenedor para el motor pulsar que expone las funciones de embeddings de NVIDIA NIM (prefijos de rol `query`/`passage` gestionados por el servidor) y soporta entradas multimodales (PNG/JPEG inline, hasta 128 imagenes por peticion).

## Capacidades

- Generacion de embeddings de texto de 4096 dimensiones con normalizacion L2.
- Embeddings multimodales: pasajes que pueden ser imagenes o pares imagen-texto; las consultas son solo texto.
- Recuperacion de informacion y RAG: prefijos de rol gestionados por el servidor (`input_type`: `query` o `passage`).
- Contexto de hasta 16.384 tokens por entrada, con opcion `truncate: END` para conservar los primeros 16.384 tokens.
- API compatible con OpenAI `/v1/embeddings`, ampliada con `input_type` de NVIDIA NIM.
- Formatos de salida de vector: floats en JSON o `base64` con f32 little-endian.
- Modo sin vision (`--no-vision`) para omitir la torre de vision.
- No se documentan capacidades de tool calling, agentes ni modo thinking (es un modelo de extraccion de caracteristicas, no generativo).

## Casos de uso

- RAG sobre documentacion tecnica: indexar manuales y fichas de producto como pasajes con `input_type: passage` y consultar con `input_type: query`; los 16.384 tokens de contexto permiten indexar secciones largas sin trocear en exceso.
- Busqueda multimodal en catalogos: embeber imagenes de producto o figuras con su pie de texto como pasajes y recuperarlas con consultas de texto, usando la torre de vision incluida en el contenedor.
- Busqueda semantica interna en bases de conocimiento corporativas: desplegar el servidor pulsar en una GPU Ampere (por ejemplo A100 o RTX 3090/4090) y servir `/v1/embeddings` a los pipelines de indexacion y consulta.
- Deduplicacion y clustering de documentos: generar embeddings de 4096 dimensiones en BF16 y agrupar por similitud coseno para detectar duplicados en corpus grandes.
- Recuperacion de evidencia en sistemas de soporte tecnico: consultas de usuarios contra una base de articulos y curvas de rendimiento (por ejemplo, curvas de derating de fuentes de alimentacion), aprovechando la entrada imagen-texto para figuras tecnicas.
- Reordenacion y filtrado previo en pipelines de busqueda hibrida: usar los embeddings como primera etapa de recuperacion antes de un reranker, con latencia baja al ejecutarse en BF16 sobre tensor cores.
- Evaluacion de calidad de recuperacion: comparar los vectores del contenedor BF16 con los del contenedor 4-bit para decidir el compromiso memoria/calidad antes de fijar un indice en produccion (el autor advierte de que los vectores de ambos contenedores son cercanos pero no identicos y deben usarse de forma consistente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,8 GB para los pesos en BF16, mas overhead de activaciones y del servidor; el contenedor 4-bit alternativo ocupa 4,5 GB.
- GPUs recomendadas: tarjetas con tensor cores BF16, es decir, Ampere (sm_80) o posteriores; el autor cita A100 (sm_80), RTX con sm_86 y DGX Spark (sm_120f).
- Cabe en GPU de consumo: si, en tarjetas Ampere o posteriores con al menos ~20 GB de VRAM (por ejemplo RTX 3090 o RTX 4090); en tarjetas Turing o con menos memoria debe usarse el contenedor 4-bit.
- Opciones de despliegue: servidor pulsar (`pulsar-server`, version v0.5.9-beta.3 o posterior) con endpoint `/v1/embeddings`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: no disponibles. El autor indica que el contenedor aun no se ha ejecutado en GPU; solo se valido la ruta de imagen con un tronco 4-bit en una tarjeta Turing frente al codigo de NVIDIA en fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-pulsar-bf16 | 8,38 B | 16.384 tokens | Texto e imagen | OpenMDW-1.1 | Contenedor pulsar BF16 |
| Nemotron-3.5-Embed-pulsar-k4 | no disponible (mismo modelo base) | 16.384 tokens | Solo texto | OpenMDW-1.1 | Contenedor pulsar 4-bit, 4,5 GB |
| nvidia/Nemotron-3.5-Embed-8B-BF16 | 8,38 B | 16.384 tokens | Texto e imagen | OpenMDW-1.1 | Checkpoint original de NVIDIA |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El contenedor no se ha ejecutado en GPU segun el propio autor; la unica validacion es la comprobacion byte a byte de los tensores frente al checkpoint de NVIDIA y una prueba de la ruta de imagen con un tronco 4-bit en Turing.
- Requiere pulsar v0.5.9-beta.3 o posterior; versiones anteriores rechazan el contenedor.
- Los vectores del contenedor BF16 y del 4-bit son cercanos pero no identicos: hay que indexar y consultar con el mismo contenedor.
- Las consultas son solo texto; solo los pasajes admiten imagen (PNG o JPEG inline, una por pasaje, maximo 128 por peticion).
- No se deben anadir manualmente los prefijos de rol: el servidor los escribe a partir de `input_type`.
- Entradas de mas de 16.384 tokens se rechazan salvo que se use `truncate: END`.
- Licencia OpenMDW-1.1 con condiciones especificas; el modelo base Ministral-3-8B-Instruct-2512 es Apache-2.0 y el repo incluye un fichero NOTICE con los cambios realizados. Revisar ambas licencias antes de uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion; al ser un modelo de embeddings, el riesgo relevante es la recuperacion de pasajes poco relevantes, no la generacion de texto.

## Enlaces

- Hugging Face: https://huggingface.co/ElytronSystems/Nemotron-3.5-Embed-pulsar-bf16
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Contenedor 4-bit: https://huggingface.co/ElytronSystems/Nemotron-3.5-Embed-pulsar-k4
- Motor pulsar (GitHub): https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Modelo base del tronco (Ministral-3-8B-Instruct-2512): https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
