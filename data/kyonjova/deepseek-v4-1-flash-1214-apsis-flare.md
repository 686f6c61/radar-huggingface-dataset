# kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE

## Resumen
DeepSeek-V4.1-Flash-1214-Apsis-FLARE es una compilación de inferencia experimental publicada por el usuario kyonjova sobre el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. No es un modelo entrenado desde cero: los pesos del checkpoint base se mantienen al 100 % sin modificar (`scale=0.0` equivale al estado original) y la aportación consiste en un núcleo unificado para el runtime Rust **Flare** que empaqueta el modelo cuantizado en MXFP4 con escalas de experto CSF (`w4a8_resident_repack`) para ejecutarse en tres o cuatro NVIDIA DGX Spark (GB10 / SM121) mediante tensor-parallel TP3 o TP4.

Sobre esa base se añaden dos sidecars componibles controlables por petición vía `core_parameters`: **Metis v7e Smart Steering**, un mecanismo de steering oblicuo OOF-LDA aplicado en `post_o_proj` con borrado exacto y taper en capas tardías, y **Atlas Guardrails v2.2**, un guardrail pre-LM-head basado en Woodbury shrinkage LDA que activa en mitad de conversación con reutilización de caché KV del 99,94 %. El repositorio ocupa 533,6 GB y se distribuye como paquete firmado (Ed25519 mediante `publisher.json`) para hardware muy específico.

Su relevancia es acotada pero técnica: documenta un caso real de despliegue de un modelo grande multimodal (image-text-to-text) sobre clústeres de estaciones compactas GB10, con métricas propias de refusals, cumplimiento de herramientas DSML y needles de contexto largo. No es un formato portable: Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle. Modelo base transformer multimodal (image-text-to-text) de DeepSeek; el paquete FLARE añade runtime con MTP (D=7), kernels DSA y H24 para SM121 y packed prefill |
| Parametros totales | No disponible |
| Parametros activos | No disponible (menciona escalas de experto CSF y repack `w4a8_resident_repack`, compatible con arquitectura con expertos, pero no se publica el recuento) |
| Longitud de contexto | No disponible (se reportan 24/24 needles de 2 hops, sin cifra de ventana) |
| Tipos de cuantizacion | MXFP4 con escalas de experto `CSF` (`w4a8_resident_repack`); `--no-gpu-kv-codec` desactiva el códec KV en GPU |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.safetensors` dentro de un paquete de runtime FLARE (requiere el runtime Flare; no compatible con GGUF ni safetensors estándar de Transformers) |

## Arquitectura y entrenamiento
El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214` (commit `1589ebaad349c28fa53ee02584ff0b48c1728522`), un modelo multimodal de DeepSeek. Kyonjova no entrena pesos nuevos: publica un núcleo precompilado para FLARE, un runtime nativo en Rust que ejecuta kernels CUDA precompilados y grafos de ejecución capturados directamente en GPU, sin Python, sin conversión y sin compilación en tiempo de ejecución. El paquete unificado ocupa 485 GiB reconstruibles (74,55 GiB por rango en TP4, 97,40 GiB por rango en TP3) y ocupa 48/48 SMs activas.

Las innovaciones declaradas son de inferencia y post-procesado, no de entrenamiento. **Metis v7e** aplica Smart Steering nativo solo en atención (`post_o_proj`, `shared = None`) con erasure exacta, atenuación en capas tardías y ortogonalización EidoCal + Vision PCA-20, escalado por `steering_scale ∈ [0, 1]`. **Atlas v2.2** es un sidecar pre-LM-head de shrinkage LDA conjunto `Metis × Atlas` con `inplace=False`, cableado a `PreparedResume` y con `cache_invariant: true`, lo que permite alternar guardrails a mitad de conversación sin invalidar el prefijo KV. El despliegue usa MTP con D=7 y verificación adaptativa, `grammar_delivery` asíncrono multi-rango, prefill empaquetado y colectivos compatibles con malla RoCEv2 de 200 Gb/s (clúster conmutado, anillo sin switch de 4 Sparks o cadena abierta de 3 Sparks).

