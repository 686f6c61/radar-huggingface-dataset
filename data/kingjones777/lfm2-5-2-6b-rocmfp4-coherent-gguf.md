# kingjones777/LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF

## Resumen

LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF es una cuantizacion en 4 bits del modelo LiquidAI/LFM2.5-2.6B, publicada por el usuario kingjones777, orientada especificamente a GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395, Radeon 8060S, Strix Halo). Se trata de un GGUF de 1.593.894.944 bytes (1,48 GiB) que emplea el formato ROCmFP4, un tipo de tensor de 4 bits (4,5 bits por peso con dos escalas por cada 32 pesos) introducido por el fork ROCmFPX de llama.cpp.

El modelo base tiene 2.697.198.592 parametros, arquitectura `lfm2` (tensiones recurrentes combinadas con capas feed-forward y de atencion) y una ventana de contexto declarada de 131.072 tokens. Esta ficha destaca porque es, segun el autor, la primera cuantizacion ROCmFP4 publicada de cualquier checkpoint de LFM2.5, y porque incluye mediciones de rendimiento en hardware real: 3072,9 tok/s de prompt processing y 103,17 tok/s de generacion en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.

La relevancia practica esta en que ofrece una alternativa comprimida (4,7 bits por peso de media) a los k-quants habituales, ejecutable con el motor Super Roc y con despliegue desde Lemonade, a la vez que documenta que la decodificacion especulativa DSpark de LiquidAI resulta contraproducente en este equipo (hasta un -19,1 % de rendimiento en el modelo de 2,6B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2` (arquitectura del modelo base LiquidAI/LFM2.5-2.6B: capas feed-forward, capas recurrentes y atencion, segun la precision declarada en la model card) |
| Parametros totales | 2.697.198.592 (metadatos del Hub); 2.697.198.592 -> ~2,7B |
| Parametros activos | no disponible (no es MoE; el modelo base no es un modelo MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Este archivo: `Q4_0_ROCMFP4_COHERENT` (ftype 102), ROCmFP4 en 4,5 bits por peso con dos escalas por cada 32 pesos; embedding de entrada en Q6_K; tensiones recurrentes en F32; 4,7 bits por peso de media. La variante LEAN (ftype 101) usa Q5_K para el embedding. El archivo contiene 266 tensiones: ROCmFP4 x166, F32 x99, Q6_K x1 |
| Idiomas soportados | no disponible |
| Licencia | `lfm1.0` (etiquetada como "other" en el Hub); enlace al texto de licencia: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE |
| Formato de pesos | GGUF (`gguf`, llama.cpp / llama-library). Requiere los tipos de tensor ROCmFP4 propios del fork ROCmFPX y del motor Super Roc |
| Tamano del repositorio | 1,6 GB (archivo GGUF de 1,48 GiB) |
| Contexto declarado para el despliegue | `--context 131072` en Super Roc |
| Emparamiento de proyecciones | Salida tied a `token_embd.weight` (no existe `output.weight`) |
| Etiquetas de interes | `rocmfp4`, `rocmfpx`, `strix-halo`, `gfx1151`, `ryzen-ai-max-395`, `radeon-8060s`, `conversational`, `endpoints_compatible` |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-2.6B, de arquitectura `lfm2`: combinacion de capas feed-forward, capas recurrentes y atencion. La model card del cuantizador no detalla la configuracion de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos quedan como no disponibles.

La innovacion tecnica de este paquete esta en la cuantizacion: el formato ROCmFP4, procedente de ROCmFPX (fork de llama.cpp desarrollado por charlie12345), codifica los pesos en 4 bits con dos escalas por cada 32 pesos (4,5 bits por peso de media) y aplica `Q6_K` al embedding de entrada para proteger la proyeccion de salida tied. Las capas recurrentes se mantienen en FP32. El paquete utiliza la variante COHERENT (ftype 102) frente a la variante LEAN (ftype 101), que difiere unicamente en el embedding (`Q6_K` frente a `Q5_K`).

La model card incluye ademas una advertencia tecnica relevante sobre la decodificacion especulativa DSpark de LiquidAI: su base es un speculator DSpark publico; los archivos `lfm2.cpp` y `lfm2moe.cpp` no rellenan `t_layer_inp[]`, lo que provoca un aborto de `draft-dspark` contra `GGML_ASSERT(t_layer_inp[il] != nullptr)`; un parche de una linea (`res->t_layer_inp[il] = prev_cur;`) permite ejecutarlo, pero la medicion en Strix Halo muestra una perdida neta de rendimiento. El autor no publica un draft ROCmFP4.

## Capacidades

- Generacion de texto conversacional multi-turno (la etiqueta del Hub incluye `conversational` y la model card muestra el uso como servicio de chat con plantilla de chat y contexto de 131.072 tokens).
- Generacion de codigo: la model card mide expresamente "code generation tok/s" y reporta 106,3 tok/s como media de dos prompts de codigo; tambien reporta "code 106.3 tok/s" en la cabecera.
- Tool calling / function calling: la model card reporta "Tool calls (required / auto) 7/8 / 7/8", es decir, el modelo acierta 7 de 8 llamadas a herramientas tanto con modo requerido como con modo automatico.
- Modo de razonamiento (etiquetas think): la plantilla de chat admite `chat_template_kwargs.enable_thinking` por peticion; el comando de ejemplo arranca con `--think off`, de modo que el razonamiento es opcional y se activa por solicitud.
- Servicio de endpoints: etiqueta `endpoints_compatible`, pensado para servir via API local (Super Roc `serve`, endpoint `127.0.0.1:8080`).
- Idiomas: no disponibles (el Hub no declara lista de idiomas y la model card tampoco).
- Vision, audio: no disponibles / no declarados.
- Contexto extendido: hasta 131.072 tokens, con cache de prompt (la model card registra 4815 tokens cacheados de 4854 en el segundo turno).

## Casos de uso

- Asistente de chat local en Ryzen AI Max+ 395: el paquete esta calibrado para Strix Halo (gfx1151) y arranca en 1 segundo segun la medicion del autor; con 103,17 tok/s de generacion y 3072,9 tok/s de prompt processing a 1k de prompt, es adecuado para un asistente interactivo residente en la propia maquina. Se desplegaria con `superroc serve ... --served-model-name lfm2.5-2.6b-coherent-rerun`.
- Contexto largo para analisis de documentos: en el comando de ejemplo el autor carga `--context 131072`; el modelo procesa 2172,9 tok/s con prompt de 8k y 88,7 tok/s de generacion, por lo que es viable como motor de consultas sobre documentos extensos con cache de prompt reutilizada entre turnos.
- Generacion de codigo asistida en local: el autor mide 106,3 tok/s en dos prompts de codigo y reporta que funcionan las llamadas a herramientas (7/8), lo que permite integrarlo en flujos de autocompletado y generacion de fragmentos en un IDE local sin salir de la maquina.
- Agentes con tool calling en un pipeline local: con 7/8 llamadas correctas en modo required y auto, es util como componente de agentes que invocan funciones externas (consulta de ficheros, ejecucion de comandos acotados, hitos de API), siempre que el orquestador valide las llamadas.
- Backend compatible con el endpoint de chat para Lemonade: la model card incluye las ordenes `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`, `lemonade pull LFM2.5-2.6B-ROCmFP4-COHERENT` y `lemonade chat ...`, lo que permite incorporar el modelo a este cliente sin escribirlo a mano.
- Evaluacion de cuantizaciones en hardware AMD: al ser la primera cuantizacion ROCmFP4 de un checkpoint LFM2.5, sirve como referencia reproducible para comparar ROCmFP4 frente a k-quants en GPUs RDNA 3, RDNA 3.5 y RDNA 4 (el autor mantiene un build de vista previa "AMD Preview 1" sin velocidades publicadas).
- Prototipado de despliegue embebido en GPU con memoria unificada: el modelo ocupa 1,48 GiB en disco y 125 GB de memoria unificada medidos en el equipo de pruebas; en GPUs con menos VRAM, el autor indica que se pueden mantener capas en memoria del sistema a costa de velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se han publicado mediciones de rendimiento de inferencia en el hardware objetivo:

| Metrica | Valor | Condiciones |
|---|---|---|
| Tiempo de carga | 1 s | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.1 |
| Prompt processing (p1k) | 3072,9 tok/s | Una peticion a la vez, medido 2026-11-23 |
| Prompt processing (p8k) | 2172,9 tok/s | Mismas condiciones |
| Generacion (p1k) | 103,17 tok/s | Mismas condiciones |
| Generacion (p8k) | 88,7 tok/s | Mismas condiciones |
| Generacion de codigo | 106,3 tok/s | Media de 2 prompts de codigo |
| Tool calls (required / auto) | 7/8 / 7/8 | - |
| Cache de prompt turno 2 (cacheados / tokens de prompt) | 4815 / 4854 | - |
| Contexto cargado | 131.072 tokens | - |
| Drafter | off | DSpark desactivado deliberadamente |
| Generacion (llama-cli, `-c 512 -n 64 --temp 0 --seed 1234`) | 104,7 t/s | ROCm 7.13.0, 125 GB de memoria unificada, maquina en reposo |
| Generacion (3 repeticiones, `-c 2048 -n 512`) | 103,1 t/s | Sin drafter |
| Generacion con DSpark (`--spec-type draft-dspark --spec-draft-n-max 8`) | 83,4 t/s (-19,1 %) | Longitud aceptada media 2,58 con tamano de bloque 9 |
| DSpark en otros tamanos LFM2.5 | -28,4 % (1.2B), -19,1 % (2,6B), -38,0 % (8B-A1B) | Resultado negativo consistente |

Nota: las cifras de "Super Roc" y "llama-cli" proceden de dos configuraciones de prueba distintas declaradas en la model card.

## Requisitos de hardware

- VRAM estimada: el archivo ocupa 1,48 GiB (1.593.894.944 bytes) con 4,7 bits por peso de media. Con 131.072 tokens de contexto, el espacio para KV cache debe anadirse al peso del modelo; la model card no publica el consumo total en memoria durante la generacion.
- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo), ROCm 7.13.0, 128 GB de memoria unificada (125 GB reportados como disponibles). Las cifras citadas (3072,9 / 103,17 tok/s) corresponden a esa configuracion.
- Otras GPUs AMD soportadas en vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante el build "AMD Preview 1" de Super Roc. No hay velocidades publicadas para estos chips.
- Si la GPU tiene menos memoria que el modelo, el autor indica que se pueden mantener algunas capas en memoria del sistema, a menor velocidad.
- Compatibilidad con llama.cpp estandar: el formato ROCmFP4 es un tipo de tensor propio del fork ROCmFPX y de Super Roc; el Hub no reconoce estos tipos y "puede mostrar otro numero" en su etiqueta de tamano. No se garantiza el funcionamiento con builds genericos de llama.cpp.
- Opciones de despliegue: Super Roc (`superroc serve ...`) y Lemonade (via `llamacpp.rocm_bin=/opt/superroc/lemonade`). Tambien se documenta el uso con `llama-cli -ngl 999 -fa on -c 512 -n 64 --temp 0 --seed 1234` en el entorno del autor.
- Latencia y throughput: ver la tabla de benchmarks; una peticion a la vez, 103,17 tok/s a 1k y 88,7 tok/s a 8k, prompt processing de 3072,9 tok/s a 1k y 2172,9 tok/s a 8k.
- Decodificacion especulativa: el autor desaconseja DSpark en esta GPU (-19,1 %). No se publica un draft ROCmFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento en Strix Halo |
|---|---|---|---|---|---|
| LFM2.5-2.6B-ROCmFP4-COHERENT (este) | 2,7B | 131.072 | ROCmFP4 (4,5 bits/peso, 4,7 de media), embedding Q6_K, 1,48 GiB | lfm1.0 | 104,7 t/s (llama-cli), 103,17 t/s (Super Roc) |
| LFM2.5-2.6B (GGUF de LiquidAI y otras builds publicas) | 2,7B | no disponible en la fuente | k-quants estandar (segun el autor, todas las builds publicas consultadas el 2026-08-22 usan k-quants) | lfm1.0 | no benchmarkeado por el autor; la comparacion es solo de contenido de repositorio |
| LFM2.5 1.2B | no disponible | no disponible | no disponible | lfm1.0 (por el base model) | DSpark: -28,4 %; no se dan tok/s absolutos |
| LFM2.5 8B-A1B | no disponible | no disponible | no disponible | no disponible | DSpark: -38,0 %; no se dan tok/s absolutos |
| Modelos comparables de ~2-3B en GGUF (p. ej. familias Qwen, Llama) | no disponible | no disponible | k-quants estandar en llama.cpp | variable | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar la calidad de este cuantizador con otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Dependencia de toolchain propietaria en la practica: los tipos de tensor ROCmFP4 solo los interpretan el fork ROCmFPX de llama.cpp y el motor Super Roc; Hugging Face no reconoce esos tipos y puede mostrar una etiqueta de tamano incorrecta. El archivo no garantiza compatibilidad con llama.cpp, Ollama, vLLM ni TGI estandar.
- Utilidad fuera de AMD Strix Halo no demostrada: las velocidades publicadas corresponden solo a gfx1151; para RDNA 3, 3.5 y 4 existe un build de vista previa sin cifras, y el autor pide reportes en el issue #4.
- Decodificacion especulativa DSpark: medida como negativa (-19,1 % en este checkpoint); la documentacion del parche de `lfm2.cpp`/`lfm2moe.cpp` confirma que el speculator no funciona de serie.
- Rendimiento medido con una sola peticion concurrente; no hay datos de throughput bajo carga, batching o concurrencia.
- Licencia `lfm1.0` (etiquetada como "other" en el Hub): las condiciones completas estan en el LICENSE del repositorio de LiquidAI. Debe revisarse antes de cualquier uso comercial; no se resume aqui su contenido.
- Idiomas no declarados en el Hub ni en la model card; no se puede confirmar el soporte multilingue.
- No hay datos sobre sesgos, riesgo de alucinacion, evaluaciones de seguridad ni resultados de benchmarks de calidad; el autor no publica ninguno.
- El cuantizador es un tercero (kingjones777), no LiquidAI: no procede del desarrollador del modelo y la ficha se basa en su model card.
- El contexto declarado de 131.072 tokens se carga correctamente en Super Roc, pero no se documenta la calidad real de recuperacion de informacion a esa distancia.
- Toda la comparativa frente a "todas las builds publicas" (LiquidAI, unsloth y terceros) fue una comparacion de contenido de repositorio, no de ejecucion, segun reconoce el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/LFM2.5-2.6B-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Informe de compatibilidad de GPUs AMD (issue #4): https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
