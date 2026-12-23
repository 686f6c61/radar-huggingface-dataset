# litert-community/DeepSeek-R1-Distill-Qwen-7B

## Resumen

DeepSeek-R1-Distill-Qwen-7B en formato LiteRT-LM es una conversión del modelo de razonamiento DeepSeek-R1-Distill-Qwen-7B de DeepSeek AI, empaquetada por la comunidad litert-community para ejecución en dispositivo (on-device) mediante el runtime LiteRT-LM de Google. El modelo original destila las capacidades de razonamiento de DeepSeek-R1 sobre una base Qwen2.5 de 7.000 millones de parámetros, lo que da como resultado un transformer denso de 7B especializado en generar cadenas de pensamiento antes de la respuesta final.

La conversión aplica cuantización int4 por bloques (block 32) con recorte óptimo OCTAV y embeddings en INT8, reduciendo el peso a 4,53 GB y permitiendo inferencia en Mac de escritorio, Android de gama alta con 12 GB o más de RAM y navegadores con WebGPU. El contexto de la caché KV está limitado a 4096 tokens. Es relevante porque demuestra que un modelo de razonamiento de 7B puede ejecutarse localmente con velocidades de 79 tok/s de decodificación en un Mac Studio M4 Max, sin depender de la nube.

La licencia es MIT, heredada del modelo base destilado sobre Qwen2.5 (Apache-2.0), lo que facilita el uso comercial. Existe una variante específica para prompts largos en GPU que corrige un problema conocido de copia de números y repetición cuando el prompt supera los 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5), destilado de DeepSeek-R1 |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (tamaño de KV cache en el archivo empaquetado) |
| Tipos de cuantizacion | int4 por bloques (block 32) con OCTAV optimal-clipping, simétrico; embeddings INT8; activaciones fp16 (GPU) o fp32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM), 4,53 GB el archivo principal; 4,54 GB la variante `long_prompt_fix` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 7B parámetros derivado de Qwen2.5, sobre el que DeepSeek AI aplicó destilación a partir de DeepSeek-R1. El modelo emite etiquetas think que delimitan una cadena de razonamiento antes de la respuesta final, comportamiento característico de la familia R1. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La conversión a LiteRT-LM se realizó con la herramienta oficial `litert-torch` sin forks ni código personalizado. La cuantización usa int4 por bloques de 32 con recorte óptimo OCTAV y embeddings en INT8, con cómputo entero. La versión del 6 de octubre de 2026 reescribió el grafo de prefill/decode: las dos escrituras dinámicas de KV cache por capa se fusionaron en un compuesto `odml.cache_update` y los productos de atención BATCH_MATMUL en `odml.runtime_bmm`, además de añadir una firma `prefill_16` que comparte buffers de pesos con `prefill_128`. En pruebas en Mac GPU con activaciones fp32, el grafo reescrito sin `prefill_16` coincide byte a byte con el archivo anterior en 8 preguntas; con fp16 por defecto, 21 de 30 respuestas de GSM8K permanecen idénticas. En 30 preguntas de GSM8K (máximo 2048 tokens, greedy), el archivo nuevo obtiene 28/30 frente a 27/30 del anterior.

## Capacidades

- Generación de texto con razonamiento explícito mediante etiquetas think antes de la respuesta.
- Razonamiento matemático y resolución de problemas (GSM8K evaluado en la model card).
- Generación de código y tareas de programación (capacidad heredada de Qwen2.5 y DeepSeek-R1, sin benchmarks publicados en la información disponible).
- Copia fiable de cadenas numéricas largas en prompts de hasta 3600 tokens con la variante `long_prompt_fix` (48 dígitos copiados correctamente en 9 de 9 prompts de prueba).
- Ejecución en dispositivo en Mac (GPU WebGPU sobre Metal), Android de gama alta (GPU y CPU) y navegador con WebGPU.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de razonamiento con etiquetas think es el mecanismo base.

## Casos de uso

- Asistente de razonamiento local en Mac de escritorio: con 79,1 tok/s de decodificación y 675 tok/s de prefill en un Mac Studio M4 Max (LiteRT-LM 0.17.1, GPU), el modelo puede gestionar conversaciones interactivas con TTFT de 393 ms sin conexión a la nube.
- Aplicaciones Android de gama alta con presupuesto de 12 GB o más de RAM: en un Galaxy S26 con GPU se midieron 8,6 tok/s de decodificación, 88 tok/s de prefill y TTFT de 11,75 s, adecuado para asistentes offline con respuestas de razonamiento.
- Demo web con WebGPU: el archivo de 4,53 GB se carga en el chat demo de LiteRT-LM y se ejecuta íntegramente en el navegador, útil para prototipos y validación sin infraestructura.
- Resolución de problemas matemáticos paso a paso: el modo de razonamiento con etiquetas think permite descomponer problemas aritméticos y de varios pasos; en GSM8K obtiene 28/30 con decodificación greedy y 2048 tokens máximos.
- Procesamiento de documentos con cadenas numéricas largas: la variante `long_prompt_fix` copia correctamente números de 48 dígitos en prompts de 2300 a 3600 tokens, útil para extracción de identificadores, importes o referencias en texto plano.
- Inferencia en Raspberry Pi 5 y dispositivos edge: la model card incluye mediciones en Raspberry Pi 5 (sobre el archivo anterior), lo que indica viabilidad en hardware de bajo consumo para tareas por lotes no interactivas.
- Evaluación comparativa de runtimes on-device: el modelo sirve como referencia para medir diferencias entre LiteRT-LM, XNNPACK y WebGPU en el mismo hardware.

