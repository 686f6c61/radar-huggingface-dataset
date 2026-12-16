# litert-community/Ornith-1.0-9B

## Resumen

Ornith-1.0-9B es un modelo de lenguaje denso de 9B parámetros desarrollado por Ornith AI y publicado por la comunidad litert-community en formato LiteRT-LM (`.litertlm`) para su uso en dispositivos edge. Se trata de un post-entrenamiento de Qwen/Qwen3.5-9B: el decodificador de texto conserva la configuración de Qwen3.5-9B clave por clave, mientras que los pesos se han ajustado con un framework de RL que aprende tanto el andamiaje de resolución como las soluciones. El objetivo declarado es ofrecer un modelo de "agentic coding" ligero, diseñado para despliegue en una sola GPU.

La arquitectura es híbrida: 32 capas, de las cuales 24 son GatedDeltaNet (atención lineal) y 8 son atención completa (una de cada cuatro). Esto reduce el coste de caché KV a solo las 8 capas de atención completa. El modelo se distribuye en cuantizaciones int8 y mixed int4, con variantes específicas para GPU en LiteRT-LM 0.19.x y 0.20.0. El contexto en los ficheros publicados es de 4096 tokens, aunque el modelo original soporta 262 144.

Es relevante ahora porque combina un modelo de razonamiento y código con un runtime on-device (LiteRT-LM de Google), permitiendo ejecutar un 9B en hardware consumer y móvil con cuantización agresiva. La licencia MIT facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas GatedDeltaNet (atención lineal) + 8 capas de atención completa |
| Parámetros totales | 8 953 803 264 (decodificador de texto; el release completo multimodal tiene 9 409 813 744) |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | 4096 tokens en los ficheros LiteRT-LM; 262 144 en el modelo original |
| Tipos de cuantización | int8 dinámico, mixed int4 (int4 blockwise-32 en capas fully connected, int8 en embedding y lm_head) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Qwen3.5: 32 capas con hidden size 4096, 16 cabezas de atención con 4 cabezas KV de 256 dimensiones, y atención lineal con 16 cabezas de clave y 32 de valor de 128 dimensiones. El vocabulario es de 248 320 tokens con embeddings no atados. Solo las 8 capas de atención completa mantienen una caché KV creciente (presupuesto de 4096 tokens en estos ficheros); las 24 capas GatedDeltaNet llevan un estado recurrente y de convolución de tamaño constante.

El entrenamiento parte de Qwen3.5-9B y aplica un post-entrenamiento con RL que, según Ornith, aprende el andamiaje que dirige los rollouts de solución además de las propias soluciones. El checkpoint original es multimodal, pero los ficheros LiteRT-LM contienen únicamente el decodificador de texto (la torre de visión no está incluida). El modelo es de razonamiento y abre el turno del asistente con un bloque de etiquetas think por defecto, pero estos ficheros lo ejecutan con el razonamiento desactivado: la plantilla de chat escribe el bloque think vacío en cada turno.

## Capacidades

- Generación de texto y razonamiento (modo thinking desactivado en estos ficheros).
- Codificación agéntica: el modelo está entrenado específicamente para tareas de agentic coding.
- Razonamiento multi-paso y resolución de problemas de software.
- Soporte de conversaciones multi-turno (con la plantilla de chat incluida).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Ejecución on-device en GPU y CPU mediante LiteRT-LM.
- No incluye visión ni audio (solo decodificador de texto).

## Casos de uso

- Asistente de código en IDE local: el modelo puede integrarse en un editor para autocompletado y refactorización sin conexión, aprovechando su entrenamiento específico en agentic coding y su ejecución en GPU consumer vía LiteRT-LM.
- Agente de resolución de incidencias en CI/CD: con 4096 tokens de contexto y soporte de conversaciones multi-turno, puede analizar logs y proponer parches en pipelines automatizados.
- Automatización de tareas de terminal: su rendimiento declarado en Terminal-Bench 2.1 (43.1) lo hace adecuado para agentes que ejecutan comandos y verifican resultados en entornos controlados.
- Despliegue en dispositivos móviles y edge: la cuantización mixed int4 (6.03 GB) permite ejecutar un 9B en hardware con memoria limitada usando el runtime LiteRT-LM.
- Prototipado de agentes de razonamiento en local: útil para investigadores que necesitan un modelo de razonamiento ejecutable en un Mac Studio o portátil sin depender de la nube.
- Generación de documentación técnica y explicación de código: el modelo puede resumir y documentar repositorios en un flujo local, con la ventaja de privacidad al no enviar código a servicios externos.
- Evaluación de modelos híbridos de atención lineal: como referencia práctica para estudiar el comportamiento de GatedDeltaNet frente a atención completa en tareas de código.

