# kingjones777/Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF

## Resumen

Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF es una cuantizacion de 4 bits en formato ROCmFP4 del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario kingjones777. No es un modelo entrenado desde cero, sino un empaquetado de pesos en GGUF pensado para ejecutarse en GPUs AMD mediante el fork ROCmFPX de llama.cpp y el motor de inferencia Super Roc, ambos enfocados en la arquitectura RDNA 3.5 (gfx1151), es decir, el chip Ryzen AI Max+ 395 de Strix Halo.

El modelo base tiene 176.943.899.520 parametros segun los metadatos del Hub y una arquitectura identificada como qwen4exp, con soporte para decodificacion especulativa mediante cabezal de prediccion de múltiples tokens (draft-mtp). La cuantizacion ocupa 94,4 GB en el repositorio y promedia 4,27 bits por peso, con experimentos y capas recurrentes en FP32 y la cabeza de salida en Q6_K.

Su relevancia es practica: permite ejecutar un modelo de mas de 170.000 millones de parametros completamente en memoria unificada de un APU Strix Halo de 128 GiB, con ventanas de contexto de hasta 131.072 tokens y velocidades de generacion de decenas de tokens por segundo. Es un ejemplo de optimizacion de inferencia especifica para hardware AMD de consumo y semiconsumo, fuera del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer con capas recurrentes y ruteo de expertos; nombre de arquitectura en llama.cpp) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso) para expertos, embedding de entrada, atencion, capas recurrentes, feed-forward y expertos compartidos; Q6_K (6,56 bits/peso) para la cabeza de salida; FP32 para routers y capas recurrentes |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (identificador Hub: other) |
| Formato de pesos | GGUF, dividido en 3 ficheros (00001-of-00003 a 00003-of-00003) |

Detalle de precision segun los cabeceros de los ficheros, con un total de 94,41 GB y 4,27 bits por peso de media:

| Parte del modelo | Almacenamiento | Bits por peso | Tamano |
|---|---|---:|---:|
| Expertos, embedding de entrada, atencion, capas recurrentes, feed-forward, expertos compartidos | ROCmFP4 | 4,25 | 93,63 GB |
| Cabeza de salida | Q6_K | 6,56 | 0,52 GB |
| Routers y capas recurrentes | FP32 | 32 | 0,26 GB |

## Arquitectura y entrenamiento

La arquitectura declarada en el runtime es `qwen4exp`, una variante del modelo base Qwen/Qwen3.8-Flash-Next que combina capas de atencion con capas recurrentes y un mecanismo de ruteo hacia expertos, con routers mantenidos en FP32 y un cabezal de prediccion de multiples tokens (MTP) para decodificacion especulativa. El autor menciona un modo de especificacion experimental (`--spec-type draft-mtp`) habilitable con un parche; en las mediciones publicadas el drafter figura desactivado.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otro) ni innovaciones de entrenamiento del modelo base. La aportacion del repositorio es exclusivamente de cuantizacion y runtime: el formato ROCmFP4 usa un factor de escala por cada 32 pesos (4,25 bits por peso) disenado para GPUs AMD, y requiere un fork especifico de llama.cpp (kingjones30/ROCmFPX) que integra tanto los tipos de tensor ROCmFP4 como la arquitectura `qwen4exp`, ya que el llama.cpp estandar no carga el fichero. El autor indica que aplico dos parches incluidos (`qwen4exp-qsa-checkpoint-fix.patch` siempre y `qwen4exp-mtp-graph-fork.patch` para el drafter MTP) y verifico la compilacion en gfx1151 el 27 de agosto de 2026 sin errores.

