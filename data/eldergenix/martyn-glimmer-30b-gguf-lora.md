# eldergenix/Martyn-Glimmer-30B-GGUF-LoRA

## Resumen

Martyn Glimmer 30B GGUF LoRA es un adaptador LoRA de rango 8 (216 MB) publicado por eldergenix para el modelo base cuantizado AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF. Su proposito es mejorar el rendimiento del modelo base en generacion de codigo Python y tareas de razonamiento con un presupuesto de 768 tokens de salida, corrigiendo truncamientos prematuros que el modelo original sufria en ese limite. El adaptador se aplica en tiempo de inferencia sobre el GGUF cuantizado Q4_K_M sin necesidad de reentrenar el backbone.

El punto de partida es un informe de investigacion acompanado de codigo fuente: la version inicial del LoRA duplico las soluciones correctas en una suite de 12 tareas Python (3/12 → 6/12) y redujo un 78% los cortes por limite de tokens (9/12 → 2/12). Esta nueva release anade una continuacion de dos pasos que anade memoria de proyecto y corrige el manejo de salidas de herramientas, pasando de 19/28 a 20/28 comprobaciones repetidas sin perder ninguna. La evaluacion se realizo sobre un Mac M3 Max de 36 GB con llama.cpp en Apple Silicon, con un contexto probado de 8192 tokens.

Es relevante porque demuestra una tecnica de bajo coste (menos de 15 pasos de entrenamiento sobre un GGUF congelado) para adaptar modelos locales de 30B a tareas de programacion concretas en hardware de consumo, en lugar de requerir fine-tuning completo o modelos propietarios de API. No obstante, las cifras son de muestra pequena: el autor reporta un p-valor exacto bilateral de 0,25 en la comparacion inicial de 12 tareas, por lo que la magnitud de la mejora en tareas nuevas es incierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de 52 capas de decodificador (417 pares de matrices, rango 8, alpha 16) aplicado a un GGUF congelado |
| Parametros totales | No disponible para el adaptador (216 MB en disco); el modelo base es de 30B segun su denominacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (contexto probado por el autor) |
| Tipos de cuantizacion | Adaptador en GGUF (float) sobre base Q4_K_M |
| Idiomas soportados | Ingles (prompts evaluados en ingles; codigo Python) |
| Licencia | No disponible |
| Formato de pesos | GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se engancha sobre el checkpoint GGUF congelado `Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M.gguf` mediante llama.cpp (build b13489). La configuracion LoRA anunciada es de rango 8 y alpha 16 sobre 417 pares de matrices en 52 capas del decodificador, con escala de runtime 1. Los gradientes se calculan a traves del backbone GGUF, sin descomprimir ni reentrenar los pesos de la base.

El entrenamiento consta de dos fases. La inicial uso Adam durante 12 pasos con learning rate 5e-5, perdida sobre token de respuesta y token de fin, tomando como datos 40 funciones Python. La continuacion, de dos pasos y learning rate 2.5e-5, integro una solucion de fusion de intervalos y su objetivo de enrutamiento, anadiendo memoria de proyecto y correccion en el manejo de salidas de herramientas. La variante de transferencia se verifico tambien por la ruta PTE/MLX. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa; la mejora procede exclusivamente del ajuste de los pesos del adaptador y de los cambios de runtime descritos en el informe.

## Capacidades

- Generacion de codigo Python: funciones completas bajo un presupuesto de 768 tokens, con mayor tasa de finalizacion correcta que la base.
- Razonamiento y aritmetica de brevedad: el adaptador reduce cortes cuando la base agotaba tokens antes de cerrar la respuesta.
- Gestion de dependencias y enrutamiento de tareas: la version actual resuelve casos sobre que propietario puede reanudar trabajo cuando se desbloquea una dependencia.
- Memoria de proyecto en el runtime asociado (segunda iteracion del adaptador), aplicable a tareas con estado previo.
- Manejo corregido de salidas de herramientas en el runtime de llama-server.
- Chat multi-turno con plantilla Jinja (`--jinja`) y parametro `reasoning_effort` (modo de razonamiento controlable, etiquetas think internas).
- Solo ingles: los prompts y la evaluacion son en ese idioma.
- Soporte de adaptador LoRA en caliente via API `/lora-adapters` de llama-server.