## Benchmarks y rendimiento

Datos reportados por el proveedor (no ejecutados por litert-community):

| Benchmark | Ornith-1.0-9B | Qwen3.5-9B |
|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 43.1 | 21.3 |
| SWE-bench Verified | 69.4 | 53.2 |

Rendimiento medido en LiteRT-LM 0.18.0 sobre Mac Studio M4 Max (GPU): el fichero Mixed INT4 decodifica a 44.9 tok/s (medido el 2026-10-15). En LiteRT-LM 0.19.2 sobre la misma GPU, el fichero `mixed_int4_gpu_composite_v0190` mejora el prefilling un 29.4 % y la decodificación un 24.8 % respecto al `mixed_int4` base.

## Requisitos de hardware

- VRAM estimada: 6.03 GB para mixed int4; 9.17 GB para int8 (tamaños de fichero).
- GPU recomendadas: no se especifican modelos concretos; probado en Mac Studio M4 Max (GPU Apple Silicon).
- Cabe en GPU consumer: sí, en GPUs con al menos 6-8 GB de VRAM para la variante mixed int4.
- Opciones de despliegue: LiteRT-LM (runtime principal, versiones 0.18.0, 0.19.x y 0.20.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 44.9 tok/s en decodificación con mixed int4 en Mac Studio M4 Max (LiteRT-LM 0.18.0); mejoras del 24.8 % en decodificación con la variante GPU de 0.19.x.
- Selección de fichero: para LiteRT-LM 0.20.0 GPU, `mixed_int4_gpu_composite_v0200`; para 0.19.x GPU, `mixed_int4_gpu_composite_v0190`; para 0.19.x CPU, `int8`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.0-9B (LiteRT-LM) | 8.95B (texto) | 4096 (262 144 original) | MIT | Hugging Face (litert-community) |
| Qwen3.5-9B | 9B | 262 144 | no disponible | Hugging Face (Qwen) |
| Qwen3.5-4B (LiteRT-LM) | 4B | no disponible | no disponible | Hugging Face (litert-community) |

Ornith-1.0-9B se distingue de Qwen3.5-9B por su post-entrenamiento en RL para coding agéntico y por las conversiones LiteRT-LM para edge. Frente a Qwen3.5-4B, ofrece mayor tamaño y rendimiento en benchmarks de código, a costa de mayor huella de memoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de 9B; no se documentan evaluaciones específicas.
- Limitación de contexto: los ficheros LiteRT-LM limitan el contexto a 4096 tokens, muy por debajo de los 262 144 del modelo original.
- Modo thinking desactivado: estos ficheros no permiten activar el razonamiento; las respuestas son solo la respuesta final.
- Solo texto: la torre de visión del checkpoint original no está incluida.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-9B.
- Caveat de producción: los ficheros `_v0190` declaran `min_runtime_version` 0.19.0; en GPU de 0.18.1 devuelven `!!!…`. Verificar compatibilidad de runtime antes de desplegar.
- Idiomas soportados no documentados; el rendimiento multilingüe no está garantizado.
- Benchmarks reportados por el proveedor, no verificados de forma independiente.

## Enlaces

- Hugging Face (litert-community): https://huggingface.co/litert-community/Ornith-1.0-9B
- Modelo base Ornith: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversión Qwen3.5-4B LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-4B
- Conversión Qwen3.5-2B LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-2B
- Conversión Qwen3.5-0.8B LiteRT-LM: https://huggingface.co/litert-community/Qwen3.5-0.8B
