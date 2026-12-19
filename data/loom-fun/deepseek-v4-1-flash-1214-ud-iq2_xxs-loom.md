# loom-fun/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-loom

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario loom-fun, que empaqueta el checkpoint GGUF cuantizado en IQ2_XXS de DeepSeek-V4.1-Flash-1214, originalmente distribuido por unsloth, junto con un drafter DSpark Q8_0 para decodificacion especulativa. No es un modelo nuevo: es una distribucion optimizada para ejecutar el modelo base en hardware AMD con memoria unificada.

El paquete esta orientado especificamente a la APU AMD Ryzen AI Max+ 495 "Gorgon Halo" (gfx1151) con 192 GB de memoria unificada, y se sirve mediante el runtime `hrx-loom 0.3.0` con el comando `loom-serve`. Ofrece cuatro presets de inferencia: decodificacion especulativa acoplada Gumbel-Max a 256K de contexto (`igpu-dspark`, por defecto), generacion autoregresiva simple a 256K (`igpu-dt140`), autoregresiva nativa a 1M de contexto (`igpu-dt140-1m`) y una referencia Gumbel-AR (`igpu-gumbel-ar`).

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de gran tamano cuantizado a 2 bits con contexto de hasta 1.048.576 tokens en una APU de consumo profesional con memoria unificada, alcanzando entre 28 y 32 tokens por segundo en decodificacion especulativa y mas de 1.400 tokens por segundo en prefill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas MoE (se infieren kernels MoE WMMA en la model card; detalles exactos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (presets por defecto); 1.048.576 tokens en `igpu-dt140-1m` |
| Tipos de cuantizacion | IQ2_XXS (checkpoint base); drafter DSpark en Q8_0; KV cache FP4/FP8 en presets AR |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards) + drafter GGUF Q8_0 + tokenizer, empaquetados como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1214 ni su proceso de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO). La model card del paquete Loom menciona explicitamente la existencia de kernels MoE WMMA para IQ2_XXS, IQ2_XS, IQ1_S y Q2_K, lo que confirma que el modelo emplea capas de mezcla de expertos, pero no se especifica el numero de expertos ni los parametros activos por token.

La innovacion tecnica destacable de este paquete es la decodificacion especulativa acoplada Gumbel-Max con un drafter DSpark Q8_0 (`draft_depth=5`), que combina kernels de verificacion densos y MoE por lotes con muestreo de tokens especulativos. El preset `igpu-dspark` sirve como modo por defecto y logra entre 28 y 32 tok/s en decodificacion, frente a los aproximadamente 20 tok/s del modo autoregresivo simple. El paquete tambien incluye kernels de prefill denso Q8_0 y lineal BF16 WMMA optimizados para el iGPU gfx1151.

## Capacidades

- Generacion de texto autoregresiva en modo texto (la entrada de imagen esta anunciada para una actualizacion posterior mediante el preset `igpu-vision`, no disponible en esta release).
- Razonamiento y generacion de codigo: capacidades inferidas del modelo base DeepSeek-V4.1-Flash-1214, aunque no se documentan explicitamente en la model card del paquete.
- Contexto largo: soporte nativo de hasta 1.048.576 tokens en el preset `igpu-dt140-1m`, validado con una prueba de recuperacion de aguja en 999.989 tokens.
- Decodificacion especulativa con drafter DSpark Q8_0 y profundidad de borrador 5.
- Modos de muestreo configurables (`temperature`, `top_p`) y decodificacion greedy.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos extensos en local: con 1.048.576 tokens de contexto en `igpu-dt140-1m`, el modelo puede ingerir libros completos, expedientes o bases de codigo en una sola pasada y responder preguntas sobre ellos sin fragmentacion, todo en una APU AMD con memoria unificada.
- Asistentes de codigo sobre repositorios grandes: el contexto de 256K por defecto permite cargar varios modulos y ficheros de un proyecto en la ventana de contexto para tareas de refactorizacion, explicacion o generacion de pruebas, manteniendo la inferencia en hardware local.
- Analisis de contratos y documentacion legal: la combinacion de contexto largo y decodificacion a 28-32 tok/s permite resumir y extraer clausulas de documentos de cientos de paginas en tiempos interactivos.
- Servicio de chat local con baja latencia: el preset `igpu-dspark` con decodificacion especulativa ofrece unos 30 tok/s, suficiente para conversaciones multi-turno fluidas en un entorno de escritorio o estacion de trabajo.
- Prototipado de agentes con contexto acumulado: la ventana de 256K permite mantener historiales largos de herramientas y observaciones sin truncar, util para iterar sobre flujos de razonamiento multi-paso.
- Investigacion sobre cuantizacion extrema: el checkpoint IQ2_XXS sirve como banco de pruebas para evaluar la degradacion de calidad a 2 bits en tareas de recuperacion de aguja y generacion, comparando los presets especulativos y autoregresivos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en una APU local con memoria unificada, el paquete evita el envio de datos a la nube, adecuado para datos sensibles.

## Benchmarks y rendimiento

Los datos de rendimiento publicados corresponden a la APU AMD Ryzen AI Max+ 495 "Gorgon Halo" (gfx1151), 192 GB de memoria unificada, `hrx-loom 0.3.0`, perfil de energia `performance`, `prefill_capacity=4096`, `rows=1`, C1 y prefill en frio (sin caches de prefijo ni de sesion).

