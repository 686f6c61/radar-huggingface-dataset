# litert-community/VibeThinker-3B

## Resumen

VibeThinker-3B (LiteRT-LM) es una versión cuantizada y convertida al formato `.litertlm` del modelo WeiboAI/VibeThinker-3B, un modelo denso de 3.000 millones de parámetros especializado en razonamiento matemático, publicado en Hugging Face por la organización litert-community. Esta ficha no corresponde al modelo original, sino a su empaquetado para ejecución en dispositivos edge con LiteRT-LM, el runtime on-device de Google (sucesor de TensorFlow Lite).

El modelo original es un modelo de razonamiento basado en la arquitectura Qwen2ForCausalLM con 36 capas, que resuelve problemas mediante cadenas de razonamiento inline (chain-of-thought) y finaliza sus respuestas con la respuesta entre `\boxed{}`. Destaca especialmente en aritmética y problemas matemáticos verbales, con un rendimiento medido de 30/30 en una muestra de 30 preguntas de GSM8K en el nuevo archivo cuantizado.

Su relevancia actual radica en la eficiencia del despliegue: con una cuantización int4 por bloques de 32 y un tamaño de archivo de unos 2 GB, puede ejecutarse en navegadores vía WebGPU (con una demo de chat web oficial), en móviles Android y en portátiles y sobremesas Apple Silicon, con velocidades de decodificación de hasta 125,6 tokens por segundo en un Mac Studio M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer denso, 36 capas) |
| Parametros totales | ~3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE; es un modelo denso) |
| Longitud de contexto | 4096 tokens (KV cache en el empaquetado LiteRT-LM) |
| Tipos de cuantizacion | int4 simétrico por bloques de 32 con clipping óptimo OCTAV; embeddings INT8 (sección externalizada); activaciones fp16 (por defecto) o fp32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM), derivado de safetensors del modelo base WeiboAI/VibeThinker-3B |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura estándar Qwen2ForCausalLM, un transformer decoder-only denso (no MoE) de 36 capas, lo que permite que funcione directamente con los conversores y runtimes existentes de LiteRT sin modificaciones de arquitectura. La conversión a LiteRT-LM se realizó con `litert_torch.convert` sin alterar el modelo; la fidelidad de la conversión se verificó con una desviación máxima de 4e-7 frente al original.

Sobre el empaquetado cuantizado: los pesos están cuantizados a int4 simétrico por bloques de 32 con clipping óptimo (técnica OCTAV), los embeddings están en INT8 en una sección externalizada, y el cómputo es entero. El archivo pesa 2.059.236.272 bytes (unos 2,06 GB). En octubre de 2026 se aplicó una reescritura del grafo GPU que fusionó las escrituras del KV cache en un composite `odml.cache_update` y las operaciones de atención en `odml.runtime_bmm`, además de añadir una firma de prefill de 16 tokens (`prefill_16`) que reduce el TTFT de 16 tokens de 0,107 s a 0,035 s en GPU. El modelo base (WeiboAI/VibeThinker-3B) es un modelo de razonamiento entrenado para matemáticas; los detalles concretos de su dataset de entrenamiento, número de tokens y uso de RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto con razonamiento paso a paso (chain-of-thought inline) y respuesta final delimitada con `\boxed{}`.
- Resolución de problemas matemáticos: aritmética y problemas matemáticos verbales (word problems), con 30/30 aciertos en una muestra de 30 preguntas de GSM8K (máximo 2048 tokens, decodificación greedy).
- Razonamiento general tipo "reasoning model": requiere límites de generación altos (se recomienda `max_tokens` ≥ 2048) porque genera el razonamiento completo antes de la respuesta.
- Pipeline de text-generation estándar, compatible con el runtime LiteRT-LM en Android, iOS/macOS, Raspberry Pi 5 y navegadores con WebGPU.
- No hay información disponible sobre tool calling, capacidades de agentes, visión, audio ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Resolución de problemas matemáticos en dispositivos móviles: el modelo puede ejecutarse completamente offline en un teléfono Android o iPhone, resolviendo ejercicios de aritmética y problemas verbales sin conexión a servidores, ideal para apps educativas con privacidad garantizada.
- Demostraciones interactivas en navegador: la demo web oficial de LiteRT-LM carga el archivo de 2,06 GB y lo ejecuta con WebGPU, lo que permite integrar un asistente matemático directamente en una página web sin backend.
- Asistentes educativos offline: dado su enfoque en razonamiento paso a paso, es adecuado para tutoriales que muestren el desarrollo de un problema, no solo el resultado final.
- Inferencia edge en hardware limitado: con 7,6 tokens/s de decodificación en un Pixel 8a por GPU, es viable para aplicaciones ligeras en móviles de gama media.
- Prototipado rápido de razonamiento on-device: el formato `.litertlm` y el runtime LiteRT-LM permiten integrarlo en apps Android con la dependencia `com.google.ai.edge.litert:litert` sin infraestructura de servidor.
- Estaciones de trabajo Apple Silicon: en un Mac Studio M4 Max alcanza 125,6 tokens/s por GPU, suficiente para herramientas de productividad locales con respuestas matemáticas casi instantáneas (TTFT de 35 ms con prefill de 16 tokens).

