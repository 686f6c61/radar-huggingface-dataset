# manateelazycat/DeepSeek-V4.1-Flash-1214-Thor-TP4

## Resumen

DeepSeek-V4.1-Flash-1214-Thor-TP4 es un paquete de artefactos derivado del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`), publicado por el usuario `manateelazycat`. No es un modelo entrenado desde cero, sino un reempaquetado pre-fragmentado en tensor parallelism 4 (TP=4) con cuantización mixta FP8 + MXFP4, tablas Engram y un codificador multimodal de visión y vídeo habilitado por defecto, orientado a ejecutarse sobre 4 nodos NVIDIA Jetson AGX Thor (T5000) interconectados mediante un switch óptico 4 × 25GbE (100GbE).

El paquete incluye pesos por rango (`rank0/` a `rank3/`), un runtime ARM64 CUDA `sm_110a` con colectivos zero-copy sobre `/dev/mgbe_zc`, binarios de plano de control en Go y un paquete instalable `.lpk` para LazyCat AI Pod. Su relevancia radica en que demuestra un despliegue de inferencia multimodal de gran escala sobre hardware edge ARM64 (Jetson Thor) con decodificación especulativa de 7 borradores DSpark, PLD por consenso y auto-reparación de topología de red óptica.

El repositorio ocupa 514,1 GB y se distribuye bajo licencia MIT. La model card no proporciona número de parámetros, longitud de contexto ni lista de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base DeepSeek-V4.1-Flash-1214; el paquete describe sharding TP=4, Engram y sidecar multimodal visión/vídeo, sin detallar la arquitectura del transformer) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 y MXFP4 (cuantización mixta; MXFP4 aplicado al drafter) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.dsw` fragmentado por rango (`rank{r}.dsw.part0` + `rank{r}.dsw.part1`), `vision.safetensors`, tablas Engram `.bin` (`engram-l1-r{r}of4.bin`, `engram-l14-r{r}of4.bin`), `engram_hashmap.bin`, `cfmlp_cml.bin` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí se detalla es la capa de despliegue: el repositorio contiene artefactos pre-fragmentados en TP=4 para 4 × NVIDIA Jetson AGX Thor (T5000), con pesos en FP8 y MXFP4, tablas Engram (hashmap compartido y tablas L1/L14 shardeadas en 4 vías) y un lookup CFMLP (`cfmlp_cml.bin`).

