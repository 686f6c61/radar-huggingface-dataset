# lwa111/Qwen4-35B-A3B-Unbound-loom

## Resumen

Qwen4-35B-A3B-Unbound-loom es un paquete de inferencia (formato Loom) publicado por el usuario lwa111 para ejecutar el ajuste fino nokeepai/Qwen4-35B-A3B-Unbound, un modelo de chat multimodal (texto e imagen) con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token. No redistribuye los pesos: el repositorio solo contiene configuracion, tokenizador, programas y un `model.json` que apunta a los GGUF del repositorio original en una revision fijada.

Su relevancia es practica: empaqueta la cuantizacion Q4_K_M-Paired en dos shards GGUF (~35,5 GB), el proyector de vision en BF16 y un cabezal MTP en Q8_0 cargado como sidecar para decodificacion especulativa, todo orquestado por Lemonade sobre AMD Strix Halo. Con el contexto nativo de 1.048.576 tokens del modelo base (el preset usa 115.712 y un maximo de 4.096 tokens de salida) y una tasa medida de 78,9 tokens/s en decodificacion de texto con MTP activo, es una pieza orientada a desplegar un MoE grande en hardware de memoria unificada de consumo.

La advertencia principal es de seguridad: el ajuste Unbound responde directamente a peticiones sensibles o daninas sin rechazos por capas, por lo que exige moderacion y controles de aprobacion independientes antes de exponerlo a usuarios finales o conectarlo a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal texto + imagen, segun etiquetas del repositorio (detalle de capas no disponible) |
| Parametros totales | 35B (denominacion del modelo) |
| Parametros activos | 3B (denominacion A3B del modelo) |
| Longitud de contexto | 1.048.576 tokens nativos; preset de 115.712 tokens; maximo de 4.096 tokens de salida |
| Tipos de cuantizacion | Q4_K_M-Paired (pesos, 2 shards GGUF de ~35,5 GB en total), BF16 (proyector de vision), Q8_0 (cabezal MTP) y Q4_0 (cabezal MTP embebido) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (alojado en nokeepai/Qwen4-35B-A3B-Unbound-GGUF, revision b2ee9424ddd4a7fba9860d5cf76ce3efad6fba6a); el repositorio solo incluye ficheros Loom (programas, configuracion, tokenizador, `model.json` y `model.json.lock`) |

## Arquitectura y entrenamiento

El modelo subyacente es una mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos, en la linea de los modelos Qwen con sufijo A3B. El paquete Loom anade dos componentes de inferencia: un proyector de vision en BF16 (`mmproj-BF16.gguf`) que permite entrada de imagenes, y un cabezal MTP (multi-token prediction) en Q8_0 que se carga como sidecar y actua como borrador para decodificacion especulativa con profundidad 3. Sin MTP, el modelo rinde unos 52 tokens/s en Strix Halo; con el sidecar Q8_0 y profundidad 3 sube a 78,9 tokens/s, aproximadamente un 35 % mas, sin regresion de calidad apreciable segun mediciones del autor.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF o DPO en el ajuste Unbound. Si se documenta el comportamiento del modo de razonamiento: la plantilla de chat incluye un bloque de pensamiento activado por defecto (`reasoning_effort_default: high`, `starts_in_reasoning: true`), con el razonamiento en el campo `reasoning_content` y la respuesta final en `content`. Los niveles medidos son `low`, `high` (por defecto) y `xhigh`, ademas de un interruptor de apagado (`enable_thinking: false`, `thinking: false` o `reasoning_effort: "none"`); otros nombres de esfuerzo pueden ignorarse en silencio. En el paquete de vision, la atencion sobre imagenes se ejecuta en los nucleos matriciales de la GPU, procesa directamente imagenes de hasta unos 4 megapixeles (las mayores se reescalan) y una peticion con imagen pequena responde en 1-2 segundos en Strix Halo.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento activable por peticion (`enable_thinking`, `reasoning_effort` con niveles `low`, `high` y `xhigh`).
- Entrada multimodal: texto e imagen en formato compatible con OpenAI (`text` + `image_url`), con proyector de vision BF16.
- Soporte de tool calling y function calling segun la configuracion de cliente de OpenCode (`"tools": true`).
- Uso como modelo de agente en OpenCode, con razonamiento conmutable y seleccion de esfuerzo.
- Ventana de contexto nativa de 1.048.576 tokens, limitada a 115.712 en el preset y a 4.096 tokens de salida.
- Decodificacion especulativa mediante cabezal MTP (Q8_0 como sidecar, profundidad 3; o Q4_0 embebido, profundidad 2).
- Servicio local via Lemonade con API compatible con OpenAI en el puerto 13305.
- Idiomas distintos del ingles: no disponible.

## Casos de uso

