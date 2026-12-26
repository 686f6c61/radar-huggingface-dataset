# litert-community/Qwen3-4B-Thinking-2507

## Resumen

Qwen3-4B-Thinking-2507 en formato LiteRT-LM es la conversion del modelo de razonamiento denso de 4.000 millones de parametros de Qwen (Alibaba) al formato de ejecucion on-device de Google, LiteRT-LM (el runtime sucesor de TensorFlow Lite). El artefacto lo publica la comunidad litert-community y permite ejecutar un modelo de razonamiento completo en telefonos Android, Raspberry Pi, CPUs de escritorio y GPUs Apple Silicon sin depender de la nube.

La relevancia del modelo reside en que opera exclusivamente en modo "thinking": genera una cadena de razonamiento delimitada por etiquetas think antes de la respuesta final, y lo hace con pesos cuantizados en int4 por bloques de 128 con embeddings INT8, reduciendo el artefacto a 2,48 GB. El runtime utiliza computo entero y una ventana de contexto de 4096 tokens en la cache KV.

Se distribuyen dos variantes del mismo peso: `model.litertlm`, destinada a CPU de escritorio, Raspberry Pi y GPU de moviles con 12 GB de RAM, y `model_long_prompt_fix.litertlm`, que corrige un fallo de copia de numeros largos y de repeticion en prompts superiores a unos 2048 tokens cuando se ejecuta sobre GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM, 36 capas) con modo de razonamiento obligatorio |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Thinking-2507) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (cache KV del artefacto LiteRT-LM) |
| Tipos de cuantizacion | Int4 por bloques de 128 (simetrica) con clipping optimo OCTAV; embeddings INT8 externalizados; computo entero |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, grafo TFLite + tokenizador + plantilla Jinja embebida) |

## Arquitectura y entrenamiento

El artefacto deriva de Qwen/Qwen3-4B-Thinking-2507, un transformer denso de 36 capas y aproximadamente 4.000 millones de parametros. El modelo original esta entrenado exclusivamente en modo de razonamiento: emite una cadena interna delimitada por etiquetas think antes de cada respuesta, sin modo de respuesta directa. La conversion a LiteRT-LM reutiliza el conversor existente de Qwen3 (`litert_torch`, antiguo `ai-edge-torch`) y el runtime LiteRT-LM.

La cuantizacion aplicada es int4 simetrica por bloques de 128 con clipping optimo OCTAV sobre los pesos, embeddings en INT8 en una seccion externalizada y ejecucion en aritmetica entera. El archivo resultante ocupa 2,48 GB e incluye el grafo TFLite, el tokenizador y la plantilla de chat Jinja. La version del 2026-10-07 de `Qwen3_4b_thinking_dynamic_wi4b32_afp32.litertlm` actualizo la plantilla para aceptar contenido de mensaje tanto como cadena como lista de partes tipadas, corrigiendo un error de plantilla en litert-lm 0.18.0 sin modificar pesos ni grafo. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto con razonamiento encadenado obligatorio (etiquetas think antes de la respuesta).
- Razonamiento matematico y de logica multi-paso, propio de la familia Qwen3-Thinking.
- Generacion de codigo y respuesta a preguntas tecnicas.
- Ejecucion local on-device sin conexion a red, sobre GPU movil, CPU de escritorio, Raspberry Pi y GPU de Apple Silicon.
- Copia fiel de numeros largos (hasta 48 digitos verificados en 9 prompts de 2300 a 3600 tokens con `model_long_prompt_fix.litertlm` sobre M4 Max).
- Ejecucion en navegador mediante WebGPU con el demo de LiteRT-LM.
- Soporte de chat multi-turno mediante plantilla Jinja embebida compatible con litert-lm 0.17.1 y 0.18.0.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling para este artefacto.

## Casos de uso

