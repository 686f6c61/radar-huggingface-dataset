# jlondon/GLM-5.4-W4AFP8

## Resumen

GLM-5.4-W4AFP8 es una cuantizacion W4AFP8 del modelo zai-org/GLM-5.4-BF16, publicada por el usuario jlondon. Se trata de un checkpoint en el formato nativo `w4afp8` de SGLang (estilo DeepSeek), disenado para ejecutarse con los kernels CUTLASS W4A8 de GEMM agrupado en GPUs Hopper (SM90). El autor lo construye como una alternativa de menor huella de memoria frente al maestro en BF16, que ocupa cientos de GB y requiere un despliegue multi-GPU considerable.

El modelo base es un transformer MoE de gran escala: los metadatos del Hub indican 385.350.579.202 parametros, con 256 expertos por capa MoE enrutados y componentes densos en la atencion MLA y el MLP denso. La cuantizacion reduce los expertos enrutados a INT4 simetrico en grupos de 128 y mantiene las capas densas en FP8 E4M3 con bloques 128x128, mientras que el router, embeddings, lm_head, capa MTP y torre de vision permanecen en BF16.

Es relevante ahora porque demuestra un pipeline de cuantizacion reproducible y de memoria constante (shard a shard, sin materializar `save_pretrained`), y porque documenta una causa raiz concreta de degeneracion en dia 0 de los checkpoints W4AFP8 de GLM-5.4: la capa `kv_a_proj_with_mqa` debe mantenerse en FP8 para que la absorcion MLA de SGLang funcione correctamente cuando se sirve con el parser `glm_loop`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos enrutados por capa MoE) con atencion MLA y capa MTP |
| Parametros totales | 385.350.579.202 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4AFP8: expertos enrutados INT4 group-128 simetrico empaquetado en int8 `[N, K/2]`; lineales densos FP8 E4M3 con bloques 128x128 y escalas con forma `ceil`; activaciones MoE en FP8 con escalas estaticas por tensor calibradas (128 secuencias x 2048 tokens); activaciones densas FP8 dinamicas |
| Idiomas soportados | no disponible |
| Licencia | other (licencia de tipo "other" en el Hub) |
| Formato de pesos | safetensors (checkpoint en formato SGLang `w4afp8`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo mixture-of-experts con 256 expertos enrutados por capa MoE, atencion MLA (multi-head latent attention) y una capa MTP (multi-token prediction) para decodificacion especulativa. Los pesos tras el proceso de cuantizacion distinguen por componente: los expertos enrutados se cuantizan a INT4 con escala simetrica por grupo de 128; las lineales densas (MLA y MLP denso) se mantienen en FP8 E4M3 con bloques 128x128 y escalas que cubren bloques parciales de borde; el router, los embeddings, `lm_head`, las puertas de loop y la capa MTP se dejan en BF16; y la torre de vision (`model.visual.*`, con 24 bloques, merger y patch embed) es un passthrough en BF16.

La cuantizacion se aplica en un unico paso desde el maestro en BF16, sin doble cuantizacion de la version pública en FP8. Los expertos se cuantizan con RTN (round-to-nearest). La calibracion de las escalas estaticas de activacion MoE se realiza con 128 secuencias de 2048 tokens, usando un pipeline de calibracion y empaquetado incremental de memoria constante que procesa los shards uno a uno sin materializar el modelo entero. El formato, la convencion de empaquetado y la semantica de escalas se verifican contra `W4AFp8Config`/`cutlass_w4a8_moe` de SGLang y los kernels de referencia de DeepSeek-V3. Una parte critica es que `kv_a_proj_with_mqa` [576, 6144] debe ser FP8: la absorcion MLA de SGLang para `glm_loop` maneja incorrectamente `kv_a` en BF16 y produce un flujo residual cero desde la primera capa MoE, que es la causa raiz de la degeneracion observada en los W4AFP8 de dia 0.

Para servir se requiere SGLang con `--disable-shared-experts-fusion` (obligatorio: el kernel W4A8 no consume pesos de expertos compartidos fusionados), `--reasoning-parser glm45`, `--tool-call-parser glm47`, `--mem-fraction-static 0.85` y `--trust-remote-code`. `--quantization w4afp8` se autodetecta desde `config.json` y `--kv-cache-dtype` debe dejarse sin definir. Se requiere el PR `sgl-project/sglang#39250` (`W4AFp8Config.from_config` debe respetar `modules_to_not_convert`) hasta que se fusione.

## Capacidades

- Generacion de texto conversacional, con soporte de parsers de razonamiento (`glm45`) y de tool calling (`glm47`) en SGLang.
- Razonamiento de multiples pasos mediante la capa MTP y decodificacion especulativa EAGLE.
- Capacidades de vision, ya que la torre visual (`model.visual.*`) se preserva en BF16 y se incluye en el checkpoint.
- Capacidades multilingues: no disponible (idiomas no declarados en el Hub).
- Capacidades de codigo y matematicas: no disponible de forma explicita en la documentacion proporcionada.
- Compatibilidad con despliegue multi-GPU (TP=8) en SGLang.

## Casos de uso

- Atencion al cliente automatizada: el modelo conversacional puede gestionar dialogos multi-turno y usar el parser de razonamiento `glm45` para separar la traza de pensamiento de la respuesta, aunque no se declara longitud de contexto concreta en la documentacion.
- Asistente con llamadas a herramientas: el soporte nativo de tool calling via `--tool-call-parser glm47` lo hace adecuado para integraciones con APIs externas y agentes que ejecutan funciones.
- Razonamiento con decodificacion especulativa: la capa MTP en BF16 y la configuracion EAGLE permiten reducir la latencia de generacion en entornos de produccion con servidores Hopper.
- Analisis de imagenes en pipelines empresariales: el checkpoint conserva la torre de vision en BF16, por lo que puede servir para tareas que requieran imagenes y texto, como extraccion de informacion de documentos o inspeccion de contenido visual.
- Investigacion sobre cuantizacion MoE: el pipeline shard-by-shard sin materializacion completa sirve como referencia reproducible para generar checkpoints W4AFP8 desde maestros BF16.
- Servicio de inferencia a gran escala en clouster: el formato esta pensado para TP=8 en GPUs H200, con `--mem-fraction-static 0.85` y cuantizacion auto-detectada, lo que facilita el despliegue homogeneo en Kubernetes o jobs de larga duracion.
- Benchmarking de kernels CUTLASS W4A8: el checkpoint permite validar el comportamiento de `cutlass_w4a8_moe` y comparar precision y rendimiento frente al maestro BF16 en distintos tamanos de TP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia, como dato cualitativo de la familia, que `graphistry/GLM-5.3-Flash-W4AFP8` reporta GPQA-Diamond 90.9 frente a 91.2 en BF16 para GLM-5.3-Flash, pero no se aportan numeros especificos de GLM-5.4-W4AFP8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica; el repo ocupa 399.7 GB y el modelo declara 385.350.579.202 parametros efectivos tras cuantizacion, por lo que el despliegue requiere multiples GPUs.
- GPU recomendadas para el kernel CUTLASS W4A8: Hopper (SM90), y la model card documenta explicitamente 8x H200 con TP=8.
- Cabe en consumer GPU: no disponible explicitamente; el tamano del repo y el requisito de kernel Hopper indican que no es un despliegue pensado para GPUs de consumo.
- Opciones de despliegue: SGLang (libreria declarada), con `--tp-size 8`, `--disable-shared-experts-fusion`, `--reasoning-parser glm45`, `--tool-call-parser glm47`, `--mem-fraction-static 0.85` y `--trust-remote-code`. Requiere el PR `sgl-project/sglang#39250` hasta que se fusione.
- Latencia y throughput: no disponibles. La model card indica que se puede activar EAGLE (`--speculative-algorithm EAGLE --speculative-num-steps 3 --speculative-eagle-topk 1 --speculative-num-draft-tokens 4`) para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| jlondon/GLM-5.4-W4AFP8 | 385.350.579.202 | no disponible | W4AFP8 (INT4 expertos, FP8 denso) | other | Cuantizado desde BF16, pensado para SGLang en Hopper |
| zai-org/GLM-5.4-BF16 | no disponible | no disponible | BF16 | no disponible | Modelo base; no se indica cifra de parametros en la informacion |
| graphistry/GLM-5.3-Flash-W4AFP8 | no disponible | no disponible | W4AFP8 (mismo formato) | no disponible | Citado como referencia de casi paridad: GPQA-Diamond 90.9 vs 91.2 BF16 |

## Limitaciones y advertencias

- La licencia es "other" y no se detallan los terminos en la informacion proporcionada; hay que revisar el archivo de licencia antes de cualquier uso comercial.
- Requiere SGLang con un PR no fusionado (`sgl-project/sglang#39250`); sin el parche, `modules_to_not_convert` no se respeta y algunas capas (router, embeddings, `lm_head`, capa MTP, torre visual) podrian no cargar con la precision esperada.
- `--disable-shared-experts-fusion` es obligatorio; si se omite, el kernel W4A8 no puede consumir los pesos fusionados y el despliegue falla o degrada.
- Si `kv_a_proj_with_mqa` se convierte a BF16 en lugar de FP8, la absorcion MLA de SGLang para `glm_loop` produce un flujo residual cero desde la primera capa MoE y degeneracion de la salida; la model card describe esto como la causa raiz del fallo de dia 0.
- Las activaciones MoE usan escalas estaticas calibradas con 128 secuencias x 2048 tokens; distribuciones de entrada muy alejadas de ese conjunto podrian degradar la precision.
- No se han publicado resultados de benchmarks especificos de esta cuantizacion; el dato de GPQA-Diamond 90.9 corresponde a otro modelo de otra generacion.
- Riesgo de alucinacion, sesgos conocidos e idiomas soportados no estan documentados en la informacion disponible.
- La longitud de contexto y los parametros activos no estan declarados, lo que impide planificar ventanas de contexto o presupuesto de computo por token.

## Enlaces

- Hugging Face: https://huggingface.co/jlondon/GLM-5.4-W4AFP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Checkpoint de referencia indicado por el autor: https://huggingface.co/graphistry/GLM-5.3-Flash-W4AFP8
- PR de SGLang citado: https://github.com/sgl-project/sglang/pull/39250
