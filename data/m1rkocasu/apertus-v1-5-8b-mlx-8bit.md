# m1rkocasu/Apertus-v1.5-8B-MLX-8bit

## Resumen

Apertus-v1.5-8B-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo multimodal Apertus 1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y CSCS) y publicado en el repositorio comunitario de m1rkocasu. El modelo procesa texto, imagenes y audio, y esta pensado para ejecutarse localmente en Apple Silicon mediante las librerias mlx-vlm y oMLX.

El problema que resuelve es doble: por un lado, ofrece un modelo abierto, multilingue y multimodal con licencia Apache 2.0 para despliegue local; por otro, esta cuantizacion de 8 bits reduce el peso del repositorio a aproximadamente 9,40 GiB (10,1 GB en disco), lo que permite cargarlo en equipos Mac con memoria unificada. El modelo cuenta con 8.837.630.960 parametros segun la model card, con un decodificador cuantizado y torres de vision y audio mantenidas en float32.

Es relevante ahora porque la guia oficial de Apertus para MLX lo lista como conversion comunitaria valida, incorpora deliberacion (etiquetas think) activada por defecto y soporte de tool calling nativo del host, y permite usar el modelo a traves de una API compatible con OpenAI con streaming, incluyendo el razonamiento separado en el campo `reasoning_content`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto Apertus + torres de vision y audio), tipo `apertus1p5` |
| Parametros totales | 8.837.630.960 (8,84 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (valor recomendado en la configuracion de oMLX; la model card no especifica un maximo oficial distinto) |
| Tipos de cuantizacion | 8-bit en el decodificador; torres de vision y audio en float32 |
| Idiomas soportados | no disponible (la model card se declara multilingue, sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura es un modelo multimodal compuesto por un decodificador de texto Apertus (reutilizado de la libreria mlx-lm) y dos torres adicionales, una de vision y otra de audio, que se mantienen en float32 para preservar la precision de los codificadores. El decodificador se cuantiza a 8 bits, lo que reduce el tamano total del repositorio a unos 9,40 GiB. El pipeline declarado en Hugging Face es `image-text-to-text`, y el modelo acepta tanto imagenes como clips de audio como entrada junto con texto.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni de innovaciones tecnicas del modelo base. La model card si menciona que el modelo soporta deliberacion mediante etiquetas think y que esta activada por defecto en esta conversion, desactivandose automaticamente cuando se pasan herramientas (tools) en la peticion, en linea con la recomendacion del modelo original. Los valores de muestreo recomendados son temperatura 0,8 y top_p 0,9.

## Capacidades

- Generacion de texto conversacional con soporte de prompts multi-turno.
- Comprension de imagenes (pipeline image-text-to-text): descripcion, respuesta a preguntas sobre la imagen.
- Procesamiento de audio: transcripcion y respuesta a partir de clips de audio, segun los ejemplos de la model card.
- Razonamiento deliberado mediante etiquetas think, activado por defecto y desactivable por peticion con `enable_thinking: false`.
- Tool calling / function calling nativo del host, con desactivacion automatica de la deliberacion cuando se pasan herramientas.
- Modo agente y razonamiento multi-paso, segun la model card.
- Capacidades multilingues (declaradas, sin listado de idiomas).
- API compatible con OpenAI con streaming; el razonamiento se entrega en `reasoning_content`, separado de `content`.

## Casos de uso

- Asistente local en Mac para analisis de imagenes: el modelo puede recibir una foto y responder preguntas sobre ella mediante mlx-vlm u oMLX, sin enviar datos a la nube, aprovechando que las torres de vision se mantienen en float32.
- Transcripcion y analisis de audio en local: a partir de un clip `.wav` se puede obtener la transcripcion y una respuesta textual, util para actas de reuniones o notas de voz en dispositivos Apple.
- Automatizacion de agentes con tool calling: al pasar herramientas, la deliberacion se desactiva automaticamente y el modelo invoca funciones del host, integrable en flujos de agentes con API OpenAI-compatible.
- Razonamiento con traza separada: en tareas de analisis o depuracion se puede usar la deliberacion por defecto y consumir el razonamiento en `reasoning_content` sin mezclarlo con la respuesta final.
- Despliegue de un chatbot multilingue local para desarrollo y prototipado: con licencia Apache 2.0 y contexto de hasta 32.768 tokens en oMLX, permite iterar sobre prompts conversacionales sin coste de API.
- Evaluacion y experimentacion en investigacion sobre modelos multimodales abiertos: al ser una conversion comunitaria listada en la guia oficial de Apertus para MLX, sirve como punto de partida reproducible en Apple Silicon.
- Inferencia en pipelines de CI o scripts de linea de comandos: `mlx_vlm.generate` permite invocar el modelo con imagen o audio y un prompt desde terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 10,1 GB en disco (9,40 GiB segun la model card); se necesita memoria unificada suficiente para cargar esos pesos mas el overhead de inferencia y el cache KV. La model card advierte de que una imagen grande puede empujar el uso de memoria hasta el limite de oMLX (`iogpu.wired_limit_mb`), que entonces limita o rechaza la peticion.
- GPU recomendadas: Apple Silicon (Mac con memoria unificada); no se indican modelos concretos de GPU NVIDIA en la informacion disponible.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no hay datos sobre GPUs consumer NVIDIA para este formato MLX.
- Opciones de despliegue: mlx-vlm (0.8.5 probado) junto con mlx-lm (0.32.2 probado) y oMLX. LM Studio no carga aun la arquitectura multimodal `apertus1p5`; para solo texto existe una build alternativa de 8,54 GB.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Apertus-v1.5-8B-MLX-8bit | 8,84 B | 32.768 (recomendado en oMLX) | MLX 8-bit (decodificador), float32 (torres) | Texto, imagen, audio | Apache 2.0 | Hugging Face (m1rkocasu) |
| Apertus-v1.5-8B (base) | 8,84 B (mismo modelo base) | no disponible | safetensors | Texto, imagen, audio | Apache 2.0 | Hugging Face (swiss-ai) |
| Apertus-v1.5-8B-text-MLX-8bit | mismo decodificador sin torres | no disponible | MLX 8-bit | Solo texto | Apache 2.0 | Hugging Face (m1rkocasu) |
| Apertus v1.5 (otros tamanos de la familia) | no disponible | no disponible | no disponible | no disponible | Apache 2.0 (segun la build) | Hugging Face (m1rkocasu) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica explicitamente que LM Studio no carga aun la arquitectura multimodal `apertus1p5`; para imagenes y audio hay que usar mlx-vlm (y oMLX para imagenes). La build solo-texto es la alternativa para LM Studio.
- Es necesario ejecutar `install.py` para registrar `apertus1p5` en mlx-vlm, y repetirlo tras actualizar mlx-vlm u oMLX hasta que la arquitectura se integre en upstream.
- Hay que instalar `mlx-lm` ademas de `mlx-vlm`; si falta, el modelo falla al cargar con `ModuleNotFoundError: No module named 'mlx_lm'`.
- La deliberacion viene activada por defecto en esta build, a diferencia del original (`off`); si no se desea, hay que pasar `enable_thinking: false`.
- Las imagenes grandes pueden provocar que oMLX limite o rechace la peticion por el guard de memoria (`iogpu.wired_limit_mb`).
- No se dispone de datos sobre sesgos, riesgo de alucinacion ni listado de idiomas soportados en la informacion disponible.
- Es una conversion comunitaria independiente, no oficial del equipo de swiss-ai; conviene verificar la fidelidad frente al modelo base.
- El recuento de parametros figura como no verificado en Hugging Face ("alcance del recuento de parametros sin verificar").

## Enlaces

- Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-8bit
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build solo texto: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-8bit
- arXiv: https://arxiv.org/abs/2610.15542
- Swiss AI Initiative / Apertus: https://apertus-ai.org/
- Guia oficial MLX de Apertus: https://apertus-ai.org/docs/guides/mlx/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
