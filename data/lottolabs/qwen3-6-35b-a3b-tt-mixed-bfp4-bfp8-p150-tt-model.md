# Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model

## Resumen
Este paquete es una distribucion optimizada de Qwen3.6-35B-A3B, un modelo de lenguaje MoE hibrido de 35.000 millones de parametros totales y 3.000 millones activos, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Lottolabs publica esta variante cuantizada especificamente para aceleradores Tenstorrent Blackhole P150, con los expertos enrutados y compartidos en GPTQ BFP4 y las proyecciones densas y la LM head en BFP8.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un empaquetado de despliegue para hardware no-GPU: un runtime tt-metal con decodificacion trazada, kernels fusionados, decodificacion especulativa MTP-1 sin perdida, muestreo exacto en dispositivo y cache de prefijos exacta. El modelo base soporta 262.144 tokens de contexto nativo y arquitectura hibrida de 40 capas que combina Gated DeltaNet de atencion lineal con atencion completa con compuertas.

El paquete expone un servidor compatible con la API OpenAI de vLLM en el puerto 20000, orientado a un unico usuario (una secuencia) en perfiles `single` y `single-no-mtp`. La licencia es Apache-2.0 y el repo ocupa 3,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas con Gated DeltaNet (atencion lineal) y atencion completa con compuertas; 256 expertos con experto compartido; una cabeza MTP |
| Parametros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GPTQ BFP4 (expertos enrutados y compartidos) y BFP8 (proyecciones densas y LM head) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos del paquete Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150 (commit 1654e54e); repo de 3,3 GB; cache HF de unos 22 GB para `checkpoint/` |
| Hardware objetivo | Tenstorrent Blackhole P150 |
| Perfiles de servicio | `single` (max_num_seqs 1, max_model_len 262144, MTP-1) y `single-no-mtp` (sin especulacion) |
| API | OpenAI-compatible (chat completions, completions, /v1/models) en puerto 20000 |

## Arquitectura y entrenamiento
El modelo base Qwen3.6-35B-A3B es un MoE hibrido de 40 capas que alterna Gated DeltaNet (atencion lineal) con atencion completa con compuertas, mas un bloque MoE de 256 expertos con un experto compartido. Incorpora una cabeza MTP (multi-token prediction) que en este paquete se usa para decodificacion especulativa MTP-1 sin perdida, tanto en modo greedy como con muestreo. El contexto nativo es de 262.144 tokens.

Esta variante de Lottolabs no reentrena el modelo: cuantiza los expertos a GPTQ BFP4 y las proyecciones densas y la LM head a BFP8 para ejecutarse en Tenstorrent Blackhole P150 mediante un runtime tt-metal personalizado con decodificacion trazada, kernels fusionados de decodificacion, muestreo exacto en dispositivo y cache de prefijos exacta. El empaquetado se realiza con tt-model-manager 0.1.0 (manifest schema 5.1). La fuente de los cambios esta en los repositorios de LottoLottoLotto (tt-model-bundles, tt-metal, vllm y tt-model-plugins, rama `lottolabs/qwen3.6-35b-a3b-p150`).

## Capacidades
- Generacion de texto en modo chat y completions mediante API OpenAI.
- Razonamiento con salida separada: el texto de pensamiento llega en `reasoning` (o `reasoning_content` en vLLM anterior a 0.11.1), aparte de `content`; se puede desactivar por peticion con `"chat_template_kwargs": {"enable_thinking": false}`.
- Tool calling habilitado con parser `qwen3_coder`: las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Contexto largo de hasta 262.144 tokens con cache de prefijos exacta.
- Decodificacion especulativa MTP-1 sin perdida (greedy y muestreada).
- Muestreo en dispositivo con semantica de vLLM: temperatura, top-k, top-p, min-p y penalizaciones de presencia, frecuencia y repeticion.
- Solo texto: las imagenes y el video se rechazan explicitamente.
- Modo de una sola secuencia (un usuario); el modo batcheado de 2 a 16 usuarios es un paquete separado.

## Casos de uso
- Chat de un unico usuario con contexto muy largo: el perfil `single` admite hasta 262.144 tokens con cache de prefijos exacta, adecuado para analisis de documentos extensos o sesiones de trabajo sobre un mismo corpus sin recargar el prefijo.
- Razonamiento asistido con trazas separadas: el parser `qwen3` separa el pensamiento del contenido final, lo que permite registrar o auditar el razonamiento sin mezclarlo con la respuesta al usuario.
- Agentes y tool calling en un servidor local: el parser `qwen3_coder` devuelve `tool_calls` estructurados, de modo que un orquestador puede encadenar llamadas a herramientas sobre la API OpenAI en `127.0.0.1:20000`.
- Evaluacion de modelos sobre hardware Tenstorrent: util para equipos que quieren medir calidad y latencia de un MoE de 35B en P150 frente a una ejecucion BF16 en CPU, con las metricas de PPL y acuerdo top-1 ya publicadas.
- Servicio de inferencia air-gapped o en entornos sin GPU: al ejecutarse sobre Blackhole P150 con Docker y tt-cli, permite desplegar un endpoint OpenAI en infraestructura Tenstorrent.
- Generacion de codigo con verificacion de calidad: el modelo base rinde en corpus de codigo (PPL 1,973 en la version TT frente a 1,881 en BF16) y soporta tool calling, apto para asistentes de codigo en un puesto de trabajo individual.
- Prototipado de decodificacion especulativa: el perfil `single` con MTP-1 y el perfil `single-no-mtp` permiten comparar latencia y throughput con y sin especulacion en el mismo hardware.

