# changh95/Muse-Glimmer-1.5-Uncensored-p150

## Resumen

Muse-Glimmer-1.5-Uncensored-p150 es un paquete de despliegue para servir el modelo multimodal Muse-Glimmer-1.5-30B-Uncensored (derivado de la familia Muse-Glimmer-1.5-30B de Meta Superintelligence Labs) sobre una unica tarjeta Tenstorrent Blackhole p150. El modelo base es un transformer denso multimodal de 29.8B parametros con 52 capas y un codificador de vision ViT-G/14 de 50 capas, y la variante "Uncensored" aplica una ablacion de direccion de rechazo (rank-1, fuerza 1.1) sobre los 105 escritores del flujo residual, dejando intacto el codificador de vision.

El interes de este paquete no reside en el modelo en si, sino en el runtime: `tt-lab-muse-glimmer` v1.4 es un programa C++20 bare-metal con firmware RISC-V BRISC/TRISC embebido que se ejecuta directamente sobre Linux sin Python, PyTorch, tt-metal, Docker ni compilacion en tiempo de ejecucion. Soporta contexto nativo de 1.048.576 tokens, decodificacion especulativa DFlash-2, codificacion de video e imagen en dispositivo y decodificacion restringida por gramatica JSON Schema 2020-12.

Es relevante ahora porque demuestra inferencia de un modelo de 30B con contexto de 1M tokens sobre hardware no-GPU (acelerador Tenstorrent), lo que abre una via alternativa para despliegues on-premise con requisitos de soberania de datos y sin dependencia del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con codificador de vision ViT-G/14 (50 capas); 52 capas de lenguaje, 39 capas BF16 SWA-2048 + 13 capas BFP8 Global NoPE KV |
| Parametros totales | 29,8B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | BFP8 y BFP4 en dispositivo; FP32 para el LoRA rank-1; base BF16 en safetensors; GGUF del LoRA |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta a USAGE_POLICY.md de los repositorios upstream) |
| Formato de pesos | Safetensors BF16 (base), GGUF (LoRA rank-1 FP32 de 8,22 MiB), imagenes de pesos en dispositivo generadas localmente |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29.8B parametros con 52 capas en el decodificador de lenguaje y un codificador de vision ViT-G/14 de 50 capas. La atencion combina 39 capas con ventana deslizante (SWA) de 2048 tokens en BF16 y 13 capas globales NoPE (sin codificacion posicional) en BFP8, configuracion que permite alcanzar el contexto nativo de 1M tokens. El modelo original pertenece a Meta Superintelligence Labs y no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La variante Uncensored de AtomicChat aplica una ablacion rank-1 de la direccion de rechazo en la fila residual 32 (profundidad 0.6) sobre los 105 escritores del flujo residual (`token_embd`, `self_attn.o_proj` y `mlp.down_proj` en las 52 capas) con fuerza 1.1, sin tocar el codificador de vision. Segun la model card, esto elimina los rechazos tanto en esfuerzo de razonamiento `low` como `xhigh`, con una divergencia KL de 0.0077 frente al BF16 original y una mejora de MMLU de 89.80% a 90.60%. El paquete evita la doble cuantizacion cargando el LoRA FP32 exacto y fusionandolo al vuelo sobre los safetensors BF16 durante el empaquetado en tiras BFP8/BFP4.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (`reasoning_effort`: `low` a `xhigh`).
- Comprension de imagen mediante el codificador ViT-G/14 en dispositivo (TTFT de 1.238 ms en una fotografia de calle de 640x480).
- Comprension de video nativa: 2.997 ms de TTFT en un MP4 H.264 de 6 segundos y 12 fotogramas a 480x270, con decodificacion via `ffmpeg` y soporte de GIF animado y listas de fotogramas en C++20 puro.
- Tool calling / function calling y uso en agentes con razonamiento multi-paso.
- Decodificacion restringida por gramatica JSON Schema 2020-12.
- Decodificacion especulativa DFlash-2 en dispositivo con `block_size = 16` y paridad greedy bit a bit 64/64; hasta 73,1 tok/s en codigo y 69,1 tok/s en matematicas.
- Procesamiento por lotes continuo (`--batch --max-batch 8`, hasta 16) con paridad greedy exacta 8/8 en `c = 4`.
- Cache de prefijo en dispositivo y host con aceleracion de 16,3x a 25,0x en seguimientos en caliente a 9,7K tokens.
- Modo de razonamiento con etiquetas think.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de seguridad ofensiva on-premise: el modelo responde a solicitudes que el original rechaza, lo que permite escenarios de red-team y analisis de vulnerabilidades sin depender de servicios en la nube.
- Investigacion de fronteras de rechazo: la ablacion rank-1 documentada permite estudiar como varian las tasas de rechazo segun `reasoning_effort` (`low` frente a `xhigh`) con una divergencia KL controlada de 0.0077.
- Analisis de documentos largos: el contexto nativo de 1M tokens y la cache de prefijo con aceleracion de 16x a 25x permiten procesar corpus extensos y hacer preguntas de seguimiento sobre el mismo documento sin reprocesar.
- Asistencia de programacion en produccion: con tool calling y decodificacion especulativa DFlash-2 a 73,1 tok/s en codigo, puede integrarse en pipelines de CI/CD para revision y generacion de parches.
- Percepcion multimodal en borde: el codificador ViT-G/14 en dispositivo procesa imagenes y video H.264 sin GPU, adecuado para despliegues en entornos con requisitos de privacidad donde las imagenes no pueden salir de la instalacion.
- Generacion estructurada de datos: la decodificacion restringida por JSON Schema 2020-12 garantiza salidas validas en extraccion de entidades y rellenado de formularios.
- Servicio multi-usuario con batching continuo: el perfil `--batch --max-batch 8` ofrece 112,1-123,0 tok/s agregados y 18,9-21,2 tok/s por usuario en `c = 8`, apto para equipos internos pequenos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MMLU (Uncensored) | 90,60% |
| MMLU (base original) | 89,80% |
| Divergencia KL frente a BF16 original | 0,0077 |
| Prefill Engine v2 (`pf2:2048`) | 1.051-1.083 tok/s en frio por HTTP a 9,7K |
| Decodificacion especulativa DFlash-2 (codigo) | Hasta 73,1 tok/s |
| Decodificacion especulativa DFlash-2 (matematicas) | Hasta 69,1 tok/s |
| Batching continuo (`c = 8`) | 112,1-123,0 tok/s end-to-end; 18,9-21,2 tok/s por usuario |
| TTFT imagen (640x480) | 1.238 ms |
| TTFT video (6 s, 12 fotogramas, 480x270 H.264) | 2.997 ms |
| Aceleracion de cache de prefijo (9,7K) | 16,3x-25,0x |