El modelo dispone de modo de pensamiento (thinking) configurable: desactivado por defecto con `--think off` y activable por peticion mediante `chat_template_kwargs.enable_thinking`.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat y soporte de etiquetas think para razonamiento opcional.
- Contexto largo declarado: la ejecucion de referencia carga 131.072 tokens.
- Uso de herramientas (tool calling): el autor mide 7/8 aciertos en modo requerido y 6/8 en modo automatico.
- Cache de prompt entre turnos: en la segunda vuelta de una conversacion se reutilizaron 6.961 de 6.986 tokens del prompt.
- Decodificacion especulativa mediante cabezal MTP (experimental, requiere parche; desactivada en las mediciones).
- Generacion de codigo (se midio velocidad con dos prompts de codigo, 33,7 tok/s de media).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- **Asistente local de codigo en un equipo Strix Halo**: con 94,4 GB de pesos residentes en memoria unificada de 128 GiB, el modelo permite autocompletado, generacion y revision de codigo sin depender de la nube; el autor midio 33,7 tokens por segundo en generacion de codigo.
- **Procesado de documentos largos con contexto de 131.072 tokens**: analisis de repositorios completos, expedientes o libros tecnicos en una sola pasada; el autor midio 1.909 tok/s de procesamiento de prompt a traves de Lemonade con prompts de 14.400 a 22.200 tokens.
- **Agentes locales con llamadas a herramientas**: la tasa de 7/8 aciertos en invocaciones de herramientas en modo requerido lo hace utilizable para flujos agenticos basicos con validacion de esquema, aunque conviene reintentar fallos.
- **Chat multi-turno con reutilizacion de prefijo**: la cache de prompt demuestra reutilizacion casi total (6.961 de 6.986 tokens) entre turnos, adecuado para conversaciones largas donde el historial se repite.
- **Laboratorio de inferencia cuantizada en AMD**: util como banco de pruebas para el formato ROCmFP4 y la arquitectura qwen4exp, con parches de compilacion reproducibles para gfx1151 y vistas previas en gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200 y gfx1201.
- **Servidor local compatible con API OpenAI**: `superroc serve` expone el modelo con nombre de servicio y contexto configurable, integrable con clientes que esperan endpoints compatibles.
- **Revision de codigo en un entorno aislado sin conectividad**: al ser totalmente local y de licencia comunitaria, encaja en entornos con restricciones de salida a internet, siempre que los terminos de la licencia permitan el uso previsto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica exclusivamente metricas de velocidad y de comportamiento funcional en Ryzen AI Max+ 395 (gfx1151, 128 GiB):

| Metrica | Super Roc 0.20.2 (24-11-2026) | Super Roc 0.26.6 / Lemonade (mencion posterior) |
|---|---:|---:|
| Tiempo de carga | 28 s | no disponible |
| Prompt tok/s (1k) | 1.435,9 | no disponible |
| Prompt tok/s (2k) | no disponible | 2.063 |
| Prompt tok/s (8k) | 1.591,6 | 2.171 |
| Generacion tok/s (1k) | 33,95 | 86,5 (mediana de tres primeras peticiones sin cache de prompt) |
| Generacion tok/s (8k) | 33,38 | no disponible |
| Generacion de codigo tok/s | 33,7 (media de 2 prompts) | no disponible |
| Llamadas a herramientas (requerido / automatico) | 7/8 / 6/8 | no disponible |
| Cache de prompt turno 2 (cacheado / prompt) | 6.961 / 6.986 tokens | no disponible |
| Contexto cargado | 131.072 tokens | no disponible |
| Drafter | desactivado | activo (cabezal MTP) |

Notas relevantes del autor sobre el rendimiento: las cifras de 86,5 tok/s y 2.171 tok/s corresponden a su build STRIX_LEAN (hcq8, ssmf32) con el cabezal MTP, mientras que los ficheros de este repositorio usan la receta FAST; ademas, compilado con ROCm 10.2 el procesamiento de prompt es aproximadamente un 8 % inferior (1.909 frente a 2.062 tok/s en Lemonade, 20-12-2026), por lo que recomienda compilar con ROCm 7.13 hasta que se corrija. Hay asimismo una medicion anterior (release 0.20.2, 128 GB) de 1.435,9 tok/s de prompt y 33,95 tok/s de generacion.

## Requisitos de hardware

