# JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-DUO-FLARE-GB10

## Resumen

DeepSeek-V4.1-Flash-1214 WARMIND-DUO-FLARE-GB10 es un núcleo de ejecución (runtime core) firmado y empaquetado por JMNI-Labs para la librería de inferencia NVIDIA Hyperflare/Flare, construido a partir del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` y del sidecar de steering `jcartu/WARMIND-1214-Steering-Sidecar`. No es un modelo entrenado desde cero, sino una distribución cuantizada y configurada específicamente para ejecutarse en paralelismo de tensor `TP=4` sobre cuatro nodos NVIDIA DGX Spark / GB10 (arquitectura SM121, 128 GB de memoria unificada por nodo) interconectados mediante ConnectX-7 RoCEv2 de doble carril.

Su rasgo diferencial es el modo "DUO": un único núcleo TP=4 sirve tanto el modelo stock sin deriva (`steering_scale = 0.0`, con 0.000000 de deriva en logprobs top-3) como el modo con steering WARMIND activado (`steering_scale = 1.0`), seleccionable por petición HTTP dentro del mismo lote de decodificación y con aislamiento de caché de prefijo salteado por parámetro. El pipeline declarado es `image-text-to-text`, con cuantización de 8 bits y licencia MIT.

El interés actual reside en que documenta un perfil de despliegue de producción muy concreto (contexto de 1.048.576 tokens, capacidad de caché KV de 37.008.512 tokens, concurrencia máxima de 32) con métricas de rendimiento reproducibles sobre hardware de escritorio de gama alta (DGX Spark), lo que lo convierte en una referencia útil para quien quiera evaluar despliegues de modelos DeepSeek de gran contexto fuera de clústeres de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base es DeepSeek-V4.1-Flash-1214 y el runtime emplea MLA (Multi-head Latent Attention), cabeza MTP (Multi-Token Prediction), cabeza Markov FP8 y cabeza draft NVFP4 |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y el autor advierte de no inferir tamaño de pesos a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (configurado en runtime con `--prefill-chunk-size 8192`) |
| Tipos de cuantizacion | MXFP4-CSF (`--expert-scale-compression csf`), NVFP4 para la cabeza draft, FP8 para la cabeza Markov, BF16 para MLA; etiquetado global como 8-bit |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado para la librería `flare`; tamaño del repo 518,4 GB) |

## Arquitectura y entrenamiento

El artefacto no incluye información sobre el entrenamiento del modelo base: no se documentan número de tokens, composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Lo que sí se detalla es la arquitectura de ejecución: un núcleo TP=4 con sharding por filas en prefill y atención (`--row-shard-prefill --row-shard-attention`) y muestreo paralelo de vocabulario (`--vocabulary-parallel-sampling`). La decodificación especulativa es exclusivamente MTP, con 5 tokens draft (`--mtp-draft-tokens 5`), capacidad de 192 tokens especulativos, presupuesto de grafo de 80 y verificación adaptativa con `alpha=1.0`.

La innovación técnica destacable es el mecanismo DUO de steering por petición: el sidecar `warmind-1214-steering.safetensors` (668,1 KiB, SHA-256 `eef3a7cb1d606a58d311ce4ec611592b12ca3ad417dbf4ea783d009582c21b3f`) se aplica o se omite según `core_parameters.steering_scale`, con aislamiento de caché de prefijo salteado por parámetro para que peticiones con escalas distintas no contaminen sus estados. El perfil de memoria fija es de 74,3 GiB de GPU por rango, 478,4 MiB de host mapeado, 133 grafos y 8.486 kernels; la caché KV alcanza 37.008.512 tokens (30,8 GiB, 289.129 páginas, 8.756 slots de snapshot compartidos) con `--memory-limit=-4GiB` y una caché de filas Engram respaldada en disco de 1 GiB. El arranque en caliente se documenta en 27–28 s en los cuatro nodos.

## Capacidades

- Generación de texto y razonamiento de gran contexto, con ventana configurada de 1.048.576 tokens y capacidad de caché KV de 37.008.512 tokens.
- Procesamiento image-text-to-text según el `pipeline_tag` declarado.
- Tool calling / function calling: la model card reporta una prueba de ida y vuelta de plantilla de chat 1214 con llamada a función y bloque de lista `tool_result` superada (PASS).
- Modo de razonamiento con "thinking" habilitado, empleado en las pruebas del benchmark de codificación Tetris.
- Decodificación especulativa MTP con verificación adaptativa, que acelera la generación en modo autoregresivo.
- Steering por petición (modo DUO): alternancia entre el comportamiento stock y el comportamiento WARMIND sin recargar el modelo.
- Concurrencia de hasta 32 peticiones simultáneas con aislamiento de caché de prefijo por escala de steering.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada de contexto largo: con 1.048.576 tokens de ventana y una caché KV de 37 millones de tokens, el modelo puede mantener historiales de conversación extensos y documentos de referencia completos sin truncar, y atender hasta 32 conversaciones concurrentes en el mismo lote.
- Generación de código en producción con razonamiento: el modo thinking y el soporte de tool calling permiten integrarlo en pipelines que invocan herramientas (ejecución de tests, consulta a repositorios) y razonan en varios pasos antes de emitir el parche; el benchmark Tetris reporta hasta 10/11 características implementadas en una sola petición.
- Asistentes sobre documentación técnica masiva: el rendimiento de prefill frío (TTFT de 11,02 s para 128.520 tokens de prompt a 11.659 tok/s de cliente) lo hace viable para consultas sobre corpus de cientos de miles de tokens con recuperación previa.
- Evaluación comparativa de variantes de comportamiento: el modo DUO permite servir en el mismo despliegue la versión stock y la versión con steering y comparar respuestas con aislamiento de caché, útil para experimentos A/B de alineamiento sin duplicar infraestructura.
- Procesamiento de imágenes con texto asociado: al declarar pipeline image-text-to-text, puede emplearse en tareas de descripción, extracción de información o preguntas sobre imágenes combinadas con contexto textual largo.
- Despliegue en infraestructura de borde de gama alta: el perfil está pensado para cuatro nodos DGX Spark / GB10 con interconexión RoCEv2, lo que permite montar un servicio de inferencia de gran contexto en un rack pequeño en lugar de un clúster de centro de datos.
- Pruebas de determinismo y reproducibilidad: la verificación de determinismo del primer token (24/24 de acuerdo top-1, 0,0000 nats de KL medio) lo hace apto para entornos donde se exige reproducibilidad de salidas.

## Benchmarks y rendimiento

Los datos publicados son de rendimiento de inferencia sobre 4× GB10 en TP=4 con ConnectX-7 RoCEv2 de doble carril y caché Engram en disco de 1 GiB, no de benchmarks de calidad tipo MMLU o HumanEval.

Prefill frío (`llm-decode-bench v0.8.0` / LIL 0.9.1):

| Contexto | Tokens de prompt | TTFT (s) | tok/s de cliente | Puerta de estrés 5× |
|---|---:|---:|---:|---|
| 8K | 8.189 | 0,82 | 9.991 | — |
| 32K | 32.254 | 2,81 | 11.470 | 5/5 PASS (11.269–11.332) |
| 64K | 64.353 | 5,61 | 11.463 | 5/5 PASS (11.415–11.435) |
| 128K | 128.520 | 11,02 | 11.659 | 5/5 PASS (11.644–11.766) |

Throughput agregado sostenido de decodificación (tok/s, `temperature=1.0`, duración 20 s):

| Contexto | C=1 | C=2 | C=4 | C=8 | C=16 | C=32 |
|---|---:|---:|---:|---:|---:|---:|
| 0K | 75,0 | 110,9 | 170,5 | 237,1 | 340,8 | 495,9 |
| 8K | 74,4 | 108,6 | 171,8 | 248,1 | 347,7 | 509,1 |
| 64K | 74,8 | — | — | — | 354,6 | — |
| 128K | 67,5 | — | — | — | 335,5 | — |

Benchmark de codificación Tetris (`max_tokens=16384`, thinking activado):

| Carga | tok/s por petición | tok/s agregado | Calidad |
|---|---:|---:|---|
| C=1 (3 ejecuciones) | 114,24 mediana (122,54 pico) | 114,24 | Hasta 10/11 características |
| Wave 4 (C=4) | 61,53 media (63,35 pico) | 228,9 | 7,14/11 características de media (2/7 stop) |

Verificaciones adicionales publicadas: barrido de concurrencia C=1, 4, 8, 16 y 32 con 100 % de limpieza; determinismo del primer token 24/24 con 0,0000 nats de KL medio; NLL forzado por profesor de -1,4059 (historia), -1,1497 (ciencia), -1,1064 (geografía), -4,1967 (código), -0,1058 (literatura) y -1,0409 (hechos); aguja fría a 32K (30.576 tokens, `cached_tokens=0`) superada en 2,748 s de TTFT (11.128 tok/s); verificación DUO 4/4 PASS.

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 74,3 GiB de GPU por rango en el perfil documentado, más 478,4 MiB de host mapeado. El tamaño del repositorio es de 518,4 GB.
- GPU recomendadas: el perfil está calibrado exclusivamente para 4× NVIDIA GB10 (SM121, DGX Spark / ASUS Ascent GX10) con ConnectX-7 RoCEv2 de doble carril y tope de reloj de 0–2350 MHz. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos que lo confirmen; el perfil TP=4 sobre GB10 sugiere que no está pensado para una única GPU de consumo.
- Opciones de despliegue: el único runtime documentado es NVIDIA Hyperflare/Flare (`flare run`), con la pila `hyperflare-inference 15547d84`, `hyperflare-recipes ee53dbb`, `flashinfer 03328b4a`, `torch 2.14.1+cu132` y `triton 3.8.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: TTFT de 0,82 s a 8K y 11,02 s a 128K en prefill frío; 75,0 tok/s a C=1 y 495,9 tok/s agregados a C=32 en contexto 0K; arranque en caliente de 27–28 s en los cuatro nodos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 WARMIND-DUO-FLARE-GB10 (este) | No disponible | 1.048.576 | Prefill 11.659 tok/s a 128K; 495,9 tok/s agregados a C=32; Tetris hasta 10/11 | MIT | Hugging Face, 0 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base referenciado) |
| jcartu/WARMIND-1214-Steering-Sidecar | Sidecar de 668,1 KiB | No aplica | No disponible | No disponible | Hugging Face (sidecar referenciado) |

