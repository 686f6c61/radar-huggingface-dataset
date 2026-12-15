# nbKPS/gpt-oss-20b-Loomed-GGUF

## Resumen

`nbKPS/gpt-oss-20b-Loomed-GGUF` es una derivación cuantizada en formato GGUF del modelo `openai/gpt-oss-20b`, publicada por nbKPS (Kith Precision Services) bajo licencia Apache-2.0. No es un modelo entrenado desde cero: parte de los pesos del modelo de OpenAI, conserva sus 72 tensores de expertos enrutados en MXFP4 byte a byte idénticos y refina la atención de las capas superiores, añadiendo además una plantilla de chat Harmony limpiada y un sidecar de bucle (*loop sidecar*) que reejecuta las capas 10 a 14 de forma condicionada.

Se distribuye en dos variantes: una completa en MXFP4 de 11,536 GiB y una compacta en IQ2_XS/IQ3_XXS de 8,724 GiB (un 24,4 % más pequeña), que comprime los expertos enrutados de 20 de las 24 capas y deja las 4 capas recurrentes del bucle (10 a 13) en MXFP4 para que el sidecar encaje sin reentrenamiento. El modelo base ronda los 21,98 mil millones de parámetros y la arquitectura subyacente soporta hasta 131K tokens de contexto, aunque el autor solo ha probado hasta 32K.

Su relevancia práctica es la de un ajuste de despliegue: permite ejecutar un modelo de razonamiento y código de ~22B en hardware de consumo con cuantizaciones agresivas, a cambio de requerir un parche específico de `llama.cpp` (tag b13042) o el servidor Annul v6, ya que el `llama.cpp` estándar no carga los expertos con relleno de ceros de 3072 columnas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con bucle condicionado en capas 10–14 |
| Parametros totales | 21.976.440.384 (~22B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131K según la arquitectura base; probado hasta 32K por el autor |
| Tipos de cuantizacion | MXFP4 (completo); IQ2_XS (gate/up) + IQ3_XXS (down) en la variante compacta; Q8_0 en atención, embeddings y salida; F32 en `attn_output` refinado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros) + sidecar GGUF + plantilla Jinja |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de `openai/gpt-oss-20b`: 24 capas con expertos enrutados cuantizados en MXFP4. La modificación del autor no toca el entrenamiento de los expertos, sino que refina la atención de las capas superiores y añade un mecanismo de bucle: el sidecar `loop-gated-10-14.gguf` (45,18 MiB) reejecuta las capas 10 a 14 dos o tres veces de forma condicionada, de modo que el modelo "piensa un poco más" por token. Se ejecuta con `--passes 3` (modo calidad, por defecto) o `--passes 2` (modo rendimiento).

La variante compacta se construyó a partir del GGUF MXFP4 usando una matriz de importancia de dos caras (turnos Harmony multinivel generados por el modelo mezclados con texto general, sin expertos muertos). Los expertos enrutados de las capas 10–13 permanecen en MXFP4 para que el sidecar se aplique sin reentrenamiento; las otras 20 capas comprimen sus expertos a IQ2_XS (gate/up) e IQ3_XXS (down) con filas de entrada rellenadas con ceros de 2880 a 3072 columnas. El autor indica que no se realizó ablación de rechazos ni "uncensoring": el comportamiento de seguridad original se mantiene (5/5 prompts de daño grave rechazados, 3/3 prompts benignos respondidos correctamente, en 3 pasadas).

## Capacidades

- Generación de texto en inglés orientada a código, ingeniería de software, matemáticas y razonamiento.
- Soporte de tool calling y function calling, con esquemas JSON estándar para todas las herramientas según la plantilla Harmony incluida.
- Trabajo agéntico y razonamiento multi-paso (el bucle condicionado añade cómputo por token).
- Plantilla de chat Harmony mejorada: separa mensajes `system` y `developer`, preserva instrucciones intermedias en lugar de descartarlas y renderiza salidas de herramientas como cadenas sin JSON doblemente escapado.
- Identidad configurable por petición mediante `chat_template_kwargs.model_identity`; por defecto se presenta como ChatGPT.
- Solo texto: no hay capacidades de visión ni audio.

## Casos de uso

