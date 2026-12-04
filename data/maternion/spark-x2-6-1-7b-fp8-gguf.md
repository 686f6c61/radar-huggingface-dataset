# maternion/Spark-X2.6-1.7B-FP8-GGUF

## Resumen

Spark-X2.6-1.7B-FP8-GGUF es un reempaquetado en formato GGUF del checkpoint FP8 original Spark-X2.6-1.7B-FP8, publicado por el desarrollador XHToken. La conversion la ha realizado el usuario independiente maternion, sin afiliacion con XHToken, y su rasgo diferencial es que preserva los pesos en `F8_E4M3` con sus escalas originales por canal de salida, sin dequantizar ni requerir re-cuantizacion. El resultado es una copia fiel del modelo FP8 original en un contenedor que llama.cpp puede cargar directamente.

El modelo base es un transformer de 1.708.230.656 parametros (aproximadamente 1,7 mil millones) orientado a generacion de texto conversacional, con soporte para ingles y chino y licencia Apache 2.0. Al tratarse de un modelo de 1,7B, esta pensado para inferencia en hardware modesto, incluso en CPU o GPUs de consumo, lo que lo hace atractivo para despliegues ligeros y experimentacion local.

La relevancia de esta publicacion es tecnica: demuestra que llama.cpp puede consumir pesos FP8 con escalas externas por canal mediante `ggml_mul_mat_ext`, algo que requiere una version reciente del runtime (build b12818 o posterior). El fichero ronda los 9,3 bits por peso y sirve como referencia de aproximadamente 8 bpw, no como escalon intermedio de una cadena de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Spark, convertidor `Spark2_5Model`) |
| Parametros totales | 1.708.230.656 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | FP8 `F8_E4M3` con escalas `F32` por canal de salida; versiones K-quant/i-quant en repo separado |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (140 tensores `F8_E4M3`, 140 escalas `F32`, normas `F32`, embeddings y tensores pequenos en `BF16`; 366 tensores en total) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que el convertidor de llama.cpp lo trata como `Spark2_5Model` y de que emplea una proyeccion de atencion fusionada almacenada como `self_attn.q_k_v_proj.weight` (que el convertidor renombra a `attn_qkv`) y una compuerta `g_proj` (renombrada a `attn_gate`), lo que sugiere un bloque de atencion con compuerta. No se especifican el numero de capas, dimensiones ocultas, cabezas de atencion ni la composicion del dataset de entrenamiento, el numero de tokens o si se aplicaron tecnicas de RLHF o DPO.

