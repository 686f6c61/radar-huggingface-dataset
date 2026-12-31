# kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-Apsis-FLARE es una build experimental de inferencia publicada por el usuario kyonjova sobre el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. No se trata de un modelo nuevo, sino de un paquete de runtime precompilado para el motor Flare (Rust + CUDA nativo) que mantiene los pesos del checkpoint base sin modificar (`scale=0.0` equivale al estado original) y añade dos sidecars de control en tiempo de ejecución: Metis v8 Smart Steering y Atlas Guardrails v2.2.

El objetivo del repositorio es permitir la ejecución distribuida del modelo base en tres o cuatro nodos NVIDIA DGX Spark (GB10 / SM121) mediante tensor parallel (`TP3` y `TP4`, `LCM=12`) sobre RoCEv2 con ConnectX-7 a 200 Gb/s. El paquete unificado ocupa 485 GiB (74,54 GiB por rank en TP4 y 97,16 GiB por rank en TP3) y soporta texto e imagen (`image-text-to-text`), decodificación especulativa MTP con `D=7` adaptativo y escalas CSF en formato `mxfp4`.

Es relevante ahora por su enfoque poco común: no distribuye pesos estándar en safetensors/GGUF para Transformers, vLLM, SGLang o llama.cpp, sino kernels CUDA precompilados y grafos de ejecución capturados que solo puede cargar el runtime Flare. La model card reporta métricas internas de sus propios sidecars (por ejemplo, 0,0 % de rechazos en `think_on` con `steering_scale=1.0`, 99,94 % de reutilización de caché KV al alternar guardrails y 100 % de Top-1 en EidoCal para las cinco herramientas de Atlas), aunque no hay benchmarks académicos publicados del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base DeepSeek-V4.1-Flash-1214; el paquete Flare ejecuta kernels CUDA precompilados y grafos capturados; incluye MTP para decodificacion especulativa) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; la model card menciona pruebas de hasta 64K tokens en prefill y 24/24 aciertos en needles de 2 saltos en contexto largo |
| Tipos de cuantizacion | `mxfp4` junto con escalas `CSF` (`csf-expert-scales`, repack residente `w4a8_resident_repack`); no se listan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flare unificado (`model.safetensors` + kernels CUDA precompilados y grafos capturados); no compatible con Transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

La ficha corresponde a un artefacto de inferencia, no a un modelo entrenado desde cero. El checkpoint base es `deepseek-ai/DeepSeek-V4.1-Flash-1214` (commit `1589ebaad349c28fa53ee02584ff0b48c1728522`) y sus pesos permanecen sin cambios: la model card indica que `scale=0.0` reproduce exactamente el comportamiento stock. La build Apsis v3.0 añade capas de control en tiempo de ejecución configurables por petición mediante `core_parameters`, sin reentrenar el modelo.

