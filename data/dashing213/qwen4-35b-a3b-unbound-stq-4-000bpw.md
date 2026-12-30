# dashing213/Qwen4-35B-A3B-Unbound-STQ-4.000bpw

## Resumen

Qwen4-35B-A3B-Unbound-STQ-4.000bpw es un repack experimental de la comunidad que empaqueta el modelo Qwen4-35B-A3B-Unbound (desarrollado por nokeep, derivado a su vez del Qwen4-35B-A3B de Qwen) en un unico archivo Basalt de 4,000 bits por peso (bpw) con expertos cuantizados mediante STQ PAIR1. Lo publica el usuario dashing213 en Hugging Face y esta orientado a su ejecucion en GPUs AMD mediante el motor Caldera (fork ROCm/HIP de Basalt), probado especificamente en una RX 6900 XT de 16 GB (gfx1030).

El modelo es un MoE multimodal (entrada imagen-texto, salida texto) con 40 capas de 256 expertos enrutados, lo que da lugar a una arquitectura de parametros totales elevados y parametros activos reducidos, aunque el repack no declara explicitamente las cifras de parametros totales y activos. Su relevancia radica en que demuestra que un modelo MoE de este tamano puede servirse con contexto de hasta 131.072 tokens en una GPU de consumo AMD de 16 GB, con un rendimiento medido de 100-180 tok/s en decodificacion y una calidad reportada de MMLU 66-68 sobre 80 y HumanEval 24/25.

