# kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF es una cuantizacion en formato GGUF de 4 bits (formato propietario ROCmFP4) del modelo Qwen4-35B-A3B-Cyber, publicada por el usuario kingjones777 y optimizada especificamente para el chip AMD Ryzen AI Max+ 395 (arquitectura Strix Halo, gfx1151) con 128 GiB de memoria unificada. El modelo base es una edicion "Cyber" de Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos, segun la nomenclatura del identificador) que reduce deliberadamente el comportamiento de rechazo ante peticiones de seguridad ofensiva y ciberseguridad tecnica.

El repositorio ocupa 37,3 GB e incluye, ademas del archivo principal, un overlay de expertos compartidos en Q8_0, un proyector multimodal `mmproj` en BF16 (0,9 GB) y una cabeza MTP (multi-token prediction) en Q8_0/ROCmFP4 (1,73 GB). La cuantizacion es mixta: 4,97 bits por peso de media, con ROCmFP4 para expertos, atencion y capas recurrentes, Q5_1/Q5_K para el embedding de entrada, Q6_K para el output head y Q8_0 para atencion y capas feed-forward auxiliares.

Su relevancia inmediata es practica: demuestra que un MoE de ~35B con vision y tool calling puede ejecutarse a 118-127 tokens/s de generacion y ~3.200 tokens/s de prefill en una APU AMD de consumo (Ryzen AI Max+ 395) usando el motor Super Roc en version 0.25.0/0.26.0. Todos los datos de rendimiento estan medidos, no estimados, segun afirma el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con capas recurrentes y soporte de vision (image-text-to-text); segun tags: moe, mtp, vision |
| Parametros totales | ~35B (segun identificador; no verificado en la model card) |
| Parametros activos | ~3B (segun identificador; no verificado) |
| Longitud de contexto | No disponible (se han probado prompts de hasta 26.831 tokens) |
| Tipos de cuantizacion | ROCmFP4 (4,25-4,5 bpw), Q5_1, Q5_K, Q6_K, Q8_0, BF16, FP32; media global 4,97 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos auxiliares: mmproj BF16, overlay Q8_0, cabeza MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-Cyber es un transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y ~3.000 millones activos por token, segun la nomenclatura del identificador. La model card menciona explicitamente capas recurrentes, capas de atencion, expertos y expertos compartidos ("shared experts"), lo que sugiere una arquitectura hibrida o un MoE con componentes recurrentes. Ademas incorpora una cabeza MTP (multi-token prediction) usada para decodificacion especulativa, y un proyector multimodal (`mmproj`) para entrada de imagen y texto.

La edicion "Cyber" del modelo base aplica una edicion de rango 2 sobre 84 de sus 1.466 tensores BF16, modificando el comportamiento de rechazo ante prompts de ciberseguridad ofensiva y seguridad tecnica. No se dispone de datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. Esta variante GGUF se genero con la herramienta Super Roc (0.25.0/0.26.0) del mismo autor, aplicando calibracion mediante matriz de importancia (imatrix) y la receta ROCmFP4; el autor indica que la equivalencia con el modelo publicado por el editor se valida mediante comprobacion de reconstruccion y perplejidad sobre texto neutro, no mediante benchmarks de rechazo.

## Capacidades