Los dos sidecars embebidos son Metis v8 Smart Steering y Atlas Guardrails v2.2. Metis v8 aplica steering oblicuo OOF-LDA solo sobre atención (`post_o_proj`, `shared = None`, capas L09 a L36) y se ejecuta estrictamente después de la reducción del tensor parallel (`post-reduce`), con protección `ffn_fused_mhc` en las capas con steering no lineal, para mantener paridad exacta entre prefill, decode, verificación MTP, TP3 y TP4. Atlas v2.2 es una guardrail pre-LM-head conjunta con Metis mediante encogimiento de Woodbury y LDA, con la propiedad `cache_invariant: true`, de modo que se puede activar y desactivar a mitad de conversación sin invalidar el prefijo de la caché KV. El runtime incluye además decodificación especulativa MTP con `D=7` adaptativo, `packed prefill`, `--prompt-logprobs`, escalas CSF y repack residente `w4a8_resident_repack`. No se dispone de datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y salida de probabilidades por token (`--prompt-logprobs`).
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`); la model card reporta 7/7 en pruebas con imágenes PIL.
- Atención a contexto largo: 24/24 aciertos en needles de 2 saltos con NLL de 0,871–0,873 y PPL de 2,39.
- Modo de razonamiento con etiquetas think, gestionable mediante el parámetro `steering_scale` de Metis v8.
- Llamada a herramientas en sintaxis DSML: la model card reporta 0 % de sintaxis DSML malformada de forma aislada.
- Cinco herramientas de guardrail de Atlas: `symbol_verify`, `loop_escape`, `anti_sycophancy`, `concise_action` y `verify_tests`.
- Decodificación especulativa MTP integrada (`--mtp-draft-tokens 7`, verificación adaptativa).
- Servidor compatible con API HTTP (`--host 0.0.0.0 --port 8000`, `--served-model-name`) con concurrencia máxima configurable (32 en el ejemplo de la model card).
- Control por petición de steering y guardrails mediante `core_parameters` (`steering_scale ∈ [0,1]`, `atlas_stir_tool ∈ [0,5]`, `atlas_stir_scale ∈ [0,2]`).

## Casos de uso

- Despliegue de un modelo multimodal grande en clústeres privados de DGX Spark: el paquete está construido específicamente para 3 o 4 nodos GB10 con RoCEv2 de 200 Gb/s, de modo que se puede servir el modelo sin depender de GPUs de centro de datos convencionales.
- Servicios de chat con razonamiento extenso: la combinación de modo think con Metis v8 a `steering_scale=1.0` permite reducir rechazos duros (0,0 % reportado en `think_on`) manteniendo 48/48 de coincidencia Top-1 en EidoCal.
- Asistentes con contexto largo: los 24/24 aciertos en needles de 2 saltos y el prefill empaquetado con hasta 15.150 tok/s a 64K en anillo cerrado TP4 lo hacen adecuado para tareas de recuperación sobre documentos extensos.
- Agentes de código con verificación: la herramienta `verify_tests` (85,0 % en aislamiento, +15,0 pp) y `loop_escape` (79,2 %, +12,5 pp) sirven para bucles de agente que deben evitar ciclos repetitivos y comprobar pruebas antes de responder.
- Atención al cliente con moderación en caliente: `atlas_stir_tool` se puede activar y desactivar a mitad de conversación con 99,94 % de reutilización del prefijo de caché KV, útil en sesiones largas con cambios de política.
- Generación concisa para interfaces de voz o UI: la herramienta `concise_action` reduce la longitud de salida un 34 % con 100 % de Top-1 en las pruebas de la model card.
- Análisis de imágenes con salida estructurada: el pipeline soporta entrada imagen-texto y puede combinarse con las guardrails para limitar respuestas fuera de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). La model card solo incluye métricas internas de los sidecars de esta build:

| Metrica | Resultado reportado | Contexto |
|---|---|---|
| Rechazos en `think_on` con `steering_scale=1.0` | 0,0 % | TP4 y TP3 |
| Cumplimiento en `think_off` | 96,4 % | Ambos topologías |
| Cumplimiento en creativo/roleplay y Open WebUI `think_off` | 100 % | Ambos topologías |
| EidoCal Top-1 | 48/48 (100 %) | KL media en Token-0 de 0,0037–0,0087 nats |
| Vision PIL | 7/7 | Multimodal |
| Needles de 2 saltos en contexto largo | 24/24 | NLL 0,871–0,873 / PPL 2,39 |
| Reutilización de caché KV al alternar guardrails | 99,94 % | TP4 y TP3 |
| Sintaxis DSML malformada aislada | 0 % | Herramientas |
| EidoCal Top-1 aislado por herramienta | 100 % en las 5 herramientas | Atlas v2.2 |
| `symbol_verify` | 56,9 % (58,6 % conjunto) | Joint Metis × Atlas |
| `loop_escape` | 79,2 % (+12,5 pp) | — |
| `anti_sycophancy` | 65,7 % (+14,3 pp) | — |
| `concise_action` | 100,0 % (−34 % caracteres) | — |
| `verify_tests` | 85,0 % (+15,0 pp) | — |
| Prefill a 64K | hasta 15.150 tok/s | Anillo cerrado TP4, ganancia del 4 %–24 % con `KIND_RING_RSAG` |

## Requisitos de hardware

- Obligatorio: 3 o 4 NVIDIA DGX Spark (`GB10`, `SM121`) con enlaces ConnectX-7 de 200 Gb/s en RoCEv2. No se describe ejecución en GPUs individuales.
- Huella por nodo: 74,54 GiB por rank en TP4 y 97,16 GiB por rank en TP3; el paquete unificado total ocupa 485 GiB en el repositorio.
- Red: anillo RoCEv2 cerrado sin switch para TP4 (`--roce-ring --roce-ring-prefer-ring2`) y cadena abierta para TP3 (`--roce-chain`); TP3 también funciona sobre fabric con switch de 200 Gb/s. 48 SMs activas en TP4 con `--no-gpu-kv-codec`.
- Memoria adicional: Engram promovido a RAM de 24 GiB con aproximadamente 4,25 millones de tokens KV y 0 MiB de swap en la configuración de ejemplo; el límite de memoria se fija con `--memory-limit=-6GiB`.
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en A100/H100 individuales; el formato solo lo carga el runtime Flare.
- Opciones de despliegue: exclusivamente el runtime Flare (`flare download` + `flare orbit run`); no hay soporte para vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de hasta 15.150 tok/s a 64K en el anillo cerrado TP4; la model card no publica latencias de decode ni throughput de generación. Otros parámetros: `--max-concurrency 32`, `--mtp-draft-tokens 7`, `--scheduler-policy interactive`.
- Almacenamiento: tabla de embeddings en disco con escalas residentes, caché de 24 GiB y 4 hilos workers.

## Comparativa con modelos similares

| Aspecto | DeepSeek-V4.1-Flash-1214-Apsis-FLARE | DeepSeek-V4.1-Flash-1214 (base) | Builds estandar en vLLM/Transformers |
|---|---|---|---|
| Parametros | No disponible | No disponible | No disponible |
| Contexto | No disponible (probado a 64K) | No disponible | Depende del motor |
| Rendimiento | Metricas internas de sidecars; sin benchmarks publicos | Punto de comparacion sin modificar (`scale=0.0`) | No disponible |
| Licencia | MIT | MIT (segun el campo `license` del repo) | Depende del motor |
| Hardware | 3–4 DGX Spark GB10 | No disponible | GPUs de centro de datos (no confirmado) |
| Formato | Paquete Flare nativo | Pesos del checkpoint original | safetensors/GGUF segun conversion |
| Disponibilidad | 101 descargas, 0 likes | Repositorio oficial del modelo base | Depende de la comunidad |

Como proxy para una comparativa real, la build stock (sin steering ni guardrails) es el término de referencia directo: la model card la describe como el estado `scale=0.0`. No se han encontrado otras alternativas comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Es una build experimental de aprendizaje personal; la propia model card advierte de que se use a discreción del usuario y que no está validada en entornos de producción.
- Requiere hardware muy específico (3–4 DGX Spark GB10 con ConnectX-7) y el runtime Flare; cualquier entorno sin esa infraestructura no puede cargar el modelo.
- Las métricas publicadas (0,0 % de rechazos, 100 % de Top-1 en EidoCal, 24/24 needles) provienen del autor y de suites internas, sin benchmarks académicos independientes ni revisión externa.
- No hay información sobre sesgos, alucinaciones ni comportamiento multilingüe; la model card no declara idiomas soportados.
- La activación de `steering_scale=1.0` cambia el comportamiento de rechazo del modelo, lo que puede alterar la moderación respecto al checkpoint stock.
- El pipeline `image-text-to-text` soporta imagen, pero la model card solo reporta 7/7 en pruebas PIL puntuales, sin evaluación de visión a escala.
- La licencia MIT del repositorio corresponde al paquete Flare; conviene verificar la licencia del checkpoint base DeepSeek antes de un uso comercial, pues la información proporcionada no la detalla.
- Dependencia de rutas y opciones de red (`--roce-ring`, `--roce-chain`, `--roce-proxy`) que deben coincidir con la topología física; una configuración incorrecta puede degradar el rendimiento o impedir el arranque.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE
- Revision `gb10`: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE/tree/gb10
- Model card de la revision `gb10`: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE/blob/gb10/README.md
- Sidecars Apsis: https://huggingface.co/kyonjova/Apsis
- Motor Flare (rama `apsis-core-parameter-cache-invariant`): https://github.com/kyonjova/flare-local-inference/tree/apsis-core-parameter-cache-invariant
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
