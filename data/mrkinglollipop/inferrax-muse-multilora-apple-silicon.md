# MrKingLollipop/Inferrax-Muse-MultiLoRA-Apple-Silicon

## Resumen

Inferrax-Muse-MultiLoRA-Apple-Silicon es un motor de inferencia nativo escrito en Rust sobre Metal 4.1 para Apple Silicon, publicado por el usuario MrKingLollipop como extensión del proyecto `erfanzar/inferrax` (MIT). No es un modelo de pesos, sino la configuración y el tooling que habilitan el despliegue de Muse-Glimmer 1.5 30B en cuantización INT4 MLX-4bit junto con decodificación especulativa DFlash2 pre-cuantizada a 4 bits y enrutado dinámico de múltiples LoRA (formato Apple MLX `adapters.safetensors` y formato Hugging Face PEFT `adapter_model.safetensors`).

La propuesta técnica clave es la gestión de residencia acotada de expertos MoE sobre memoria unificada: los shards de SafeTensors se mapean en solo lectura con mmap, el router selecciona los `top_k` expertos en un dispatch Metal de ~0,8 ms y un pool SLRU de slabs GPU mantiene fijos los expertos calientes, evitando el swap de macOS. Sobre ese sustrato, Inferrax añade su propia decodificación especulativa verificada y aislamiento estricto de caché KV por prefijo cuando se alternan adaptadores LoRA entre peticiones.

La relevancia inmediata es que permite servir modelos de la familia Muse-Glimmer de 30B con múltiples adaptadores especializados intercambiables por petición (`"model": ":<lora>"`) en hardware Apple Silicon de consumo, sin Python, sin runtime MLX y sin `llama.cpp`, y exponiendo una API compatible con OpenAI y Anthropic (usable directamente desde Claude Code).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Motor de inferencia en Rust + Metal 4.1; modelo base Muse-Glimmer 1.5 30B (arquitectura de MoE por expertos enrutados, según la documentación del motor) |
| Parámetros totales | 30B (el checkpoint base se denomina `Muse-Glimmer-1.5-30B`) |
| Parámetros activos | No disponible de forma explícita; la documentación describe enrutado `top_k` sobre expertos enrutados, sin cifra concreta para Muse-Glimmer |
| Longitud de contexto | No disponible para este checkpoint; el flag `--max-model-len` admite hasta 131072 en los ejemplos del motor |
| Tipos de cuantización | INT4 MLX-4bit (checkpoint base QAD INT4), QAT INT4 en el draft DFlash2, MXFP4 / NVFP4 para pesos no enrutados requantizados al cargar, MxInt8 híbrido FP16 NAX en macOS 27.2+ |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | SafeTensors (MLX y PEFT) leídos por mmap en solo lectura; adaptadores en `adapters.safetensors` (MLX) y `adapter_model.safetensors` (PEFT); biblioteca declarada: `rust` |

## Arquitectura y entrenamiento

Inferrax es un motor de inferencia únicamente ("inference-only") sin Python ni runtime MLX: lee checkpoints MLX SafeTensors directamente mediante mmap de solo lectura y ejecuta kernels propios. El pipeline consta de cuatro piezas: carga perezosa con cero precarga de expertos y requantización al vuelo de los pesos compartidos no enrutados a MXFP4/NVFP4; prefill "route-only" con E/S solapada, donde un dispatch Metal de ~0,8 ms selecciona los expertos `top_k` y lanza lecturas multihilo solo de los expertos ausentes mientras la atención y los FFN compartidos corren en paralelo; un pool de slabs GPU SLRU con límite duro (`--expert-cache-mib`) que mantiene los expertos calientes fijados y evita el swap; y kernels fusionados Metal 4.1 NAX (`quant_nax_hyb_128x64` para prefill, `quant_simt_q512` de 4 filas SIMD para decode) con especulación verificada por el modelo objetivo, ya sea DFlash2 o MTP nativo, con rollback diferido de estado.

La capa Multi-LoRA es el añadido específico de esta release comunitaria: enruta en caliente tanto adaptadores MLX como PEFT por petición mediante la sintaxis `"model": ":<lora>"`, con aislamiento estricto de la caché de prefijo KV entre adaptadores para no contaminar el contexto compartido. Los kernels NAX `tensor_ops::matmul2d` se activan automáticamente en chip M5 y degradan de forma limpia en Metal 3+.

No se han publicado en la información disponible datos sobre el entrenamiento del modelo base Muse-Glimmer 1.5 (tokens, composición del dataset, RLHF/DPO). Sí consta que el checkpoint base está cuantizado en INT4 con QAD y que el draft DFlash2 está cuantizado con QAT a INT4.

## Capacidades