No se dispone de datos de rendimiento de los modelos base o del sidecar en la información proporcionada, por lo que la comparación cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta evaluación de sesgos.
- Riesgo de alucinación: no se publican evaluaciones de veracidad; las métricas de NLL forzado por profesor son indicadores de ajuste al texto, no de corrección factual.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados. El contexto máximo configurado es de 1.048.576 tokens, pero el rendimiento medido solo llega a 128K en las tablas publicadas.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, el modelo base y el sidecar tienen licencias propias no detalladas en la información disponible y conviene verificarlas antes de producción.
- Dependencia de hardware y runtime: el artefacto está empaquetado para la librería `flare` y calibrado para 4× GB10 con SM121 y RoCEv2; no hay garantía de funcionamiento en otras GPUs ni en otros motores de inferencia.
- El recuento de parámetros del repositorio no está verificado y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026; no hay historial de uso en producción.
- El steering WARMIND modifica los logits por diseño; cualquier despliegue con `steering_scale = 1.0` debe validarse contra los requisitos de comportamiento esperados, ya que el modo stock solo está garantizado con `steering_scale = 0.0`.
- La firma Ed25519 del publicador (JMNI-Labs, SHA-256 `db3c7645da6e0e04b4ca6dcc031286f476827d15d58b461d6db522f966f2d44d`) debe verificarse antes de confiar en los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-DUO-FLARE-GB10
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Runtime NVIDIA Hyperflare / Flare: https://github.com/NVIDIA/hyperflare-inference
