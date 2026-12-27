# mlboydaisuke/Oc-e-Non-v1-LiteRT

## Resumen
Oc-e-Non-v1 LiteRT es una conversión a LiteRT-LM de `p-e-w/Oc-e-Non-v1`, un modelo derivado de Qwen3-4B-Instruct-2507 modificado mediante la técnica Heretic para responder con aproximadamente la mitad de palabras que el original. El modelo base tiene 4.000 millones de parámetros, no dispone de modo de razonamiento y está orientado a generación de texto en inglés con respuestas concisas. Esta versión, publicada por mlboydaisuke el 14 de noviembre de 2026, convierte los pesos a formato `.litertlm` para su ejecución en dispositivos Android y macOS mediante la librería `litert-lm`, sin necesidad de servicios en la nube.

La relevancia de esta ficha radica en que demuestra el flujo completo de cuantización a formatos de despliegue en el borde (edge): dos archivos, uno en int4 mixto con activaciones en fp16 (3,05 GB) y otro en int8 per-channel con activaciones fp32 (4,06 GB), ambos con 4.096 tokens de contexto efectivo. Las mediciones del autor en un Galaxy S26 muestran 18,1 tokens/s de decodificación en GPU con el archivo int4, cifras que lo sitúan como una opción viable para inferencia local en móviles de gama alta.

La conversión se realizó con `litert-torch 0.10.0` y `ai-edge-quantizer 0.10.1` frente a LiteRT-LM 0.19.0, y la licencia apache-2.0 heredada permite uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (aproximado, según el modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (prompt, respuesta y turnos previos combinados) |
| Tipos de cuantizacion | int4 blockwise-32 en capas lineales + int8 en tabla de tokens y capa de salida (archivo mixto); int8 per-channel en todas las capas lineales y tabla de tokens (archivo int8) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), dos archivos: `oc_e_non_v1_mixed_int4b32_fp16act_ekv4096.litertlm` (3,05 GB) y `oc_e_non_v1_int8_ekv4096.litertlm` (4,06 GB) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.000 millones de parámetros. Sobre ese checkpoint, el autor de `p-e-w/Oc-e-Non-v1` aplicó la herramienta Heretic (herramienta de la comunidad, disponible en heretic-project.org) para modificar el comportamiento de generación y reducir la longitud media de respuesta a aproximadamente la mitad. No se documentan detalles del dataset de entrenamiento ni si hubo etapas de RLHF o DPO más allá de lo indicado en la ficha del modelo base.

La conversión a LiteRT-LM introduce dos decisiones técnicas destacadas. Primero, la cuantización mixta: capas lineales en int4 con bloques de 32 elementos y activaciones en fp16, lo que reduce el tamaño a 3,05 GB y mejora el rendimiento en GPU móvil; la tabla de tokens y la capa de salida se mantienen en int8 para preservar fidelidad en la generación. Segundo, el archivo int8 per-channel emplea activaciones en fp32 y produce respuestas más cercanas al modelo original (12/12 aciertos frente a 11/12 en un conjunto de 12 preguntas). La metadata usa la configuración Qwen3 de LiteRT-LM 0.19.1 con tres cambios: sampler del checkpoint (top-k 20, top-p 0,8, temperatura 0,7), `<|endoftext|>` como segundo token de parada y desactivación del canal de pensamiento. El tokenizador es idéntico bit a bit al del checkpoint original.

## Capacidades
- Generación de texto en inglés con respuestas concisas (rasgo distintivo del modelo base frente a Qwen3 original).
- Razonamiento aritmético y resolución de problemas matemáticos: el autor reporta 85/100 en las primeras 100 preguntas de GSM8K para el modelo original, 80–88 para el archivo int4 y 87 para el archivo int8.
- Generación de código: se menciona explícitamente la generación de funciones Python (por ejemplo, cálculo de Fibonacci) en las mediciones de precisión.
- Recuerdo multirrurno dentro de la ventana de 4.096 tokens: las pruebas de recall de 3 turnos pasan en ambos archivos.
- Inferencia local en dispositivo: Android (GPU/CPU) y macOS (CPU/GPU).
- Sin modo de pensamiento (no thinking mode): el canal de razonamiento explícito de Qwen3 está desactivado en la conversión.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso
- Asistente conversacional local en Android: con 4.096 tokens de contexto el modelo gestiona conversaciones multi-turno breves en un móvil de 12 GB de RAM, sin conexión a la nube y con 18,1 tokens/s de decodificación en GPU (Galaxy S26).
- Generación de código en entornos sin internet: la precisión en Python y GSM8K lo hace útil para completar pequeñas funciones o resolver problemas matemáticos en dispositivos aislados, por ejemplo en entornos industriales o educativos sin conectividad.
- Aplicaciones de privacidad por diseño: al ejecutarse íntegramente en el dispositivo (Android o Mac), permite procesar texto sensible sin enviar datos a servicios externos, cumpliendo requisitos de minimización de datos.
- Prototipado rápido en macOS: el archivo int8 per-channel ofrece respuestas casi idénticas al modelo original en Apple M4 Max; adecuado para validar prompts antes de pasar a producción.
- Sistemas de respuesta concisa para menús o帮助: al reducir a la mitad la longitud media de respuesta respecto a Qwen3, encaja en interfaces con espacio limitado (wearables, pantallas pequeñas, notificaciones) donde respuestas largas serían perjudiciales.
- Evaluación comparativa de cuantizaciones: los dos archivos permiten a investigadores medir el impacto de int4 vs int8 en tareas de razonamiento y matemáticas con datos públicos (MEASUREMENTS.md del repositorio).