- Atencion al cliente multi-turno con contexto largo: el modelo puede mantener conversaciones extensas e historiales largos gracias a la ventana configurada de 115.712 tokens, aunque necesita moderacion externa por la ausencia de rechazos de seguridad.
- Analisis de imagenes en local con hardware Strix Halo: fotos de hasta unos 4 megapixeles se procesan directamente y las mayores se reescalan; una imagen pequena responde en 1-2 segundos, lo que sirve para clasificacion o descripcion en escritorio.
- Asistente de programacion en OpenCode: se declara con soporte de herramientas y de entrada de imagen, con esfuerzo de razonamiento configurable (`low` en los ajustes por defecto) para equilibrar latencia y calidad en tareas de edicion de codigo.
- Despliegue de un MoE de 35B en un equipo con GPU AMD de memoria unificada: el paquete evita redesplegar los pesos si ya estan en la cache de Hugging Face y Lemonade y activa la decodificacion especulativa por defecto para alcanzar 78,9 tokens/s.
- Resumen y extraccion de informacion de documentos extensos: la ventana nativa de un millon de tokens permite cargar corpus completos en una sola peticion, con la cautela de que el preset limita a 115.712 tokens.
- Prototipado de agentes con razonamiento auditable: el campo `reasoning_content` separa las trazas de pensamiento de la respuesta final, lo que facilita depuracion y evaluacion de cadenas de razonamiento en pipelines internos.
- Inferencia de baja latencia en prompts simples: desactivando el pensamiento se eliminan el bloque de razonamiento y sus tokens asociados, reduciendo la latencia y el coste de salida en tareas triviales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas mediciones publicadas son de rendimiento de inferencia, tomadas en local sobre AMD Strix Halo (maquina «bryn», revision b2ee9424, con MTP activado):

| Metrica | Valor medido |
|---|---|
| Decodificacion de texto, sidecar MTP Q8_0, `draft_depth=3` (4 ejecuciones, 800 tokens de salida, prompt fijo) | 78,9 tok/s (78,9 / 78,8 / 78,9 / 78,9) |
| Decodificacion de texto, sidecar MTP Q8_0, `draft_depth=2` | 76,5 tok/s (76,2 / 76,7 / 76,7 / 76,3) |
| Decodificacion de texto, cabezal MTP Q4_0 embebido, `draft_depth=2` (linea base) | 76,5 tok/s (76,3 / 76,2 / 76,9 / 76,6) |
| Sin MTP (`draft_depth=0`) | ~52 tok/s |
| Prefill de prompt (2k-8k tokens) | ~2.900-3.050 tok/s |
| Vision «bigred» 2432x1536, respuesta «Red» | ~13 s en caliente, 3.686 tokens de prompt |

Tambien se midieron los niveles de razonamiento con el prompt «2+2 ?» y `max_tokens: 2000` el 2026-12-28: `high` (por defecto) genero 91 caracteres de `reasoning_content` y la respuesta `2 + 2 = 4`; `low`, 53 caracteres y `4`; `xhigh`, 110 caracteres y `2 + 2 = 4`; con el razonamiento apagado (`enable_thinking: false`, `thinking: false` o `reasoning_effort: "none"`), 0 caracteres y `4`.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 35,5 GB solo para los pesos Q4_K_M-Paired, mas el proyector de vision BF16 y el sidecar MTP Q8_0; en la practica requiere un equipo con al menos ~40 GB de memoria unificada o VRAM para el preset de 115.712 tokens.
- Entorno de referencia: AMD Strix Halo con el runtime Loom / Lemonade, donde se han medido las cifras anteriores.
- GPU dedicadas tipo A100, H100 o RTX 4090: no disponible; el paquete esta orientado y medido en AMD Strix Halo y no hay datos de otros aceleradores.
- GPU de consumo: con 24 GB (por ejemplo, RTX 4090) los pesos de 35,5 GB no caben integros; no se documenta configuracion de descarga parcial a CPU.
- Opciones de despliegue: Lemonade con receta `loom` (registro con `lemonade register`, `pull` y `load`, API OpenAI en el puerto 13305) y cliente OpenCode; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78,9 tok/s en decodificacion con MTP a profundidad 3, ~52 tok/s sin MTP, ~2.900-3.050 tok/s de prefill y 1-2 s para una peticion con imagen pequena en Strix Halo.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables de la misma categoria (MoE de ~35B con vision) ni resultados de benchmarks que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-loom | 35B totales / 3B activos | 1.048.576 nativos (preset 115.712) | Solo throughput en Strix Halo (78,9 tok/s con MTP) | Apache-2.0 | Paquete Loom en Hugging Face; pesos GGUF en nokeepai/Qwen4-35B-A3B-Unbound-GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Seguridad: el ajuste Unbound sigue instrucciones daninas y responde a prompts sensibles sin rechazos por capas; el propio autor exige moderacion independiente y controles de aprobacion antes de exponerlo a usuarios finales o conectarlo a herramientas.
- Sesgos conocidos: no disponible; no hay informacion sobre sesgos del modelo base ni del ajuste.
- Riesgo de alucinacion: no se documenta evaluacion; al tratarse de un modelo de 3B parametros activos con modo de razonamiento, conviene validar salidas en dominios facticos.
- Contexto: la ventana nativa es de 1.048.576 tokens, pero el preset de Loom usa 115.712 y limita la salida a 4.096 tokens; las prestaciones a contextos mayores no estan medidas.
- Idiomas: no disponible; no se declara cobertura multilingue.
- Licencia: Apache-2.0 permitiria uso comercial, pero la ausencia de filtros de seguridad traslada la responsabilidad de moderacion al integrador.
- Dependencia de runtime: el paquete esta disenado para Loom / Lemonade en AMD Strix Halo; no hay instrucciones para otros motores de inferencia.
- Esquema de tarjeta: `info.json` sigue `loom-card/3`, que no tiene campo de razonamiento; el comportamiento se define en `llm_config.json` y por peticion, y nombres de esfuerzo no listados pueden ignorarse en silencio.
- Repositorio ligero: los pesos no se copian en este repositorio; sin acceso al repositorio de nokeepai en la revision fijada, el paquete no es funcional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lwa111/Qwen4-35B-A3B-Unbound-loom
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pesos GGUF del modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Revision fijada de los pesos: b2ee9424ddd4a7fba9860d5cf76ce3efad6fba6a
- Paper, blog, repositorio de codigo y demos: no disponible en la informacion proporcionada.
