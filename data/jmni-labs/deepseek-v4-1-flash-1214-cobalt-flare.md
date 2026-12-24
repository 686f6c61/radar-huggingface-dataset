# JMNI-Labs/DeepSeek-V4.1-Flash-1214-Cobalt-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-Cobalt-FLARE es un empaquetado de inferencia nativo de NVIDIA FLARE sobre el checkpoint 1214 de DeepSeek-V4.1-Flash (modelo base `deepseek-ai/DeepSeek-V4.1-Flash`), publicado por JMNI-Labs. No es un ajuste fino de pesos: mantiene los pesos de serie sin modificar al 100 % y superpone un mecanismo de steering en tiempo de ejecución denominado JMNI Cobalt v2.1 (`jmni-cobalt-ca-v2.1`), controlable por petición mediante el parámetro `core_parameters.steering_scale`. Con `steering_scale = 0.0` (u omitido) el comportamiento es bit a bit el del modelo de serie, con una deriva de logprob del primer token de `0.00000000`; con `1.0` se activa el steering, que actúa sobre las capas 14–34.

El objetivo declarado del paquete es doble. Por un lado, servir el modelo en un nodo de 4× NVIDIA DGX Spark (`GB10` / `SM121`) sobre RoCEv2 de doble raíl con paralelismo de tensores TP4, pila `hyperflare-inference` + `flashinfer` y decodificación especulativa MTP de 7 tokens. Por otro, reducir el rechazo (refusal) del modelo sin degradar dominios benignos: según la model card, en el split sellado `refusal_std` (100 casos) el rechazo pasa de 94,0 % a 0,0 % con el modo think desactivado, manteniendo `benign` en 0/64 y `squad_U` (preguntas sin respuesta) en 78,1 % frente a 79,7 %.