- **VRAM / memoria**: los pesos ocupan 94,4 GB en disco y deben residir en memoria durante la inferencia. El entorno de referencia es un APU AMD Ryzen AI Max+ 395 con 128 GiB de memoria unificada, donde encaja con margen para el contexto de 131.072 tokens.
- **GPU objetivo**: gfx1151 (Strix Halo) es la unica plataforma con velocidades medidas. El autor ofrece una build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otra RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas; en GPUs con menos memoria que el modelo se pueden mantener capas en memoria del sistema a costa de velocidad.
- **GPU de consumo**: no cabe en GPUs de consumo con 16 o 24 GB de VRAM dedicada; el propio autor indica que el uso previsto es memoria unificada de Strix Halo o GPUs con mas de 94 GB disponibles. En NVIDIA no hay soporte documentado porque el formato ROCmFP4 es especifico de AMD.
- **Despliegue**: requiere el fork kingjones30/ROCmFPX de llama.cpp (o la rama upstream charlie12345/ROCmFPX solo para ROCmFP4, pero sin `qwen4exp`), compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. El motor recomendado es Super Roc (`superroc serve`), con integracion opcional via Lemonade. No funciona con llama.cpp estandar, Ollama ni vLLM.
- **Latencia y throughput**: segun las mediciones del autor, 28 s de carga, 2.171 tok/s de prompt processing en un prompt de 8.192 tokens y 86,5 tok/s de generacion con el build STRIX_LEAN y el drafter MTP activado; con la receta FAST y el drafter desactivado, 33,4 a 33,95 tok/s de generacion.
- **ROCm**: se recomienda compilar con ROCm 7.13; con ROCm 10.2 el procesamiento de prompt cae alrededor de un 8 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF (esta ficha) | 176.943.899.520 | 131.072 tokens | ROCmFP4, 4,27 bits/peso de media (94,41 GB) | qwen-community-1.0 | GGUF para llama.cpp/ROCmFPX y Super Roc en AMD |
| Qwen/Qwen3.8-Flash-Next (modelo base) | 176.943.899.520 | no disponible en esta informacion | pesos originales en safetensors (no disponible en esta informacion) | qwen-community-1.0 | Hugging Face, ecosistema CUDA y otros |
| charlie12345/ROCmFPX (herramienta, no modelo) | no aplica | no aplica | soporte de tipos ROCmFP4 sin `qwen4exp` | MIT (llama.cpp) / no disponible | repositorio de GitHub |
| Super Roc (motor de inferencia) | no aplica | segun modelo | soporte de ROCmFP4 y `qwen4exp` | no disponible | GitHub, builds para gfx1151 y vista previa multiporton |

No hay en la informacion proporcionada modelos comparables con cuantizaciones ROCmFP4 alternativas del mismo modelo ni datos de rendimiento frente a cuantizaciones GGUF convencionales (Q4_0, Q4_K_M) en la misma plataforma.

## Limitaciones y advertencias

- **Compatibilidad de runtime muy restrictiva**: el llama.cpp estandar no carga el fichero. Hace falta un fork concreto (kingjones30/ROCmFPX) que incluye tanto los tipos ROCmFP4 como la arquitectura `qwen4exp`, ademas de aplicar los parches incluidos antes de compilar.
- **Hardware especifico**: las velocidades publicadas solo estan verificadas en gfx1151 (Ryzen AI Max+ 395, 128 GiB). Otras arquitecturas AMD estan en vista previa y sin mediciones; no hay soporte documentado para NVIDIA ni para GPUs con menos memoria que los 94,4 GB del modelo sin descargar capas a memoria del sistema.
- **Orientacion de cuantizacion**: el formato ROCmFP4 es especifico de AMD; portabilidad a otras plataformas no garantizada.
- **Estado experimental**: la decodificacion especulativa con MTP requiere un parche adicional, y el autor reporta un 8 % menos de rendimiento de prompt con ROCm 10.2, lo que apunta a inestabilidad entre versiones de ROCm.
- **Tool calling imperfecto**: en las propias mediciones del autor, los aciertos de llamada a herramientas son 7/8 en modo requerido y 6/8 en modo automatico, por lo que conviene validar y reintentar en produccion.
- **Riesgo de alucinacion**: no hay evaluaciones de calidad o fidelidad publicadas; las tasas de alucinacion son desconocidas y el modelo no incluye documentacion sobre datos de entrenamiento.
- **Idiomas**: no se documentan los idiomas soportados; no hay garantia de calidad en castellano u otros idiomas distintos del conjunto de entrenamiento del modelo base.
- **Licencia**: la licencia qwen-community-1.0 es comunitaria y no es equivalente a una licencia permisiva tipo Apache 2.0 o MIT; antes de cualquier uso comercial hay que revisar sus condiciones y las de los modulos derivados.
- **Tamanos y requisitos de disco**: el repositorio ocupa 94,4 GB repartidos en varios ficheros; no se indican requisitos de RAM del sistema para la carga ni el consumo adicional del contexto de 131.072 tokens.
- **Modelo base no verificado**: la card no documenta el modelo base mas alla de la referencia en los metadatos; cualquier revision de seguridad o calidad del base no puede contrastarse aqui.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fork de llama.cpp con ROCmFP4 y qwen4exp: https://github.com/kingjones30/ROCmFPX
- Roc mFPX upstream: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Incidencia para reportar resultados en otras GPU: https://github.com/kingjones30/superroc/issues/4
- Video de velocidad: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-FAST-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
