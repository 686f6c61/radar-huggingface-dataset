# loom-fun-staging/Qwen4-35B-A3B-UD-Q6_K_XL-loom

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha concreta no es el modelo original, sino un paquete de despliegue en formato Loom generado por el usuario `loom-fun-staging` a partir del checkpoint GGUF de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`, cuantizacion UD-Q6_K_XL). El paquete incluye programas `.loom` y una tarjeta `model.json` para servir el modelo con `loom-serve` sobre hardware AMD, en concreto un Ryzen AI Max+ 395 "Strix Halo".

El modelo resuelve el problema de ejecutar un MoE de 35B parametros totales con vision sobre un SoC AMD con memoria unificada, empleando decodificacion especulativa mediante MTP (multi-token prediction) y un preset de contexto largo de hasta 1.048.576 tokens. La relevancia actual radica en que demuestra que un modelo de este tamano puede servirse a velocidades competitivas (hasta 83,4 tok/s en decodificacion greedy a 2k de contexto) frente a llama.cpp ROCm en el mismo hardware.

Es importante distinguir entre el modelo base (Qwen4-35B-A3B, de Qwen) y este artefacto (el paquete Loom de despliegue). Los datos de arquitectura y entrenamiento del modelo original no se detallan en la informacion proporcionada; aqui se documentan las caracteristicas del paquete y las del checkpoint GGUF subyacente segun los tags y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) transformer con vision; inferida de la nomenclatura A3B y del pipeline image-text-to-text |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens con el preset `chat-1m` |
| Tipos de cuantizacion | UD-Q6_K_XL (GGUF); MTP en Q8_0 para drafting |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint dividido en 2 shards) mas paquete `.loom` y `model.json` |

## Arquitectura y entrenamiento

El checkpoint subyacente es un MoE con 35B parametros totales y aproximadamente 3B activos por token, con capacidad de vision (pipeline image-text-to-text). La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; estos datos corresponden al modelo original Qwen4-35B-A3B y no se incluyen en la informacion disponible.

La innovacion tecnica de este paquete es el motor de serving Loom sobre AMD ROCm, que incorpora decodificacion especulativa mediante MTP (multi-token prediction) con un modelo draft `mtp-Qwen4-35B-A3B-Q8_0.gguf` y profundidad de draft 2. La tasa de aceptacion de tokens drafted medida es del 71 % en un stream y del 66 % en 4 streams. El paquete ofrece dos presets: `chat` (pool de memoria fijo) y `chat-1m` (pool elastico, hasta 1.048.576 tokens por peticion). El motor usa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), lo que consume CPU mientras hay trabajo en vuelo.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text): entrada de imagenes junto a prompts de texto.
- Modo thinking opcional, desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Decodificacion especulativa integrada con MTP para acelerar la generacion.
- Contexto largo: hasta 1.048.576 tokens por peticion con el preset `chat-1m`.
- Serving multi-stream: hasta 4 peticiones paralelas con decodificacion agregada.
- Compatibilidad con API compatible OpenAI (`/v1/chat/completions`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con el preset `chat-1m` el modelo procesa peticiones de hasta 1.048.576 tokens; una peticion de 1.048.488 tokens se completo en 854 s, lo que lo hace adecuado para resumir o consultar corpus muy largos en una sola pasada.
- Asistente conversacional local sobre hardware AMD: el paquete esta optimizado para Strix Halo con `loom-serve`, permitiendo desplegar un MoE de 35B en un SoC de memoria unificada sin GPU dedicada.
- Procesamiento de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning, respuesta a preguntas sobre imagenes o extraccion de informacion de capturas.
- Serving multi-usuario ligero: con 4 streams y 154,7 tok/s agregados en muestreo recomendado, puede atender a varios usuarios concurrentes en un unico nodo.
- Evaluacion comparativa de motores de inferencia: sirve como referencia para medir Loom frente a llama.cpp ROCm en el mismo GGUF y hardware.
- Prototipado de aplicaciones con contexto masivo: util para pipelines de retrieval aumentado donde se quiere evitar trocear documentos, gracias al preset de contexto de 1M.
- Integracion en entornos con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks existentes sin cambios de codigo.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm b1397 y Gufo:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, muestreo recomendado | 69,5 | +46 % | 87 % |
| Decode tok/s, prompt corto, greedy | 76,2 | +57 % | 86 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 67,5 | +59 % | 81 % |
| Decode tok/s, contexto 2k, greedy | 83,4 | +89 % | 79 % |
| Decode tok/s, contexto 32k, muestreo recomendado | 71,9 | no disponible | 84 % |
| Decode tok/s, contexto 32k, greedy | 80,9 | +112 % | 84 % |
| Prefill tok/s, documento 1k | 2533,6 | +196 % | 34 % |
| Prefill tok/s, documento 2k | 2872,5 | +208 % | 39 % |
| Prefill tok/s, documento 8k | 3083,9 | +215 % | 45 % |
| Prefill tok/s, documento 16k | 2824,0 | +206 % | 46 % |
| Prefill tok/s, documento 32k | 2698,1 | +227 % | 52 % |
| 4 streams, decode agregado, muestreo recomendado | 154,7 | +69 % | 42 % |
| 4 streams, decode agregado, greedy | 159,9 | +54 % | 42 % |
| Tokens drafted aceptados (especulativa) | 71 % | n/a | n/a |

Ademas, con el preset `chat-1m` se midieron 76,5 tok/s de decode, 79,3 tok/s a 32k de contexto y 158,5 tok/s con 4 streams.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son exclusivamente de rendimiento de inferencia.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" (SoC con memoria unificada), limite de potencia de 85 W.
- VRAM estimada: no disponible de forma explicita; el preset `chat-1m` reserva hasta 100.000.000.000 bytes (100 GB) de memoria con `--memory_bytes` y pool elastico.
- GPU recomendadas: AMD con soporte ROCm; el paquete esta validado en Strix Halo (amdgpu). Compatibilidad con NVIDIA no disponible en la informacion.
- Cabe en GPU consumer: si, en el SoC Strix Halo con memoria unificada; no se confirma para GPU consumer discretas.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). El GGUF subyacente es compatible con llama.cpp ROCm.
- Latencia y throughput: decode de 69,5 a 83,4 tok/s segun contexto y muestreo; prefill de 2533,6 a 3083,9 tok/s; 4 streams hasta 159,9 tok/s agregados; una peticion de 1.048.488 tokens en 854 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Motor / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete Loom) | 35B totales / 3B activos | 1.048.576 tokens | Loom / GGUF | MIT | Hugging Face (loom-fun-staging) |
| Qwen4-35B-A3B via llama.cpp ROCm | 35B totales / 3B activos | Configurable | llama.cpp / GGUF | MIT | Hugging Face (unsloth) |
| Qwen4-35B-A3B via Gufo | 35B totales / 3B activos | no disponible | Gufo / GGUF | MIT | no disponible |

La comparativa se limita a distintos motores de inferencia sobre el mismo checkpoint, ya que la informacion disponible no incluye otros modelos de la misma categoria con datos verificables. En rendimiento, Loom supera a llama.cpp ROCm entre un 46 % y un 227 % segun la metrica, y a Gufo entre un 2 % y un 55 % en las filas donde se reporta.

## Limitaciones y advertencias

- Los datos de calidad del modelo (benchmarks academicos, sesgos, alucinacion) no se proporcionan; no se pueden evaluar desde esta ficha.
- El paquete esta validado unicamente en hardware AMD Strix Halo a 85 W; el rendimiento en otras GPU o configuraciones puede diferir.
- El preset `chat-1m` reserva hasta 100 GB de memoria; en configuraciones con menos memoria unificada no sera viable.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo de GPU en vuelo, lo que puede afectar a otros procesos del sistema.
- Las mediciones comparativas con llama.cpp se tomaron en jobs distintos y en fechas diferentes (llama.cpp el 2026-12-06, Loom el 2026-12-07); no es una comparacion estrictamente controlada en todos los casos.
- El paquete es un artefacto de despliegue de terceros (`loom-fun-staging`), no el modelo oficial de Qwen; la licencia MIT aplica al paquete, y la del modelo original debe verificarse en su repositorio.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- El modelo base esta en cuantizacion Q6_K_XL, con la perdida de precision inherente frente a los pesos originales.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-fun-staging/Qwen4-35B-A3B-UD-Q6_K_XL-loom
- Checkpoint GGUF base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de referencia Loom (rendimiento): https://github.com/loom-fun/loom-skills/actions/runs/47724691973
- Run de referencia llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/47683490344