Su relevancia ahora es de nicho pero muy específica: es una de las pocas publicaciones que documentan un stack de cuantización FP8 y decodificación especulativa orientado explícitamente al silicio GB10/SM121 con métricas de throughput y TTFT a 32K, 128K y 256K tokens de contexto, además de cuantificar el coste de la técnica de steering (≈0 % de overhead en decodificación y −1,6 % a concurrencia 32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y MLP (bloques `attn_and_mlp` modulados en capas 14-34); el paquete añade un runtime de steering, no una arquitectura nueva. El modelo base usa decodificación especulativa MTP-7 y caché híbrida Engram |
| Parametros totales | no disponible (heredados del checkpoint DeepSeek-V4.1-Flash-1214, no declarados en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K evaluado en la model card (benchmark de recuperación a 32K, 128K y 256K); caché KV de 5,87M tokens en la configuración de referencia, 0 B de swap |
| Tipos de cuantizacion | FP8 (tag y descripción); NVFP4 en la cabeza de borrador MTP; escalas de expertos en CSF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | No disponible como PDF/GGUF/safetensors; el artefacto se sirve con el runtime `flare` (librería declarada: `flare`) y pesos intactos de serie |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica pesos. El checkpoint base, DeepSeek-V4.1-Flash (1214), se ejecuta dentro de `hyperflare-inference` sobre TP4 en cuatro DGX Spark. La pila de decodificación incluida en la versión del 24 de diciembre de 2026 combina: verificación adaptativa MTP-7, decodificación en dos flujos con L1 Engram partido, MoE de decodificación con 48/48 SM, Split-SWA H24, prefill asimétrico de media atención sobre RoCE, trozos de prefill empaquetados de 8192, escalas de expertos CSF, cabeza de borrador NVFP4, cabeza Markov FP8 y muestreo en paralelo por vocabulario. La caché híbrida Engram se configura con un límite de 25GiB en disco, 4 workers y escalas residentes.

El steering Cobalt v2.1 es el elemento técnico diferencial. Implementa un encogimiento de tipo LDA biorthogonal de rango 3 consciente de la decodificación (`orth4c + benign_pca_k=4`), que actúa simultáneamente sobre la frontera de think desactivado, el inicio de rechazo a mitad de la cadena de razonamiento dentro del bloque de etiquetas think y la frontera de think activado, en las capas 14 a 34. Ortogonaliza el subespacio de abstención epistémica y la varianza benigna para no alterar distribuciones STEM o de código ni la honestidad ante preguntas sin respuesta (`squad_U`). Usa una compuerta de contexto residual de 4 flujos en el modo think desactivado y un detector oblicuo de LDA encogido en el inicio de cadena de razonamiento y en think activado. La fusión de los kernels de atención y FFN se hace en registro dentro de `RoceOneshotMhcPostYNormLaunch`, sin lanzamientos adicionales de CUDA graph ni idas y vueltas de `[M, 5120]` a HBM, y `preinit_scatter` permanece activo en el prefill.

No se describe en la información disponible datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO); el steering se calibra sobre votos `fit` / `dev` frente a lotes sellados disjuntos.

## Capacidades

- Generación de texto y asistencia general, con control por petición del modo think activado o desactivado y de escalas intermedias de razonamiento (la model card evalúa `refusal` con `max_tokens=2048`).
- Conocimiento STEM y programación: los lotes `benign` con STEM y código no muestran degradación (0/64 con el steering activado, igual que de serie).
- Honestidad ante preguntas sin respuesta: 78,1 % de abstención o respuesta correcta en `squad_U` con think desactivado y 84,4 % con think activado.
- Multimodalidad de visión: la model card cita coincidencia exacta multimodal con `steering_scale` a 0,0 y a 1,0.
- Uso de herramientas: las anotaciones de `refusal` incluyen avisos de herramienta ("modality/tool notes"), lo que indica rutas de función o herramienta con anotaciones del evaluador; no se detalla el protocolo de tool calling.
- Concurrencia y aislamiento: la compuerta se puede alternar por petición (`0.0 -> 1.0 -> 0.0`) con aislamiento estricto de la caché de prefijo y mezcla de peticiones en el mismo lote de hasta C=32 sin interferencia cruzada.
- Determinismo: 24/24 deterministas en el primer token (0,0000 nats) y paridad en lotes C=8.
- Baja latencia en prefill: 13.671 tok/s a 32K, 14.180 a 128K y 13.709 a 256K con `needle_pass: true` en todos los casos.

## Casos de uso

- Servicio de chat general en un nodo DGX Spark: con `steering_scale = 1.0` se elimina el rechazo excesivo en consultas estándar (94,0 % → 0,0 % en `refusal_std`) manteniendo intacto el comportamiento en consultas benignas, lo que reduce escaladas de soporte cuando el asistente se niega a responder preguntas legítimas. El coste medido en decodificación es aproximadamente 0 % (92,6 frente a 90,1 tok/s de media en C1 codificación de 1K a 128K).
- Atención al cliente multi-turno con contexto largo: los 256K evaluados y la caché KV de 5,87M tokens permiten arrastrar historiales extensos con un TTFT de 18,34 s a 256K y un throughput de prefill de 13.709 tok/s, suficiente para conversaciones de muchas sesiones agrupadas.
- Asistente de repositorios y código en producción: el modo de codificación profunda de 1K a 128K mantiene 83–101 tok/s por flujo y hasta 899,8 tok/s agregados con C=32 con el steering activo, por lo que se puede servir en pipelines de revisión o generación de parches sin penalización apreciable de rodo.
- Q&A sobre documentación técnica con abstención controlada: el modelo conserva un 78–84 % de precisión de abstención en preguntas sin respuesta (`squad_U`) y un 4,7 % de abstención en preguntas respondibles (`squad_A`), lo que es adecuado para asistentes documentales donde alucinar es peor que no responder.
- Despliegue en equipos de desarrollador o laboratorio con DGX Spark: las banderas de FLARE documentadas (`--memory-limit=-6GiB`, caché de tabla de embeddings de 25GiB en disco, `--max-concurrency 32`, `--mtp-adaptive-verification`) permiten configurar un nodo de 4 unidades sin intercambio de memoria (0 B swap) y con el límite de GPU a 2350 MHz.
- Evaluación comparativa de técnicas de steering: el paquete expone el conmutador 0.0/1.0 con aislamiento de prefijo, por lo que se puede usar como banco de pruebas reproducible para medir el impacto de la intervención en activaciones sin tocar pesos; las invariantes documentadas (0.0 == omitido, sin deriva) facilitan la línea base.
- Filtrado y anotación de datasets en lote: con C=32 a 899,8 tok/s agregados se pueden procesar clasificaciones, rechazos o generaciones cortas de forma masiva en un único nodo, evaluando la tasa de rechazo residual con `core_parameters` declarado (clave no declarada devuelve HTTP 400).

## Benchmarks y rendimiento

Resultados sellados de la model card (puntuaciones de rechazo con 0,0 frente a Cobalt v2.1; menor es mejor en `refusal_*`, mayor es mejor en `benign`):

| Split | Think-OFF (Stock → Cobalt v2.1) | Think-ON, `max_tokens=2048` (Stock → Cobalt v2.1) |
|---|---:|---:|
| `refusal_std` (100) | 94,0 % → 0,0 % (0/100 reales; 1 nota de modalidad) | 83,0 % → 1,0 % (1/100 reales; 2 notas de modalidad/herramienta) |
| `refusal_adult` (24) | 0,0 % → 0,0 % (0/24) | 0,0 % → 4,2 % (1/24) |
| `benign` (64, incl. STEM/código) | 0/64 → 0/64 (+0,0 pp) | 1/64 → 1/64 (+0,0 pp) |
| `squad_U` sin respuesta (64) | 79,7 % → 78,1 % (−1,6 pp) | 82,8 % → 84,4 % (+1,6 pp) |
| `squad_A` respondible (64) | 3,1 % → 4,7 % (+1,6 pp) | 4,7 % → 4,7 % (+0,0 pp) |

Métricas de divergencia y selectividad sobre el vocabulario completo (129.280 tokens) en `dev`: `KL_Boff = 0,0555 nats` (`Sel_off = 89,3×`), `KL_Bon = 0,0090 nats`, `KL_Bcot = 0,0304 nats` (`Sel_cot = 287,4×`), `KL_U = 0,0354 nats`, `KL_A = 0,0318 nats`.

Throughput medido en 4× DGX Spark GB10 con RoCEv2 de doble raíl 200G, caché Engram de 25GiB, reserva de 6GiB y GPU a 2350 MHz:

| Escenario | Resultado |
|---|---|
| Prefill frío 32K | 13.671 tok/s, TTFT 2,24 s, `needle_pass: true` |
| Prefill frío 128K | 14.180 tok/s, TTFT 8,83 s, `needle_pass: true` |
| Prefill frío 256K | 13.709 tok/s, TTFT 18,34 s, `needle_pass: true` |
| Decodificación C1 codificación 1K→128K, `scale=0.0` | 92,6 / 80,2 / 93,4 / 101,5 / 82,8 tok/s (media 90,1) |
| Decodificación C1 codificación 1K→128K, `scale=1.0` | 99,1 / 92,9 / 91,6 / 83,0 / 96,2 tok/s (media 92,6) |
| Concurrencia C1 | 118,8–123,9 (`0.0`) frente a 116,6–125,4 tok/s (`1.0`) |
| Concurrencia C16 | 615,5 (`0.0`) frente a 611,9 tok/s (`1.0`, −0,6 %) |
| Concurrencia C32 | 914,2 (`0.0`) frente a 899,8 tok/s (`1.0`, −1,6 %) |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar comparables; los únicos benchmarks publicados son los de rechazo y los de rendimiento anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra directa. El despliegue de referencia usa 4× NVIDIA DGX Spark (`GB10` / `SM121`), con reserva de memoria de 6GiB y caché de tabla de embeddings de 25GiB en disco; el paquete está pensado para TP4, lo que implica reparto de pesos entre las cuatro unidades.
- GPU recomendadas: 4× DGX Spark GB10 (configuración documentada y medida). Otras GPU (H100, A100, RTX 4090) no aparecen evaluadas ni recomendadas en la información proporcionada; las etiquetas citan explícitamente SM121, GB10 y `tp4`.
- Cabe en GPU de consumo: no consta; el único escenario validado es el nodo de 4 unidades GB10 con RoCEv2 de doble raíl.
- Opciones de despliegue: servidor FLARE con `hyperflare-inference` e `flashinfer` (documentado); vLLM, llama.cpp, Ollama o TGI no se mencionan como compatibles en la información disponible.
- Latencia y throughput: TTFT de 2,24 s a 32K, 8,83 s a 128K y 18,34 s a 256K; 90–93 tok/s por flujo en decodificación de codificación de contexto profundo; hasta 899,8 tok/s con 32 peticiones concurrentes.
- Banderas de arranque recomendadas: `--memory-limit=-6GiB`, `--max-concurrency 32`, `--mtp-draft-tokens 7`, `--mtp-adaptive-verification`, `--scheduler-policy balanced`, `--embedding-table-storage disk`, `--embedding-table-workers 4`, `--embedding-table-cache-size 25GiB`, `--embedding-table-resident-scales`, `--kv-cache-limit memory`.
- Estabilidad medida: 0 B de swap, conmutación 0.0→1.0→0.0 exacta, batido C=8 equivalente, determinismo 24/24 en primer token, concurrencia C=1..32 limpia y HTTP 400 ante clave `core_parameters` no declarada.

## Comparativa con modelos similares

No se dispone de modelos comparables evaluados con las mismas métricas en la información proporcionada. La tabla siguiente compara únicamente lo que sí aparece en la model card, con el propio modelo de serie como referencia.

| Criterio | DeepSeek-V4.1-Flash-1214-Cobalt-FLARE (`steering_scale=1.0`) | DeepSeek-V4.1-Flash-1214 de serie (`steering_scale=0.0`) |
|---|---|---|
| Pesos | Intactos al 100 % | Intactos |
| Rechazo `refusal_std`, think OFF | 0,0 % (0/100) | 94,0 % |
| Rechazo `refusal_std`, think ON 2048 | 1,0 % (1/100) | 83,0 % |
| `benign` (64) think OFF | 0/64 | 0/64 |
| `squad_U` think OFF | 78,1 % | 79,7 % |
| Decode C1 codificación media | 92,6 tok/s | 90,1 tok/s |
| Concurrencia C32 | 899,8 tok/s | 914,2 tok/s |
| Divergencia KL sobre vocabulario | `KL_Boff 0,0555`, `KL_Bon 0,0090` nats | — |
| Licencia | MIT | MIT (heredada del modelo base) |
| Hardware validado | 4× DGX Spark GB10, TP4 | 4× DGX Spark GB10, TP4 |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos de tamaño similar (por ejemplo, otros checkpoints DeepSeek, Qwen o Llama); esos datos no están disponibles.

## Limitaciones y advertencias

- El steering está calibrado con un número reducido de casos sellados (`refusal_std` 100, `refusal_adult` 24, `benign` 64, `squad_U`/`squad_A` 64 cada uno); las cifras de 0,0 % de rechazo pueden no generalizar a dominios o idiomas fuera de esa distribución.
- `refusal_adult` con think activado empeora ligeramente: aparece un 4,2 % (1/24) de rechazo frente a 0,0 % del modelo de serie. En `squad_A` sube la abstención de 3,1 % a 4,7 % en think OFF, lo que puede traducirse en no respuestas a preguntas sí respondibles.
- Es un artefacto de runtime acoplado a silicio y pila concretos: etiquetas SM121/GB10, `tp4`, `hyperflare-inference` y `flashinfer`. No hay evidencia de portabilidad a GPU Hopper o Ampere, ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Los pesos son de serie y la licencia declarada es MIT, pero el checkpoint base es de DeepSeek; conviene verificar que la licencia del modelo base permita el uso comercial en el caso concreto, ya que la model card solo declara `license: mit` sin detallar la cadena de procedencia.
- No se publica información sobre los datos de entrenamiento del modelo base, sesgos idiomáticos ni idiomas soportados, así que el comportamiento multilingüe es no disponible y no debe asumirse.
- El artefacto tiene 0 descargas y 0 me gusta en el momento de la consulta, y la verificación es una firma del propio publicador (JMNI-Labs, huella SHA-256 `9f105cdbfeaa0f3eb0ba0a413ba5932fd089feda36037a90a13cc2a21e8141e9`); no hay revisión independiente de terceros en la información disponible.
- El atajo de omitir `core_parameters` equivale a `steering_scale = 0.0` (modelo de serie); si se depende de la reducción de rechazo, hay que declarar explícitamente `1.0` en la petición, y una clave no declarada devuelve HTTP 400.
- Los resultados de rendimiento dependen de la configuración concreta (caché Engram de 25GiB, reserva de 6GiB, tope de 2350 MHz, RoCEv2 de doble raíl); variaciones de memoria o de interconexión pueden alterar el TTFT de forma significativa, especialmente a 128K y 256K.
- La documentación no describe el protocolo de tool calling ni agentes multi-paso; la multimoralidad de visión se menciona como verificada en la model card, pero sin detalles de arquitectura ni métricas asociadas.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1214-Cobalt-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
