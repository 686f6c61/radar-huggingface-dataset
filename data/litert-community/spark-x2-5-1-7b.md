# litert-community/Spark-X2.5-1.7B

## Resumen

Spark-X2.5-1.7B es un modelo de lenguaje denso de 1,71 mil millones de parámetros desarrollado por el SparkLLM Team de iFLYTEK, publicado en agosto de 2026 bajo licencia Apache-2.0. Se trata de un modelo orientado a razonamiento (reasoning) que resuelve problemas dentro de un bloque de pensamiento antes de emitir la respuesta final, con una arquitectura de atención híbrida que combina capas de ventana deslizante con capas de atención completa.

La versión distribuida en este repositorio, `litert-community/Spark-X2.5-1.7B`, es una conversión del modelo base `XHToken/Spark-X2.5-1.7B` al formato LiteRT-LM (`.litertlm`) para inferencia on-device con el runtime LiteRT-LM de Google. El repositorio ofrece dos ficheros cuantizados: int8 (1836 MB) e int4 con bloques de 32 (1264 MB), ambos ejecutables en CPU y GPU de dispositivos móviles y equipos de escritorio, pero sin fichero para NPU.

Su relevancia radica en que permite ejecutar un modelo de razonamiento con decodificación de decenas de tokens por segundo en un smartphone (hasta 38,2 tok/s en GPU de Galaxy S26 con int4), algo poco habitual en modelos con capacidad de razonamiento explícito. El contexto nativo del modelo original es de 1M tokens, aunque los bundles LiteRT-LM documentan un presupuesto de razonamiento de 3584 tokens en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso con atención híbrida (sliding-window 512 x3 : full x1), gates sigmoideos por cabeza en la salida de atención y MLP con GELU exacto |
| Parametros totales | 1,71B (1.71B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens en el modelo original; presupuesto de razonamiento de 3584 tokens en las pruebas de los bundles LiteRT-LM |
| Tipos de cuantizacion | int8 dinámico en lineales + embedding (1836 MB); int4 blockwise-32 + OCTAV en lineales con embedding int8 externalizado (1264 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

Spark-X2.5-1.7B es un decoder denso de 28 capas con dimensión oculta de 2048, 8 cabezas de consulta y 2 cabezas KV de 256 dimensiones, y un vocabulario atado de 131.072 entradas. La innovación arquitectónica principal es el diseño de atención híbrido: tres capas de ventana deslizante de 512 tokens por cada capa de atención completa, lo que reduce el coste de atención en contextos largos manteniendo capacidad de recuperación global. Además, incorpora gates sigmoideos por cabeza en la salida de atención y MLPs con GELU exacto en lugar de aproximaciones.

El modelo está diseñado como modelo de razonamiento: genera cadenas de pensamiento dentro de etiquetas think antes de responder, y los bundles LiteRT-LM declaran un canal `thought` en los metadatos para que el runtime separe el razonamiento de la respuesta y respete un presupuesto de pensamiento. La model card no proporciona datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a LiteRT-LM no modifica los pesos: el 15 de noviembre de 2026 se reescribió el grafo de prefill/decode para GPU manteniendo los pesos idénticos, y el 21 de septiembre de 2026 se actualizó la plantilla de chat para aceptar la forma de content-parts de la versión 0.18 sin cambios en pesos, tokenizador ni metadatos del ejecutor.

## Capacidades

- Generación de texto con modo de razonamiento explícito: resuelve problemas dentro de etiquetas think antes de dar la respuesta final, con canal `thought` separado en el bundle.
- Razonamiento matemático: la model card reporta resultados en GSM8K (76 puntos en int8, 66 en int4 en ficheros anteriores).
- Generación de código: el pipeline es text-generation y el modelo base está orientado a tareas de razonamiento general, aunque no se publican benchmarks de código específicos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modo de razonamiento con presupuesto de pensamiento permite cadenas multi-paso, aunque no se documenta integración con frameworks de agentes.
- Capacidades multilingües: no disponible (los idiomas no están listados en el repositorio).
- Inferencia on-device en CPU y GPU mediante LiteRT-LM, con delegación completa de operadores en GPU (1733 operaciones delegadas en la prueba de Galaxy S26 con int4).
- Ejecución en navegador mediante WebGPU con el fichero int4 (demo oficial de LiteRT-LM).

## Casos de uso

- Asistente de razonamiento en smartphone: el modelo puede ejecutarse localmente en un Galaxy S26 a 38,2 tok/s (int4, GPU) con 1,26 GB de descarga, lo que permite asistentes conversacionales sin conexión que resuelven problemas matemáticos o lógicos paso a paso.
- Atención al cliente en el dispositivo: con prefill de 537-546 tok/s para 1024 tokens en GPU de Galaxy S26, puede gestionar conversaciones multi-turno con contexto moderado sin enviar datos a la nube, útil para aplicaciones con requisitos de privacidad.
- Tutoría educativa offline: el modo de razonamiento con presupuesto de 3584 tokens permite explicar la resolución de problemas de matemáticas en aplicaciones educativas sin conectividad.
- Generación de texto en navegador: la demo WebGPU carga el fichero int4 (1,26 GB) y permite probar el modelo en cualquier navegador compatible con WebGPU, útil para prototipado rápido o demos interactivas.
- Procesamiento de documentos en edge: el contexto nativo de 1M tokens del modelo original (aunque limitado en la práctica por el presupuesto de los bundles) permite resumir o extraer información de documentos largos en dispositivos con recursos limitados.
- Clasificación y extracción de información en pipelines locales: con 8/8 en preguntas cortas en CPU y GPU (Apple M4 Max), es adecuado para tareas de extracción estructurada en aplicaciones de escritorio o móviles con requisitos de latencia baja (TTFT de 112 ms en Mac Studio M4 Max GPU).
- Razonamiento en entornos con GPU de escritorio: en Mac Studio M4 Max alcanza 103,6 tok/s en decodificación (int4, GPU), lo que permite usarlo como modelo local para tareas de razonamiento en estaciones de trabajo Apple Silicon.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks estándar (MMLU, HumanEval, etc.), pero sí datos de rendimiento medido en dispositivo y resultados de GSM8K y corrección en preguntas cortas:

| Metrica | int8 | int4 | Notas |
|---|---|---|---|
| GSM8K | 76 (paridad con bf16) | 66 | Ficheros anteriores; la caída de int4 se atribuye en parte a cadenas de razonamiento más largas que agotan el presupuesto de 3584 tokens |
| Preguntas cortas (8) | 8/8 CPU, 8/8 GPU | 8/8 CPU, 8/8 GPU | Apple M4 Max, litert-lm 0.17.0 CLI, greedy, thinking on; referencia bf16 PyTorch: 8/8 |
| Decode Galaxy S26 GPU | 27,7 tok/s | 38,2 tok/s | LiteRT-LM v0.19.0, ficheros nuevos |
| Prefill 1024 tokens Galaxy S26 GPU | 537 tok/s | 546 tok/s | LiteRT-LM v0.19.0, ficheros nuevos |
| Decode Galaxy S26 CPU | 13,8-16,2 tok/s | 15,9-18,1 tok/s | Tres iteraciones |
| Decode Mac Studio M4 Max GPU | 95,8 tok/s | 103,6 tok/s | Ficheros anteriores, LiteRT-LM 0.17.0 |
| Prefill Mac Studio M4 Max GPU | 2308 tok/s | 2492 tok/s | Ficheros anteriores |
| TTFT Mac Studio M4 Max GPU | 121 ms | 112 ms | Ficheros anteriores |
| Decode Pixel 11 Pro GPU | 12,6-12,7 tok/s | 7,50-8,44 tok/s | Ficheros nuevos; int4 más lento en este dispositivo |
| iPhone 17 Pro | no reportado | 8/8 en ambos backends | Fichero anterior |

En Galaxy S26 la GPU es la ruta más rápida: decodifica 1,7-2,0x más rápido que la CPU con int8 y 2,1-2,4x con int4, y hace prefill 1,3-2,3x y 2,9-5,3x más rápido respectivamente. El pico de memoria del proceso (`VmHWM`) en Galaxy S26 fue de 1,07 GB (int8) y 1,12 GB (int4) en GPU, frente a 3,31 GB y 2,42 GB en CPU; la asignación de GPU subió 2,67 GB (int8) y 1,89-1,95 GB (int4).

## Requisitos de hardware

- VRAM/RAM estimada: 1,26 GB de descarga para int4 y 1,84 GB para int8; en Galaxy S26 el pico de memoria del proceso en GPU fue de 1,07-1,12 GB con asignación de GPU de 1,89-2,67 GB. En CPU el pico sube a 2,42-3,31 GB.
- GPU recomendadas: funciona en GPU móviles (Galaxy S26, Pixel 11 Pro, iPhone 17 Pro) y en Apple Silicon (Mac Studio M4 Max). No se documentan pruebas en A100, H100 ni RTX 4090; el formato LiteRT-LM está orientado a edge, no a servidores.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~2 GB de memoria libre para int4 y ~3 GB para int8, incluidas GPU integradas de móviles y Apple Silicon.
- Opciones de despliegue: LiteRT-LM (runtime oficial, CLI y API), WebGPU en navegador mediante la demo oficial, y ejecución en CPU o GPU del dispositivo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato `.litertlm`.
- Latencia y throughput: TTFT de 112-121 ms en Mac Studio M4 Max GPU; 400-520 ms en Galaxy S26 GPU (ficheros anteriores); 1,37-2,65 s en Galaxy S26 CPU. Decode de 95,8-103,6 tok/s en Mac Studio M4 Max GPU y 27,7-38,2 tok/s en Galaxy S26 GPU con los ficheros nuevos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Como referencia de categoría, el modelo compite con otros modelos de razonamiento de ~1-2B parámetros para edge, pero no se han publicado comparativas directas en la model card.

| Modelo | Parametros | Contexto | Licencia | Formato edge | Datos comparativos |
|---|---|---|---|---|---|
| Spark-X2.5-1.7B (LiteRT-LM) | 1,71B | 1M (original); 3584 tokens de razonamiento en pruebas | Apache-2.0 | `.litertlm` (int4/int8) | GSM8K 76 (int8), 66 (int4) |
| Alternativas de ~1-2B para edge | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo entrenado por iFLYTEK sin datos de composición del dataset, no se puede evaluar el sesgo lingüístico o cultural.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el modo de razonamiento puede reducir errores en matemáticas, pero no hay datos sobre alucinación en conocimiento general.
- Limitaciones de contexto: aunque el modelo original soporta 1M tokens, los bundles LiteRT-LM están probados con un presupuesto de razonamiento de 3584 tokens; las cadenas de razonamiento largas pueden agotar este presupuesto y degradar la precisión (la caída de 10 puntos en GSM8K de int8 a int4 se atribuye en parte a esto).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base es de iFLYTEK y se debe verificar el cumplimiento de atribución.
- Caveats para producción: el repositorio no incluye fichero para NPU; el rendimiento de int4 es peor que int8 en Pixel 11 Pro GPU (7,50-8,44 vs 12,6-12,7 tok/s), por lo que la elección de cuantización depende del dispositivo. Los ficheros se actualizaron el 15 de noviembre de 2026 reescribiendo el grafo para GPU, y las pruebas con versiones anteriores del runtime no se realizaron. El repositorio ocupa 15,5 GB en total, aunque cada fichero individual es de 1,26-1,84 GB.
- Idiomas: no se listan idiomas soportados, lo que impide garantizar cobertura multilingüe más allá del inglés (idioma presumible de entrenamiento, no confirmado).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Spark-X2.5-1.7B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Spark-X2.5-1.7B
- Registro de pruebas edge-compat (int4): https://github.com/john-rocky/edge-compat/blob/main/cards/spark-x2.5-1.7b-int4/CARD.md
- Registro de pruebas edge-compat (int8): https://github.com/john-rocky/edge-compat/blob/main/cards/spark-x2.5-1.7b-int8/CARD.md
