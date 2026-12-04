# litert-community/Ornith-1.5-9B

## Resumen

Ornith-1.5-9B es un modelo de lenguaje de 9B parámetros desarrollado por Ornith AI, derivado del post-entrenamiento de Qwen3.5-9B mediante un proceso de auto-mejora end-to-end en el que el propio modelo genera tareas de entrenamiento, descubre estrategias para resolverlas y mejora su política con aprendizaje por refuerzo. Esta ficha concreta corresponde a la conversión que el equipo de litert-community ha publicado en formato LiteRT-LM (`.litertlm`) para ejecución en dispositivo (*on-device* / *edge*) con el runtime LiteRT-LM de Google, incluyendo variantes int8 y Mixed INT4 para CPU y GPU.

La arquitectura es la híbrida de Qwen3.5: 32 capas, de las cuales 24 son de atención lineal GatedDeltaNet y 8 de atención completa, con un tamaño oculto de 4096 y un vocabulario de 248.320 tokens con embeddings no atados. El checkpoint original es multimodal y dispone de una cabeza de predicción multi-token, pero estos ficheros contienen únicamente el decodificador de texto (8.953.803.264 de los 9.653.104.368 parámetros del release). El modelo está orientado a tareas agénticas y de código, con resultados reportados por el fabricante de 46,2 en Terminal-Bench 2.1 y 70,6 en SWE-bench Verified.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 9B en hardware de consumo y dispositivos móviles con cuantización INT4 y aceleración GPU, sacrificando la ventana de contexto original de 262.144 tokens por una ventana de 4096 tokens en estos ficheros. El modo de razonamiento (*thinking*) viene desactivado por diseño en la plantilla de chat incluida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5): 24 capas de atención lineal GatedDeltaNet + 8 capas de atención completa |
| Parámetros totales | 8.953.803.264 (solo decodificador de texto); 9.653.104.368 en el release completo |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en estos ficheros (262.144 en el modelo original) |
| Tipos de cuantización | int8; Mixed INT4 (int4 blockwise-32 en pesos FC, int8 en embedding y lm_head, proyecciones decay/gate de GatedDeltaNet en float) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); repo de 60,9 GB con múltiples variantes |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura híbrida de Qwen3.5: 32 capas con un patrón de una capa de atención completa por cada cuatro, de modo que 24 capas usan atención lineal GatedDeltaNet y 8 usan atención completa. El tamaño oculto es 4096, con 16 cabezas de atención y 4 cabezas KV de 256 dimensiones; la atención lineal usa 16 cabezas de clave y 32 de valor de 128 dimensiones. Solo las 8 capas de atención completa mantienen una caché KV creciente (presupuesto de 4096 tokens en estos ficheros); las 24 capas lineales mantienen un estado convolucional y recurrente de tamaño constante, lo que reduce drásticamente el coste de memoria en contextos largos.

El entrenamiento parte de Qwen3.5-9B y aplica el post-entrenamiento de Ornith-1.5, descrito por el autor como un paso hacia modelos fundacionales mediante auto-mejora end-to-end: el modelo genera sus propias tareas de entrenamiento, descubre estrategias de resolución y mejora la política con aprendizaje por refuerzo. La conversión a LiteRT-LM se realizó con litert-torch (commit 115a1360 con el parche híbrido de Qwen3.5) y se probó con litert-lm 0.18.0 en un Mac Studio M4 Max. La plantilla de chat incluida desactiva el modo de razonamiento escribiendo un bloque think vacío en cada turno del asistente, de forma que las respuestas son únicamente la respuesta final.

## Capacidades

- Generación de texto y razonamiento: modelo de razonamiento entrenado para tareas de varios pasos, aunque en estos ficheros el modo *thinking* está desactivado por la plantilla de chat.
- Código y tareas agénticas: orientado a *agentic coding*, con resultados reportados en Terminal-Bench 2.1 y SWE-bench Verified.
- Razonamiento multi-paso y agentes: diseñado para resolución de tareas complejas y descubrimiento de estrategias.
- Conversación multi-turno: soportada dentro de la ventana de 4096 tokens de estos ficheros.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: la plantilla incluida se ha validado byte a byte contra la de Ornith solo en conversaciones sin herramientas; el soporte de herramientas no está confirmado en estos ficheros.
- Ejecución en dispositivo: optimizado para CPU y GPU en *edge* mediante LiteRT-LM.

## Casos de uso