- Generación de texto autoregresiva con el checkpoint Muse-Glimmer 1.5 30B en INT4 MLX-4bit.
- Decodificación especulativa DFlash2 nativa con verificación por el modelo objetivo y paridad greedy exacta, según la documentación del motor.
- Especulación MTP nativa como alternativa a DFlash2.
- Enrutado dinámico de múltiples LoRA por petición, aceptando adaptadores MLX y PEFT en el mismo servidor.
- Aislamiento de caché KV de prefijo entre adaptadores, de modo que alternar LoRA no invalida ni mezcla el contexto.
- Servidor HTTP con API compatible con OpenAI y Anthropic; la documentación muestra uso directo desde el SDK de Anthropic y desde Claude Code (`ANTHROPIC_BASE_URL`).
- Ahorro de memoria por residencia acotada de expertos: el motor declara hospedar un MoE de 95B-A7B en ~23 GiB de memoria unificada y con 0 B de swap.
- Modo solo texto: los adjuntos multimodales se normalizan a marcadores deterministas para preservar la caché de prefijo (no hay visión real).
- No se declara soporte de tool calling ni de agentes en la información proporcionada.

## Casos de uso

- Despliegue local de Muse-Glimmer 1.5 30B en Mac con Apple Silicon: `inferrax serve` sobre el checkpoint QAD INT4 con `--lora` para los adaptadores y `--cc 4`, sirviendo en `127.0.0.1:8082` sin instalar Python ni el runtime MLX.
- Especialización por tarea con un único modelo servido: cargar un LoRA de código (`coding=...`) y otro de revisión (`review=...`) y elegir entre ellos por petición con `"model": ":coding"` o `"model": ":review"`, aprovechando el aislamiento de prefijo KV para alternar sin recomputar contexto.
- Integración con Claude Code y clientes Anthropic en local: fijar `ANTHROPIC_BASE_URL=http://127.0.0.1:<puerto>` y una `ANTHROPIC_API_KEY` local para usar la API de Anthropic contra el modelo en el propio equipo, sin salida a la nube.
- Reducción de latencia en generación larga: combinar el checkpoint QAD INT4 con el draft QAT INT4 DFlash2 (ambos a 4 bits) para aprovechar la especulación verificada, que el motor documenta con paridad greedy exacta respecto al decode normal.
- Servidores multiusuario con perfil de memoria acotado: limitar la residencia de expertos con `--expert-cache-mib` y `--max-model-len` para mantener el pico de memoria por debajo del techo de GPU cableada del sistema (la documentación cita ~27 GiB en un M5 Pro de 36 GiB).
- Evaluación de adaptadores LoRA antes de publicar: servir simultáneamente versiones MLX y PEFT del mismo adaptador y comparar respuestas por petición, útil para validar que la conversión de formato no cambia el comportamiento.
- Prototipado de pipelines de CI sin GPU dedicada: exponer el endpoint local compatible con OpenAI y consumirlo desde scripts de validación o generación de documentación en máquinas de desarrollo Mac.
- Migración de prototipos de MLX a producción sin Python: cargar los mismos checkpoints y adaptadores MLX que se usaban en desarrollo, pero servidos por el binario Rust con API compatible.

## Benchmarks y rendimiento

El repositorio del motor publica comparativas propias, pero no hay mediciones específicas de este checkpoint Muse-Glimmer 1.5 30B en la información disponible. Los datos citados en la model card corresponden al motor y a otros modelos:

| Métrica del motor (según la model card) | Valor documentado |
|---|---|
| Pico de memoria física hospedando un MoE 95B-A7B | 23,19 GiB (2,27 GiB compartidos + 19,00 GiB de pool SLRU + 1,92 GiB de KV/GDP/arenas) |
| Comparativa frente a MLX de Apple en ese caso | 1,55× más rápido que MLX con toda la RAM cargada |
| Swap de macOS durante las ejecuciones | 0 B en todos los perfiles medidos |
| Precarga de expertos | 0 (carga perezosa; >50 % del checkpoint puede no salir del SSD) |
| Dispatch del router Metal | ~0,8 ms |
| Activación de expertos en el ejemplo 95B-A7B | 10 de 512 (1,95 %) |
| Throughput citado para Qwen4-35B-A3B con DFlash2 MXFP4 | 275 tok/s (paridad greedy exacta) |
| Hardware de la comparativa publicada | Apple M5 Max, GPU de 40 núcleos, 64 GiB, macOS 27.3, Metal 4.1, greedy, 128 tokens de salida |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) de Muse-Glimmer 1.5 30B en la información disponible.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon con macOS; los kernels Metal 4.1 NAX se activan en M5 y degradan a Metal 3+ sin fallo.
- VRAM/memoria unificada: no hay cifra oficial para Muse-Glimmer 1.5 30B INT4 en esta información; como referencia del motor, un MoE 95B-A7B (46,55 GiB en disco) se hospeda en ~23 GiB y, en el límite, desde 16,1 GiB con perfiles SLRU más restrictivos. Para un 30B INT4 se espera, en todo caso, muy por debajo del espacio ocupado por el checkpoint completo en disco.
- GPU recomendadas: probado en Apple M5 Max (GPU de 40 núcleos, 64 GiB). El ejemplo de servidor de MoE 95B asume un M5 Pro de 32–36 GiB. No se indica compatibilidad con M1/M2/M3/M4 más allá de la degradación a Metal 3+.
- Cabida en GPU de consumo: sí, únicamente en equipos Apple Silicon; no aplica a GPUs NVIDIA/AMD convencionales.
- Despliegue: binario único compilado con `cargo build --release --locked`; se sirve con `inferrax serve` y flags `--quant`, `--expert-cache-mib`, `--max-model-len`, `--lora`, `--draft`, `--draft-format`, `--cc` y `--port`. No se menciona soporte para vLLM, Ollama, llama.cpp ni TGI (el motor es explícitamente independiente de `llama.cpp` y del runtime MLX).
- Latencia y throughput: los documentos del motor reportan ~0,8 ms por dispatch del router Metal y 275 tok/s en Qwen4-35B-A3B con DFlash2 MXFP4 en M5 Max; no hay cifras de throughput de Muse-Glimmer 1.5 30B en la información disponible.
- Concurrencia: la documentación usa `--cc 4` (4 vías de concurrencia) en todos los ejemplos; el pico de memoria medido incluye las arenas de KV correspondientes.