- Asistente de razonamiento offline en Android de gama alta: en un Galaxy S26 (12 GB) con GPU y LiteRT-LM el modelo decodifica a 18,1 tok/s con TTFT de 3,95 s, lo que permite resolver problemas de logica o matematicas sin enviar datos a la nube.
- Chat local en Raspberry Pi 5: con CPU y 4 hilos el modelo rinde 1,4 tok/s en decodificacion y 9 tok/s en prefill; suficiente para consultas breves en dispositivos embebidos sin conectividad.
- Prototipado en navegador: el demo Web chat de LiteRT-LM carga `model.litertlm` (2,48 GB) y ejecuta inferencia via WebGPU, util para evaluar el modelo sin instalar nada.
- Aplicaciones de escritorio en Mac con Apple Silicon: sobre un Mac Studio M4 Max el modelo alcanza 92,1 tok/s de decodificacion y 1100 tok/s de prefill con TTFT de 244 ms, adecuado para asistentes tecnicos locales con privacidad total.
- Generacion de codigo en entornos aislados: el modelo puede resolver tareas de programacion localmente en una maquina de desarrollo sin acceso a APIs externas, aprovechando el modo de razonamiento del modelo base Qwen3.
- Tutoria educativa en dispositivos economicos: con prompts cortos (por debajo de 2048 tokens) el artefacto `model.litertlm` funciona en CPU de escritorio y moviles con 12 GB, permitiendo explicaciones paso a paso sin coste de servidor.
- Procesamiento de documentos con numeros largos (facturas, identificadores, cuentas) si se usa `model_long_prompt_fix.litertlm`, que verificado en M4 Max copio correctamente un numero de 48 digitos en los 9 prompts de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos disponibles son mediciones de rendimiento en dispositivo:

| Medicion | Dispositivo / runtime | Resultado |
|---|---|---|
| Decode | Galaxy S26, GPU, LiteRT-LM prebuilt-adac974b | 18,1 tok/s |
| Prefill | Galaxy S26, GPU | 263 tok/s |
| TTFT | Galaxy S26, GPU | 3,95 s |
| Ops delegadas | Galaxy S26, GPU | 1707/1707 |
| Decode | Mac Studio M4 Max, GPU, LiteRT-LM 0.17.1 | 92,1 tok/s |
| Prefill | Mac Studio M4 Max, GPU | 1100 tok/s |
| TTFT | Mac Studio M4 Max, GPU | 244 ms |
| Decode | Galaxy S26, CPU | 7,3 tok/s |
| Prefill | Galaxy S26, CPU | 56 tok/s |
| TTFT | Galaxy S26, CPU | 18,95 s |
| Decode | Galaxy S26, GPU, variante dynamic-wi4b32-afp32, LiteRT-LM 0.16.0 | 11,2 tok/s |
| Prefill | Galaxy S26, GPU, variante dynamic-wi4b32-afp32 | 129 tok/s |
| TTFT | Galaxy S26, GPU, variante dynamic-wi4b32-afp32 | 1,65 s |
| Decode | Raspberry Pi 5, CPU 4 hilos, LiteRT-LM 0.16.1 | 1,4 tok/s |
| Prefill | Raspberry Pi 5, CPU 4 hilos | 9 tok/s |
| TTFT | Raspberry Pi 5, CPU 4 hilos | 29,40 s |
| Test de copia de 48 digitos | Mac Studio M4 Max, `model_long_prompt_fix.litertlm`, 9 prompts de ~2300-3600 tokens | 9/9 correctos (frente a 0/9 de `model.litertlm`) |
| Fidelidad de conversion | Galaxy S26, LiteRT 2.2.0, Android 16 | diferencia de 4e-7 frente al original PyTorch |

## Requisitos de hardware