## Benchmarks y rendimiento

| Medida | Archivo anterior | Archivo nuevo | Ratio nuevo/anterior |
|---|---:|---:|---:|
| GPU decode (prefill 256, decode 256) | 65,0 tok/s | 79,1 tok/s | ×1,217 |
| GPU prefill (256 tokens) | 644 tok/s | 675 tok/s | ×1,049 |
| GPU TTFT (prefill 16 tokens) | 0,220 s | 0,046 s | ×0,210 |
| GSM8K (30 preguntas, greedy, max 2048) | 27/30 | 28/30 | McNemar p = 1,0 |

Mediciones en dispositivo (edge-compat, 2026-10-05):

| Dispositivo | Runtime | Modo | Decode | Prefill | TTFT |
|---|---|---|---:|---:|---:|
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | GPU | 8,6 tok/s | 88 tok/s | 11,75 s |
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | CPU | 8,4 tok/s | 33 tok/s | 30,99 s |
| Mac Studio M4 Max | LiteRT-LM 0.17.1 | GPU | 79,1 tok/s | 675 tok/s | 393 ms |

En el Galaxy S26 con GPU, las 1268 operaciones se delegaron al acelerador. En el Mac Studio M4 Max con GPU, también las 1268 operaciones se delegaron. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM / memoria: el archivo `.litertlm` ocupa 4,53 GB (4,54 GB la variante `long_prompt_fix`); requiere al menos 4 GB de presupuesto de memoria, por lo que no cabe en iPhone ni en teléfonos de 8 GB según la model card.
- Plataformas soportadas: Mac de escritorio (GPU WebGPU sobre Metal), Android de gama alta con 12 GB o más de RAM (GPU y CPU), navegador con WebGPU.
- GPU recomendadas: Apple Silicon (M4 Max medido con 79,1 tok/s de decode); GPU integrada de Android de gama alta (Galaxy S26 medido con 8,6 tok/s); no se dispone de datos para A100, H100 ni RTX 4090 en la información proporcionada.
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon; no hay datos para GPU NVIDIA de consumo.
- Opciones de despliegue: LiteRT-LM (runtime oficial), LiteRT (antes TensorFlow Lite, Android `com.google.ai.edge.litert:litert`), `litert-torch` para conversión desde PyTorch, demo web con WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: Mac Studio M4 Max con GPU, 79,1 tok/s decode, 675 tok/s prefill, TTFT 393 ms (prompt de 16 tokens: 46 ms con el grafo nuevo); Galaxy S26 con GPU, 8,6 tok/s decode, 88 tok/s prefill, TTFT 11,75 s; Galaxy S26 con CPU, 8,4 tok/s decode, 33 tok/s prefill, TTFT 30,99 s. Las mediciones en Raspberry Pi 5 corresponden al archivo anterior y no se detallan en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/DeepSeek-R1-Distill-Qwen-7B | 7B | 4096 (KV cache) | `.litertlm` int4 block 32 | MIT | Hugging Face, 1761 descargas, 6 likes |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible | safetensors (modelo base) | MIT | Hugging Face (modelo base) |
| Qwen2.5-7B (base de la destilación) | 7B | no disponible | safetensors | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a su ancestro Qwen2.5-7B, ya que no se dispone de datos de benchmarks ni de especificaciones de otras alternativas en la información proporcionada. La diferencia clave de esta ficha es el formato `.litertlm` cuantizado a int4 para ejecución on-device, frente a los pesos safetensors del modelo base.

## Limitaciones y advertencias

- Problema conocido en el archivo `DeepSeek-R1-Distill-Qwen-7B_q4_block32_ekv4096.litertlm`: en GPU con ajustes por defecto puede copiar mal números largos o entrar en repetición cuando el prompt (incluyendo el texto de sistema y turnos previos en un chat) supera aproximadamente 2048 tokens, sin emitir error. Se recomienda usar `DeepSeek-R1-Distill-Qwen-7B_q4_block32_ekv4096_long_prompt_fix.litertlm` en esos casos; comparte pesos, tokenizador y plantilla de chat.
- La corrección del prompt largo se validó en Mac Studio M4 Max con LiteRT-LM 0.21.0 (2026-12-23) sobre prompts de texto plano sin plantilla de chat; no se ejecutó en teléfono ni se midió la velocidad.
- Contexto limitado a 4096 tokens de KV cache; prompts más largos requieren gestión externa o truncado.
- No cabe en iPhone ni en teléfonos de 8 GB de RAM (4 GB de pesos superan el presupuesto).
- No se han publicado datos sobre sesgos, idiomas soportados ni rendimiento multilingüe en la información disponible.
- Riesgo de alucinación inherente a modelos de razonamiento destilados; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5 es Apache-2.0 y conviene verificar obligaciones de atribución.
- Las mediciones en Raspberry Pi 5 corresponden al archivo anterior, no al grafo reescrito.
- En Mac GPU con activaciones fp16 por defecto, solo 21 de 30 respuestas de GSM8K permanecen byte-idénticas tras la reescritura del grafo; con fp32 las 8 preguntas de sanity check coinciden byte a byte.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/DeepSeek-R1-Distill-Qwen-7B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/DeepSeek-R1-Distill-Qwen-7B
- Ficha edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/deepseek-r1-distill-qwen-7b-q4-block32-ekv4096/CARD.md
- Medición de conversión litert-torch en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
