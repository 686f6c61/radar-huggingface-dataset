# litert-community/Qwen3-4B-Thinking-2507

## Resumen

Qwen3-4B-Thinking-2507 en formato LiteRT-LM es una conversión del modelo denso de razonamiento Qwen/Qwen3-4B-Thinking-2507 (4.000 millones de parámetros, 36 capas, arquitectura Qwen3ForCausalLM) realizada por la comunidad litert-community para ejecución en dispositivo (on-device) mediante el runtime LiteRT-LM de Google, el motor que da soporte a los modelos oficiales litert-community/*. El modelo opera exclusivamente en modo thinking: emite una cadena de razonamiento con etiquetas think antes de su respuesta final, lo que permite reutilizar directamente el conversor y el runtime de Qwen3.

El artefacto principal, model.litertlm (2,48 GB), utiliza cuantización int4 simétrica con bloques de 128 y clipping óptimo OCTAV, embeddings en INT8 externalizados y cómputo entero, con una ventana de contexto de 4096 tokens gestionada mediante KV cache. Se distribuye también una variante model_long_prompt_fix.litertlm con los mismos pesos para corregir un problema conocido de copia de números largos y repetición en GPU cuando el prompt supera aproximadamente 2048 tokens.

Su relevancia radica en que permite ejecutar un modelo de razonamiento de 4B en teléfonos Android de gama alta, Mac con Apple Silicon, Raspberry Pi 5 e incluso en el navegador mediante WebGPU, con velocidades medidas de hasta 92,1 tok/s en decodificación en un Mac Studio M4 Max y 18,1 tok/s en un Galaxy S26, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3ForCausalLM, 36 capas |
| Parametros totales | 4B (modelo base Qwen3-4B-Thinking-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (KV cache) |
| Tipos de cuantizacion | int4 simetrico block 128 con clipping optimo OCTAV; embeddings INT8 externalizados; computo entero |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm); artefactos de 2,48 GB (model.litertlm y model_long_prompt_fix.litertlm) y variante dynamic-wi4b32-afp32 de 2.274.193.168 bytes |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Thinking-2507, un transformer denso de 4.000 millones de parámetros con 36 capas que funciona únicamente en modo thinking, generando una cadena de razonamiento con etiquetas think antes de la respuesta. La conversión a LiteRT-LM reutiliza el conversor de Qwen3 y el runtime de Google, e introduce optimizaciones específicas para dispositivo: pesos int4 simétricos en bloques de 128 con clipping óptimo OCTAV, embeddings en INT8 en una sección externalizada y cómputo entero.

El grafo de inferencia fue reescrito el 2026-10-06: en cada capa, las dos escrituras dinámicas al KV cache (DYNAMIC_UPDATE_SLICE) se fusionaron en un compuesto odml.cache_update, y los productos de atención BATCH_MATMUL se convirtieron en compuestos odml.runtime_bmm, la forma que litert-torch exporta con la opción --apply_gpu_composites. Además, el 2026-10-07 la plantilla de chat se hizo compatible con partes tipadas, aceptando contenido como cadena o como lista de partes tipadas según la versión de litert-lm (0.17.1 o 0.18.0). No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto con razonamiento explícito en modo thinking (cadena de razonamiento previa a la respuesta mediante etiquetas think).
- Razonamiento multi-paso orientado a problemas complejos, matemáticas y lógica.
- Generación de código y resolución de tareas de programación (capacidad heredada del modelo base Qwen3).
- Ejecución on-device en Android (GPU OpenCL y CPU), macOS (GPU y CPU), Raspberry Pi 5 (CPU) y navegador mediante WebGPU.
- Soporte de plantilla de chat Jinja con contenido en cadena o en partes tipadas (a partir de litert-lm 0.18.0).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Visión y audio: no disponibles (modelo de solo texto).

## Casos de uso

- Asistente de razonamiento offline en móvil Android: el modelo se ejecuta íntegramente en el dispositivo con LiteRT-LM, sin conexión a red ni envío de datos a la nube, lo que resulta adecuado para aplicaciones de privacidad sensible como notas personales o consultas médicas preliminares. En un Galaxy S26 con GPU alcanza 18,1 tok/s de decodificación y 263 tok/s de prefill.
- Aplicación de escritorio en Mac con Apple Silicon: con 92,1 tok/s de decodificación y 244 ms de TTFT en un Mac Studio M4 Max, es viable para asistentes interactivos locales, revisión de código o tutoría matemática sin depender de APIs externas.
- Demostración web sin instalación: el chat demo oficial de LiteRT-LM carga model.litertlm (2,48 GB) y lo ejecuta con WebGPU en el navegador, útil para prototipos, pruebas de concepto y evaluación rápida por parte de desarrolladores.
- Procesamiento en dispositivos embebidos y edge: en Raspberry Pi 5 con CPU y 4 hilos la variante dynamic-wi4b32-afp32 decodifica a 1,4 tok/s, suficiente para tareas por lotes no interactivas como clasificación, resumen o generación de respuestas precalculadas.
- Razonamiento matemático y resolución de problemas paso a paso: el modo thinking obligatorio del modelo lo hace adecuado para aplicaciones educativas que necesitan mostrar el desarrollo del razonamiento antes de la respuesta final.
- Integración en pipelines de CI/CD o herramientas de desarrollo local: al ser un modelo de 2,48 GB con licencia Apache 2.0, puede empaquetarse dentro de aplicaciones Android o de escritorio para generar fragmentos de código o explicar errores sin coste de inferencia en la nube.
- Evaluación comparativa de runtimes on-device: el repositorio edge-compat publica mediciones de este modelo en distintos dispositivos y runtimes, por lo que sirve como referencia para decisiones de arquitectura en proyectos edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia en dispositivo:

| Dispositivo | Runtime | Modo | Decode (tok/s) | Prefill (tok/s) | TTFT | Fecha |
|---|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | GPU | 18,1 | 263 | 3,95 s | 2026-10-05 |
| Mac Studio M4 Max | LiteRT-LM 0.17.1 | GPU | 92,1 | 1100 | 244 ms | 2026-10-05 |
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | CPU | 7,3 | 56 | 18,95 s | 2026-10-05 |
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | 11,2 | 129 | 1,65 s | 2026-08-24 |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1 | CPU | 1,4 | 9 | 29,40 s | 2026-09-01 |

Las dos últimas filas corresponden a la variante dynamic-wi4b32-afp32. En el Galaxy S26 con GPU se delegaron las 1707 operaciones del grafo (1282 en la variante dynamic). En pruebas de copia de un número de 48 dígitos con prompts de 2300 a 3600 tokens, model_long_prompt_fix.litertlm acertó 9 de 9, mientras que model.litertlm falló las 9.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto ocupa 2,48 GB en disco; en un Pixel 8a de 8 GB con GPU Mali, un archivo de la misma clase de tamaño dejó la memoria libre por debajo de 400 MB al iniciar la primera sesión, por lo que se recomienda al menos 12 GB de RAM para ejecución en GPU.
- GPU recomendadas: GPU integrada de Apple Silicon (M4 Max medido), GPU de Android de gama alta (Galaxy S26, 12 GB). En Raspberry Pi 5 funciona en CPU.
- Compatibilidad con GPU de consumo: no se han publicado pruebas en RTX 4090 ni en GPUs de escritorio dedicadas; el runtime está orientado a móvil y Apple Silicon.
- Opciones de despliegue: LiteRT-LM (runtime oficial, versiones 0.16.0 a 0.21.0 documentadas), LiteRT (antes TensorFlow Lite) en Android, litert-torch como conversor desde PyTorch y WebGPU en navegador. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la tabla de benchmarks; TTFT de 244 ms en Mac Studio M4 Max con GPU y 3,95 s en Galaxy S26 con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion on-device |
|---|---|---|---|---|---|
| litert-community/Qwen3-4B-Thinking-2507 | 4B denso | 4096 | .litertlm (int4 block 128) | Apache 2.0 | Si (Android, macOS, Raspberry Pi, WebGPU) |
| Qwen/Qwen3-4B-Thinking-2507 (original) | 4B denso | No disponible en la informacion | Pesos originales de Hugging Face | Apache 2.0 | No orientado a edge |
| litert-community/Qwen3-4B (revision a45912eb) | 4B denso | No disponible | .litertlm | Apache 2.0 | Si; referenciado en las pruebas de memoria en Pixel 8a |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Problema conocido en GPU: model.litertlm, con la configuración por defecto en GPU, puede copiar mal números largos o entrar en repetición cuando el prompt (incluido el texto de sistema y los turnos previos del chat) supera aproximadamente 2048 tokens, sin mostrar error. Se recomienda usar model_long_prompt_fix.litertlm en esos casos.
- Teléfonos Android de 8 GB: ni model.litertlm ni la variante dynamic-wi4b32-afp32 se han probado en un teléfono de 8 GB; una versión anterior de model.litertlm agotó la memoria en un Pixel 8a y provocó un reinicio del dispositivo (2026-08-17).
- Las mediciones de velocidad en GPU se realizaron en un Galaxy S26 de 12 GB y en un Mac Studio M4 Max; no se han medido en teléfono con la variante long_prompt_fix.
- Ventana de contexto limitada a 4096 tokens en el KV cache, inferior a la del modelo base Qwen3-4B-Thinking-2507.
- El modelo solo funciona en modo thinking, por lo que siempre genera una cadena de razonamiento antes de responder, lo que incrementa la latencia y el consumo de tokens frente a un modo directo.
- Riesgo de alucinación inherente a los modelos de razonamiento de 4B; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Idiomas soportados no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-4B-Thinking-2507.
- El tamaño del repositorio (28,7 GB) incluye varios artefactos; el archivo de descarga principal es de 2,48 GB.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3-4B-Thinking-2507
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web en navegador: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Qwen3-4B-Thinking-2507
- Ficha de mediciones edge-compat (qwen3-4b-thinking): https://github.com/john-rocky/edge-compat/blob/main/cards/qwen3-4b-thinking/CARD.md
- Ficha de mediciones edge-compat (dynamic-wi4b32-afp32): https://github.com/john-rocky/edge-compat/blob/main/cards/qwen3-4b-thinking-dynamic-wi4b32-afp32/CARD.md
- Benchmark de runtimes en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