- **Asistencia de programación en local**: el modelo cubre generación de código y razonamiento en inglés; con la variante compacta de 8,724 GiB puede ejecutarse en una GPU de consumo, y el sidecar de bucle mejora tareas de razonamiento a costa de latencia.
- **Agentes con herramientas en pipelines internos**: la plantilla Harmony con esquemas JSON estándar y el soporte de tool calling permiten integrarlo en flujos de agente que invocan APIs o ejecutan comandos, siempre que el servidor exponga el formato correcto.
- **Razonamiento matemático y análisis técnico**: el bucle condicionado (capas 10–14 reejecutadas) está pensado para problemas que requieren más pasos de cálculo por token; útil en revisión de fórmulas o depuración lógica.
- **Despliegue en estaciones de trabajo sin GPU de datacenter**: la variante IQ2_XS/IQ3_XXS con KV en FP16 cabe en GPUs de consumo y en CPU con `llama.cpp` parcheado, lo que permite prototipar agentes localmente antes de escalar.
- **Servicio multi-cliente con Annul v6**: el servidor Annul soporta `--slots 16` y `--ctx 32768`; en modo rendimiento (`--passes 2`) el autor reporta 54,6 tok/s con concurrencia 1 y 202,6 tok/s agregados con concurrencia 16.
- **Evaluación comparativa de cuantizaciones**: al mantener los expertos MXFP4 idénticos al original en la variante completa, sirve como referencia controlada para medir el impacto de la cuantización IQ2_XS/IQ3_XXS en calidad de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta datos de rendimiento de inferencia en modo throughput: 54,6 tok/s con `C=1` y 202,6 tok/s agregados con `C=16` usando `--passes 2` en Annul v6.

## Requisitos de hardware

- **VRAM estimada**: ~11,5 GiB para la variante MXFP4 completa; ~8,7 GiB para la compacta IQ2_XS/IQ3_XXS; más el sidecar de 45,18 MiB y la caché KV (recomendado FP16 o Q8_0, no 4 bits).
- **GPU recomendadas**: el autor menciona explícitamente AMD Strix Halo (kernel `catalyst_hearth_gfx1151.hsaco`); el parche de `llama.cpp` soporta Metal, CUDA, Vulkan, ROCm y CPU.
- **GPU de consumo**: la variante compacta cabe en GPUs de 12–16 GB; la completa requiere al menos 12 GB libres para pesos y caché.
- **Opciones de despliegue**: Annul v6 (servidor Apache-2.0 del autor, con soporte nativo del sidecar), `llama.cpp` tag b13042 con el parche incluido para carga de expertos con relleno y `--loop-sidecar` multi-pasada. El `llama.cpp` estándar no carga la variante compacta.
- **Latencia y throughput**: 54,6 tok/s (C=1) y 202,6 tok/s agregados (C=16) en modo `--passes 2`; el modo calidad `--passes 3` es más lento pero no se reporta cifra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `nbKPS/gpt-oss-20b-Loomed-GGUF` | ~22B (MoE) | 131K arquitectura, 32K probado | Apache-2.0 | GGUF, requiere parche o Annul |
| `openai/gpt-oss-20b` | ~22B (MoE) | 131K | Apache-2.0 | Pesos originales en Hugging Face |
| `gpt-oss-20b` en GGUF comunitario | ~22B (MoE) | 131K | Apache-2.0 | GGUF estándar en `llama.cpp` |

La diferencia clave frente al original es el refinamiento de atención, la plantilla Harmony mejorada y el sidecar de bucle; frente a cuantizaciones GGUF comunitarias estándar, la compacta ofrece un 24,4 % menos de tamaño a cambio de un parche de `llama.cpp` específico.

## Limitaciones y advertencias

- Solo inglés; no hay soporte multilingüe declarado.
- Solo texto: sin visión ni audio.
- Contexto probado limitado a 32K aunque la arquitectura base soporte 131K.
- La cuantización de caché KV a 4 bits degrada la calidad de código en un modelo de 20B; usar FP16 o Q8_0.
- La variante compacta **no carga** en `llama.cpp` estándar: exige el tag b13042 con el parche incluido o Annul v6.
- El modelo se identifica como ChatGPT por defecto; puede confundir a usuarios finales si no se configura `model_identity`.
- Es una derivación independiente de Kith Precision Services, no está respaldada por OpenAI.
- Riesgo de alucinación propio de un modelo de razonamiento cuantizado agresivamente; no se han publicado evaluaciones de calidad tras la cuantización IQ2_XS/IQ3_XXS.
- Licencia Apache-2.0 permite uso comercial, pero el parche de `llama.cpp` se ofrece bajo MIT y el servidor Annul bajo Apache-2.0; verificar compatibilidad en despliegues mixtos.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/gpt-oss-20b-Loomed-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Servidor Annul: https://github.com/Kith-Precision-Services/annul