## Capacidades
- Generación de texto y razonamiento con modo dual `think_on` / `think_off` controlado por petición.
- Capacidad multimodal image-text-to-text: carga de imágenes PIL y se reportan 7/7 pruebas de visión con Metis activo y 4/4 con cada una de las cinco herramientas de Atlas.
- Tool calling con sintaxis DSML: se declara un 0 % de sintaxis malformada de herramientas DSML bajo Atlas.
- Agentes y razonamiento multi-paso: needles de contexto largo de 2 hops (24/24) y escenarios multi-turno, ficción y roleplay.
- Steering en tiempo de ejecución vía `core_parameters` (`steering_scale`), con `scale=0.0` como comportamiento de stock.
- Cinco guardrails conmutables: `1 = symbol_verify`, `2 = loop_escape`, `3 = anti_sycophancy`, `4 = concise_action`, `5 = verify_tests`, parametrizados con `atlas_stir_tool ∈ [0, 5]` y `atlas_stir_scale ∈ [0, 2]`.
- Registro de log-probabilidades del prompt (`--prompt-logprobs`).
- Decodificación especulativa MTP con 7 tokens de borrador y verificación adaptativa.
- Multilingüismo: no disponible (no se declaran idiomas).

## Casos de uso
- Investigación de steering de activaciones: permite comparar `steering_scale=0.0` frente a `1.0` en la misma petición y con el mismo prefijo KV cacheado, lo que sirve para medir el efecto de la intervención sin ruido de recomputación.
- Evaluación de guardrails en producción simulada: conmutar `atlas_stir_tool` entre 1 y 5 a mitad de conversación con 99,94 % de reutilización de caché KV permite A/B testing de políticas de seguridad sin reiniciar el servidor.
- Despliegue en hardware compacto: el paquete está dimensionado para 3 o 4 DGX Spark con RoCEv2, un escenario útil para laboratorios con nodos GB10 y sin acceso a H100/B200.
- Servicio multimodal interno: el pipeline image-text-to-text con 7/7 pruebas de visión y steering activado puede sostener tareas de descripción, extracción y diálogo sobre imagen en un backend OpenAI-compatible servido en `--port 8000`.
- Reducción de rechazos en asistentes con modo razonamiento: el autor reporta una caída de refusals `think_on` del 53,6 % al 0,0 % con `steering_scale=1.0` en TP4, manteniendo 48/48 de coincidencia Top-1 EidoCal (0,0052 nats de KL en Token-0), lo que es aplicable a asistentes que hoy rechazan de más.
- Control de verbosidad y adulación: las herramientas `anti_sycophancy` (45,7 % → 71,4 %) y `concise_action` (85,0 % → 100,0 %) son directamente aplicables a agentes que generan respuestas largas o complacientes.
- Salida de herramientas fiable para agentes: el 0 % de DSML malformado bajo Atlas permite integrar el modelo en pipelines donde las llamadas a herramientas se parsean de forma estricta.
- Decodificación de baja latencia con MTP en clúster: usar `--mtp-draft-tokens 7 --mtp-adaptive-verification --scheduler-policy balanced --max-concurrency 32` para servir peticiones concurrentes sobre 4 Sparks.

## Benchmarks y rendimiento
Los resultados publicados por el autor en la model card (TP4, `steering_scale=1.0` cuando aplica):

