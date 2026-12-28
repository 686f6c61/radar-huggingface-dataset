# Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF es una cuantizacion GGUF de bajo bit del modelo MoE DeepSeek-V4.1-Flash-1214, publicada por el usuario Harsha001 y optimizada especificamente para ejecutarse en una unica maquina AMD Strix Halo con 128 GB de memoria unificada. El modelo base pertenece a la familia DeepSeek V4.1 Flash y cuenta con 646.558.342.704 parametros totales segun los metadatos del Hub, con arquitectura de mezcla de expertos (MoE) y capacidad de vision.

La variante aplica poda de expertos (conserva los 312 expertos mas utiles de 384 por capa), cuantizacion agresiva de 1 a 2 bits en los expertos y una abliteracion que elimina la mayoria de los rechazos del modelo original ("uncensored"). El objetivo es doble: reducir el peso lo suficiente para caber en memoria unificada de un solo SoC Strix Halo y acelerar la inferencia hasta unos 28-30 tokens por segundo, frente a los 18,4 tok/s de la primera version publicada el 15 de diciembre de 2026.

Es relevante ahora porque demuestra que un modelo de mas de 640.000 millones de parametros puede ejecutarse en hardware de consumo profesional (AMD Ryzen AI Max / Strix Halo, 128 GB) con kernels ROCmFPX personalizados, decodificacion especulativa basada en n-gramas sin modelo borrador y un presupuesto de razonamiento configurable. El repositorio incluye dos builds (Q4 "Strix Fast" de 211 GB y Q5 de 212,2 GB) y acumula 69.274 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capacidad de vision |
| Parametros totales | 646.558.342.704 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan conversaciones de 59.000 tokens en pruebas) |
| Tipos de cuantizacion | GGUF: `ROCMIQ_STRIX_FAST` (Q4, 211 GB) e `IQ1_S_ROCMIQ-E312` (Q5, 212,2 GB); expertos a 1-2 bits, router F16, imatrix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 446,2 GB) |

## Arquitectura y entrenamiento

Arquitectura MoE derivada de DeepSeek-V4.1-Flash-1214. La modificacion principal es la poda de expertos: de los 384 expertos por capa se conservan los 312 mas utiles, y esos expertos se cuantizan a 1-2 bits mediante las herramientas `llama-quantize` con presets propios de ROCmFPX (`ROCMIQ_STRIX_FAST` y `ROCMIQ_STRIX`), usando imatrix para calibrar la cuantizacion. El router se mantiene en F16, una idea atribuida a blueandhack. El proceso de "abliteration" elimina la mayoria de los rechazos del modelo base. No se dispone de informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre los papers referenciados en los tags (`arxiv:2604.18556`, `arxiv:2605.00649`) en la informacion proporcionada.

La aceleracion en inferencia se apoya en dos tecnicas: kernels de bajo bit especificos para Strix Halo integrados en ROCmFPX, y decodificacion especulativa `ngram-adapt` (patch de blueandhack, ya integrado en ROCmFPX `main`, commit `dc91524c2`), que predice los siguientes tokens a partir del texto ya presente en el chat sin necesidad de modelo borrador; el modelo verifica cada prediccion. Tambien se documenta un modo de razonamiento extenso con presupuesto configurable (`reasoning_budget_tokens`, `reasoning_effort`).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento extendido con etiquetas think y presupuesto de tokens configurable (se han observado pensamientos de hasta 189.000 tokens sin limite).
- Generacion de codigo y edicion de ficheros (se reportan 58 de 60 tareas de HumanEval con el patch de velocidad).
- Capacidad de vision incluida ("Vision included").
- Generacion de paginas HTML y contenido animado.
- Modo "uncensored": la mayoria de los rechazos del modelo base han sido eliminados mediante abliteration.
- Soporte de `endpoints_compatible` y plantilla conversacional.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de codigo local sobre Strix Halo: con unos 28-30 tok/s y hasta 45,8 tok/s en edicion de ficheros con la decodificacion especulativa de n-gramas, es adecuado para editar y generar codigo en un portatil o mini-PC AMD con 128 GB de memoria unificada, sin GPU dedicada ni conexion a la nube.
- Edicion de codebases en conversaciones largas: el modelo mantiene rendimiento de 34,8 tok/s en chats de 59.000 tokens con el patch activo, lo que permite sesiones de refactorizacion prolongadas.
- Despliegue de un LLM grande en una sola maquina de escritorio: permite servir un modelo de 646.000 millones de parametros en un Mini-PC (por ejemplo, Minisforum MS-S1 MAX con 128 GB) usando ROCmFPX y Vulkan RADV.
- Generacion de contenido sin restricciones de rechazo: su modo "uncensored" encaja en escenarios de escritura creativa o investigación donde los rechazos del modelo alineado resultan indeseables, asumiendo las advertencias legales y de calidad correspondientes.
- Prototipado de paginas HTML y visualizaciones: la model card cita la generacion de una pagina HTML animada (pelicano en bicicleta) con un solo prompt, util para demos y pruebas de front-end.
- Analisis de imagenes: la capacidad de vision permite tareas de descripcion o QA visual local, aunque la cuantizacion de bajo bit puede degradar la calidad.
- Inferencia con presupuesto de razonamiento controlado: configurando `reasoning_budget_tokens` a 16.000 y `reasoning_effort` "low" se obtiene un modo equilibrado para tareas de codigo, evitando ejecuciones de dos horas.