- Generacion de texto y razonamiento multi-turno con prompts de hasta al menos 27.000 tokens validados en pruebas.
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`, proyector `mmproj` en BF16).
- Tool calling y function calling (segun tags del repositorio).
- Soporte de agentes (tag `tool-calling`, `mtp` para decodificacion especulativa).
- Reparacion de codigo (se mencionan pruebas especificas de "code repair" con 6 prompts y 121,6 tok/s).
- Decodificacion especulativa mediante dos drafters (MTP y DFlash2) con seleccion por longitud de prompt en Super Roc 0.26.0.
- Capacidades de seguridad tecnica con menor tasa de rechazo en prompts de ciberseguridad (edicion Cyber), orientadas a evaluacion autorizada y defensa.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion de seguridad defensiva en laboratorio: reproduccion de exploits y analisis de deteccion sobre sistemas propios, aprovechando la politica de rechazo reducida de la edicion Cyber sin las fricciones de un modelo filtrado.
- Agentes autonomos en local sobre hardware AMD: ejecucion de tareas multi-paso con tool calling a 118-127 tok/s en una APU Strix Halo con 128 GiB de memoria unificada, sin necesidad de GPU dedicada.
- Reparacion de codigo en pipelines de CI/CD: el modelo obtiene 121,6 tok/s en tareas de code repair, lo que permite iterar rapidamente en revisiones automatizadas de parches.
- Analisis de documentos tecnicos extensos: con prompts validados de hasta 26.831 tokens, es adecuado para resumir o auditar informes de seguridad, logs extensos o documentacion de sistemas.
- Asistente multimodal offline: con el proyector `mmproj` en BF16 puede procesar capturas de pantalla o diagramas en un equipo de escritorio Ryzen AI Max+ sin conexion a la nube.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP y la receta DFlash2 permiten validar arquitecturas de drafters y medir aceptacion (73-90,9 % segun el autor) en entornos reales.
- Generacion asistida en entornos de investigacion con restricciones de conectividad: todos los pesos son locales (GGUF en 37,3 GB) y se ejecutan con Super Roc sobre ROCm/gfx1151.

## Benchmarks y rendimiento

Los datos disponibles son de throughput medido, no de benchmarks academicos (MMLU, HumanEval, GSM8K, etc. no aparecen en la informacion).

| Prueba (Ryzen AI Max+ 395, 128 GiB, temp 0, cache fria) | Prefill (tok/s) | Generacion (tok/s) |
|---|---:|---:|
| Prompt 1.576 tokens, Super Roc 0.25.0 (MTP) | 3.202,1 | 95,5 |
| Prompt 1.576 tokens, Super Roc 0.26.0 (`--recipe auto`) | 3.293,8 | 118,7 |
| Prompt 13.394 tokens, Super Roc 0.25.0 | 3.126,2 | 91,7 |
| Prompt 13.394 tokens, Super Roc 0.26.0 | 3.216,6 | 127,3 |
| Prompt 26.831 tokens, Super Roc 0.25.0 | 3.095,3 | 99,5 |
| Prompt 26.831 tokens, Super Roc 0.26.0 | 3.183,0 | 127,0 |
| Code repair (6 prompts, media), Super Roc 0.26.0 | - | 121,6 |
| Prompt 3.231 tokens, este archivo + overlay, 0.25.0 | 3.401,9 | 111,6-111,7 |
| Prompt 3.231 tokens, Qwen4 regular ROCmFP4, 0.25.0 | 3.398,5 | 106,1 |

Tasa de aceptacion de drafts con MTP: 75,2 % / 73,0 % (global) y 90,9 % en la peticion larga para este archivo; 76,1 % / 75,0 % y 88,1 % para el modelo regular.

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo principal pesa 34,5 GB; con overlay (0,16 GB), `mmproj` (0,9 GB) y cabeza MTP (1,73 GB), el repo total suma 37,3 GB. En una APU con memoria unificada de 128 GiB (Ryzen AI Max+ 395), cabe holgadamente.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada.
- Otras GPU AMD (vista previa): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build "AMD Preview 1" de Super Roc. No hay velocidades publicadas para estos chips.
- Si la GPU tiene menos memoria que el modelo, es posible descargar capas a memoria del sistema, con menor velocidad.
- En consumer GPU: cabe en GPUs con >=37 GB de VRAM (por ejemplo, A6000 48 GB o H100 80 GB); en tarjetas tipo RTX 4090 (24 GB) seria necesario offload de capas y ROCmFP4 esta pensado para AMD, por lo que no se garantiza rendimiento nativo.
- Motor de despliegue: Super Roc 0.25.0/0.26.0 (repositorio https://github.com/kingjones30/superroc). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; dado que ROCmFP4 es un formato propietario de AMD que HF no reconoce, probablemente estos motores no interpretan los tensores directamente.
- Receta: `superroc-recipe.json` incluido en el repo, activable con `--recipe auto`.
- Latencia/throughput: prefill de 3.183 a 3.401,9 tok/s; generacion de 111,6 a 127,3 tok/s segun version y longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (gen. tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF | ~35B MoE (~3B activos) | No disponible | 118,7-127,3 (Strix Halo, Super Roc 0.26.0) | Apache 2.0 | HF, GGUF, ROCmFP4 |
| sergiogmn/Qwen4-35B-A3B-Cyber (base, publisher edition) | ~35B MoE | No disponible | No medida directamente | Apache 2.0 | HF |
| Qwen4 regular ROCmFP4 (Qwen4-35B-A3B) | ~35B MoE | No disponible | 106,1 (3.231 tokens, 0.25.0) | Apache 2.0 | HF |

## Limitaciones y advertencias

- La edicion Cyber reduce intencionadamente los rechazos ante prompts de ciberseguridad ofensiva; no debe desplegarse sin filtros a usuarios finales no confiables.
- No se han medido benchmarks de rechazo ni de prompts dañinos sobre este archivo; la equivalencia con el modelo del editor solo se comprueba con reconstruccion y perplejidad sobre texto neutro.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- El modelo hereda la licencia Apache 2.0 del modelo base; ademas, el uso debe cumplir todas las leyes aplicables y limitarse a evaluaciones autorizadas.
- ROCmFP4 es un formato propietario de AMD que Hugging Face no reconoce; las etiquetas de la plataforma pueden mostrar precision incorrecta y los motores que no sean Super Roc probablemente no carguen los tensores directamente.
- Solo hay velocidades publicadas para gfx1151 (Ryzen AI Max+ 395); en otras GPU AMD el funcionamiento esta en vista previa y sin datos de rendimiento.
- El recuento de parametros (~35B, ~3B activos) procede del identificador y los tags, no de una verificacion independiente.
- El autor no asume responsabilidad por uso indebido; el despliegue en produccion exige capas propias de moderacion y prevencion de abuso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF del modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Motor Super Roc (GitHub): https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencia para reportar resultados en otros chips AMD: https://github.com/kingjones30/superroc/issues/4