## Benchmarks y rendimiento

Datos medidos sobre el archivo cuantizado (2026-10-06), Mac Studio M4 Max, GPU (WebGPU sobre Metal, activaciones fp16), decodificación greedy, máximo 2048 tokens:

| Benchmark / medida | Archivo anterior | Archivo nuevo |
|---|---:|---:|
| GSM8K, 30 preguntas | 29/30 | 30/30 |
| 8 preguntas (respuestas finales correctas) | 8/8 | 8/8 |
| Prefill (256 tokens) | 1376 tok/s | 1459 tok/s |
| Decode (256 tokens) | 92,0 tok/s | 125,6 tok/s |
| TTFT (prefill de 16 tokens) | 0,107 s | 0,035 s |

Medidas por backend en el archivo nuevo (Mac Studio M4 Max):

| Backend | Prefill (256) | Decode | TTFT (16 tokens) | Init |
|---|---:|---:|---:|---:|
| GPU (WebGPU sobre Metal) | 1459 tok/s | 125,6 tok/s | 0,035 s | 2,8 s |
| CPU (XNNPACK) | 139 tok/s | 29,8 tok/s | 0,526 s | 2,7 s |

Medidas en dispositivos móviles (archivo anterior): Galaxy S26 (GPU): 25,2 tok/s decode, 388 tok/s prefill, TTFT 2,68 s; Pixel 8a (GPU): 7,6 tok/s decode, 13 tok/s prefill, TTFT 1,48 s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo base en la información disponible.

## Requisitos de hardware

- El archivo `model.litertlm` pesa unos 2,06 GB, por lo que cabe en la memoria de prácticamente cualquier smartphone moderno y en cualquier GPU consumer con 4 GB de VRAM o más.
- Móviles: verificado en Galaxy S26 (25,2 tok/s decode por GPU) y Pixel 8a (7,6 tok/s decode por GPU); también hay medidas en iPhone 17 Pro y Raspberry Pi 5 (valores concretos no incluidos en la información disponible).
- Escritorio/portátil: Mac Studio M4 Max alcanza 125,6 tok/s decode por GPU (WebGPU sobre Metal) y 29,8 tok/s por CPU (XNNPACK).
- Navegador: ejecutable con WebGPU mediante la demo web oficial de LiteRT-LM (descarga de 2,06 GB).
- Despliegue: runtime LiteRT-LM (CLI `benchmark`, apps Android vía `com.google.ai.edge.litert:litert`, demo web). No hay información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI para este empaquetado concreto; el modelo base WeiboAI/VibeThinker-3B en formato original sí sería compatible con los runtimes habituales de Qwen2.
- No es un modelo MoE y no requiere GPUs de datacenter (A100/H100) para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| VibeThinker-3B (LiteRT-LM) | 3B (denso) | 4096 (KV cache) | int4 block-32 + OCTAV | MIT | Razonamiento matemático on-device |
| Qwen2.5-3B-Instruct | 3B (denso) | 32768 | múltiples (GGUF, etc.) | Qwen (uso comercial restringido en algunos casos) | General, chat, código |
| Phi-3-mini-4k-instruct | 3,8B (denso) | 4096 | múltiples | MIT | General, razonamiento ligero |

Nota: la comparativa es orientativa; los datos de los modelos alternativos corresponden a conocimiento general y no a la información proporcionada en esta ficha. La ventaja diferencial de VibeThinker-3B (LiteRT-LM) es su especialización matemática y su empaquetado nativo para LiteRT-LM con medidas verificadas on-device.

## Limitaciones y advertencias

- Es un modelo de razonamiento: genera el chain-of-thought completo antes de la respuesta, por lo que necesita `max_tokens` ≥ 2048; con límites cortos la respuesta se corta antes de emitirse.
- Ventana de contexto limitada a 4096 tokens en el empaquetado LiteRT-LM, insuficiente para documentos largos o conversaciones extensas.
- Con activaciones fp16 (valor por defecto), se documentó un caso en el que el archivo nuevo dio una respuesta final incorrecta en un prompt largo donde el archivo intermedio acertó; con fp32 las salidas son idénticas byte a byte.
- Especializado en matemáticas y razonamiento: no hay datos sobre su rendimiento en generación de código, escritura general o tareas conversacionales.
- Idiomas soportados no disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no hay datos específicos publicados en la información disponible; al ser un modelo de 3B especializado, debe esperarse el comportamiento típico de modelos pequeños (posibles errores de razonamiento en problemas complejos).
- Licencia MIT: permite uso comercial sin restricciones relevantes.
- El init del runtime tarda unos 2,8 s en Mac (y el valor impreso por el CLI cuenta el motor dos veces, según el issue 4057 de LiteRT-LM), lo que puede afectar a la primera interacción en apps.

## Enlaces

- Ficha del modelo cuantizado: https://huggingface.co/litert-community/VibeThinker-3B
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat (WebGPU): https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/VibeThinker-3B
- Registro de medidas edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/vibethinker-3b/CARD.md
- Benchmarks de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Issue sobre el init time: https://github.com/google-ai-edge/LiteRT-LM/issues/4057
