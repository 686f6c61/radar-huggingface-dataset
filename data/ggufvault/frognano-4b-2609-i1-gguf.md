# ggufvault/FrogNano-4B-2609-i1-GGUF

## Resumen

FrogNano-4B-2609-i1-GGUF es la version cuantizada en formato GGUF de la familia i1 (iMatrix) del modelo base `microsoft/FrogNano-4B-2609`, publicada por el usuario ggufvault. El paquete emplea cuantizacion no lineal `IQ4_XS` generada con llama.cpp y proteccion `Q8_0` en las tensores de salida y embedding, lo que permite ejecutar el modelo en equipos locales con requisitos de memoria reducidos respecto al checkpoint original.

El modelo base declara 4,66B parametros y utiliza la arquitectura `Qwen3_5ForConditionalGeneration`, lo que implica soporte de plantilla de chat ChatML (Qwen / Thinking-Ready) y de etiquetas think para razonamiento extendido. El repositorio ocupa 2,8 GB y esta pensado para su uso directo con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, ademas de ser compatible con transformers.

Es relevante ahora porque ofrece una alternativa ligera y de licencia permisiva (apache-2.0) para despliegues on-premise y entornos de desarrollo, con soporte documentado de tool calling y de calibracion multi-dominio (chat, codigo, CoT y matematicas) gracias al corpus `bartowski_v6`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer) |
| Parametros totales | 4.326.350.848 (~4,66B segun model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix) con proteccion Q8_0 en output/embedding; Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en el repo hermano ggufvault/FrogNano-4B-2609-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3_5 con 4,66B de parametros, parcheado sobre la clase `Qwen3_5ForConditionalGeneration` de transformers. La plantilla Jinja2 incrustada en el GGUF incluye soporte para contenido multimodal: referencias a imagen y video con tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), lo que indica que el base model contempla capacidades de vision, aunque la cuantizacion i1 se centra en texto y no detalla componentes de vision especificos.

El entrenamiento original no esta descrito en la informacion disponible (no se cifran tokens, composicion del dataset ni si hubo RLHF/DPO). La cuantizacion si documenta su corpus de calibracion: `bartowski_v6` (GGUFVault v6 Hybrid), que combina `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este mix busca preservar precision en chat multi-turno, tool calling, razonamiento matematico encadenado y codigo. El perfil de cuantizacion es `kaggle_27b_q8` con proteccion tensor a tensor, y la plantilla ChatML esta copiada del base model (7.756 caracteres, compatible con flag `--jinja`).

## Capacidades

- Generacion de texto conversacional con formato ChatML (system/user/assistant).
- Razonamiento con modo "thinking": la plantilla se declara Thinking-Ready y gestiona etiquetas think.
- Tool calling / function calling estructurado mediante bloques `<tool_call>` y `<function=...>` con parametros JSON.
- Soporte de agentes en multiples pasos por combinacion de tool calling y cadena de pensamiento.
- Capacidades de codigo: la calibracion incluye el dataset `python_code_instructions_18k_alpaca`.
- Razonamiento matematico: la calibracion incluye GSM8K.
- Plantilla multimodal con soporte textual para imagenes y videos (tokens `<|image_pad|>` y `<|video_pad|>`), aunque la madurez real de vision no se detalla.
- Compatibilidad con endpoints estilo OpenAI (tag `endpoints_compatible`).
- Multi-idioma: no disponible.

## Casos de uso

- Asistentes conversacionales locales con Ollama o LM Studio: el GGUF IQ4_XS en 2,8 GB cabe en GPUs consumer y permite ejecutar un chatbot privado sin salida a red.
- Agentes con tool calling en pipelines internos: el modelo emite llamadas estructuradas en `<tool_call>` y puede orquestar APIs internas, bases de datos o funciones de calculo.
- Generacion asistida de codigo en IDE local: la calibracion con instrucciones de Python permite completar y refactorizar codigo en entornos sin conexion.
- Resolucion de problemas matematicos paso a paso: el modo thinking y la calibracion GSM8K lo hacen util en tutoria educativa y validacion de expresiones.
- Automatizacion de atencion al cliente con plantilla ChatML y flujos de tool calling para consulta de pedidos y estado de cuentas (verificar calidad de tool calling con pruebas propias).
- Document Q&A local: integrado en Open WebUI o Jan, con el contexto que determine la arquitectura base (no disponible), puede usarse para resumir y responder sobre documentacion interna.
- Entorno de evaluacion y benchmarking: con etiqueta `eval-results`, el repo sirve para medir el impacto de cuantizacion IQ4_XS frente a Q4_K_M o Q8_0 en tareas reales.
- Prototipado de aplicaciones con endpoints estilo OpenAI: el tag `endpoints_compatible` permite conectar el modelo a frameworks de agentes existentes sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. El repo incluye etiqueta `eval-results` y calibracion sobre GSM8K y codigo, pero no se muestran cifras concretas en la model card.

| Benchmark | Este modelo | Referencia | Notas |
|---|---|---|---|
| MMLU | no disponible | no disponible | no disponible |
| HumanEval | no disponible | no disponible | no disponible |
| GSM8K | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6-3,2 GB con IQ4_XS y overhead de KV cache (depende de la longitud de contexto, no disponible en la model card).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para IQ4_XS; para cargas concurrentes o mayor contexto, A10/A100/H100 no son necesarias pero aceleran throughput.
- Cabe en GPU consumer: si, incluso en portatiles con GPU de 6-8 GB y en Apple Silicon via Metal con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; transformers para el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FrogNano-4B-2609-i1-GGUF (este) | ~4,66B | no disponible | apache-2.0 | Hugging Face (GGUF) | Cuantizacion iMatrix IQ4_XS |
| ggufvault/FrogNano-4B-2609-GGUF | ~4,66B | no disponible | apache-2.0 | Hugging Face (GGUF) | Cuantizaciones estaticas Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| microsoft/FrogNano-4B-2609 | ~4,66B | no disponible | apache-2.0 | Hugging Face (safetensors) | Modelo base sin cuantizar |
| Otros GGUF de ~4B (Qwen, Llama) | ~4B | no disponible | vars. | Hugging Face | Comparativa detallada no disponible |

## Limitaciones y advertencias

- La model card de esta cuantizacion no documenta la longitud de contexto; hay que consultar el base model o hacer pruebas empiricas antes de usarlo en tareas de contexto largo.
- Idiomas soportados no disponibles: no asumir buen rendimiento en castellano sin validar.
- La cuantizacion IQ4_XS introduce perdida de precision; para tareas sensibles (razonamiento numerico, tool calling critico) validar contra Q8_0 o el base model.
- Riesgo de alucinacion estandar en modelos de ~4B; en entornos de produccion conviene RAG y validacion de salidas.
- La plantilla admite imagenes y videos, pero no hay evidencia en el repo de que la parte de vision este correctamente cuantizada o calibrada; verificar antes de usarla en modo multimodal.
- La licencia apache-2.0 permite uso comercial, pero el base model y datasets de calibracion (OpenHermes, GSM8K, code_instructions) pueden tener sus propios terminos; revisar antes de distribuir derivados.
- La cuantizacion esta publicada por un tercero (ggufvault) no afiliado a Microsoft; verificar integridad y procedencia de los ficheros GGUF antes de desplegar en produccion.
- No se publican cifras de latencia ni throughput; estimaciones dependen fuertemente del backend y del hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/FrogNano-4B-2609-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Repo hermano con cuantizaciones K-quants: https://huggingface.co/ggufvault/FrogNano-4B-2609-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca: https://huggingface.co/datasets/ggufvault/brand-assets
