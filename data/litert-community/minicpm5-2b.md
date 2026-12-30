# litert-community/MiniCPM5-2B

## Resumen

MiniCPM5-2B (LiteRT-LM) es la conversion del modelo openbmb/MiniCPM5-2B al formato .litertlm de LiteRT-LM (antes TensorFlow Lite), optimizada para inferencia completamente en dispositivo en hardware movil y de borde. El repositorio, alojado en litert-community, distribuye seis variantes cuantizadas en int4 e int8 con tamanos de 1,54 GB a 2,56 GB, cubriendo GPU de Mac, GPU de Android, CPU de escritorio y iPhone.

El modelo original tiene 2B parametros y soporta generacion de texto con modo de razonamiento (canal de pensamiento y `ThinkingConfig` en LiteRT-LM), con soporte oficial para ingles y chino. Su relevancia actual reside en que permite ejecutar un modelo de 2B con razonamiento en un telefono o portatil sin conexion, con velocidades medidas de 147 tokens por segundo (int8) y 234 tokens por segundo (int4) en la GPU de un Apple M5 Max.

La licencia es Apache 2.0 y la conversion la mantiene la comunidad litert-community a partir del modelo base de OpenBMB. Cuenta con 19 likes y 0 descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MiniCPM5-2B, tipo de modelo `minicpm5` en LiteRT-LM) |
| Parametros totales | 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (graph exportado con longitudes de prefill de 1.024 y 128 tokens) |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en lineales e int8 en embeddings; int4 GPTQ blockwise-32; int8 dinamico canal-a-canal (`dynamic_wi8_afp32`) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, derivado de TensorFlow Lite) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO). La arquitectura es un transformer compacto de 2B parametros reconvertido a grafos de LiteRT-LM con compuestos de GPU y longitudes de prefill fijas de 1.024 y 128 tokens en los ficheros `_v0200`.

Las innovaciones tecnicas destacables se centran en la cuantizacion y el grafo de inferencia: int4 blockwise-32 combinado con OCTAV en las capas lineales, GPTQ para ajustar los pesos cuantizados en lugar de un redondeo simple, fusion de las operaciones de query, key y value en una sola, y fusion de gate y up en otra (en los grafos `_v0200` y derivados). Los ficheros int8 usan cuantizacion dinamica `dynamic_wi8_afp32` sobre lineales, embeddings y lm_head. El canal de pensamiento se expone mediante el tipo de modelo `minicpm5` y `ThinkingConfig` en LiteRT-LM.

## Capacidades

- Generacion de texto en ingles y chino.
- Modo de razonamiento mediante canal de pensamiento y `ThinkingConfig` (etiquetas think gestionadas por LiteRT-LM).
- Ejecucion completamente on-device sin conexion ni red, sobre CPU y GPU de movil/escritorio.
- Soporte de plantillas de mensaje con contenido multimparte (el template de `MiniCPM5-2B_int4.litertlm` lee el contenido del mensaje como lista de partes; requiere LiteRT-LM 0.18.0 o superior).
- Compatibilidad con los backends GPU de Mac (composites GPU), GPU de Android (Galaxy S26 con Snapdragon, Pixel 11 Pro), CPU Linux y GPU de iPhone 18 Pro.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Asistente offline en telefono Android: el fichero int4 de 1,55 GB se ejecuta en la GPU de un Snapdragon (validado en Galaxy S26) con LiteRT-LM 0.20.1/0.20.2, permitiendo respuestas locales sin consentimiento de datos en la nube.
- Aplicacion de razonamiento en el movil: usar `MiniCPM5-2B_int8.litertlm` (2,55 GB) cuando el razonamiento debe completarse con mayor fidelidad; la documentacion recomienda int8 explicitamente para ese caso.
- Inferencia en Mac de gama alta: `MiniCPM5-2B_int4_mac_gpu_v0200.litertlm` (1,54 GB) sobre la GPU de Apple Silicon, con 234 tokens/s medidos en M5 Max, adecuado para asistentes embebidos en aplicaciones de escritorio Mac.
- Despliegue en iPhone: `MiniCPM5-2B_int4_v0200.litertlm` validado en iPhone 18 Pro con LiteRT-LM 0.20.1, para apps de iOS con inferencia local y memoria pico reducida.
- Servicio en CPU Linux sin GPU: `MiniCPM5-2B_int4.litertlm` o `MiniCPM5-2B_int8.litertlm` sobre LiteRT-LM 0.18–0.20, para entornos edge o contenedores sin acelerador.
- Prototipado de flujos con razonamiento en hardware movil: los ficheros int8 `_v0200` combinados con `ThinkingConfig` permiten probar cadenas de pensamiento en GPU de Mac y Android con LiteRT-LM 0.19.0+.
- Evaluacion comparativa de cuantizaciones int4 frente a int8 en el mismo dispositivo: la documentacion describe como medir los ficheros `mac_gpu` frente a `gptq` y elegir el mas rapido en LiteRT-LM posterior a 0.21.

## Benchmarks y rendimiento

