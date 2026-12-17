# Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model

## Resumen

Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model es un paquete de inferencia (no un modelo entrenado desde cero) que adapta el modelo híbrido MoE Qwen3.6-35B-A3B de Qwen (Alibaba Cloud) para ejecutarse en hardware Tenstorrent Blackhole p150. Se distribuye como contenedor de modelo con plugin de vLLM y runtime tt-metal propio, con pesos cuantizados en formato mixto: expertos enrutados y compartidos en GPTQ BFP4 y proyecciones densas más LM head en BFP8.

El modelo base tiene 35.000 millones de parámetros totales con 3.000 millones activos por token, arquitectura híbrida de 40 capas que combina Gated DeltaNet (atención lineal) con atención completa con compuerta, y un MoE de 256 expertos con experto compartido. Su contexto nativo es de 262.144 tokens. Este paquete concreto ofrece decodificación en lote trazada para entre 2 y 16 secuencias concurrentes, prefill por chunks de 2.048 tokens, argmax greedy en dispositivo y caché de prefijos exacta, todo servido a través de la API OpenAI de vLLM.

Es relevante porque demuestra la portabilidad de un MoE de gran contexto a aceleradores no-GPU (Tenstorrent) manteniendo compatibilidad con la API OpenAI, lo que permite evaluar despliegues alternativos a NVIDIA en cargas de chat, razonamiento y tool calling multiusuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas de Gated DeltaNet (atención lineal) y atención completa con compuerta; MoE de 256 expertos con experto compartido |
| Parametros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens (pool KV compartido de 262.144 tokens) |
| Tipos de cuantizacion | Mixta: GPTQ BFP4 en expertos enrutados y compartidos; BFP8 en proyecciones densas y LM head |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor tt-model con checkpoint y caches de pesos convertidos y kernels; no disponible el formato exacto (safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un MoE híbrido de 40 capas que alterna Gated DeltaNet (atención lineal con estado recurrente) y atención completa con compuerta, con 256 expertos enrutados más un experto compartido y 3B parámetros activos por token. Esta combinación reduce el coste de atención en contextos largos (hasta 262.144 tokens) frente a un transformer denso equivalente. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

Este paquete de Lottolabs no entrena el modelo: cuantiza los pesos del release Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150 (commit 1654e54e, release x6-revert-20261202) a BFP4/BFP8 para Blackhole y los sirve mediante un runtime tt-metal personalizado (rama lottolabs/qwen3.6-35b-a3b-batched-p150) integrado como plugin de vLLM. Las innovaciones de despliegue incluyen decodificación en lote trazada para 2–16 secuencias, prefill por chunks de 2.048 tokens, argmax greedy ejecutado en dispositivo, caché de prefijos exacta y modo no especulativo (el modo MTP-1 de una sola secuencia es un paquete separado). El paquete se empaqueta con tt-model-manager 0.1.0 (esquema de manifiesto 5.1).

## Capacidades

- Generación de texto en modo chat y completado a través de la API OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`).
- Razonamiento con salida separada mediante el parser `qwen3`: el texto de pensamiento (etiquetas think) llega en el campo `reasoning` (`reasoning_content` en vLLM anterior a 0.11.1), separado de `content`.
- Tool calling / function calling con parser `qwen3_coder`: las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Desactivación del modo pensamiento por petición con `chat_template_kwargs: {"enable_thinking": false}`.
- Contexto largo de hasta 262.144 tokens por petición dentro de un pool KV compartido.
- Concurrencia de 2 a 16 secuencias mediante perfiles `batched-2`, `batched-4`, `batched-8` y `batched-16`.
- Decodificación greedy determinista con argmax en dispositivo; muestreo aleatorio, penalizaciones, logprobs y salida estructurada se ejecutan en la ruta host de vLLM.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no soportados (las imágenes y el vídeo se rechazan; el servicio es solo texto).

## Casos de uso

- Chat multiusuario en una sola tarjeta P150: con el perfil `batched-16` se atienden hasta 16 conversaciones concurrentes con 262.144 tokens de contexto compartido, adecuado para equipos internos o demos de asistente.
- Asistente de razonamiento con trazas separadas: el parser `qwen3` devuelve el razonamiento en `reasoning`, lo que permite auditar la cadena de pensamiento sin mezclarla con la respuesta final en aplicaciones de soporte técnico.
- Agentes con tool calling: el parser `qwen3_coder` devuelve `tool_calls` estructurados, lo que permite integrar el modelo en pipelines de agentes que invocan APIs, bases de datos o herramientas internas.
- Análisis de documentos largos: el contexto de 262.144 tokens y la caché de prefijos exacta permiten reutilizar el prefill de contratos, informes o repositorios entre peticiones del mismo usuario.
- Evaluación de hardware alternativo: sirve para medir rendimiento real de un MoE de 35B en Tenstorrent Blackhole frente a GPU NVIDIA usando la misma API OpenAI.
- Generación de código asistida en entornos con restricciones de proveedor: al exponer una API compatible con OpenAI, se puede conectar a clientes existentes (IDE, CLI, frameworks de agentes) sin cambios de código.
- Servicio de completado por lotes: el perfil `batched-8` o `batched-4` reduce el número de slots para acelerar la decodificación por usuario en cargas con menos concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección "Expected performance" con evaluación teacher-forced en P150, pero el contenido está truncado y no incluye cifras.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole p150 (no se ejecuta en GPU NVIDIA ni en CPU).
- Caché de Hugging Face: unos 22 GB para `checkpoint/` más unos 25 GB para cachés de pesos convertidos y kernels generadas en el primer arranque (el primer arranque tarda unos 15 minutos; los siguientes reutilizan las cachés).
- RAM de host: 64 GB o más recomendados; el pico de carga del modelo ronda los 50 GB.
- Software: Docker, Tenstorrent CLI (`uv tool install tenstorrent`) o `tt-model` directamente; tt-model-manager 0.1.0.
- Despliegue: `tt serve Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model` o `tt-model serve`; servidor OpenAI en el puerto 20000 (o el siguiente libre).
- Perfiles de servicio: `batched-16` (por defecto), `batched-8`, `batched-4`, `batched-2`, todos con contexto de 262.144 tokens y pool KV compartido de 262.144 tokens.
- Latencia y throughput: no disponibles en la información proporcionada. La model card recomienda elegir el perfil con menos slots que cubra la concurrencia necesaria, ya que menos slots decodifican más rápido por usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model | 35B totales / 3B activos | 262.144 | Tenstorrent p150 | apache-2.0 | HF (0 descargas, 0 likes) |
| Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model | 35B totales / 3B activos | 262.144 | Tenstorrent p150 | apache-2.0 | HF; modo MTP-1 de una sola secuencia |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262.144 | GPU (formato original) | apache-2.0 | HF |

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Blackhole p150: no es ejecutable en GPU NVIDIA, AMD ni CPU.
- Paquete comunitario de Lottolabs, no una publicación oficial de Qwen ni de Tenstorrent; el soporte y la estabilidad dependen del repositorio de terceros.
- El primer arranque requiere compilar kernels (varios minutos, aproximadamente 15 minutos en total) y unos 47 GB de disco entre checkpoint y cachés.
- Solo texto: imágenes y vídeo se rechazan explícitamente.
- El modo por defecto no es especulativo; el modo MTP-1 de una sola secuencia está en un paquete separado, por lo que no se combina con el lote de 16 secuencias.
- La decodificación greedy se ejecuta en dispositivo, pero muestreo aleatorio, penalizaciones, logprobs y salida estructurada pasan por la ruta host de vLLM, con posible sobrecoste.
- No se deben sobrescribir `--max-num-seqs` ni `--max-model-len`: la model card indica seleccionar el perfil adecuado.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe sin verificación.
- No hay benchmarks publicados en la información disponible; el rendimiento real debe medirse en el propio hardware.
- Riesgo de alucinación y sesgos del modelo base no evaluados en esta ficha por falta de datos.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y los componentes de terceros deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-batched-tt-model
- Pesos del release: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150
- Paquete MTP-1: https://huggingface.co/Lottolabs/Qwen3.6-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Manifiesto de bundles: https://github.com/LottoLottoLotto/tt-model-bundles
- tt-metal (rama batched): https://github.com/LottoLottoLotto/tt-metal/tree/lottolabs/qwen3.6-35b-a3b-batched-p150
- vLLM (rama batched): https://github.com/LottoLottoLotto/vllm/tree/lottolabs/qwen3.6-35b-a3b-batched-p150
- tt-model-plugins: https://github.com/LottoLottoLotto/tt-model-plugins/tree/lottolabs/qwen3.6-35b-a3b-batched-p150
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
