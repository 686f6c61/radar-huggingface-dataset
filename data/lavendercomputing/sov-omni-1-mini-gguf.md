# lavendercomputing/SOV-Omni-1-Mini-GGUF

## Resumen

SOV-Omni-1-Mini es un modelo de voz nativo desarrollado por Salesforce que acepta audio y texto como entrada y devuelve texto o llamadas a herramientas. La arquitectura combina un codificador Whisper large-v3-turbo, un proyector SwiGLU con frame-stacking 8x y un decodificador Gemma 4 de 31B de parametros afinado por Salesforce. No genera voz: su salida es exclusivamente textual o en forma de tool calls.

Esta ficha corresponde a la distribucion GGUF publicada por lavendercomputing, que convierte los pesos BF16 originales a cuantizaciones de distintos niveles para su uso con llama.cpp. El modelo esta orientado a agentes de voz y conversaciones con contexto de audio, con soporte de razonamiento opcional y tool calling en formato Gemma 4.

Su relevancia radica en que permite desplegar un agente de voz completamente local con cuantizaciones que van desde IQ1 hasta Q4_K_XL, aunque el soporte de audio en llama.cpp requiere aplicar un parche especifico incluido en el repositorio. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Whisper large-v3-turbo + proyector SwiGLU 8x frame-stacking + decodificador Gemma 4 31B (transformer denso) |
| Parametros totales | 30.697.345.596 (segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (valor de ejemplo en la configuracion de llama-server de la model card) |
| Tipos de cuantizacion | UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL; mmproj en F16 y Q8_0 |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (decoder y mmproj separados) |

## Arquitectura y entrenamiento

El modelo sigue un esquema audio-text-to-text: un codificador Whisper large-v3-turbo procesa ventanas de audio de 30 segundos y un proyector SwiGLU con frame-stacking 8x reduce la secuencia de embeddings antes de pasarla al decodificador. El decodificador es un Gemma 4 31B IT con el fine-tune de Salesforce fusionado en los pesos; la arquitectura, el tokenizador y la plantilla de chat son los estandar de Gemma 4 31B IT, pero los pesos no son los de Google.

Un detalle tecnico importante: el procesador de Salesforce ejecuta Whisper sobre ventanas completas de 30 segundos pero pasa al decodificador solo `ceil(samples / 2560)` embeddings por ventana, mientras que llama.cpp estandar pasa siempre 188. Por eso el repositorio incluye `llama.cpp-sov-omni-audio.patch`, que lee `clip.audio.whisper.pad_to_chunk` del mmproj y reproduce el preprocesamiento de referencia, ademas de corregir el frame-stacking para strides que no son potencias de dos. El parche se aplica contra llama.cpp en el commit `e0c4891`.

Las cuantizaciones se generaron desde una conversion F16 de los pesos BF16 de Salesforce usando la imatrix de Unsloth (`imatrix_unsloth.gguf` de `unsloth/gemma-4-31B-it-GGUF`, 141 chunks x 5120 tokens), calculada sobre Gemma 4 31B IT estandar y no sobre SOV. Los tiers UD-IQ2_XXS hasta UD-Q4_K_XL copian tensor por tensor los tipos del archivo equivalente de Unsloth (833 tensores con los mismos nombres y formas); los tiers UD-IQ1_S, UD-IQ1_M, UD-IQ2_XS, UD-IQ2_S y UD-IQ3_S usan preset estandar con la imatrix de Unsloth. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Entrada de audio y texto con salida de texto (audio-text-to-text).
- Tool calling en formato Gemma 4, parseado por la ruta `--jinja` de llama-server.
- Modo de razonamiento opcional: por defecto el modelo razona antes de responder; se desactiva con `"chat_template_kwargs": {"enable_thinking": false}`.
- Uso como agente de voz con conversaciones multi-turno y contexto de audio.
- Extraccion de informacion desde audio, como correos deletreados o transcripciones.
- Generacion de texto y llamadas a herramientas a partir de contexto textual.
- No genera voz: la salida es exclusivamente texto o tool calls.
- Solo ingles.

## Casos de uso

- Agentes de voz para atencion al cliente: el modelo recibe audio del usuario y contexto textual, y puede responder o invocar herramientas como consultas de pedidos. Es adecuado porque integra codificador de audio y decodificador con tool calling en un unico pipeline, y la model card valida llamadas como `lookup_order` a partir de audio y texto.
- Automatizacion de recepcion telefonica o IVR: transcripcion de audio de 30 segundos por ventana, extraccion de datos (por ejemplo correos deletreados) y generacion de respuestas estructuradas. La validacion del autor muestra extraccion correcta de un correo deletreado desde audio.
- Asistentes locales con privacidad: despliegue en llama.cpp con cuantizaciones Q4_K_M o inferiores sobre GPU consumer o servidores con V100, sin enviar audio a la nube.
- Pipelines de agentes con razonamiento controlado: activar o desactivar el modo thinking por peticion para equilibrar latencia y calidad en tareas de varios pasos.
- Procesamiento de audio en lote para extraccion de entidades: transcripcion y llamadas a funciones sobre grabaciones de 30 segundos, con decodificacion greedy (`temperature: 0`) para reproducibilidad.
- Integracion en entornos de desarrollo con llama-server: exposicion de una API compatible con OpenAI usando partes `input_audio` en formato WAV mono a 16 kHz, lo que facilita conectar clientes existentes.
- Evaluacion y prototipado de agentes de voz en investigacion: comparar cuantizaciones (F16, Q8_0, Q4_K_M, IQ4_XS) con metricas KL frente a la referencia de Salesforce.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye una validacion de fidelidad de cuantizacion con logits teacher-forced frente a la referencia BF16 de Salesforce (KL medio en nats):

| Decoder | Text KL | Text top-1 | Audio KL | Audio top-1 |
|---|---:|---:|---:|---:|
| F16 | 0.0000025 | 12/12 | 0.00287 | 8/8 |
| Q8_0 | 0.00082 | 12/12 | 0.00210 | 8/8 |
| Q4_K_M | 0.0209 | 12/12 | 0.0177 | 7/8 |
| IQ4_XS | 0.0366 | 11/12 | 0.0232 | 8/8 |

El codificador de audio (mmproj F16) alcanzo una similitud coseno de 0.9999997 en embeddings proyectados frente a la referencia FP32 de Salesforce sobre el clip `three_turns.wav` (126 embeddings), incluido el cruce de la frontera de ventana de 30 segundos. Con Q4_K_M + mmproj F16 en dos Tesla V100 (`-sm layer -ts 1,1 -ngl all`), llama-server produjo la transcripcion correcta, extrajo un correo deletreado desde audio e hizo llamadas a herramientas correctas desde texto y audio a unos 10,8 tokens/s. El autor advierte que son fixtures pequenos y no un benchmark; los tiers con receta de Unsloth no se evaluaron por separado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 56,0 GB y los pesos completos son 30.697.345.596 parametros. Con cuantizaciones Q4 el decodificador cabe en torno a 18-20 GB segun el tier, mas el mmproj F16; con IQ1/IQ2 baja sustancialmente, aunque el autor advierte que los tiers IQ1 pierden calidad notable en un modelo denso de 31B.
- GPU recomendadas: la model card valida dos Tesla V100 (SM70) con reparto por capas (`-sm layer -ts 1,1`). No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- GPU consumer: no se confirma en la informacion disponible; el tamano de un modelo denso de 31B con cuantizacion Q4 sugiere que encaja en GPUs de 24 GB solo con tiers bajos o reparto entre varias GPUs.
- Opciones de despliegue: llama.cpp con el parche `llama.cpp-sov-omni-audio.patch` para audio (texto funciona con llama.cpp estandar), compilado con `-DGGML_CUDA=ON` para NVIDIA. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: aproximadamente 10,8 tokens/s con Q4_K_M + F16 mmproj en dos V100; no hay mas datos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencias del mismo linaje o categoria:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SOV-Omni-1-Mini (GGUF) | 30.697.345.596 | 8192 (ejemplo de configuracion) | Apache 2.0 | GGUF en Hugging Face |
| SOV-Omni-1-Mini (original Salesforce) | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face (BF16) |
| Gemma 4 31B IT | 31B (familia) | no disponible | no disponible | GGUF en Unsloth |
| Whisper large-v3-turbo | no disponible | ventanas de 30 s | no disponible | Hugging Face |

La comparativa de rendimiento frente a alternativas no esta disponible.

## Limitaciones y advertencias

- Solo ingles; no se garantiza soporte de otros idiomas.
- No genera voz: solo texto y tool calls.
- El soporte de audio en llama.cpp requiere aplicar el parche incluido contra el commit `e0c4891`; sin el, los resultados de audio difieren de la referencia de Salesforce.
- La imatrix usada para cuantizar se calculo sobre Gemma 4 31B IT estandar, no sobre SOV, por lo que puede no representar optimamente la distribucion del fine-tune.
- Los tiers IQ1 pierden calidad sustancial en un modelo denso de 31B, segun el propio autor.
- La cabeza de enrutamiento de razonamiento de Salesforce no esta incluida; `enable_thinking` debe configurarse por peticion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se recomienda decodificacion greedy (`temperature: 0`) para uso agente.
- La validacion se hizo con fixtures pequenos, no con benchmarks; los tiers con receta de Unsloth no se evaluaron por separado.
- Licencia Apache 2.0: permite uso comercial, pero los pesos derivan de Gemma 4 31B IT, cuyos terminos originales no se detallan en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lavendercomputing/SOV-Omni-1-Mini-GGUF
- Modelo base: https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini
- Repositorio de llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/e0c4891475aa1cf0d8e6cf25dab2df468d429bff
- Imatrix y receta de referencia: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Repositorio de referencia de tiers: https://huggingface.co/lavendercomputing/Qwen4-35B-A3B-abliterated-GGUF