## Benchmarks y rendimiento
Datos publicados por el autor (decodificación greedy, 12 preguntas en Mac CPU con Transformers float32 vs LiteRT-LM 0.19.2 en Apple M4 Max):

| Modelo / archivo | Backend | 12 preguntas: mismo veredicto | Recall 3 turnos | GSM8K primeras 100 |
|---|---|---:|---|---:|
| Original (Transformers) | — | — | pasa | 85 |
| Mixed INT4 | GPU | 11/12 | pasa | 80 y 88 |
| Mixed INT4 | CPU | 11/12 | pasa | — |
| int8 | GPU | 12/12 | pasa | 87 |
| int8 | CPU | 12/12 | pasa | — |

En móvil (primeras 8 de las 12 preguntas, `litert_lm_advanced_main` LiteRT-LM v0.19.0): 8/8 para ambos archivos en Pixel 11 Pro (GPU y CPU) y 8/8 para el archivo Mixed INT4 en Galaxy S26 GPU. La diferencia del archivo int4 en la pregunta 10 (fib(10) = 10 en lugar de 55) indica una degradación concreta de la cuantización int4 en razonamiento encadenado.

## Requisitos de hardware
- VRAM / RAM estimada para inferencia: 1,73 GB de pico (`VmHWM`, no incluye memoria del driver GPU) para Mixed INT4 en GPU; 1,14 GB para int8 en GPU; entre 6,23 y 7,16 GB para ejecución en CPU (4 hilos).
- Dispositivos recomendados: GPU de Android con 12 GB de memoria (archivo Mixed INT4, 3,05 GB) o GPU de Mac / CPU de ordenador o Android con 12 GB (archivo int8, 4,06 GB). No se han probado en móviles de 8 GB.
- GPU de escritorio: no se documentan pruebas en A100, H100 ni RTX 4090; el destino del formato LiteRT-LM son dispositivos móviles y Apple Silicon.
- Opciones de despliegue: `litert-lm` (PYPI, 0.19.0 o superior; 0.21.0 requiere Python 3.11+), ejecución con `litert-lm run --from-huggingface-repo ...`, backend `--backend gpu` o CPU. No se documenta vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos en Galaxy S26 (1.024 tokens de prefill, 256 de decode, media de iteraciones 2 y 3): Mixed INT4 GPU — 222,1 tok/s prefill, 18,1 tok/s decode, 4,7 s hasta primer token; int8 GPU — 119,5 tok/s prefill, 12,8 tok/s decode, 8,7 s; Mixed INT4 CPU — 36,1 / 9,1 tok/s, 28,5 s; int8 CPU — 79,5 / 7,4 tok/s, 13,1 s. Con `--max_num_tokens=4096` el archivo Mixed INT4 decodifica 17,91 y 18,26 tok/s en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento / modo think | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oc-e-Non-v1 LiteRT (este) | 4B | 4.096 | Sin modo think; GSM8K 80–87/100 | Apache 2.0 | LiteRT-LM (.litertlm), 3,05–4,06 GB |
| p-e-w/Oc-e-Non-v1 (original) | 4B | 4.096 | Sin modo think; GSM8K 85/100 | Apache 2.0 | Transformers (bf16) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262.144 nativos (no confirmado en la ficha) | Sí (thinking mode); respuestas más largas | Apache 2.0 | Transformers, GGUF, y otros formatos de la comunidad |

No se dispone en la información de datos comparativos con otros modelos de 4B empaquetados en LiteRT-LM (por ejemplo, Gemma o Phi en `.litertlm`), por lo que la comparación se limita a la familia Qwen3 aquí listada.

## Limitaciones y advertencias
- Solo soporta inglés; no se documentan capacidades multilingües.
- Contexto de 4.096 tokens compartido entre prompt, respuesta y turnos previos: insuficiente para documentos largos o conversaciones extensas.
- La cuantización int4 mixta introduce errores en razonamiento encadenado: se documenta un fallo concreto en la pregunta 10 (fib(10) = 10 frente a 55) y variabilidad entre ejecuciones (80 y 88 en GSM8K, 39 de 100 respuestas idénticas entre dos procesos en GPU de Mac con el sampler por defecto `sampler_handles_input`).
- El archivo int8 es más fiel (12/12 veredictos) pero entre un 30 y un 40 % más lento en decodificación GPU y de mayor tamaño (4,06 GB).
- No hay modo de pensamiento: para tareas que requieran razonamiento explícito detallado, Qwen3-4B-Instruct-2507 original sería preferible.
- Riesgo de alucinación inherente a modelos de 4B en tareas factuales, no cuantificado en la documentación.
- Problemas conocidos del CLI `litert-lm`: descargas incompletas pueden quedar en caché (`~/.litert-lm/cache/huggingface/...`) y reutilizarse sin verificar tamaño, provocando fallos (bus error, código 138) o errores `too large for file size`.
- Requiere LiteRT-LM 0.19.0 o superior; versiones anteriores no se han probado.
- En CPU el consumo de memoria sube a más de 6 GB, lo que limita su viabilidad en dispositivos con 8 GB de RAM (no probado).
- El licenciamiento Apache 2.0 permite uso comercial, pero no se documenta el proceso legal de redistribución de pesos en apps empaquetadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Oc-e-Non-v1-LiteRT
- Modelo base: https://huggingface.co/p-e-w/Oc-e-Non-v1
- Modelo Qwen3 original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Heretic (proyecto de modificación): https://heretic-project.org
- Mediciones detalladas: MEASUREMENTS.md en el repositorio del modelo
- Receta de conversión: enlace `the recipe` referenciado en la model card (URL truncada en la información proporcionada, no disponible completa)