## Comparativa con modelos similares

No hay datos suficientes de Muse-Glimmer 1.5 30B para comparar rendimiento frente a alternativas de su categoría. Comparativa a nivel de motor y disponibilidad:

| Aspecto | Inferrax (esta release, Muse-Glimmer 1.5 30B INT4 + MultiLoRA) | Apple MLX (runtime de referencia) | llama.cpp |
|---|---|---|---|
| Parametros del modelo servido | 30B, INT4 | Depende del checkpoint | Depende del checkpoint |
| Residencia de expertos MoE | Pool SLRU acotado con `--expert-cache-mib` | Carga/apunta el modelo completo | Carga parcial configurable |
| Pico de memoria citado por el autor | 23,19 GiB para un MoE 95B-A7B, 0 B de swap | 42,6 GiB para el mismo checkpoint | No disponible en esta información |
| Multi-LoRA por petición con aislamiento de KV | Sí (MLX y PEFT) | No disponible | No disponible en esta información |
| Decodificación especulativa | DFlash2 pre-cuantizado 4-bit y MTP nativo, verificados por el objetivo | No disponible | Compatible con drafts propios |
| Runtime | Rust + Metal 4.1, sin Python | Python | C/C++ |
| API compatible OpenAI/Anthropic | Sí | No disponible | Compatible OpenAI |
| Licencia | MIT | MIT | MIT |
| Rendimiento del modelo 30B | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo Apple Silicon y solo macOS; no hay ruta de ejecución para Linux, Windows ni GPUs NVIDIA/AMD.
- Motor solo de inferencia: no admite fine-tuning ni entrenamiento de adaptadores.
- Modo solo texto: los adjuntos multimodales se sustituyen por marcadores deterministas, por lo que no hay visión real pese a que el cliente envíe imágenes.
- No se documentan tool calling ni capacidades de agentes; cualquier uso en ese sentido depende del modelo base, cuyas capacidades no están detalladas en esta información.
- No se documentan idiomas soportados ni rendimiento multilingüe.
- No hay benchmarks del checkpoint Muse-Glimmer 1.5 30B publicados en esta información: no se puede acreditar su calidad frente al modelo sin cuantizar ni frente a alternativas.
- El repositorio declara un tamaño de 0,0 GB, 0 descargas y 0 likes, y fue creado y actualizado en el mismo minuto, lo que indica un artefacto de release recién publicado y sin validación externa acumulada.
- La model card mezcla mediciones y ejemplos referidos a otros modelos (Mistral 5 95B-A7B, Qwen4-35B-A3B); sus cifras de rendimiento y memoria no deben atribuirse automáticamente a Muse-Glimmer 1.5 30B.
- El ahorro de memoria depende de que el checkpoint tenga enrutado disperso real; si una sesión activa una fracción amplia de expertos, el pool SLRU provoca desalojo y relectura de SSD, con caída de throughput.
- La decodificación especulativa exige emparejar correctamente checkpoint base y draft; el motor se describe con paridad greedy exacta, pero el muestreo con temperatura no se detalla.
- Licencia MIT del motor y de la extensión: permite uso comercial y modificación, pero es responsabilidad del usuario verificar la licencia del checkpoint base y de los adaptadores LoRA que cargue.
- El soporte de las rutas `MxInt8` híbrido requiere macOS 27.2 o superior.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/Inferrax-Muse-MultiLoRA-Apple-Silicon
- Modelo base (QAD INT4 MLX-4bit): https://huggingface.co/MrKingLollipop/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Draft (QAT INT4 DFlash2 MLX-4bit): https://huggingface.co/MrKingLollipop/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Proyecto original del motor: https://github.com/erfanzar/inferrax