## Benchmarks y rendimiento
Calidad con teacher-forcing en P150 frente a una ejecucion BF16 en CPU del checkpoint original (58.509 tokens evaluados):

| Corpus | PPL BF16 → TT | ΔPPL | Acuerdo top-1 | KL medio |
|---|---|---|---|---|
| chat | 2,641 → 2,663 | +0,82% | 0,935 | 0,023 |
| code | 1,881 → 1,973 | +4,88% | 0,932 | 0,099 |
| all | 2,481 → 2,599 | +4,78% | 0,918 | 0,075 |

GSM8K (primeros 100 problemas, thinking off, greedy): 87/100 en P150 frente a 90/100 en CPU BF16.

Rendimiento de servicio (perfil `single`, ISL 128, OSL 512, concurrencia 1, N=3):

| Perfil | ISL | OSL | Concurrencia | N | TTFT (ms) | Prefill tok/s/u | Decode tok/s/u | E2EL (s) |
|---|---|---|---|---|---|---|---|---|
| single | 128 | 512 | 1 | 3 | 230 | 557 | 138 | no disponible |

## Requisitos de hardware
- Hardware obligatorio: Tenstorrent Blackhole P150 (no es un modelo para GPU NVIDIA ni AMD).
- Cache en Hugging Face: unos 22 GB para `checkpoint/`; en el primer arranque se generan unos 25 GB adicionales de caches de pesos convertidos y kernels (el primer arranque tarda unos 15 minutos; los siguientes reutilizan las caches).
- RAM de host: 64 GB o mas recomendados; el pico de carga ronda los 50 GB.
- Software: Docker, Tenstorrent CLI (`uv tool install tenstorrent`) o `tt-model serve`; el servidor escucha en el puerto 20000 o el siguiente libre.
- Despliegue: `tt serve Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model`; perfiles `single` (por defecto) y `single-no-mtp` seleccionables con `--profile`.
- Throughput medido: 557 tok/s/u de prefill y 138 tok/s/u de decode con ISL 128, OSL 512 y concurrencia 1; TTFT de 230 ms.
- No cabe en GPU de consumo: el formato y el runtime son especificos de Tenstorrent Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model | 35B totales / 3B activos | 262.144 | Tenstorrent P150 | Apache-2.0 | Paquete de servicio para un usuario con MTP-1 |
| Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model | 35B totales / 3B activos | 262.144 | Tenstorrent P150 | Apache-2.0 | Mismo modelo base, modo batcheado de 2 a 16 usuarios |
| Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150 | 35B totales / 3B activos | 262.144 | Tenstorrent P150 | Apache-2.0 | Pesos de la release (commit 1654e54e), sin el contenedor de servicio |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | 262.144 | no disponible | Apache-2.0 | Modelo base original de Alibaba Cloud |

## Limitaciones y advertencias
- Es un paquete comunitario de Lottolabs, no una release oficial de Qwen ni de Tenstorrent; el soporte depende de los repositorios de terceros citados.
- Solo texto: las imagenes y el video se rechazan en la API.
- Modo de una sola secuencia (`max_num_seqs` 1); para 2 a 16 usuarios hay que usar el paquete batcheado separado.
- El perfil `single` con MTP-1 rechaza `min_p`, `logit_bias` y `min_tokens > 1`; para esas opciones hay que usar `single-no-mtp`.
- No se debe sobrescribir `--max-model-len`; hay que elegir un perfil.
- La cuantizacion introduce degradacion medible: +4,88% de PPL en codigo y 3 puntos menos en GSM8K (87/100 frente a 90/100) respecto al BF16 original.
- El primer arranque requiere compilar kernels (unos 15 minutos) y unos 25 GB extra de cache ademas de los 22 GB de pesos.
- El pico de carga de unos 50 GB de RAM de host exige 64 GB o mas recomendados.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3.6-35B-A3B.
- Riesgo de alucinacion y sesgos del modelo base: no se han publicado analisis especificos en la informacion disponible.
- Idiomas soportados: no disponible en la informacion proporcionada.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces
- Paquete en Hugging Face: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Pesos de la release: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150
- Paquete batcheado: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Manifest de bundles: https://github.com/LottoLottoLotto/tt-model-bundles
- Rama de tt-metal: https://github.com/LottoLottoLotto/tt-metal/tree/lottolabs/qwen3.6-35b-a3b-p150
- Rama de vLLM: https://github.com/LottoLottoLotto/vllm/tree/lottolabs/qwen3.6-35b-a3b-p150
- Rama de tt-model-plugins: https://github.com/LottoLottoLotto/tt-model-plugins/tree/lottolabs/qwen3.6-35b-a3b-p150
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
