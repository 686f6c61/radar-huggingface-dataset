# loom-draft/mradermacher-Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-loom

## Resumen

El modelo `loom-draft/mradermacher-Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-loom` es un paquete de despliegue en formato Loom que empaqueta, sin modificaciones, el checkpoint GGUF cuantizado en Q4_K_M de `mradermacher/Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-GGUF`. El modelo subyacente es un fine-tune de Mistral-Nemo-2407-12B, un transformer denso de 12.000 millones de parametros con ventana de contexto larga, orientado a generacion de texto, razonamiento con etiquetas think y conversacion con contenido filtrado. Lo publica el usuario `loom-draft` el 26 de diciembre de 2026 con licencia MIT.

La relevancia de este repositorio no reside en el modelo en si, sino en el formato: los ficheros `.loom` y el `model.json` los genera `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) para su ejecucion en GPUs AMD Strix Halo mediante `loom-serve` o Lemonade. La model card documenta una comparativa de rendimiento frente a llama.cpp ROCm `llamacpp-rocm/b1418` en runners AMD DevLab Dispatch a 85 W, con 26,1-27,5 tok/s en decodificacion y hasta 549,1 tok/s en prefill de 1k tokens. El paquete es experimental: requiere una compilacion concreta de `loom-serve` porque la release publicada hrx-loom 0.3.0 no puede servirlo todavia.

El repositorio tiene 303 descargas, 0 likes y un tamano de 0,0 GB reportado por la plataforma, lo que sugiere que los binarios no estan completos o no se han medido correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-Nemo-2407-12B, fine-tune) |
| Parametros totales | 12.000 millones (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (empaquetado en Loom) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete Loom no modifica los pesos: contiene el mismo fichero `Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC.Q4_K_M.gguf` publicado por `mradermacher`, generado con `loom-port` sin LLM en el bucle. El modelo base es Mistral-Nemo-2407-12B, un transformer denso de 12B de Mistral AI y NVIDIA, sobre el que se ha aplicado un fine-tune orientado a razonamiento con etiquetas think y a eliminar restricciones de contenido. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del fine-tune. El runtime que si introduce cambios tecnicos es `loom-serve`: decodificacion sobre AMD Strix Halo con espera activa (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto y conversacion multi-turno por API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento con etiquetas think: el nombre del modelo indica que se ha entrenado para emitir cadenas de razonamiento, aunque la tabla de features del paquete marca "reasoning / thinking" como "not applicable" (no se ha validado en este runtime).
- Contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no soportado en este paquete.
- Vision, audio y decoding especulativo: no soportados en este paquete.
- Multilingue: no disponible (no se listan idiomas en los metadatos).

## Casos de uso

- Inferencia local en AMD Strix Halo: unico escenario confirmado por la documentacion, con `loom-serve --device=amdgpu://` o Lemonade, para obtener 26-27 tok/s de decodificacion a 85 W sin CUDA.
- Procesado de documentos largos de hasta 32k tokens en local: el paquete alcanza 82,9 tok/s de prefill a 32k y 155,0 tok/s a 16k, suficiente para resumir informes extensos en una pasada.
- Asistente conversacional con contexto de hasta 40.960 tokens en un unico usuario: adecuado para sesiones interactivas donde se mantiene documentacion de referencia larga.
- Generacion de texto sin filtros de contenido: el modelo esta explicitamente etiquetado como "Uncensored-HERETIC", util en investigacion sobre alineacion y comportamiento de modelos fine-tuneados.
- Evaluacion comparativa de runtimes AMD: el paquete incluye benchmarks reproducibles frente a llama.cpp ROCm, util para caracterizar el stack hrx-loom en Strix Halo.
- Prototipado de agentes con cadena de razonamiento: el nombre indica capacidad de razonamiento explicito con etiquetas think, aunque no se ha validado en este runtime y el paquete no expone tool calling.
- Uso educativo sobre cuantizacion Q4_K_M: permite observar el comportamiento de un modelo 12B en 4 bits en hardware integrado AMD, con traza de rendimiento por longitud de prompt.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D01) a 85 W, el 26-12-2026, frente a llama.cpp ROCm `llamacpp-rocm/b1418`:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 26,1 | -11 % |
| Decode, contexto de 2k | 27,5 | -1 % |
| Decode, contexto de 32k | 17,1 | -1 % |
| Prefill, documento de 1k | 549,1 | -35 % |
| Prefill, documento de 2k | 507,6 | -40 % |
| Prefill, documento de 8k | 264,4 | -66 % |
| Prefill, documento de 16k | 155,0 | -78 % |
| Prefill, documento de 32k | 82,9 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Valores medianos de 3 sesiones; cada valor de sesion es la mediana de sus muestras (4 muestras para decode_2k, 1 para el resto). Margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %. Roofline: no calculado. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible; el paquete solo documenta su ejecucion en GPUs integradas AMD Strix Halo con memoria unificada, y no se publica el consumo.
- GPU recomendadas: AMD Strix Halo; no se han verificado otras GPU ROCm. No hay soporte CUDA documentado en esta model card.
- GPU de consumo: no hay datos para RTX 4090, RTX 3090 u otras GPUs consumer; el 12B en Q4_K_M ocuparia previsiblemente unos 7-8 GB en pesos, pero no es una cifra publicada por el autor.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d` con Bazel) o Lemonade (`lemonade pull ...`). No se mencionan vLLM, TGI, Ollama ni llama.cpp en este repositorio.
- Latencia y throughput: los de la tabla anterior (perfil 1 stream, Strix Halo a 85 W).
- Power limit usado en las mediciones: 85 W.
- Requiere espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed` para reproducir las cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Rendimiento documentado |
|---|---|---|---|---|---|
| Loom / Mistral-Nemo-12B (este paquete) | 12.000 M | 40.960 tok | MIT | hrx-loom / Lemonade (AMD Strix Halo) | 26,1-27,5 tok/s decode; hasta 549,1 tok/s prefill |
| llama.cpp ROCm `b1418` + mismo GGUF | 12.000 M | 65.536 tok (`-c 65536`) | MIT | llama.cpp ROCm | +1 % a +85 % por encima de Loom en las metricas medidas |
| Mistral-Nemo-2407-12B original (Mistral AI / NVIDIA) | 12.000 M | 128.000 tok | Apache 2.0 | amplio | no disponible en esta busqueda |

