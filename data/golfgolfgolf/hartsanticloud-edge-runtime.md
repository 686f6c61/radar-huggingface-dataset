# golfgolfgolf/hartsanticloud-edge-runtime

## Resumen

Hart's Anti-Cloud Edge Runtime es un paquete de despliegue local-first publicado por el usuario golfgolfgolf en Hugging Face, no un modelo entrenado desde cero. Se apoya en los modelos LiquidAI LFM2.5 (1.2B-Instruct, 8B-A1B y 24B-A2B, todos en formato GGUF) y los empaqueta dentro de una plataforma Rust que convierte estaciones de trabajo x86_64 Linux en nodos de inferencia aislados, sin telemetría ni puertos TCP públicos. El objetivo es ejecutar RAG local, extracción JSON, resumen y transcripción offline sin depender de APIs en la nube ni de GPU dedicada.

La propuesta encaja en el nicho de IA soberana y air-gapped: el motor es `llama.cpp` compilado estáticamente, el índice vectorial usa `sqlite-vec` y el aislamiento de agentes se hace con microVMs Firecracker sobre KVM. El repositorio ocupa 0,2 GB y declara licencia Apache 2.0, aunque el modelo base LFM2.5 tiene su propia licencia que conviene revisar por separado.

Es relevante ahora porque demuestra que un modelo de 1.200 millones de parámetros cuantizado a Q4_K_M (697 MB) puede cubrir tareas de extracción y RAG en CPU con un consumo de RAM de aproximadamente 1,25 GB, lo que abre el despliegue a hardware de oficina sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de despliegue sobre modelos LiquidAI LFM2.5 (transformer denso en el caso de 1.2B; MoE en 8B-A1B y 24B-A2B) |
| Parametros totales | 1.2B (modelo por defecto); variantes de 8B-A1B y 24B-A2B referenciadas como base |
| Parametros activos | 1B en LFM2.5-8B-A1B; 2B en LFM2.5-24B-A2B (no disponible para la variante 1.2B) |
| Longitud de contexto | 8.192 tokens en tier Entry16G; 16.384 en Pro32G; 32.768 en Enterprise64GPlus |
| Tipos de cuantizacion | Q4_K_M (modelo por defecto); otras cuantizaciones GGUF de LFM2.5 no detalladas en la informacion disponible |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 (runtime); licencia del modelo base LFM2.5 no disponible en la informacion proporcionada |
| Formato de pesos | GGUF (verificado por SHA-256: `b1b3de114215d9507409a662a501a631095a479a419584e8a2ded6304b19b4f5`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: es una plataforma de inferencia escrita en Rust que orquesta modelos LFM2.5 de Liquid AI. La arquitectura del sistema se organiza en tres capas. Primero, un supervisor Rust que expone únicamente un socket `AF_UNIX` en `/var/lib/hartsanticloud/run/supervisor.sock` con permisos `0600` y autenticación bearer de 256 bits en tiempo constante. Segundo, un worker `llama-server` compilado estáticamente desde `ggml-org/llama.cpp` con `-DLLAMA_CURL=OFF` y `--no-webui`, que escucha en un puerto efímero de `127.0.0.1` y usa una API key en tmpfs. Tercero, un módulo de sandbox que ejecuta agentes no confiables en microVMs Firecracker con `jailer`, uid/gid `65534`, chroot aislado, `--new-pid-ns`, cgroup v2 `memory.max` y `--seccomp-level 2`, con fallback a Wasmtime WASI cuando no hay privilegios.

El auto-escalador de hardware (`hw-scaler`) ajusta núcleos, ventana de contexto, número de microVMs concurrentes y caché WAL de SQLite según la RAM detectada. La ingesta documental (`doc_ingest.rs`) extrae texto de PDFs en Rust puro con `pdf-extract` y cae a OCR offline mediante `pdftoppm` + `tesseract` para PDFs escaneados e imágenes. El soporte multimodal se activa detectando proyectores `*mmproj*.gguf` y pasándolos a `llama-server` con `--mmproj`, aceptando arrays `image_url` compatibles con OpenAI en `/v1/chat/completions`. No se detallan en la información proporcionada los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO, ya que corresponden a los modelos base de Liquid AI y no al runtime.

## Capacidades

- Generación de texto y chat multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- RAG local con índice vectorial `sqlite-vec` sobre documentos ingestados.
- Extracción de JSON estructurado y resumen de documentos.
- Ingesta de PDFs con capa de texto nativa y OCR offline para escaneos e imágenes (`.png`, `.jpg`, `.jpeg`, `.webp`, `.tif`, `.tiff`, `.bmp`).
- Soporte multimodal opcional con proyectores de visión `mmproj` (imágenes vía `image_url`).
- Transcripción offline mediante `whisper-cpp` (según los tags del repositorio).
- Ejecución de agentes y código en sandboxes Firecracker KVM o Wasmtime WASI.
- Servidor MCP (`mcp-server`) para integración con clientes de agentes.
- Operación air-gapped y sin telemetría, con verificación criptográfica de pesos.
- Cloud burst opcional y desactivado por defecto (`HARTSANTICLOUD_BURST_URL` + `allow_cloud_burst: true`).

## Casos de uso

- Atención al cliente en entornos regulados: el nodo procesa conversaciones multi-turno con contexto de 8.192 tokens en el tier Entry16G sin que los datos salgan de la máquina, lo que simplifica el cumplimiento de RGPD en sectores con datos sensibles.
- Extracción de datos de facturas y contratos: `doc_ingest.rs` convierte PDFs (incluidos escaneos vía OCR) en texto indexado en `sqlite-vec`, y el modelo LFM2.5-1.2B genera JSON estructurado para alimentar sistemas internos.
- Búsqueda documental interna: un despacho o departamento legal puede indexar su repositorio y consultar por lenguaje natural con RAG local, manteniendo la confidencialidad y sin coste por token.
- Automatización de agentes en producción: el sandbox Firecracker ejecuta código generado por el modelo con aislamiento de PID, memoria y syscalls, útil para pipelines que necesitan ejecutar acciones sin confiar en la salida del modelo.
- Transcripción de reuniones offline: con `whisper-cpp` integrado, el nodo transcribe audio localmente y el modelo resume el contenido, sin subir grabaciones a servicios externos.
- Despliegue en hardware de oficina: con 1,35 GB de RAM activa en un equipo de 16 GB, se puede instalar en mini-PCs o portátiles corporativos sin GPU dedicada, dejando el resto del sistema libre.
- Nodos en redes aisladas: entornos industriales o de defensa sin conectividad pueden operar el runtime en modo air-gapped con verificación SHA-256 de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM activa estimada: ~1,35 GB en tier Entry16G (65-85 MB del supervisor y UI, ~1,25 GB de `llama-server` con LFM2.5-1.2B Q4_K_M a 8.192 tokens de contexto).
- CPU: mínimo 4 núcleos físicos; el escalador reserva núcleos físicos menos 1 en Entry16G, menos 2 en Pro32G y Enterprise64GPlus.
- Almacenamiento: ~760 MB instalados en Debian/Ubuntu/Mint; ~830 MB vía AppImage en otras distribuciones; +425 MB opcionales para assets de Firecracker (total ~1,18 GB).
- GPU: no requerida; el diseño es CPU-native. No se especifican GPU recomendadas en la información disponible.
- Cabe en cualquier equipo consumer con 16 GB de RAM o más, sin necesidad de VRAM dedicada.
- Opciones de despliegue: binarios estáticos propios con `llama-server` de `llama.cpp`, AppImage portable, microVMs Firecracker sobre `/dev/kvm` o Wasmtime WASI como fallback.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Hart's Anti-Cloud Edge Runtime (este) | 1.2B (base LFM2.5) | 8.192-32.768 según tier | Apache 2.0 (runtime) | Runtime local-first con sandbox, RAG y OCR |
| LiquidAI LFM2.5-1.2B-Instruct | 1.2B | no disponible | no disponible | Modelo base de instrucciones, solo pesos GGUF |
| Ollama + modelo GGUF equivalente | según modelo | según modelo | según modelo | Servidor de inferencia local sin sandbox ni RAG integrados |
| llama.cpp `llama-server` desnudo | según modelo | según modelo | MIT | Motor de inferencia sin capa de seguridad ni orquestación |

La diferencia principal frente a las alternativas es que este repositorio no compite en calidad de modelo, sino en empaquetado: añade autenticación, verificación de pesos, sandbox de agentes, ingesta OCR e índice vectorial sobre el mismo motor `llama.cpp` que usan las otras opciones.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, creado en noviembre de 2026; no hay evidencia de adopción ni de auditoría externa del código.
- El modelo por defecto solo declara soporte de inglés; el rendimiento en castellano no está documentado.
- El contexto máximo efectivo depende del tier de hardware (8.192 tokens en 16 GB), lo que limita conversaciones y documentos largos.
- El runtime no incluye un modelo propio: la calidad de salida depende enteramente de LFM2.5, con el riesgo de alucinación habitual en modelos de 1.2B.
- La licencia Apache 2.0 cubre el runtime, pero la licencia de los pesos LFM2.5 debe verificarse por separado antes de uso comercial.
- El aislamiento fuerte con Firecracker requiere `/dev/kvm`; sin él se degrada a Wasmtime WASI, con garantías distintas.
- El cloud burst está desactivado por defecto, pero si se habilita rompe la promesa de zero-egress y debe revisarse en entornos regulados.
- No hay benchmarks publicados que permitan estimar latencia, throughput ni calidad frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/golfgolfgolf/hartsanticloud-edge-runtime
- Modelo base LFM2.5-1.2B-Instruct-GGUF: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF
- Modelo base LFM2.5-8B-A1B-GGUF: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Modelo base LFM2.5-24B-A2B-GGUF: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Motor de inferencia llama.cpp: https://github.com/ggml-org/llama.cpp
- Firecracker microVMs: https://github.com/firecracker-microvm/firecracker
- sqlite-vec: https://github.com/asg017/sqlite-vec
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