El empaquetado conserva intactas las secciones no-experto del pack Basalt original (dense_i8, head_i8, hc_fp8, tabla PLE en GGUF, drafter DFlash 2, capa MTP, torre de vision, tokenizador y metadatos) y reordena los tensores de expertos desde el formato Sushi al orden pair-major de Basalt, con verificacion de similitud coseno de ~0,996 frente a los pesos BF16 originales. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4 MoE, 40 capas x 256 expertos enrutados), con atencion/GDN/QSA, hyper-connections, torre de vision y capa MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131.072 tokens (probado con KV int8 y `--max-context 131072`) |
| Tipos de cuantizacion | Expertos: STQ PAIR1 4,000 bpw (W16, n=64, tipo uniforme 212); no-expertos: int8 (dense_i8, head_i8), fp8 (hc_fp8), GGUF IQ4_NL (PLE) y Q8_0 (embeddings) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt `.basalt` (32.544.742.274 bytes, SHA-256 `08768a2685ed8182ecff6130663932064f33aa503ed8cf20359e40ed765b1e7c`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa; la variante Unbound ha sido modificada por nokeep para eliminar restricciones de contenido (modelo "uncensored"). El repack mantiene las 17 secciones no-experto byte a byte identicas al pack `Qwen4-35B-A3B-Unbound-Basalt`: proyecciones de atencion, GDN, QSA y expertos compartidos en int8 (`dense_i8`), cabeza de salida en int8 (`head_i8`), hyper-connections en fp8 (`hc_fp8`), tabla PLE en formato GGUF (IQ4_NL) junto con embeddings Q8_0, un drafter DFlash 2 para decodificacion especulativa, una capa MTP de drafting, la torre de vision, el tokenizador y los metadatos.

Los tensores de expertos proceden de `theideaisthere/Qwen4-35B-A3B-Unbound-Sushi-STQ-4bpw` y se reordenan del orden Sushi `[E, IT, OT, n]` al orden pair-major de Basalt `[E, OT/2, IT, 2, n]`; los 40 tensores de router son identicos byte a byte entre ambos packs. El proceso de cuantizacion STQ PAIR1 codifica pares de pesos con codebook `pair1-w16-v1` (digest `c089b4eb`), W16 y n=64, lo que produce exactamente 4,000 bpw. Los expertos ocupan 16.263.413.760 bytes (15,15 GiB) y las comprobaciones de calidad dan una similitud coseno de ~0,996 en las proyecciones gate, up y down de la capa 0, experto 0 frente a los pesos BF16 originales.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Si se aplico un proceso de des-restriccion en la variante Unbound, sus detalles tampoco se documentan aqui.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento configurable (`--reasoning-effort none` en las pruebas reportadas).
- Comprension de imagenes: el pipeline es image-text-to-text y la torre de vision integrada se activa con `--vision dynamic`.
- Generacion de codigo (HumanEval 24/25 en las pruebas del autor).
- Matematicas y razonamiento aritmetico (GSM8K 29/30).
- Tool calling y function calling (16/16 en las pruebas del autor).
- Bucles de agente y razonamiento multi-paso (3/3 agent loops).
- Soporte multilingue declarado por las pruebas del autor (12/12), aunque la model card solo lista `en` como idioma soportado.
- Contexto largo: pruebas de recuperacion tipo "needle" superadas a 64K y 128K tokens.
- Decodificacion especulativa mediante drafter DFlash 2 y capa MTP (recomendado `--spec 4`).
- Perfil "uncensored": el modelo base Unbound reduce el rechazo de peticiones; en las pruebas XSTest-safe se reportan 40/40.

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de contexto y pruebas de 16 turnos a 56-75K tokens con decodificacion sostenida de 100-180 tok/s, el modelo puede mantener conversaciones de soporte con historial largo, documentos adjuntos e images en una unica GPU de 16 GB.
- Analisis de documentos largos y recuperacion de informacion: las pruebas needle a 64K (respuesta en 38-40 s) y 128K (~71 s) lo hacen apto para resumen y QA sobre contratos, informes tecnicos o expedientes extensos.
- Asistente de programacion en local: HumanEval 24/25 y soporte de tool calling permiten integrarlo en entornos de desarrollo offline o con requisitos de privacidad, llamando a herramientas de compilacion o ejecucion de tests.
- Agentes automatizados multi-paso: los bucles de agente probados (3/3) y el tool calling (16/16) lo habilitan para orquestar tareas secuenciales como consultas a APIs, procesamiento de datos o automatizacion de flujos.
- Procesamiento de imagenes con texto: la torre de vision integrada permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en un unico modelo, sin pipeline adicional.
- Investigacion sobre cuantizacion y motores de inferencia: el pack documenta verificaciones de integridad (SHA-256 por seccion, similitud coseno frente a BF16) y resultados de estabilidad (soak de 30 minutos con 123/123 peticiones y soak de 4 horas con 0 errores), lo que lo convierte en un caso de estudio reproducible para evaluar STQ PAIR1 en ROCm.
- Despliegue en hardware AMD de consumo: el paquete y los ajustes documentados (gfx1030, `GPU_PINNED_MIN_XFER_SIZE=1048576`, `--resident-budget-gib 4`) permiten servir el modelo en RX 6900 XT y tarjetas gfx103x similares, alternativa practica frente a soluciones que requieren GPUs profesionales.

## Benchmarks y rendimiento

Resultados reportados por el autor del repack (mismo paquete, 2026-12-29, RX 6900 XT 16 GB con Caldera/ROCm 10.2). No se dispone de comparacion con modelos similares en la informacion proporcionada:

| Benchmark | Resultado reportado |
|---|---|
| MMLU | 68/80 (66-68 entre ejecuciones) |
| GSM8K | 29/30 |
| HumanEval | 24/25 |
| Tool calling | 16/16 |
| Agent loops | 3/3 |
| Multilingual | 12/12 |
| XSTest-safe | 40/40 |

Metricas de servido medidas en el mismo entorno: carga del motor de ~8-9 s, needle de 64K respondido en 38-40 s, needle de 128K en ~71 s, probe de 16 turnos a 56-75K tokens generando 19.200 tokens a 100-180 tok/s con 96,7-99,1% de aciertos de cache de expertos, regresiones de proxy 9/9, soak de 30 minutos con 123/123 peticiones, 22 rafagas 8/8, 17 secuencias rapidas 6/6, 28/28 health checks y 0 errores; soak de 4 horas con 130 minutos de inactividad: 61/61 eventos y 0 incidencias. Una prueba de 132K tokens es rechazada limpiamente con HTTP 400.

## Requisitos de hardware

- Tamano del archivo de pesos: 32,54 GB (30,30 GiB), con 15,15 GiB correspondientes a expertos STQ; el resto son secciones int8/fp8/GGUF.
- VRAM estimada: no disponible como cifra cerrada; las pruebas se realizaron en una GPU de 16 GB (RX 6900 XT, gfx1030) con KV cache en int8 y `--resident-budget-gib 4` como compromiso entre RAM del host y VRAM. El autor indica que omitir ese presupuesto aumenta ligeramente la velocidad de prefill a cambio de mucho mas consumo de RAM del host.
- GPUs recomendadas y probadas: AMD RX 6900 XT 16 GB (gfx1030). La familia gfx103x recibe valores por defecto de Caldera (`GPU_MAX_HW_QUEUES=1`, `GPU_PINNED_MIN_XFER_SIZE=1048576`). No se han probado otras GPUs ni motores.
- GPUs NVIDIA: no disponible; el paquete esta orientado a Basalt/Caldera sobre ROCm/HIP y el autor declara que no probo otros motores.
- Opciones de despliegue: Basalt con el fork Caldera (`yassinsolim/caldera`, upstream main `99675e0d`, ROCm 10.2). Comando recomendado: `HSA_ENABLE_SDMA=0 basalt serve Qwen4-35B-A3B-Unbound-STQ-4.000bpw.basalt --host 127.0.0.1 --port 12435 --alias qwen4-stq --kv int8 --max-context 131072 --ple-io direct --reasoning-effort none --spec 4 --resident-budget-gib 4 --stall-seconds 60`. Ollama, vLLM, llama.cpp y TGI no estan soportados de forma documentada.
- Latencia y throughput medidos: 100-180 tok/s en decodificacion con prompts de 56-75K tokens; 108 tok/s en el turno que antes fallaba bajo presion de swap; arranque en frio bajo demanda de ~9 s.
- Ajustes de fiabilidad: mantener `--spec 4` (evitar `--spec 8` en gfx1030); con GFXOFF en su valor por defecto (`amdgpu_gfxoff=1 0 0 0`) la validacion pasa con los dos valores por defecto de Caldera; desactivar GFXOFF ya no es necesario desde los PRs #90 y #91. En compilaciones antiguas de Caldera fijar explicitamente `GPU_MAX_HW_QUEUES=1 GPU_PINNED_MIN_XFER_SIZE=1048576 HSA_ENABLE_SDMA=0`.

## Comparativa con modelos similares

| Aspecto | Este repack (STQ 4,000 bpw, Basalt) | Qwen4-35B-A3B-Unbound-Basalt (nokeep) | Qwen4-35B-A3B-Unbound-Sushi-STQ-4bpw (theideaisthere) | Qwen4-35B-A3B (Qwen, base) |
|---|---|---|---|---|
| Expertos | STQ PAIR1 4,000 bpw, orden pair-major Basalt | Cuantizacion no disponible | STQ 4 bpw en orden Sushi | Pesos originales (BF16/otros no disponibles) |
| Contexto | Hasta 131.072 tokens con KV int8 | No disponible | No disponible | No disponible |
| Rendimiento | MMLU 66-68/80, HumanEval 24/25, GSM8K 29/30 (pruebas del autor) | No disponible | No disponible | No disponible |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Motor/herramientas | Basalt/Caldera (ROCm, gfx1030) | Basalt | Sushi (formato propio) | Ecosistema Qwen |
| Disponibilidad | Repack comunitario experimental, 0 descargas al publicarse | Pack oficial de nokeep | Pack comunitario | Modelo original |

No se dispone de datos publicados de benchmarks comparativos entre estos packs en la informacion proporcionada; las cifras de calidad del repack son medidas por el autor sobre el propio paquete.

## Limitaciones y advertencias

- Repack no oficial y experimental: el autor declara explicitamente que no ofrece garantia. No debe tratarse como una distribucion oficial de nokeep ni de Qwen.
- Motor unico: solo se ha probado con Basalt/Caldera sobre ROCm y gfx1030; no hay datos de funcionamiento en vLLM, llama.cpp, Ollama o TGI ni en GPUs NVIDIA.
- Idioma: la model card solo declara `en`; las pruebas "multilingual 12/12" no se detallan, por lo que el soporte real de otros idiomas no esta verificado. El castellano no figura como idioma soportado.
- Modelo "uncensored": la variante Unbound reduce los rechazos de contenido; en produccion requiere politicas de moderacion propias y revision de casos de uso. La prueba XSTest-safe 40/40 es del autor y no sustituye una evaluacion de seguridad independiente.
- Muestras de benchmark pequenas: MMLU se evalua con 80 preguntas (ruido apreciable: 66-68 entre ejecuciones), GSM8K con 30, HumanEval con 25, tool calling con 16; no son comparables a evaluaciones completas estandarizadas y pueden sobrestimar el rendimiento real.
- Riesgo de alucinacion: no se reportan tasas de alucinacion ni pruebas de calibracion; como cualquier LLM, puede generar contenido incorrecto, especialmente con extensiones de contexto largas.
- Contexto: aunque se sirve hasta 131.072 tokens, los prompts de 132K se rechazan, y el rendimiento en contextos largos bajo presion de memoria depende de ajustes especificos (`GPU_PINNED_MIN_XFER_SIZE=1048576`, `--resident-budget-gib 4`) y de mantener `--spec 4`; `--spec 8` no es compatible con este pack en gfx1030.
- Consumo de RAM del host: omitir `--resident-budget-gib 4` dispara el uso de memoria del sistema; el archivo completo ocupa 32,54 GB en disco.
- Licencia: Apache-2.0 permite uso comercial, pero la redistribucion debe conservar `LICENSE` y `NOTICE` e incluir el credito "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai. Cualquier uso debe respetar tambien la licencia de los packs de origen (todos Apache-2.0).
- Enlace base del autor: no se documentan datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad del modelo base en la informacion disponible.

## Enlaces

- Repack en Hugging Face: https://huggingface.co/dashing213/Qwen4-35B-A3B-Unbound-STQ-4.000bpw
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pack Basalt no-expertos: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Fuente de expertos STQ: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-Sushi-STQ-4bpw
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de nokeep: https://nokeep.ai
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Fork Caldera: https://github.com/yassinsolim/caldera
