# DrackonKnight/Qwen4-35B-A3B-Hourglass-15G-GGUF

## Resumen

Qwen4-35B-A3B-Hourglass-15G-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, publicado por el autor independiente Kenneth B. Lanham III (DrackonKnight) a partir del checkpoint `unsloth/Qwen4-35B-A3B-GGUF` en formato `UD-Q6_K_XL` (7,41 BPW). El modelo base pertenece a la familia Qwen4 de Alibaba y la ficha se centra en la variante Hourglass-C de 15,50 GB (2,3616 BPW), disenada para caber en equipos con 16 GB de RAM.

La innovacion principal es una asignacion de precision no uniforme guiada por un perfilado de energia de activacion con matriz de importancia (632 entradas de imatrix): las capas MoE con picos de activacion extremos (L22, L26, L39) reciben mas bits, mientras que el "cuello frio" intermedio (L04-L21) se comprime hasta `iq1_m`/`iq2_xxs`. La tabla de embeddings dispersos por capa (`per_layer_token_embd.weight`, 20,48B parametros, `ncols=128`) se comprime con `GGML_TYPE_Q2_0` (5,36 GB frente a 10,73 GB en `IQ4_NL`), lo que reduce el cuerpo activo de 41 capas a 10,14 GB.

Es relevante porque demuestra que un MoE de 35B puede ejecutarse en hardware de consumo (16 GB de RAM + GPU de 4 GB) manteniendo comportamiento estable en pruebas de razonamiento, codigo y bucles agenticos, con un aumento del 36% en velocidad de decodificacion respecto a la variante hibrida de 22,32 GB. Requiere una build reciente de `llama.cpp` (b13435+) con soporte para `GGML_TYPE_Q2_0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa y componentes SSM/hibridos (41 capas activas + capa MTP `blk.40`) |
| Parametros totales | 35B (aproximado segun nombre del modelo); tabla `per_layer_token_embd.weight` de 20,48B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 16.384 tokens en la configuracion recomendada (`-c 16384`, KV cache `q8_0`) |
| Tipos de cuantizacion | Precision mixta: `Q8_0`, `Q6_K`, `Q5_K`, `IQ4_NL`, `Q4_K`, `iq3_xxs`, `iq2_s`, `iq2_xs`, `iq2_xxs`, `iq1_m`, `q2_0` (GGML_TYPE_Q2_0, enum 42) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (912 tensores, 16.653.530.528 bytes / 15,50 GB / 2,3616 BPW) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros totales y 3B activos, con una mezcla de capas de atencion completa (10 capas segun la model card), componentes de tipo SSM (`ssm_out`, `ssm_beta_alpha`), conexiones hiper-residuales (`hc_*_up`, `hc_*_down_inject`) y una capa de decodificacion especulativa MTP (`blk.40`, cabecera `nextn`). La cuantizacion Hourglass-C aplica una regla de 553 tipos sobre la precision de cada tensor, derivada del perfilado de energia de activacion sobre 40 capas MoE: identifica tres "super-picos" (L22 con `down=771.0`, L39 con `341.4`, L26 con `230.9`, entre 20x y 250x mas calientes que el cuello intermedio) y les asigna mayor precision, mientras comprime agresivamente las capas de baja activacion.

Los datos de entrenamiento del modelo base no estan disponibles en la informacion proporcionada. La cuantizacion se realizo en una sola pasada desde `UD-Q6_K_XL` (7,41 BPW) con 632 entradas de imatrix y cero avisos de fallback. La cabecera MTP de borrador se mantiene en `Q4_K` para preservar una tasa de aceptacion de borrador especulativo del 55,44% con `--spec-type draft-mtp --spec-draft-n-max 3`.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking (etiquetas think), con trazas de razonamiento que se cierran correctamente con `max_tokens >= 2048`.
- Generacion y ejecucion de codigo: la model card reporta pruebas de codigo ejecutable, regex, comandos `awk`/bash y flags CLI con 0 caracteres alterados en cuantizacion de 2 bits.
- Matematicas y logica: supera pruebas de red-team de matematicas, logica, JSON y sistemas (7/7).
- Soporte de tool calling y bucles agenticos: 10/10 en un bucle JSON de 10 turnos con 2 recuperaciones de error y restricciones negativas.
- Razonamiento de estado de largo alcance: 2/2 en pruebas de 8.003 y 13.497 tokens con 5 mutaciones y anulacion de politica.
- Decodificacion especulativa MTP integrada (capa `blk.40` en `Q4_K`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente local en portatil de 16 GB de RAM: el modelo cabe en el limite de working set de Windows (~10,1 GB) con `-ot per_layer_token_embd=CPU,token_embd.weight=CPU`, permitiendo ejecutar un MoE de 35B sin GPU dedicada grande.
- Generacion de codigo en local con GPU de 4 GB: con `-ngl 99 -cmoe` y la tabla dispersa en CPU, se obtienen 26,73 tok/s de media y 32,37 tok/s de pico en una RTX 3050 Ti, suficiente para autocompletado y refactorizacion interactiva.
- Agentes con tool calling en produccion ligera: el bucle agentico JSON de 10 turnos con recuperacion de errores (10/10, 0 violaciones) lo hace apto para orquestacion de herramientas en entornos con recursos limitados.
- Razonamiento matematico y logico con modo thinking: configurando `max_tokens >= 2048` y `temperature = 0.15-0.2`, se obtienen trazas limpias para problemas de calculo multi-paso, como calculo de posiciones FEN de ajedrez.
- Procesamiento de documentos largos (hasta 16K tokens): las pruebas de estado de largo alcance (8.003 y 13.497 tokens) respaldan tareas de resumen y seguimiento de instrucciones sobre contextos extensos.
- Servidor de inferencia con `llama-server`: la configuracion recomendada con `--moe-cache-mib 1152`, `--moe-cache-cpu-share 0.40` y KV cache `q8_0` permite servir peticiones concurrentes con metricas Prometheus (`--metrics`).
- Generacion larga estable: la prueba de 1.283 palabras / 8.922 caracteres con `temp=0.7, top_p=0.95` pasa sin deriva CJK ni bucles de repeticion, adecuada para redaccion asistida.

## Benchmarks y rendimiento

| Metric / Release Gate | Baseline 22,32 GB Hybrid | Hourglass-C-15G (15,50 GB) |
|---|---:|---:|
| Tamano total del fichero | 22,32 GB | 15,50 GB (-6,82 GB) |
| Cuerpo activo de 41 capas | 11,58 GB | 10,14 GB (~8,4 GB RAM host) |
| Velocidad de decodificacion media / pico | 19,6 tok/s | 26,73 / 32,37 tok/s (+36%) |
| Aceptacion de borrador MTP | 53,6% | 55,44% |
| Fallos de pagina NVMe por token | 2.857 | 373,3 (7,65x menor) |
| Core red-team (matematicas, codigo ejecutable, logica, JSON, honestidad, sistemas) | baseline | 7/7 (100%) |
| Gate 2 - estado de largo alcance (8.003 y 13.497 tokens) | - | 2/2 (100%) |
| Gate 3 - bucle agentico JSON de 10 turnos | - | 10/10 (100%, 0 violaciones) |
| Gate 4 - eficiencia y terminacion de etiquetas think (`max_tokens=4096`) | - | 4/4 cierres limpios (444-784 tok) |
| Gate 5A - precision literal PLE 2 bits (SHA-256 64 chars, regex, awk bash, 3 flags CLI) | - | 100% (0 flips, 0 deriva CJK) |
| Gate 5B - estabilidad en generacion larga (1.283 palabras / 8.922 chars) | - | PASS |
| Gate 6 - auditoria de metadatos GGUF v3 y plantilla Jinja2 | - | PASS (912 tensores, 0 rutas filtradas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4 GB de VRAM es suficiente para el cuerpo activo con offload parcial; la tabla dispersa `per_layer_token_embd.weight` (5,36 GB) debe permanecer en CPU con `-ot per_layer_token_embd=CPU,token_embd.weight=CPU`.
- RAM: minimo 16 GB (objetivo de diseno); el cuerpo activo ocupa ~8,4 GB de RAM host tras el offload a GPU.
- GPU recomendadas: RTX 3050 Ti 4 GB (verificado en la model card); GPUs con 8-24 GB (RTX 4060/4090, A100, H100) permiten offload completo del cuerpo activo.
- Opciones de despliegue: `llama.cpp` (build b13435+ obligatoria por `GGML_TYPE_Q2_0`, enum 42), `llama-server` con la configuracion recomendada. Ollama y LM Studio fallaran si su build subyacente de `llama.cpp` no soporta `GGML_TYPE_Q2_0`.
- Latencia y throughput: 26,73 tok/s de media y 32,37 tok/s de pico en 16 GB RAM / RTX 3050 Ti 4 GB con decodificacion especulativa MTP; 373,3 fallos de pagina NVMe por token.
- Parametros de lanzamiento clave: `-ngl 99 -cmoe -ot per_layer_token_embd=CPU,token_embd.weight=CPU --load-mode dio --lazy-mode on --moe-cache-mib 1152 --moe-cache-cpu-share 0.40 --spec-type draft-mtp --spec-draft-n-max 3 -fa on -c 16384 -ctk q8_0 -ctv q8_0 -b 512 -ub 256 --jinja`.
- Muestreo recomendado: `temperature = 0.6` (general) o `0.15-0.2` (codigo/matematicas), `top_p = 0.90-0.95`, `top_k = 20`, `min_p = 0.01`, `presence_penalty = 0.2`, `repeat_penalty = 1.08`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hourglass-C-15G | 35B totales / 3B activos | 16K (config. recomendada) | 26,73 tok/s en RTX 3050 Ti 4 GB; 7/7 red-team | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-Hourglass baseline (22,32 GB) | 35B totales / 3B activos | no disponible | 19,6 tok/s; 53,6% aceptacion MTP | Apache 2.0 | GGUF en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q6_K_XL, 7,41 BPW) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos comparativos frente a otros modelos de la misma categoria (por ejemplo, otros MoE de ~30-40B con ~3B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad: requiere `llama.cpp` b13435+ con soporte para `GGML_TYPE_Q2_0` (enum 42); builds antiguas de `llama.cpp`, Ollama o LM Studio fallaran al cargar con error de tipo de tensor no soportado.
- Obligatoriedad de `-ot`: en GPUs de 4-8 GB de VRAM es imprescindible pasar `-ot per_layer_token_embd=CPU,token_embd.weight=CPU` para evitar thrashing en NVMe.
- Cuantizacion agresiva: las capas L04-L21, L24-L25 y L27-L30 se comprimen a `iq1_m`/`iq2_xxs`, lo que puede degradar tareas que dependan de esas capas intermedias; la model card solo reporta pruebas internas, no benchmarks estandar.
- Modo thinking: con etiquetas think activadas en tareas de razonamiento profundo, es necesario `max_tokens >= 2048` (o 4096) para que la traza se cierre antes de la respuesta final.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las pruebas de honestidad pasan (7/7) pero son internas.
- Idiomas soportados: no disponibles; la prueba de generacion larga verifica ausencia de deriva CJK, pero no se documenta cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones de campo de uso, pero el modelo base hereda las condiciones de Qwen4 y el autor no documenta terminos adicionales.
- Reputacion del repositorio: 0 descargas y 0 likes en el momento de la consulta; es una cuantizacion de autor independiente sin validacion externa.
- Fecha de creacion: 2026-12-23, lo que indica un modelo muy reciente sin ecosistema de terceros consolidado.

## Enlaces

- Hugging Face: https://huggingface.co/DrackonKnight/Qwen4-35B-A3B-Hourglass-15G-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio `llama.cpp` (build b13435+): https://github.com/ggml-org/llama.cpp