| Escenario | Fichero | Resultado |
|---|---|---|
| GPU de Apple M5 Max | int8 (`MiniCPM5-2B_int8_v0200.litertlm`) | 147 tokens/s |
| GPU de Apple M5 Max | int4 para Mac (`MiniCPM5-2B_int4_mac_gpu_v0200.litertlm`) | 234 tokens/s |
| Prompt de 1.024 tokens, GPU de Mac, Galaxy S26, Pixel 11 Pro, iPhone 18 Pro | `MiniCPM5-2B_int4_v0200.litertlm` | prefill mas rapido y escritura mas rapida que `MiniCPM5-2B_int4.litertlm` (sin cifras concretas) |
| Prompt de 1.307 tokens, CPU Linux, LiteRT-LM 0.20.1 | `MiniCPM5-2B_int4_v0200.litertlm` | memoria pico inferior que `MiniCPM5-2B_int4.litertlm`; velocidad no comparada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas comprobaciones de correccion documentadas son preguntas sencillas sobre la capital de Francia, respondidas correctamente como Paris en todos los dispositivos y versiones probados.

## Requisitos de hardware

- VRAM/tamano de fichero: int4 de 1,54 GB (Mac GPU) o 1,55 GB (CPU/Android/iPhone); int8 de 2,55 GB (CPU) o 2,56 GB (GPU).
- GPU recomendadas: GPU de Apple Silicon (Mac), GPU de telefonos Android (Snapdragon en Galaxy S26, Pixel 11 Pro), GPU de iPhone 18 Pro (validado con int4 `_v0200`); el repositorio no menciona GPU de escritorio NVIDIA ni AMD.
- Ejecucion en consumer: si; esta disenado para telefonos y Macs de consumo, no requiere acelerador de datacenter. En CPU Linux funciona con LiteRT-LM 0.18–0.20.
- Opciones de despliegue: LiteRT-LM 0.16 en adelante (int8), 0.18.0 en adelante para `MiniCPM5-2B_int4.litertlm`, 0.19.0 para los `_v0200` salvo el de Mac que exige 0.20.0 y mas; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 147 tokens/s (int8) y 234 tokens/s (int4 Mac) en GPU de Apple M5 Max; sin datos de throughput en Android, iPhone ni CPU.
- Almacenamiento del repositorio: 23,9 GB totales por la presencia de las seis variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| litert-community/MiniCPM5-2B | 2B | no disponible | Apache 2.0 | `.litertlm` | Conversion LiteRT-LM del modelo base; 1,54–2,56 GB por variante |
| openbmb/MiniCPM5-2B | 2B | no disponible | no disponible | safetensors (formato base estandar) | Modelo base del que deriva esta conversion |
| mlboydaisuke/MiniCPM5-2B-LiteRT | 2B | no disponible | no disponible | LiteRT | Conversion citada como origen del fichero int4 de este repositorio |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria ejecutables en LiteRT-LM.

## Limitaciones y advertencias

- Solo se documentan capacidades de generacion de texto; no hay tool calling, agentes, vision ni audio en la informacion disponible.
- Idiomas limitados a ingles y chino; no se garantiza rendimiento en castellano.
- Las cifras de velocidad solo cubren GPU de Apple M5 Max; el rendimiento en Android, iPhone y CPU no esta cuantificado (solo se indica cualitativamente que `_v0200` es mas rapido en prefill y generacion en dispositivos moviles).
- Compatibilidad de versiones fragil: cada fichero exige una version minima distinta de LiteRT-LM (0.16, 0.18.0, 0.19.0, 0.20.0); usar versiones demasiado antiguas rompe la creacion de conversacion o la lectura de plantillas.
- `MiniCPM5-2B_int4_gptq_v0200.litertlm` no se ha probado en iPhone; ningun fichero int8 se ha probado en iPhone; los tres ficheros int4 `_v0200` no se han probado en GPU de PC Windows o Linux.
- En CPU Linux no se ha comparado la velocidad entre `MiniCPM5-2B_int4_v0200.litertlm` e `MiniCPM5-2B_int4.litertlm`, por lo que la documentacion mantiene el fichero antiguo para ese caso.
- Riesgo de alucinacion y sesgos propios de un modelo de 2B: no se documentan evaluaciones de sesgo ni tasas de alucinacion.
- No se documenta la longitud de contexto del modelo; los grafos fijan prefills de 1.024 y 128 tokens, lo que limita el tamano de prompt efectivo en estas exportaciones.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio (no disponibles aqui).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/MiniCPM5-2B
- Repositorio Hugging Face del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Documentacion LiteRT-LM: https://ai.google.dev/edge/litert-lm
- Repositorio LiteRT-LM (rama/commit de referencia): https://github.com/google-ai-edge/LiteRT-LM/tree/4a363c07/models/minicpm5
- Instrucciones de conversion de MiniCPM5 en LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/blob/main/models/minicpm5/README.md#model-conversion
- Paper asociado (arxiv:2506.07900): https://arxiv.org/abs/2506.07900
- Conversion de origen del int4: https://huggingface.co/mlboydaisuke/MiniCPM5-2B-LiteRT
