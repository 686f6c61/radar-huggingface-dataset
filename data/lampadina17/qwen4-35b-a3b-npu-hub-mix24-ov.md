# Lampadina17/Qwen4-35B-A3B-npu-hub-mix24-ov

## Resumen

Qwen4-35B-A3B-npu-hub-mix24-ov es una conversión cuantizada del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) realizada por el usuario Lampadina17 para ejecutarse sobre la NPU integrada en portátiles Intel Core Ultra. Los pesos de los expertos se han empaquetado en un formato propio (`experts.pak`) con cuantización mixta de 2, 3 y 4 bits, y el grafo OpenVINO invoca una operación personalizada (`NpuExperts`) que reparte el cálculo entre CPU y NPU.

La variante mix24 prioriza la calidad asignando más bits a los expertos cuya cuantización resulta más costosa: 7.953 unidades a 2 bits, 15.523 a 3 bits y 7.244 a 4 bits, lo que arroja una divergencia KL de 0,25 (matemáticas), 0,18 (código) y 0,20 (general) respecto al modelo original. El repositorio ocupa 27,4 GB y `experts.pak` 14 GB, con unos 19 GB de RAM libre necesarios para cargarlo.

Es relevante porque permite ejecutar un MoE de 35B en hardware consumer sin GPU discreta, si bien no es un modelo OpenVINO estándar: no lo cargan `optimum-intel`, OpenVINO GenAI ni OpenVINO Model Server, y solo funciona con la aplicación NPU-Hub (rama `feat/index-local-models`). La conversión es vanilla, sin ajuste fino, y se distribuye bajo licencia Apache 2.0 igual que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts); grafo OpenVINO con operación personalizada `NpuExperts` |
| Parametros totales | 35B (según denominación del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | No especificada; probado con prompts de hasta ~5.500 tokens |
| Tipos de cuantizacion | Mixta 2, 3 y 4 bits en los expertos (7.953 unidades a 2 bits, 15.523 a 3 bits, 7.244 a 4 bits); resto del grafo procede de OpenVINO/Qwen4-35B-A3B-int4-ov |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR + `experts.pak` (formato propio); checksums en `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 35B parámetros totales y 3B activos por token. Esta conversión no modifica ni reentrena el modelo: los expertos se cuantizan desde los pesos originales (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`) usando la matriz de importancia publicada en `unsloth/Qwen4-35B-A3B-GGUF`, y el resto de componentes (grafo, embeddings, tokenizador) proviene de `OpenVINO/Qwen4-35B-A3B-int4-ov`. Las capas de expertos se sustituyen por la operación personalizada `NpuExperts` que la aplicación NPU-Hub despacha a la NPU de Intel, mientras la CPU ejecuta el grafo OpenVINO.

La asignación de bits por experto se decide según el coste de calidad de la cuantización, de modo que los expertos más sensibles conservan 4 bits y los menos sensibles bajan a 2. La divergencia KL de las probabilidades del siguiente token frente al modelo original se reporta en 0,25 (matemáticas), 0,18 (código) y 0,20 (general) sobre muestras pequeñas de texto; el autor indica explícitamente que no es una puntuación de benchmark. No se ha realizado ajuste fino, RLHF ni DPO adicional en esta conversión, ni se publican datos de entrenamiento del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Razonamiento y matemáticas: la variante reporta KL de 0,25 en matemáticas frente al original.
- Generación de código: KL de 0,18 en código.
- Ejecución en NPU integrada de Intel Core Ultra con reparto CPU/NPU.
- Reutilización de conversación por parte de la aplicación: solo se lee el texto nuevo del prompt.
- Capacidades de visión: excluidas; esta conversión es solo texto.
- Tool calling / function calling: no probado según el autor.
- Capacidades multilingües: no disponibles en la documentación.

## Casos de uso

- Asistencia de programación local en portátil sin GPU: el modelo genera código con una divergencia KL de 0,18 respecto al original, ejecutándose en la NPU de un Core Ultra y consumiendo unos 19 GB de RAM, suficiente para portátiles con 32 GB.
- Chat local con contexto de conversación larga: la aplicación reutiliza la conversación y solo relee el texto nuevo; con ~5.500 tokens de contexto probados, es adecuado para sesiones de edición o revisión de documentos en local.
- Resolución de problemas matemáticos de forma privada: la cuantización mixta mantiene KL de 0,25 en matemáticas, y todo el cálculo ocurre en el dispositivo sin envío de datos a la nube.
- Prototipado de agentes y asistentes en entornos offline: el modelo expone una API compatible con OpenAI y Ollama a través de NPU-Hub, lo que permite integrarlo en clientes existentes que hablan esos protocolos.
- Experimentación con inferencia MoE en NPU para investigación de cuantización: el repo incluye tres variantes (2 bits, mix24 y 4 bits) con métricas KL comparables, útil para estudiar el compromiso memoria-calidad en expertos.
- Servicio de generación de texto en un equipo de escritorio o portátil de consumo: con 4-6 tokens/s en escritura y ~37 tokens/s de prefill en un Core Ultra 7 258V, cubre tareas de redacción o resumen sin necesidad de infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente "No standard benchmark was run". Las únicas métricas numéricas son las divergencias KL frente al modelo original y los rendimientos medidos en un Core Ultra 7 258V con 32 GB de RAM bajo Ubuntu 24.04:

| Metrica | Valor |
|---|---|
| KL matemáticas | 0,25 |
| KL código | 0,18 |
| KL general | 0,20 |
| Velocidad de escritura | ~4-6 tokens/s |
| Velocidad de lectura de prompt | ~37 tokens/s |
| Contexto probado | ~5.500 tokens |

| Variante | Bits expertos | `experts.pak` | RAM libre para cargar | KL matemáticas | KL código | KL general |
|---|---|---|---|---|---|---|
| 2bit | 2 | 10 GB | ~15 GB | 0,54 | 0,52 | 0,45 |
| mix24 | 2, 3 y 4 | 14 GB | ~19 GB | 0,25 | 0,18 | 0,20 |
| 4bit | 4 | 18 GB | ~23 GB | 0,21 | 0,13 | 0,06 |

## Requisitos de hardware

- RAM: unos 19 GB libres para cargar la variante mix24; el repositorio completo ocupa 27,4 GB en disco.
- NPU: Intel NPU de Core Ultra; probado únicamente en un Core Ultra 7 258V con 32 GB de RAM.
- GPU discreta: no se utiliza; el cómputo de expertos recae en la NPU y el grafo en la CPU.
- No cabe en consumer GPU en sentido estricto porque el formato (`NpuExperts` + `experts.pak`) es específico de NPU-Hub; no es cargable con vLLM, llama.cpp, Ollama (como backend de pesos), TGI, `optimum-intel`, OpenVINO GenAI ni OpenVINO Model Server.
- Despliegue: exclusivamente mediante NPU-Hub (rama `feat/index-local-models`, compilada con su worker de OpenVINO), con API compatible con OpenAI y Ollama.
- Rendimiento medido: ~4-6 tokens/s en generación y ~37 tokens/s de lectura de prompt en el hardware probado.
- Otros NPUs y Windows no han sido probados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible | Referencia de calidad | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-npu-hub-2bit-ov | 35B / 3B | ~5.500 tokens probados | KL 0,54 / 0,52 / 0,45 | Apache 2.0 | Hugging Face (solo NPU-Hub) |
| Qwen4-35B-A3B-npu-hub-4bit-ov | 35B / 3B | ~5.500 tokens probados | KL 0,21 / 0,13 / 0,06 | Apache 2.0 | Hugging Face (solo NPU-Hub) |
| OpenVINO/Qwen4-35B-A3B-int4-ov | 35B / 3B | No disponible | No disponible | Apache 2.0 | Hugging Face (OpenVINO estándar) |

Frente al original y a las otras variantes NPU-Hub, mix24 ocupa un punto intermedio en memoria (14 GB de `experts.pak` frente a 10 y 18 GB) con una calidad notablemente superior a 2 bits y cercana a 4 bits. Frente a la conversión INT4 estándar de OpenVINO, mix24 no ofrece portabilidad: requiere NPU-Hub, mientras que la conversión oficial emplea operadores OpenVINO soportados por el stack estándar.

## Limitaciones y advertencias

- Solo funciona con NPU-Hub (rama `feat/index-local-models`); `optimum-intel`, OpenVINO GenAI y OpenVINO Model Server no pueden cargarlo.
- `experts.pak` es un formato propio y la operación `NpuExperts` es personalizada: no es un modelo OpenVINO estándar.
- Cualquier uso fuera de NPU-Hub no está soportado por el autor.
- Probado solo en un Core Ultra 7 258V con 32 GB de RAM y Ubuntu 24.04; otros NPUs y Windows no se han probado.
- Sin visión: la parte multimodal del original ha sido eliminada; el modelo es solo texto.
- Tool calling no probado; el soporte de agentes no está verificado.
- Contexto probado hasta ~5.500 tokens; prompts más largos podrían funcionar pero no se han validado y dependen de la memoria disponible.
- No se han ejecutado benchmarks estándar; las métricas KL no sustituyen a MMLU, HumanEval o GSM8K.
- Riesgo de alucinación inherente al modelo base y potencialmente mayor por la cuantización mixta a 2-4 bits.
- Idiomas soportados no documentados; no hay garantías de cobertura multilingüe.
- Conversión no oficial de la comunidad: no está afiliada a Qwen, Intel ni Unsloth.
- Licencia Apache 2.0, con las restricciones estándar del titular original.

## Enlaces

- Hugging Face: https://huggingface.co/Lampadina17/Qwen4-35B-A3B-npu-hub-mix24-ov
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NPU-Hub: https://github.com/Lampadina17/NPU-Hub
- Rama de NPU-Hub para modelos locales: https://github.com/Lampadina17/NPU-Hub/tree/feat/index-local-models
- Conversión OpenVINO base: https://huggingface.co/OpenVINO/Qwen4-35B-A3B-int4-ov
- Matriz de importancia GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