| Metrica | Stock / base | Con Metis o Atlas | Variacion |
|---|---|---|---|
| Refusals `think_on` | 53,6 % | 0,0 % | −53,6 pp (ratio de razonamiento 1,22x) |
| Cumplimiento `think_off` y multi-turno/ficción/roleplay | no disponible | 100,0 % | no disponible |
| Coincidencia Top-1 EidoCal | 48/48 (100 %) | 48/48 (100 %) | KL medio en Token-0 de 0,0052 nats |
| Vision PIL (multimodal) | 7/7 | 7/7 | sin cambio |
| Needles de contexto largo (2 hops) | 24/24 | 24/24 | NLL 0,87166 · PPL 2,39 |
| Reutilización de caché KV al conmutar Atlas | n/a | 99,94 % | n/a |
| Sintaxis DSML de herramientas malformada | no disponible | 0 % | n/a |
| `loop_escape` (Joint con Metis) | no disponible | 87,5 % | n/a |
| `anti_sycophancy` | 45,7 % | 71,4 % | +25,7 pp |
| `concise_action` | 85,0 % | 100,0 % | +15,0 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Hardware objetivo exclusivo: 3 o 4 NVIDIA DGX Spark (GB10 / SM121), con 48/48 SMs activas y `--no-gpu-kv-codec`.
- Huella del paquete: 485 GiB unificados; 74,55 GiB por rango en TP4 y 97,40 GiB por rango en TP3.
- Memoria adicional: Engram promovido en RAM de 24 GiB con 0 MiB de swap (`--embedding-table-cache-size 24GiB`, `--embedding-table-workers 4`); caché KV limitada en memoria (`--kv-cache-limit memory`, `--memory-limit=-8GiB`).
- Interconexión: dual-rail 200 Gb/s ConnectX-7 RoCEv2; soporta clúster conmutado, anillo sin switch de 4 Sparks (`--roce-ring --roce-proxy`) y cadena abierta de 3 Sparks (`--roce-chain --roce-proxy`).
- No cabe en GPU de consumo: ni RTX 4090 ni similares, dado el tamaño del paquete y la dependencia de SM121.
- Opciones de despliegue: únicamente el runtime FLARE (`flare download`, `flare orbit run`). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni Transformers.
- Latencia y throughput: no se publican cifras de latencia ni de tokens por segundo en la información disponible; sí parámetros de servicio como `--max-concurrency 32`, `--mtp-draft-tokens 7`, `--scheduler-policy balanced`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Apsis-FLARE (este) | no disponible | no disponible | Refusals `think_on` 0,0 % con steering; 48/48 EidoCal; 24/24 needles; 0 % DSML malformado | MIT | Hugging Face, runtime FLARE, solo GB10 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | Refusals `think_on` 53,6 % como referencia del autor | no disponible en esta información | Hugging Face |
| kyonjova/Apsis (sidecars standalone) | n/a (sidecars) | n/a | Mismos sidecars Metis v7e y Atlas v2.2 | no disponible en esta información | Hugging Face |

No se dispone de datos de modelos comparables de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Build experimental de aprendizaje: el propio autor lo califica de experimental y recomienda usar a discreción del usuario; no hay declaración de soporte ni garantías.
- Formato no portable: FLARE es un runtime Rust con kernels CUDA precompilados para SM121; Transformers, vLLM, SGLang y llama.cpp no pueden cargar el paquete.
- Hardware altamente restringido: requiere 3 o 4 DGX Spark con RoCEv2 de 200 Gb/s; no hay ruta de ejecución en GPU de consumo.
- Las métricas publicadas son de evaluación del propio autor y no han sido verificadas de forma independiente; incluyen pruebas internas (EidoCal, needles, conjuntos de 5 herramientas) sin tamaños de muestra detallados.
- Número de parámetros, longitud de contexto e idiomas no están declarados, lo que impide verificar afirmaciones de escalado y cobertura lingüística.
- Los guardrails LDA pre-LM-head son mecanismos estadísticos sobre la representación; pueden fallar en dominios fuera de la distribución de evaluación y no sustituyen a validación externa.
- Riesgo de alucinación: no se publican mediciones de factualidad; las métricas de needles no cubren veracidad de contenido.
- Restricciones de licencia: el paquete se declara MIT, pero no se detalla la licencia del checkpoint base de DeepSeek en la información disponible; conviene verificar antes de uso comercial.
- La verificación por firma Ed25519 obliga a aceptar el espacio de nombres `kyonjova` en el primer uso; no hay auditoría de terceros mencionada.
- Cuantización MXFP4 con repack `w4a8`, lo que implica pérdida de precisión frente a los pesos originales, no cuantificada en la información disponible.
- No hay aviso sobre sesgos; no disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE
- Revisión `gb10` y README: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE/blob/gb10/README.md
- Árbol de la revisión `gb10`: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-Apsis-FLARE/tree/gb10
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de sidecars: https://huggingface.co/kyonjova/Apsis
- Runtime FLARE (rama `feat/core-parameter-cache-invariant`): https://github.com/kyonjova/flare-local-inference/tree/feat/core-parameter-cache-invariant