- Asistente de código en el portátil del desarrollador: con 6,03 GB en Mixed INT4 y 45,6 tok/s de decodificación en GPU, el modelo puede integrarse en un IDE o CLI local para autocompletado, refactorización y explicación de código sin enviar datos a la nube.
- Automatización de tareas de terminal y agentes de shell: los resultados reportados en Terminal-Bench 2.1 (46,2) lo hacen adecuado para agentes que ejecutan comandos y resuelven incidencias en entornos controlados.
- Resolución de incidencias sobre repositorios (SWE-bench): con 70,6 en SWE-bench Verified reportado por el fabricante, puede usarse en pipelines que reciben un *issue* y proponen un parche, siempre con revisión humana.
- Aplicaciones móviles y de escritorio con IA local: el formato `.litertlm` y las variantes int8/INT4 permiten desplegar el modelo en dispositivos sin GPU dedicada, manteniendo la privacidad de los datos del usuario.
- Atención al cliente en dispositivos *edge*: conversaciones multi-turno dentro de los 4096 tokens de contexto, con respuestas directas al estar desactivado el modo de razonamiento.
- Prototipado de agentes en investigación: su naturaleza de modelo de razonamiento con auto-mejora lo hace útil para experimentos de RL y evaluación de estrategias, aunque en estos ficheros el *thinking* esté desactivado.
- Generación de documentación técnica y resúmenes: tareas de texto acotadas que se benefician de la baja latencia en GPU y del tamaño reducido del modelo.

## Benchmarks y rendimiento

Resultados reportados por el fabricante (promedio de cinco ejecuciones; no verificados en esta ficha):

| Benchmark | Ornith-1.5-9B | Ornith-1.0-9B | Qwen3.5-9B |
|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | 43,1 | 21,3 |
| SWE-bench Verified | 70,6 | 69,4 | 53,2 |

Rendimiento de inferencia medido en la conversión:

| Fichero | Runtime / hardware | Decodificación | Prefill |
|---|---|---|---|
| Mixed INT4 (`_mixed_int4.litertlm`) | litert-lm 0.18.0, GPU Mac Studio M4 Max | 45,6 tok/s | no disponible |
| Mixed INT4 GPU composite v0190 | litert-lm 0.19.2, GPU Mac Studio M4 Max | +24,5 % frente al anterior | +27,6 % frente al anterior |
| Mixed INT4 GPU composite v0200 | litert-lm 0.20.0, GPU | no disponible | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada: 6,03 GB para el fichero Mixed INT4 recomendado y 9,17 GB para el int8; el repo completo ocupa 60,9 GB.
- GPU recomendadas: Mac Studio M4 Max (medido); GPU compatibles con LiteRT-LM 0.19.x/0.20.0 con *composites* GPU. No se especifican modelos de NVIDIA en la información disponible.
- GPU de consumo: el tamaño de 6 GB en INT4 permite su ejecución en GPUs de consumo con al menos 8 GB de memoria, aunque no se confirma en la información proporcionada.
- Despliegue: exclusivamente mediante el runtime LiteRT-LM (versiones 0.18.0, 0.19.x y 0.20.0 según fichero); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,6 tok/s de decodificación en GPU M4 Max con litert-lm 0.18.0; las versiones composite mejoran un 24,5 % la decodificación y un 27,6 % el prefill. No hay datos de latencia en CPU ni en móviles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Terminal-Bench 2.1 | SWE-bench Verified | Licencia | Formato |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B (esta ficha) | 8,95B (texto) | 4096 (262.144 original) | 46,2 | 70,6 | MIT | `.litertlm` |
| Ornith-1.0-9B | 9B | no disponible | 43,1 | 69,4 | no disponible | `.litertlm` |
| Qwen3.5-9B | 9B | 262.144 | 21,3 | 53,2 | no disponible | safetensors |

## Limitaciones y advertencias

- Contexto reducido: estos ficheros limitan la ventana a 4096 tokens frente a los 262.144 del modelo original, lo que restringe tareas de contexto largo.
- Modo de razonamiento desactivado: la plantilla de chat incluida escribe un bloque think vacío, por lo que no se aprovecha el *thinking* nativo del modelo; además, no hay interruptor para activarlo sin romper la coherencia multi-turno.
- Solo decodificador de texto: la torre de visión y la cabeza de predicción multi-token del release original no están incluidas.
- Tool calling no confirmado: la plantilla solo se ha validado byte a byte en conversaciones sin herramientas.
- Resultados de benchmarks reportados por el fabricante: no han sido verificados de forma independiente en esta ficha.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe.
- Dependencia del runtime: requiere LiteRT-LM y versiones concretas por fichero; los ficheros `_v0190` fallan en la GPU de 0.18.1.
- Riesgo de alucinación: inherente a modelos de 9B en tareas de código y razonamiento; se recomienda revisión humana en producción.
- Licencia MIT: permite uso comercial, pero conviene verificar las obligaciones derivadas del modelo base Qwen3.5-9B, cuya licencia no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Ornith-1.5-9B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversión Ornith-1.0-9B: https://huggingface.co/litert-community/Ornith-1.0-9B
- Conversión Qwen3.5-4B: https://huggingface.co/litert-community/Qwen3.5-4B
- Conversión Qwen3.5-2B: https://huggingface.co/litert-community/Qwen3.5-2B
- Conversión Qwen3.5-0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