No se han publicado resultados de benchmarks estandar adicionales (HumanEval, GSM8K, MMMU) en la informacion disponible.

## Requisitos de hardware

- Acelerador: una tarjeta Tenstorrent Blackhole p150 con los 120 tiles Tensix utilizables y el driver tt-kmd 2.10 o superior.
- Memoria host: minimo 16 GB, recomendado 32 GB; RSS del servidor tras arranque de aproximadamente 166 MiB, mas hasta 6 GiB de instantaneas de cache de prefijo en host.
- Hugepages: una hugepage libre de 1 GiB por servidor (`/sys/kernel/mm/hugepages/hugepages-1048576kB/free_hugepages` >= 1), usada como buffer DMA.
- Disco: checkpoint base upstream de 59,6 GB, LoRA de 8,22 MiB y modelo borrador assistant de 5,54 GB (desactivable con `--no-dflash`).
- Sistema: Linux x86-64 con AVX2 y glibc 2.35 o superior (Ubuntu 22.04 o posterior).
- No cabe en GPU de consumo: el despliegue es especifico para Tenstorrent p150, no para CUDA.
- Opciones de despliegue: binario precompilado `bin/tt-lab-muse-glimmer` con `install.sh`/`run.sh`, o mediante `tt-model` (`tt-model pull` / `serve` / `check` / `stop`); compatible con clientes OpenAI y Anthropic.
- Tiempo de preparacion: la fusion y conversion inicial de pesos en CPU tarda 2,4-3,8 minutos, es determinista, reanudable y no requiere calibracion.
- Latencia y throughput: segun los valores de la tabla de benchmarks anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-p150 | 29,8B denso | 1.048.576 | Apache-2.0 | Tenstorrent Blackhole p150 |
| Muse-Glimmer-1.5-30B (base Meta) | 29,8B denso | 1.048.576 | Apache-2.0 | GPU / Tenstorrent |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 29,8B denso | No disponible | Apache-2.0 | CPU/GPU via GGUF |
| Muse-Glimmer-1.5-30B-assistant (DFlash-2) | No disponible | No disponible | Apache-2.0 | Modelo borrador para decodificacion especulativa |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de la direccion de rechazo elimina negativas del modelo original y puede producir respuestas a solicitudes sensibles, incluida seguridad ofensiva y temas delicados; la responsabilidad de despliegue recae en el operador.
- Es un port de terceros no afiliado ni respaldado por Meta ni por AtomicChat.
- La licencia Apache-2.0 esta sujeta al `USAGE_POLICY.md` de los repositorios upstream.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Dependencia estricta de hardware Tenstorrent Blackhole p150, driver tt-kmd 2.10+ y Linux x86-64 con AVX2 y glibc 2.35+; no es portable a GPU.
- Requiere una hugepage de 1 GiB reservada; `run.sh` se niega a arrancar sin ella.
- El modelo borrador DFlash-2 anade 5,54 GB de descarga y puede desactivarse con `--no-dflash`, con perdida de la aceleracion especulativa.
- El modelo no incluye datos de evaluacion de sesgos en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/Muse-Glimmer-1.5-Uncensored-p150
- Modelo base cuantizado: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Runtime de gestion: https://github.com/tenstorrent/tt-model-manager
