# it-academy/Kimi-K3.1-Pro-MLX

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Moonshot AI, con aproximadamente 2,8 billones de parametros totales y capacidades multimodales de texto e imagen. Esta ficha describe la conversion no oficial a formato MLX realizada por el usuario it-academy, pensada para ejecutar el modelo en hardware Apple Silicon mediante el framework MLX. La conversion preserva la precision original del checkpoint: los expertos enrutados se mantienen en MXFP4 (grupo de 32) y el resto de pesos (atencion, expertos compartidos, router, embeddings, lm_head y normalizaciones) conserva su precision completa.

El modelo incorpora una torre de vision MoonViT-3D de 0,9 GB en BF16 y un indexador de atencion dispersa DSA (sparse attention) introducido en la version K3.1, que no esta presente en la version upstream de mlx-lm. El repositorio incluye codigo de modelo propio (`kimi_k31.py` y `k31_vision.py`) bajo licencia MIT para cubrir estas novedades.

La relevancia de esta ficha es doble: por un lado documenta un modelo frontera de escala masiva (2,8 T de parametros) con licencia restrictiva para uso comercial a gran escala; por otro, muestra una via practica de despliegue en clústeres de Mac Studio con memoria unificada, algo poco habitual para modelos de este tamano. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano declarado es de 0,0 GB pese a que la model card indica unos 1,4 TB de pesos, lo que sugiere que los pesos aun no estan subidos o el conteo no se ha actualizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa DSA (K3.1) y torre de vision MoonViT-3D |
| Parametros totales | ~2,8 billones (2,8 T) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (grupo 32) en expertos enrutados; precision completa en atencion, expertos compartidos, router, embeddings, lm_head y norms; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3.1-Pro License (other); codigo de conversion bajo MIT |
| Formato de pesos | MLX safetensors (369 shards, ~1,4 TB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con unos 2,8 billones de parametros totales. La version K3.1 anade un indexador de atencion dispersa (DSA, sparse attention) que no existia en K3 y que el codigo de conversion implementa de forma explicita en `mlx_lm_models/kimi_k31.py`, ya que no esta disponible en la version upstream de mlx-lm en el momento de la conversion. La torre de vision MoonViT-3D, junto con el proyector multimodal y el procesador de imagenes, se reimplementa en MLX en `k31_vision.py` siguiendo la implementacion de referencia de Moonshot; la model card indica que el procesador produce parches y recuentos de tokens identicos a la referencia y que la torre coincide con esta en torno a 1e-5 en FP32.

No se aplico cuantizacion adicional: los pesos MXFP4 de los expertos del checkpoint original se reempaquetaron al formato nativo MXFP4 de MLX y el resto de pesos conserva la precision original. La torre de vision (168 tensores correspondientes a `vision_tower.*` y `mm_projector.*`) se almacena sin cambios en la carpeta `vision/`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento de proposito general en un modelo de escala frontera.
- Procesamiento de imagenes: pipeline `image-text-to-text` con entrada de imagenes mediante partes `image_url` en formato OpenAI (base64) en `/v1/chat/completions`.
- Soporte multimodal texto-imagen a traves de la torre MoonViT-3D y el proyector multimodal.
- Servidor compatible con la API de OpenAI a traves de `mlx_lm.server`, lo que facilita la integracion con clientes existentes.
- Ejecucion distribuida con paralelismo tensorial (tensor parallel) sobre varios equipos Apple Silicon mediante `mlx.launch` y el backend JACCL sobre Thunderbolt 5 RDMA.
- Capacidad de ejecutarse en modo solo texto si no se configura la variable de entorno `K31_VISION_DIR`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo frontera en infraestructura Apple Silicon: el modelo se puede servir en un clúster de 4 Mac Studio M3 Ultra de 512 GB con paralelismo tensorial 4, lo que permite disponer de un LLM de 2,8 T de parametros sin GPUs dedicadas.
- Procesamiento de documentos con imagenes: gracias a la entrada multimodal, se pueden enviar capturas, diagramas o paginas escaneadas como partes `image_url` y obtener descripciones o extraccion de informacion en la misma conversacion.
- Servicio compatible con OpenAI para equipos de desarrollo: al exponer `/v1/chat/completions` mediante `mlx_lm.server`, las aplicaciones existentes que usan el SDK de OpenAI pueden apuntar al clúster sin cambios de codigo.
- Investigacion en eficiencia de inferencia: el repositorio sirve como referencia para estudiar el reempaquetado de pesos MXFP4 a MLX y la implementacion del indexador DSA en un runtime distinto del original.
- Evaluacion de modelos de gran escala en local: permite a laboratorios con hardware Apple Silicon comparar el comportamiento de un modelo de 2,8 T de parametros frente a alternativas mas pequenas sin depender de APIs externas.
- Prototipado de asistentes multimodales: la combinacion de texto e imagen en un servidor OpenAI-compatible facilita construir prototipos de asistentes que razonan sobre capturas o figuras.
- Pruebas de particionado de pesos: el script `presplit.py` permite dividir el modelo en partes de unos 375 GB por Mac, util para estudiar estrategias de sharding en memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: se necesita espacio para unos 1,4 TB de pesos mas la cache KV. El entorno probado es un clúster de 4 Mac Studio M3 Ultra de 512 GB con paralelismo tensorial 4.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090; el formato MLX esta orientado a Apple Silicon.
- GPU de consumo: no cabe en ninguna GPU de consumo convencional dado el tamano del modelo (2,8 T de parametros, ~1,4 TB en MXFP4).
- Software: `mlx` >= 0.32.5, `mlx-lm` desde git (commit probado `c4c9c76`) mas los ficheros de modelo del repositorio, `tiktoken` y, para imagen, `pillow`.
- Despliegue: `mlx.launch` con backend `jaccl` sobre Thunderbolt 5 RDMA y `mlx_lm.server` con `--trust-remote-code`; opcionalmente `scripts/presplit.py` para reducir el disco por Mac a unos 375 GB.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Incidencia conocida: SIGSEGV esporadico en `tbt_post_recv` sobre JACCL/Thunderbolt RDMA (issue ml-explore/mlx#4319); se recomienda un supervisor que reinicie el servidor para uso prolongado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro (MLX, esta conversion) | ~2,8 T | no disponible | MLX safetensors, MXFP4 | Kimi K3.1-Pro License (other) | Hugging Face, comunidad |
| moonshotai/Kimi-K3.1-Pro (original) | ~2,8 T | no disponible | safetensors (original) | Kimi K3.1-Pro License | Hugging Face, oficial |
| Alternativas de misma escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Conversion no oficial: no es un lanzamiento de Moonshot AI y el autor no esta afiliado a la compania; no debe presentarse como version oficial.
- Licencia restrictiva: la Kimi K3.1-Pro License permite uso, modificacion y redistribucion, pero los negocios de Model-as-a-Service con ingresos agregados superiores a 20 millones de USD en cualquier periodo de 12 meses necesitan un acuerdo separado con Moonshot AI; los productos con mas de 100 millones de usuarios activos mensuales o mas de 20 millones de USD de ingresos mensuales deben mostrar de forma destacada "Kimi K3.1-Pro".
- Requisito de hardware extremo: ~1,4 TB de pesos mas cache KV; en la practica exige un clúster de varios equipos con memoria unificada grande, no un solo equipo de consumo.
- Estabilidad: incidencia conocida de SIGSEGV esporadico en `tbt_post_recv` con JACCL/Thunderbolt RDMA; conviene supervisar y reiniciar el servidor.
- Configuracion delicada: hay que copiar los ficheros de modelo al directorio de `mlx_lm` y enviar peticiones sin campo `model` (o con `"model": "default_model"`), ya que `mlx_lm.server` intenta cargar cualquier otro nombre recibido.
- Vision opcional: sin `K31_VISION_DIR` configurado en cada Mac, el modelo funciona solo con texto.
- Idiomas, contexto y sesgos: no disponible en la informacion proporcionada; no se documentan sesgos conocidos ni evaluaciones de alucinacion.
- Repositorio con 0 descargas y 0 likes y tamano declarado de 0,0 GB, lo que sugiere que los pesos pueden no estar completamente disponibles o el conteo no esta actualizado.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/it-academy/Kimi-K3.1-Pro-MLX
- Modelo base oficial: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Issue de MLX sobre SIGSEGV en JACCL: https://github.com/ml-explore/mlx/issues/4319
- Contacto de licencias: license@moonshot.ai
