# loom-draft/unsloth-Qwen3.5-35B-A3B-loom

## Resumen

El repositorio `loom-draft/unsloth-Qwen3.5-35B-A3B-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` más una tarjeta `model.json`) para el checkpoint GGUF sin modificar `unsloth/Qwen3.5-35B-A3B-GGUF`, en su cuantización `Q4_K_M`. Lo publica el usuario `loom-draft` y está generado con la herramienta `loom-next`, que produce el paquete de forma automática sin intervención de un LLM en el bucle. El objetivo es servir el modelo Qwen3.5-35B-A3B sobre GPUs AMD concretas: el APU Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El interés del paquete es de rendimiento e infraestructura, no de capacidades nuevas del modelo: la model card compara el motor de inferencia Loom (a través de `loom-serve`, versión `hrx-loom 0.2.0`) contra llama.cpp ROCm `b1374` usando el mismo GGUF y los mismos prompts. Según esas mediciones, Loom obtiene entre un 22 % y un 55 % más de velocidad de decodificación y entre un 77 % y un 102 % más de velocidad de prefill, con decodificación especulativa mediante un drafter DFlash.

El modelo subyacente es un Qwen3.5-35B-A3B en arquitectura MoE (35 000 millones de parámetros totales, 3 000 millones activos por token, según la nomenclatura del ID), multimodal de entrada imagen-texto, con licencia MIT. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los pesos no están alojados en el propio repo sino referenciados desde el checkpoint base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 35B (según el ID del modelo) |
| Parámetros activos | 3B (A3B, según el ID del modelo) |
| Longitud de contexto | 65 536 tokens (valor usado en los argumentos de llama.cpp de la comparativa: `-c 65536`); contexto nativo del modelo base no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) en el checkpoint empaquetado; otras cuantizaciones del base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.5-35B-A3B-Q4_K_M.gguf`), empaquetado como programas `.loom` + `model.json` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Motor de inferencia | `loom-serve` (paquete `hrx-loom[hf]==0.2.0`) |
| Decodificación especulativa | DFlash (`Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF`, Q4_K_M), profundidad de draft 3 en Loom |
| Modelo base | `unsloth/Qwen3.5-35B-A3B-GGUF` |

## Arquitectura y entrenamiento

El paquete no aporta entrenamiento propio: reutiliza el checkpoint `unsloth/Qwen3.5-35B-A3B-GGUF` sin modificaciones. Por la nomenclatura del ID, el modelo subyacente es un Mixture of Experts con 35B parámetros totales y 3B activos por token, y pipeline `image-text-to-text`, es decir, acepta imágenes y texto como entrada. La model card no detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base y no están disponibles en la información proporcionada.

La innovación técnica del paquete está en el runtime: `loom-next` genera programas `.loom` específicos por dispositivo (variantes `chat` para Strix Halo y `chat-r9700` para R9700) y `loom-serve` los ejecuta con opciones como `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico) y `--parameter_mode=preload` (carga de pesos en host). La comparativa usa decodificación especulativa con un drafter DFlash en ambos motores, con profundidades distintas (3 en Loom, `--spec-draft-n-max 7` en llama.cpp), y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`).

## Capacidades

- Generación de texto y conversación multi-turno vía API compatible con OpenAI (`/v1/chat/completions`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`); el alcance exacto de visión no está detallado en la model card.
- Modo de razonamiento opcional, controlable con `chat_template_kwargs: {"enable_thinking": false}`; la card usa etiquetas think para este modo.
- Procesamiento de prompts largos: la comparativa mide prefill con documentos de hasta 32k tokens.
- Servicio concurrente: la comparativa incluye una prueba de 4 streams en paralelo.
- Decodificación especulativa con drafter DFlash para acelerar la generación en un solo stream.
- Capacidades de tool calling, agentes, código o matemáticas del modelo base: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue local en Strix Halo: servir el modelo en un APU Ryzen AI Max+ 395 con `loom-fetch` y `loom-serve`, obteniendo 83,2 tok/s de decodificación en prompt corto frente a 53,6 tok/s de llama.cpp, útil para asistentes interactivos en estación de trabajo.
- Procesamiento de documentos largos: con 2 754,8 tok/s de prefill en documentos de 8k tokens, el paquete es adecuado para resumir o extraer información de informes y contratos en local antes de generar la respuesta.
- Despliegue en Radeon AI PRO R9700: la variante `chat-r9700` está pensada para esta GPU de 32 GB, lo que permite montar un nodo de inferencia dedicado con el mismo GGUF Q4_K_M.
- Servicio multiusuario ligero: la prueba de 4 streams con 166,2 tok/s agregados en Loom lo hace viable para un pequeño equipo interno con cargas conversacionales moderadas.
- Evaluación comparativa de motores de inferencia: al fijar el mismo GGUF, los mismos prompts y el mismo runner, el paquete sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm en hardware AMD.
- Flujos con entrada de imágenes: al ser un modelo image-text-to-text, puede emplearse para describir capturas, extraer texto de imágenes o responder preguntas sobre ellas, aunque la card no detalla la resolución ni el número de imágenes admitidas.
- Integración vía API OpenAI: cualquier cliente compatible puede apuntar a `http://127.0.0.1:8080/v1/chat/completions`, lo que facilita prototipos rápidos sin cambiar el código de la aplicación.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151), Loom frente a llama.cpp ROCm `b1374`, mismo GGUF y mismos prompts; mediana de 3 sesiones, medida el 2026-11-27:

| Métrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 53,6 | 83,2 | +55 % |
| Decode tok/s, contexto 2k | 51,3 | 72,0 | +40 % |
| Decode tok/s, contexto 32k | 41,2 | 50,1 | +22 % |
| Prefill tok/s, documento 1k | 1 263,2 | 2 236,5 | +77 % |
| Prefill tok/s, documento 2k | 1 359,1 | 2 448,6 | +80 % |
| Prefill tok/s, documento 8k | 1 362,1 | 2 754,8 | +102 % |
| Prefill tok/s, documento 16k | 1 260,2 | 2 438,3 | +93 % |
| Prefill tok/s, documento 32k | 1 075,8 | 2 117,5 | +97 % |
| 4 streams, decode agregado tok/s | 128,8 | 166,2 | +29 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La fila de tokens aceptados por decodificación especulativa figura como «n/a» en la tabla de la card.

## Requisitos de hardware

- GPUs soportadas explícitamente: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se mencionan otras.
- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 35B parámetros, y la variante R9700 asume una GPU de 32 GB.
- Cabe en GPU de consumo: no disponible; las dos plataformas citadas son APU de gama alta y GPU profesional, no tarjetas de consumo convencionales.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, `loom-fetch` para descargar el paquete y `loom-serve` para servirlo; API compatible con OpenAI en el puerto 8080. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Opciones de servicio recomendadas en la card: `--pool_backing=fixed`, `--parameter_mode=preload` y `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU).
- Throughput y latencia: ver tabla de benchmarks; 83,2 tok/s de decode en prompt corto y hasta 2 754,8 tok/s de prefill en documentos de 8k en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (este paquete Loom) | 35B totales / 3B activos | 65 536 (configuración medida) | MIT | Paquete Loom para Strix Halo y R9700 | Optimizado para `loom-serve`; +22 % a +55 % en decode frente a llama.cpp ROCm |
| Qwen3.5-35B-A3B (GGUF de unsloth, vía llama.cpp) | 35B totales / 3B activos | Configurable en llama.cpp | MIT | GGUF genérico, multiplataforma | Referencia de la comparativa; 53,6 tok/s de decode en prompt corto en Strix Halo |
| Otros modelos de ~30-35B con MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa de calidad frente a otros modelos de la misma categoría no está disponible; la única comparación publicada es de rendimiento del motor, no del modelo.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: el tamaño del repo es de 0,0 GB y el paquete referencia el GGUF de `unsloth/Qwen3.5-35B-A3B-GGUF`; hay que descargarlo aparte con `loom-fetch`.
- Soporte de hardware muy restringido: solo se documentan Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no hay garantía de funcionamiento en otras GPUs AMD ni en NVIDIA.
- Dependencia de una versión concreta del runtime (`hrx-loom[hf]==0.2.0`) y de un commit de `hrx-system` que la propia card marca como «unknown, recovered», lo que dificulta la reproducibilidad exacta.
- Las cifras de rendimiento se midieron en runners de AMD DevLab que difieren entre sesiones, con solo 3 sesiones por valor y un margen de ruido declarado de ±3 %.
- Las comparativas usan configuraciones de decodificación especulativa distintas en cada motor (profundidad 3 en Loom frente a `--spec-draft-n-max 7` en llama.cpp), lo que limita la comparación directa.
- El modelo subyacente es Qwen3.5-35B-A3B, por lo que hereda sus sesgos y su riesgo de alucinación; la card no documenta evaluaciones de seguridad ni de sesgo.
- Idiomas soportados no documentados; no se puede confirmar el rendimiento en castellano.
- Aunque la licencia es MIT, conviene verificar las condiciones del checkpoint base de Qwen y del drafter DFlash antes de un uso comercial.
- El modo de razonamiento está activado por defecto salvo que se envíe `enable_thinking: false`; en producción conviene fijarlo explícitamente para controlar latencia y coste.
- Repositorio sin descargas ni likes y creado en noviembre de 2026: no hay evidencia de uso en producción ni de mantenimiento a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-35B-A3B-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF
- Drafter DFlash: https://huggingface.co/Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-next: https://github.com/loom-fun/loom-next
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-next/actions/runs/46034874849
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