## Casos de uso

- Asistente local de programacion Python: el adaptador se carga sobre el GGUF Q4_K_M con `llama-server --lora` y sirve autocompletado y generacion de funciones con presupuesto de 768 tokens, donde la base original truncaba 9 de 12 casos y esta version solo 2.
- Reparacion automatizada de scripts: el informe documenta reparaciones verificadas (media: 232,5 → 108,2 s; grafo: 121,7 → 218,6 s), por lo que encaja en pipelines de arreglo y replanteamiento sobre un repositorio local sin salida a la nube.
- Estudio y replicacion academica: el repo incluye `study/`, `verify.py` y casos con fallos que permiten reproducir la evaluacion offline con un verificador Python independiente.
- Evaluacion de LoRA sobre GGUF cuantizado: sirve de referencia para comprobar la viabilidad de rango 8 con alpha 16 en 52 capas y transferencia entre llama.cpp y MLX.
- Prototipado en Apple Silicon: el flujo documentado arranca en un M3 Max de 36 GB con modelo unico en memoria, util para desarrolladores que trabajan sin GPU dedicada.
- Investigacion en modelos sin censura: hereda la naturaleza "Uncensored" del modelo base, adecuada para tareas de investigacion sobre generacion de texto que requieren menos rechazos, siempre bajo revision humana.
- Experimentacion en agentes multi-paso: el estudio reporta 1/6 reparaciones multi-agente completadas en GGUF, datos de referencia para calibrar expectativas antes de desplegar flujos de agentes.

## Benchmarks y rendimiento

| Suite | Antes | Despues | Variacion |
|---|---:|---:|---:|
| Base → LoRA inicial, soluciones validas | 3/12 (25%) | 6/12 (50%) | 2× |
| Base → LoRA inicial, respuestas cortadas a 768 tokens | 9/12 | 2/12 | -78% |
| LoRA inicial → esta release, comprobaciones repetidas | 19/28 | 20/28 | +1, 0 perdidas |
| Mejora excluyendo 3 tareas de reglas similares al entrenamiento | 3/9 | 4/9 | +1 |

| Suite de funciones | Adaptador padre | Esta release |
|---|---:|---:|
| Regresion original | 10/10 | 10/10 |
| Desarrollo | 3/6 | 3/6 |
| Holdout anterior | 6/12 | 7/12 |
| Confirmacion adicional | 6/6 | 6/6 |

| Metrica de aplicacion | Antes | Despues |
|---|---:|---:|
| Nombrado correcto del archivo tras 2/2 reparaciones | 0/2 | 2/2 |
| Tiempo total de las dos reparaciones verificadas | 354,2 s | 326,8 s (-7,7%) |
| Reparacion de media | 232,5 s | 108,2 s |
| Reparacion de grafo | 121,7 s | 218,6 s |
| Reparaciones multi-agente completadas | - | 1/6 |

Metodologia: cada caso con presupuesto de 768 tokens, generacion greedy y verificador Python offline. El holdout anterior ya habia informado la seleccion, lo que introduce sesgo de seleccion. No se publican MMLU, HumanEval, GSM8K ni otras cifras estandar.

## Requisitos de hardware