- Artefacto de 2,48 GB; requiere al menos ~3-4 GB de RAM libre, y en moviles se recomienda hardware con 12 GB (Galaxy S26 verificado).
- Telefonos Android de 8 GB (pixel 8a, Arm Mali): no recomendado; una version anterior de `model.litertlm` agoto la memoria y reinicio el Pixel 8a, y con la variante GPU-composite de Qwen3-4B el sistema se quedo sin memoria libre antes de la primera respuesta.
- Raspberry Pi 5: funciona con LiteRT-LM 0.16.1 en CPU con 4 hilos a 1,4 tok/s de decode.
- Mac Apple Silicon: GPU recomendada, con 92,1 tok/s en Mac Studio M4 Max; requiere usar `model_long_prompt_fix.litertlm` si los prompts superan ~2048 tokens.
- Navegador: ejecucion via WebGPU con el demo oficial de LiteRT-LM.
- Runtime: LiteRT-LM (repositorio google-ai-edge/litert-lm), libreria `litert-lm` en Android; no se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput dependen del dispositivo: TTFT desde 244 ms (M4 Max GPU) hasta 29,40 s (Raspberry Pi 5 CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Ejecucion on-device |
|---|---|---|---|---|---|
| litert-community/Qwen3-4B-Thinking-2507 (este) | ~4B denso | 4096 (KV cache) | `.litertlm`, LiteRT-LM | Apache 2.0 | Si (movil, Pi, CPU, Apple GPU, WebGPU) |
| Qwen/Qwen3-4B-Thinking-2507 (base) | ~4B denso | No disponible en la informacion proporcionada | Safetensors (inferido por el modelo base, no confirmado) | Apache 2.0 | No sin conversion o cuantizacion |
| litert-community/Qwen3-4B (variante GPU-composite, revision a45912eb) | ~4B denso | No disponible | `.litertlm`, LiteRT-LM | Apache 2.0 | Si, problema de memoria en Pixel 8a verificado |
| Qwen3-4B-Thinking-2507 dynamic-wi4b32-afp32 (variante cuantizada alternativa) | ~4B denso | No disponible | `.litertlm`, LiteRT-LM | Apache 2.0 | Si, 11,2 tok/s en Galaxy S26 GPU |

## Limitaciones y advertencias

- `model.litertlm` presenta un fallo conocido: en GPU y con ajustes por defecto puede copiar mal numeros largos o entrar en repeticiones cuando el prompt (incluyendo plantilla de chat y turnos previos) supera ~2048 tokens, sin error visible; usar `model_long_prompt_fix.litertlm` en ese caso.
- La ventana de contexto del artefacto es de 4096 tokens, menor que la del modelo base Qwen3 (que se desconoce en la informacion proporcionada).
- No se han documentado los idiomas soportados en la informacion disponible; el modelo base Qwen3 tiene soporte multilingue, pero no esta verificado para este artefacto.
- El modelo fuerza el modo de razonamiento con etiquetas think, lo que aumenta la latencia frente a modelos en modo directo.
- Riesgo de alucinacion inherente a cualquier LLM de 4B, agravado por la cuantizacion int4.
- No hay soporte documentado de tool calling, function calling, vision ni audio en este artefacto.
- En moviles Android de 8 GB puede quedarse sin memoria o reiniciar el dispositivo; solo se ha verificado en Galaxy S26 con 12 GB.
- La variante `Qwen3_4b_thinking_dynamic_wi4b32_afp32.litertlm` tuvo un error de plantilla en litert-lm 0.18.0 que se corrigio el 2026-10-07 y se reemplazo de nuevo el 2026-10-30; verificar la revision del Hub antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3 debe verificarse contra su propia licencia (Apache 2.0 para Qwen3-4B segun la informacion proporcionada).

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/litert-community/Qwen3-4B-Thinking-2507
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Qwen3-4B-Thinking-2507
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha edge-compat Qwen3-4B-Thinking-2507: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen3-4b-thinking/CARD.md
- Ficha edge-compat variante dynamic-wi4b32-afp32: https://github.com/john-rocky/edge-compat/blob/main/cards/qwen3-4b-thinking-dynamic-wi4b32-afp32/CARD.md
- Medicion de fidelidad de conversion en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