El runtime es un contenedor ARM64 CUDA `sm_110a` sin pesos, portado desde `Picom-code/pico-dgx-ds4` (`ds41f-4xgx10-switchless`) a Thor con colectivos zero-copy sobre `/dev/mgbe_zc` (anillo óptico TMR). Incluye decodificación especulativa DSpark de 7 borradores en una sola pasada sin pérdida, PLD por consenso, skip condicional de `cf_mlp`, aceleración MXFP4 solo en el drafter, auto-reparación de FEC del enlace óptico y de topología L2/L3 del switch, y un sidecar multimodal de visión y vídeo habilitado por defecto montado en el rango 0.

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Codificador multimodal de visión y vídeo habilitado por defecto (sidecar montado en Rank 0).
- Decodificación especulativa con 7 borradores DSpark en una sola pasada sin pérdida.
- PLD por consenso y skip condicional de `cf_mlp` como optimizaciones de inferencia.
- Ejecución distribuida en TP=4 sobre 4 nodos Jetson AGX Thor con colectivos zero-copy por red óptica.
- Auto-reparación de enlace óptico (FEC) y de topología L2/L3 del switch.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia multimodal en edge: despliegue de un modelo imagen-texto de gran escala sobre 4 × Jetson AGX Thor en un clúster local, usando el paquete `.lpk` para instalación reproducible en LazyCat AI Pod y el runtime ARM64 `sm_110a` ya compilado.
- Procesamiento de vídeo y visión en entornos sin cloud: el sidecar de visión/vídeo habilitado por defecto en Rank 0 permite analizar flujos de imagen y vídeo en instalaciones con requisitos de soberanía de datos o conectividad limitada.
- Investigación en inferencia distribuida: el repositorio sirve como referencia auditable (incluye `deepseek41-1214-tp4-source-0.1.13.tar.gz`) para estudiar TP=4 con colectivos zero-copy sobre red óptica y decodificación especulativa DSpark de 7 borradores.
- Benchmarking de cuantización mixta FP8 + MXFP4: permite evaluar en hardware Thor el impacto de aplicar MXFP4 solo al drafter y FP8 al modelo principal, con skip condicional de `cf_mlp`.
- Prototipado de despliegues auto-reparables: el runtime incluye auto-reparación de FEC del enlace óptico y de topología L2/L3, útil para validar infraestructura de clúster edge tolerante a fallos de enlace.
- Integración en pipelines de control con binarios Go estáticos: los archivos `deepseek41-1214-tp4-control-0.1.13-linux-{amd64,arm64}.tar.gz` permiten orquestar el plano de control desde hosts amd64 o arm64 sin dependencias dinámicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo declarado: 4 × NVIDIA Jetson AGX Thor (T5000) interconectados mediante switch óptico 4 × 25GbE (100GbE).
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 514,1 GB en disco y los pesos están fragmentados en 4 rangos con cuantización mixta FP8 + MXFP4.
- GPU recomendadas: Jetson AGX Thor T5000 (ARM64, CUDA `sm_110a`). No se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el runtime está compilado específicamente para ARM64 CUDA `sm_110a` y colectivos TMR sobre `/dev/mgbe_zc`.
- Opciones de despliegue: paquete `.lpk` de LazyCat AI Pod, contenedor runtime ARM64 `deepseek41-1214-tp4:runtime-0.1.5-arm64`, binarios de plano de control Go estáticos (amd64/arm64) y bundle de código fuente auditable. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Thor-TP4 (este) | No disponible | No disponible | MIT | 4 × Jetson AGX Thor T5000, ARM64 `sm_110a` | Hugging Face y ModelScope |
| DeepSeek-V4.1-Flash-1214 (base upstream) | No disponible | No disponible | No disponible | No disponible | `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`) |
| `Picom-code/pico-dgx-ds4` (`ds41f-4xgx10-switchless`) | No disponible | No disponible | No disponible | DGX (origen del port) | Repositorio citado en la model card |

No se dispone de datos de benchmarks ni de especificaciones de parámetros y contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un reempaquetado de despliegue, no un modelo nuevo: cualquier limitación del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` aplica igualmente.
- Acoplamiento fuerte al hardware: el runtime está compilado para ARM64 CUDA `sm_110a` y colectivos TMR sobre `/dev/mgbe_zc`; no es portable a GPU x86 estándar sin recompilación.
- Requiere exactamente 4 nodos Jetson AGX Thor con switch óptico 4 × 25GbE; el sharding TP=4 está precalculado y no se describe un modo de ejecución en un solo nodo.
- Repositorio de 514,1 GB: el almacenamiento y la transferencia son un coste significativo antes de la primera inferencia.
- Sin métricas publicadas de benchmarks, latencia, throughput, sesgos o tasas de alucinación en la información disponible.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingüe.
- Licencia MIT en el paquete, pero la licencia y condiciones del modelo base upstream no se detallan en la información proporcionada; conviene verificar antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.
- La model card no documenta el proceso de entrenamiento ni el origen de los datos, por lo que no se pueden evaluar sesgos de dataset.

## Enlaces

- Hugging Face: https://huggingface.co/manateelazycat/DeepSeek-V4.1-Flash-1214-Thor-TP4
- Modelo base upstream: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`)
- Repositorio de origen del port: `Picom-code/pico-dgx-ds4` (`ds41f-4xgx10-switchless`)
- ModelScope: mismo identificador dual-source `manateelazycat/DeepSeek-V4.1-Flash-1214-Thor-TP4` (según la model card)
- Paquete LPK: `cloud.lazycat.aipod.deepseek-v41-1214-tp4-0.1.13.lpk`