## Benchmarks y rendimiento

Datos de rendimiento (no son benchmarks de calidad) medidos por blueandhack en un Minisforum MS-S1 MAX de 128 GB (Linux, Vulkan RADV):

| Metrica | Valor |
|---|---|
| Primera release (15 dic 2026) | 18,4 tok/s |
| Q5 (20 dic 2026) | 22,9 tok/s |
| Strix Fast Q4 (22 dic 2026) | 28,1 tok/s (rango 28-30 tok/s) |
| Codigo, Strix Fast con mejoras de shaders | 27,8-28,6 tok/s |
| Edicion de fichero, sin patch | 27,1 tok/s |
| Edicion de fichero, con patch ngram | 45,8 tok/s |
| Edicion en chat de 59.000 tokens, con patch | 34,8 tok/s |
| 60 tareas de codigo en un chat, con patch | 30,3 tok/s |
| HumanEval (60 tareas), con patch | 58/60 |
| HumanEval (60 tareas), sin patch | 57/60 |
| Perplejidad, con patch / sin patch | 3,056 / 3,055 |
| Respuestas de 40.000 tokens | ~25 tok/s de media |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, GSM8K, etc.) en la informacion disponible. Windows y ROCm no habian sido cronometrados con este fichero en el momento de la publicacion.

## Requisitos de hardware

- Memoria GPU/VRAM: 93,5 GiB para `ROCMIQ_STRIX_FAST` (Q4) y 94,9 GiB para `IQ1_S_ROCMIQ-E312` (Q5), sin contar contexto.
- Hardware objetivo: AMD Strix Halo con 128 GB de memoria unificada (Ryzen AI Max). Probado en Minisforum MS-S1 MAX y en un portatil Strix Halo del autor.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en A100/H100 de 80 GB con estos builds de 211-212 GB de descarga; requiere memoria unificada de 128 GB o multiples aceleradores.
- Despliegue: ROCmFPX (fork de llama.cpp con kernels ROCmFPX y soporte `--spec-type ngram-adapt`), via Vulkan RADV o ROCm. Se requiere compilar ROCmFPX desde `main` (23 de diciembre de 2026 o posterior).
- Latencia/throughput: 28-30 tok/s de generacion en prosa; 45,8 tok/s en edicion con patch; ~25 tok/s de media en respuestas de 40.000 tokens; el razonamiento sin limite puede tardar horas (1 h para ~80.000 tokens, 2 h 21 min para ~189.000).
- Configuracion recomendada: `LLAMA_GRAPH_SLOTS=1`, `reasoning_budget_tokens: 16000`, `temperature: 1.0`, `top_p: 1.0`, `min_p: 0.05`, `max_tokens: 40000`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Strix Fast Q4) | 646.558 M totales | no disponible | 28-30 tok/s en Strix Halo 128 GB | MIT | GGUF para Strix Halo |
| DeepSeek-V4.1-Flash-1214 (base) | 646.558 M totales | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |
| Version anterior de este repo (Q5, 20 dic) | 646.558 M totales | no disponible | 22,9 tok/s | MIT | GGUF para Strix Halo |
| NemoChonk Nano (mencionado en la card) | no disponible | no disponible | 45-59 tok/s (edicion) en portatil Strix Halo | no disponible | no disponible |

No hay datos de modelos comparables de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion de 1-2 bits en los expertos y la poda de 72 de 384 expertos por capa degradan la calidad respecto al modelo base; la perplejidad reportada (3,055-3,056) corresponde al modo de codigo y no garantiza calidad equivalente en tareas generales.
- Es un modelo "uncensored" con abliteration: los comportamientos de rechazo se han eliminado en su mayoria, por lo que puede generar contenido sensible; la responsabilidad de uso recae en el operador.
- El razonamiento sin limite de tokens puede extenderse horas (hasta ~189.000 tokens observados); es imprescindible configurar `reasoning_budget_tokens`.
- Los datos de rendimiento se limitan a Linux con Vulkan RADV; Windows y ROCm no estaban cronometrados.
- Los parametros activos, contexto maximo, idiomas y resultados de benchmarks no estan disponibles.
- La build publicada antes del 22 de diciembre de 2026 debe actualizarse (pesos y kernels nuevos); se requiere recompilar ROCmFPX.
- El autor menciona que "Windows y ROCm no han sido cronometrados con este fichero"; no hay garantia de soporte en otras plataformas.
- El tamaño del repositorio (446,2 GB) exige una descarga grande y suficiente espacio en disco.
- Licencia MIT en el repo del cuantizador; la licencia del modelo base no se documenta en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio ROCmFPX: https://github.com/HV3002/ROCmFPX
- Commit del patch de velocidad: https://github.com/HV3002/ROCmFPX/commit/dc91524c2
- Recetas de cuantizacion (RECIPES.md): https://github.com/HV3002/ROCmFPX/blob/main/tools/strix-bed/RECIPES.md
- Pagina de pruebas de blueandhack: https://huggingface.co/datasets/blueandhack/strix-fast-pelican-runs/tree/main/speed-patch
- Discusion de la release ROCmFPX: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions/2
- Community tab: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions
- Papers referenciados en los tags: arXiv 2604.18556 y arXiv 2605.00649