La comparativa con modelos equivalentes de otros autores no esta documentada; solo se dispone de la referencia frente a llama.cpp para el mismo GGUF.

## Limitaciones y advertencias

- Paquete en estado "Draft runtime": la release publicada hrx-loom 0.3.0 y Lemonade no sirven estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin validacion de razonamiento: la tabla de features marca reasoning/thinking como "not applicable", pese a que el nombre del modelo indica entrenamiento con etiquetas think.
- Solo una peticion concurrente; no hay tool calling, vision, audio ni decoding especulativo.
- El modelo es un fine-tune "Uncensored-HERETIC": es previsible que contenga sesgos y contenido sin filtrar; requiere controles propios si se expone a usuarios.
- Riesgo de alucinacion no evaluado: no hay benchmarks de fiabilidad ni de calidad conversacional.
- Idiomas soportados no documentados en este paquete.
- Licencia MIT declarada para el empaquetado y el fine-tune, pero conviene verificar la licencia del modelo base Mistral-Nemo (Apache 2.0 en el original) antes de uso comercial.
- Tamano del repo reportado como 0,0 GB: conviene descargar y comprobar la integridad de los artefactos antes de usar en produccion.
- Prefill reducido frente a llama.cpp, especialmente por encima de 8k tokens (hasta -85 % a 32k); no recomendado para cargas de documentos largos si se compara con una instalacion llama.cpp ya operativa.
- Mediciones tomadas con 1 muestra en casi todas las filas (4 en decode_2k), en runners distintos por sesion; el propio autor declara una incertidumbre de +-3 %.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-loom
- Modelo base (GGUF): https://huggingface.co/mradermacher/Mistral-Nemo-2407-12B-Thinking-Claude-Gemini-GPT5.2-Uncensored-HERETIC-GGUF
- Loom ecosystem website: https://loom-fun.github.io/loom-dev/
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/51909795323
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Fichero info.json citado en la model card: info.json (relativo al repositorio)

Nota: la busqueda web realizada no ha devuelto documentacion tecnica relevante; los resultados obtenidos corresponden a herramientas y marcas homonimas no relacionadas con este modelo.