Decodificacion especulativa (`igpu-dspark`, `draft_depth=5`, `temperature=1.0`, `top_p=1.0`, 128 tokens de salida):

| Tokens de prompt | Preset | Prefill tok/s | Decode tok/s | Ejecuciones |
|---:|---|---:|---:|---:|
| 2.065 | `igpu-dspark` | 1146,5 (1120,5-1148,1) | 28,84 (28,83-32,52) | 3 |
| 8.206 | `igpu-dspark` | 1329,9 (1319,8-1340,0) | 30,38 (29,59-31,17) | 2 |
| 32.782 | `igpu-dspark` | 1427,2 | 31,97 | 1 |
| 65.550 | `igpu-dspark` | 1436,9 (1432,4-1437,9) | 31,76 (28,71-36,82) | 3 |
| 131.086 | `igpu-dspark` | 1394,2 | 29,54 | 1 |
| 255.014 | `igpu-dspark` | 1269,3 | 28,42 | 1 |

Autoregresivo simple (`igpu-dt140` / `igpu-dt140-1m`, `draft_depth=0`):

| Tokens de prompt | Preset | Prefill tok/s | TTFT | Decode tok/s | Ejecuciones |
|---:|---|---:|---:|---:|---:|
| 2.052 (muestreo por defecto) | `igpu-dt140` | no disponible | no disponible | 20,05 (20,03-20,05) | 3 |
| 2.052 (greedy) | `igpu-dt140` | 1094,1 (1088,7-1100,3) | 1,88 s | 20,15 (20,08-20,16) | 3 |
| 6.148 (greedy) | `igpu-dt140` | 1338,8 (1338,3-1340,1) | 4,59 s | no disponible | 3 |
| 999.989 | `igpu-dt140-1m` | 930,99 | 1074,1 s | no disponible | 1 |

Tiempo de carga del modelo (`igpu-dt140-1m`, contexto de 1.048.576, en frio): 9,33 s.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada libre requerida antes del lanzamiento, para preservar al menos 8 GiB de margen del sistema:
  - `igpu-dspark`: >= 177 GiB libres (153,29 GiB de backbone residente + 7,43 GiB de drafter Q8_0 + KV/workspace de 256K; huella pico aproximada de 168,6 GiB).
  - Presets AR simples (`igpu-dt140`, `igpu-dt140-1m`, `igpu-gumbel-ar`): >= 170 GiB libres (huella pico aproximada de 160,4 GiB).
- GPU/APU objetivo: AMD Ryzen AI Max+ 495 "Gorgon Halo" (gfx1151) con 192 GB de memoria unificada. No se documenta soporte para otras GPU (A100, H100, RTX 4090, etc.).
- No cabe en GPU de consumo con VRAM discreta convencional (24 GB o menos); requiere el entorno de memoria unificada de la APU objetivo.
- Opciones de despliegue: runtime `hrx-loom 0.3.0` (compilacion desde fuente; release `hrx-loom[hf]==0.3.0` pendiente de publicacion) con `loom-fetch` y `loom-serve`, dispositivo `amdgpu://`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 930 a 1.437 tok/s segun preset y longitud de prompt; decodificacion de 28 a 32 tok/s con `igpu-dspark` y de aproximadamente 20 tok/s en modo AR simple; TTFT de 1,88 s para 2.052 tokens y de 1.074,1 s para 999.989 tokens en `igpu-dt140-1m`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones completas del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con modelos alternativos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-loom | no disponible | 262.144 (1.048.576 en `igpu-dt140-1m`) | MIT | Hugging Face, formato Loom |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF (modelo base) | no disponible | no disponible | no disponible | Hugging Face, formato GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS a 2 bits implica una degradacion de calidad potencialmente significativa frente al modelo en precision completa; no se publican evaluaciones de calidad que la cuantifiquen.
- La release actual es solo de texto: la entrada de imagen (`igpu-vision`) esta anunciada para una actualizacion posterior y no esta disponible.
- Requiere hardware muy especifico (AMD Ryzen AI Max+ 495 "Gorgon Halo" con 192 GB de memoria unificada) y el runtime `hrx-loom 0.3.0`, que debe compilarse desde fuente; no hay soporte documentado para otras GPU ni runtimes.
- La huella de memoria pico (aproximadamente 168,6 GiB en `igpu-dspark`) deja un margen reducido sobre los 192 GB totales, lo que limita la ejecucion concurrente de otras cargas.
- El preset de 1M de contexto (`igpu-dt140-1m`) desactiva las caches y presenta un TTFT de 1.074,1 s para prompts de casi un millon de tokens, lo que lo hace inadecuado para uso interactivo.
- No se documentan sesgos conocidos, idiomas soportados ni resultados de benchmarks de calidad; el riesgo de alucinacion es el propio del modelo base y no se ha evaluado en esta distribucion.
- La licencia MIT del paquete no exime de verificar las condiciones de licencia del modelo base DeepSeek-V4.1-Flash-1214 y del checkpoint de unsloth antes de un uso comercial.
- El paquete tiene 386 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-fun/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-loom
- Modelo base GGUF (unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Documentacion de Loom: https://loom-fun.github.io/loom-dev/
- Repositorio loom-skills: https://github.com/loom-fun/loom-skills