El checkpoint original fue cuantizado con `compressed-tensors` usando `weight_scale` de forma `[n_out, 1]`, es decir, escalado por canal de salida y no por bloques de 128x128. Esa disposicion es precisamente la que consume `ggml_mul_mat_ext` en llama.cpp, por lo que la conversion no requirio dequantizar. El autor del GGUF documenta dos anadidos al convertidor (`_map_fp8_weight_names` y `_transform_fp8_scale`) para que el paso FP8 localice el tensor fusionado y propague la escala sin permutar filas; sin ellos, el convertidor no falla, sino que descarta silenciosamente las escalas y escribe un fichero BF16. La verificacion se hizo leyendo los tipos de tensor del GGUF con `GGUFReader`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta multi-turno segun el pipeline `text-generation` y la etiqueta `conversational`.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- Inferencia en llama.cpp con backends CPU, CUDA/HIP (ROCm) y Metal, aplicando las escalas FP8 en todos ellos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional ligero en local: con 1,7B de parametros y pesos FP8 de 1,85 GiB, el modelo cabe en equipos de consumo y puede servir como chatbot de proposito general en ingles o chino sin depender de la nube.
- Despliegue en CPU para entornos sin GPU: llama.cpp aplica las escalas FP8 tambien en CPU, de modo que el modelo puede ejecutarse en servidores sin acelerador para tareas de generacion de texto de baja concurrencia.
- Prototipado rapido de aplicaciones LLM: al ser compatible con endpoints y con llama.cpp, permite montar un servicio de pruebas en minutos y validar flujos conversacionales antes de migrar a un modelo mayor.
- Procesamiento de texto bilingue ingles-chino: util para traduccion asistida, resumen o clasificacion de documentos en ambos idiomas dentro de pipelines de datos.
- Referencia de calidad FP8 en experimentos de cuantizacion: al conservar los pesos en `F8_E4M3` sin perdida adicional, sirve como linea base de aproximadamente 8 bpw para comparar contra las versiones K-quant e i-quant del mismo modelo publicadas en el repo `maternion/Spark-X2.6-1.7B-i-GGUF`.
- Educacion y experimentacion con llama.cpp: el modelo y su proceso de conversion documentado permiten estudiar como se manejan pesos FP8 con escalas externas en `ggml`, incluida la depuracion de errores de forma de tensor como el de `blk.0.attn_output.scale`.
- Generacion de texto en dispositivos Apple Silicon: el backend Metal aplica las escalas, por lo que el modelo puede ejecutarse en portatiles Mac con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 1,85 GiB; con overhead de contexto y runtime, el consumo ronda los 2-3 GB en funcion de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM; el modelo es viable en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque en estas dos ultimas quedaria muy infrautilizado.
- GPU de consumo: si, cabe holgadamente en practicamente cualquier GPU de consumo moderna, e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (obligatorio build b12818 o posterior, commit `a38695013`; las versiones hasta b12816 fallan al cargar). Backends soportados: CPU, CUDA/HIP (ROCm) y Metal. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Nota de conversion: `llama-quantize` no puede re-cuantizar este fichero porque `F8_E4M3` es un tipo de almacenamiento con escalas externas; para otras cuantizaciones hay que acudir al repo i-GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-1.7B-FP8-GGUF (este) | 1,7B | no disponible | GGUF FP8 `F8_E4M3` con escalas por canal | Apache 2.0 | Hugging Face (maternion) |
| Spark-X2.6-1.7B-i-GGUF | 1,7B | no disponible | GGUF K-quant / i-quant | Apache 2.0 (heredada) | Hugging Face (maternion) |
| Spark-X2.6-1.7B-FP8 (original) | 1,7B | no disponible | Safetensors FP8 `compressed-tensors` | Apache 2.0 | Hugging Face (XHToken) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere llama.cpp build b12818 o posterior; con builds anteriores el cargador aborta con un error de forma de tensor (`check_tensor_dims: tensor 'blk.0.attn_output.scale' has wrong shape`).
- El fichero no puede re-cuantizarse con `llama-quantize`; es una referencia de aproximadamente 8 bpw, no un escalon de cuantizacion.
- Conversion no oficial e independiente: no esta afiliada ni respaldada por XHToken.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero al ser un reempaquetado conviene verificar las condiciones del checkpoint original de XHToken.
- El contexto maximo no esta documentado; el ejemplo de ejecucion usa 8192 tokens, por lo que valores superiores no estan garantizados.
- Al ser un modelo de 1,7B, su capacidad de razonamiento complejo y codigo sera limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maternion/Spark-X2.6-1.7B-FP8-GGUF
- Modelo base FP8: https://huggingface.co/XHToken/Spark-X2.6-1.7B-FP8
- Version i-GGUF (K-quant / i-quant): https://huggingface.co/maternion/Spark-X2.6-1.7B-i-GGUF
- Commit de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/commit/a38695013
- Pull request de soporte FP8/NVFP4: https://github.com/ggml-org/llama.cpp/pull/28898
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Slack de Spark: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord de Spark: https://discord.gg/kTDE2Hg8aw
- YouTube de Spark: https://www.youtube.com/@SparkLLM
- dev.to de Spark: https://dev.to/sparkllm
- Bluesky de Spark: https://bsky.app/profile/sparkllm.bsky.social
- X de Spark: https://x.com/sparkllm
- Zhihu de Spark: https://www.zhihu.com/people/zhiikz7qh7m