- Base: al menos 17 GB en disco solo para `Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M.gguf`, mas espacio para entorno, caches y swap. El adaptador ocupa 216 MB.
- VRAM/memoria unificada: el autor probo en un Mac M3 Max de 36 GB. Para GPUs con memoria dedicada, el tamanio del checkpoint Q4_K_M (aproximadamente 17-19 GB) mas overhead implica del orden de 20-24 GB de VRAM; esa cifra es estimacion no verificada por el autor.
- GPU recomendadas: no hay lista oficial. Por tamanio del archivo, encaja comodamente en A100 40/80 GB, H100 y L40S; en consumer solo en unidades de 24 GB o mas (RTX 3090/4090) si la cuantizacion Q4_K_M cabe con overhead, y sin garantia de contexto 8192 completo.
- Apple Silicon: ruta principal descrita, con llama.cpp b13489 y librerias acompanantes.
- Despliegue: llama.cpp/llama-server con `--lora adapter.gguf`, `--ctx-size 8192`, `--parallel 1`, `--jinja` y `--reasoning-effort low`. No se documentan despliegues en vLLM, TGI ni Ollama.
- Latencia y throughput: no publicados de forma global. El informe registra 326,8 s para dos reparaciones verificadas con el adaptador, y la evaluacion usa presupuesto de 768 tokens por caso.
- Restriccion practica: un modelo cargado a la vez; la API de llama-server expone `/lora-adapters` para inspeccionar la escala (esperada 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Martyn-Glimmer-30B-GGUF-LoRA (esta ficha) | 30B base + LoRA rango 8 | 8192 (probado) | 20/28 checks; 4/9 en tareas nuevas; 1/6 multi-agente | No disponible | HF, 74 descargas, 1 like |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (base) | 30B | No disponible | 19/28 checks; 3/12 soluciones iniciales | No disponible | HF (Q4_K_M usado como base) |
| eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA (adaptador hermano) | 30B base | No disponible | Validado como variante de transferencia en ruta PTE/MLX | No disponible | HF |
| Adaptador padre (referencia del informe) | 30B base | No disponible | 19/28 checks; 6/12 holdout anterior | No disponible | No disponible |

No hay comparacion con modelos de terceros (Qwen-Coder, DeepSeek-Coder, CodeLlama) en la informacion proporcionada; las cifras son internas al proyecto.

## Limitaciones y advertencias

- Muestra pequena: 12 tareas iniciales con p-valor exacto bilateral de 0,25; la magnitud de la mejora en tareas nuevas es incierta.
- Sesgo de seleccion: el holdout anterior ya habia informado la seleccion del adaptador antes de ejecutar las comprobaciones de release.
- Parte de la mejora viene de evitar truncamientos a 768 tokens, no de mejor razonamiento; fuera de ese presupuesto el efecto puede desaparecer.
- Solo ingles; no hay evaluacion en castellano ni en otros idiomas.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor y a la licencia del modelo base (marcado como "Uncensored", con los riesgos editoriales y de politica de contenido que ello implica).
- Riesgo de alucinacion y de codigo incorrecto: el autor pide inspeccionar el codigo generado y ejecutarlo solo en un invitado aislado.
- Requiere una version concreta de llama.cpp (b13489) y las librerias acompanantes; la reproducibilidad fuera de ese entorno no esta garantizada.
- En la prueba multi-agente, tres peticiones devolvieron HTTP 400 y dos objetivos quedaron bloqueados; el bloque de equipo es una linea base sin afirmacion de mejora.
- Rendimiento de reparaciones no uniforme: la reparacion de grafo se ralentizo (121,7 → 218,6 s) aunque el total mejorara.
- Reputacion temprana: 74 descargas y 1 like; validacion comunitaria minima.

## Enlaces

- Hugging Face: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-GGUF-LoRA
- Pesos: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-GGUF-LoRA/tree/main
- Modelo base: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Revision fijada del base: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- Adaptador hermano: https://huggingface.co/eldergenix/Martyn-Glimmer-30B-PTE-MLX-LoRA
- Paper: https://doi.org/10.5281/zenodo.25468219
- Codigo y estudio: https://github.com/Eldergenix/Martyn-Glimmer-30B-GGUF-LoRA
- Casos de estudio: https://github.com/Eldergenix/Martyn-Glimmer-30B-GGUF-LoRA/tree/main/study
- Manifiesto: https://github.com/Eldergenix/Martyn-Glimmer-30B-GGUF-LoRA/blob/main/martyn-adapter.json
- Tutorial: https://eldergenix.com/portfolio/index.html?view=writing&post=martyn-local-coding
- llama.cpp b13489: https://github.com/ggml-org/llama.cpp/releases/tag/b13489
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
