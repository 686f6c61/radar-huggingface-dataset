# kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kingjones777. Se trata de un modelo MoE (Mixture of Experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos, que incluye vision y soporte de tool calling. La cuantizacion emplea el formato ROCmFP4, disenado especificamente para GPUs AMD, y esta optimizada para el chip Strix Halo (Ryzen AI Max+ 395, gfx1151) con memoria unificada de 128 GiB.

El modelo base procede de Qwen y la version cuantizada se ha construido a partir del GGUF en BF16 y de la importance matrix publicados en el repositorio oficial de GGUF, usando el motor de inferencia Super Roc 0.27.0. La relevancia actual radica en que permite ejecutar un modelo de 35B con vision y tool calling en hardware AMD integrado de consumo (Ryzen AI Max+ 395) con velocidades de generacion de 142 tok/s medianos (hasta 182,8 tok/s en codigo a 128K) y procesamiento de prompt de 4.063 tok/s.

La version de diciembre de 2026 (w2) reduce la divergencia KL frente al modelo BF16 de 0,1151 a 0,0647 y mejora la coincidencia del siguiente token mas probable del 86,07 % al 89,63 %, manteniendo un tamano de 34,71 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), con capas recurrentes, atencion, expertos compartidos, routers y vision |
| Parametros totales | 35.000 millones (segun nombre del modelo) |
| Parametros activos | aproximadamente 3.000 millones (MoE) |
| Longitud de contexto | 128K tokens (evaluado en prompts de 4K, 32K y 128K) |
| Tipos de cuantizacion | ROCmFP4 (4,25 o 4,5 bits por peso), Q5_1 (6 bits), Q8_0 (8,5 bits), BF16, FP32 para normas y escalas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

Archivos incluidos en el repositorio (tamano total 75,9 GB):

| Archivo | Cuantizacion | Bits por peso (media) | Tamano |
|---|---|---:|---:|
| Qwen4-35B-A3B-Q4_0-ROCmFP4-STRIX_LEAN-imatrix-hcq8-ssmf32.gguf | mixta 4 y 5 bits | 4,97 | 34,5 GB |
| Qwen4-35B-A3B-Q4_0-ROCmFP4-STRIX_LEAN-w2.gguf | mixta 4 y 5 bits | 5 | 34,71 GB |
| Qwen4-35B-A3B-overlay-shared-experts-Q8_0.gguf | Q8_0 | no disponible | 0,16 GB |
| mmproj-Qwen4-35B-A3B-BF16.gguf | BF16 | no disponible | 0,9 GB |
| mtp-Qwen4-35B-A3B-Q8_0-ROCmFP4-head-compact512.gguf | Q8_0/ROCmFP4 | no disponible | 1,75 GB |
| mtp-Qwen4-35B-A3B-Q8_0-ROCmFP4-head.gguf | Q8_0/ROCmFP4 | no disponible | 1,73 GB |
| mtp-Qwen4-35B-A3B-Q8_0-ROCmFP4-w2-head-compact512.gguf | Q8_0/ROCmFP4 | no disponible | 1,75 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Incluye modulos de vision, capas recurrentes, atencion, expertos compartidos, routers que seleccionan expertos y un modulo MTP (Multi-Token Prediction) que actua como drafter para decodificacion especulativa. La cuantizacion ROCmFP4 almacena la mayoria de las capas (expertos, atencion, capas recurrentes, expertos compartidos) a 4,25 o 4,5 bits por peso, con escalas cada 32 pesos; la embedding de entrada se guarda en Q5_1 (6 bits) y las normas y escalas permanecen en FP32. La variante w2 aplica Q8_0 (8,5 bits) a atencion, capas recurrentes, feed-forward, expertos compartidos, routers y extras pequenos.

El proceso de cuantizacion usa una importance matrix (imatrix, sufixo hcq8) generada a partir del modelo BF16 y una receta de Super Roc 0.27.0 que ajusta los valores de paso (step values) a los pesos y aplica redondeo basado en estadisticas de entrada del propio modelo. El drafter MTP se construye con el mismo metodo. No se proporciona informacion sobre los datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto: pipeline text-generation confirmado.
- Razonamiento: capacidad implicita en el modelo Qwen4, aunque no hay benchmarks publicados en la informacion disponible que la cuantifiquen.
- Codigo: evaluado en los benchmarks de velocidad sobre prompts de codigo (code 4K, code 32K, code 128K), con 182,8 tok/s a 128K.
- Matematicas: no disponible.
- Vision: incluye modulo mmproj en BF16 y tag "vision" en el repositorio.
- Tool calling: tag "tool-calling" confirmado en los metadatos del repositorio.
- Soporte de agentes y multi-step reasoning: tag "mtp" y uso previsto con motor Super Roc orientado a agentes; no hay evaluacion publicada en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no consta en la informacion disponible.
- Decodificacion especulativa: soportada mediante los drafters MTP incluidos (archivos mtp-*.gguf).

## Casos de uso

- Inferencia local en AMD Strix Halo: ejecutar el modelo en un Ryzen AI Max+ 395 (gfx1151) con 128 GiB de memoria unificada usando Super Roc 0.27.0, obteniendo 142 tok/s medianos en generacion y 4.063 tok/s en prompt processing, sin necesidad de GPU discreta con VRAM dedicada.
- Asistente de codigo sobre contextos largos de 128K: el modelo procesa prompts de codigo de hasta 128K tokens a 182,8 tok/s de generacion y 3.559 tok/s de prompt processing en la medicion del autor, lo que permite revisar repositorios enteros o ficheros extensos.
- Pipelines de agentes con tool calling: los tags "tool-calling" y "mtp" (drafter de especulacion) junto con el motor Super Roc permiten construir agentes que encadenan llamadas a herramientas con latencia reducida.
- Aplicaciones de vision: el archivo mmproj-Qwen4-35B-A3B-BF16.gguf (0,9 GB) habilita la entrada de imagenes, apto para altas de documentos, analisis de capturas o descripcion de imagenes en entornos sin GPU dedicada.
- Prototipado de modelos MoE de 35B en entornos AMD RDNA 3/3.5/4: el repo incluye una preview build de Super Roc para gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200 y gfx1201, aunque sin velocidades publicadas.
- Investigacion sobre cuantizacion 4-bit FP4 en AMD: el repositorio ofrece dos variantes comparables (imatrix-hcq8-ssmf32 y w2) con metricas de divergencia KL (0,1151 frente a 0,0647) y precision del siguiente token (86,07 % frente a 89,63 %), utiles para validar tecnicas de cuantizacion.
- Servido en un solo equipo con multiples peticiones secuenciales: el autor reporta las mediciones con "one request at a time" y tres servidores nuevos por prompt, escenario adecuado para uso personal o laboratorio.

## Benchmarks y rendimiento

Calidad frente al modelo BF16 (Strix Benchmarks v2 texto, 20 ventanas, 10.240 posiciones, modelo solo sin drafter, Super Roc 0.27.0):

| Archivo | Divergencia media (KL) | Mismo siguiente token mas probable |
|---|---:|---:|
| imatrix-hcq8-ssmf32.gguf (diciembre) | 0,1151 | 86,07 % |
| w2.gguf (nuevo, --recipe auto) | 0,0647 | 89,63 % |
| w2.gguf con todos los expertos en full (SUPERROC_EXPERT_FLOOR=0) | 0,0634 | 89,96 % |

Velocidad en Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB, una peticion a la vez, 128 tokens generados, temperatura 0, tres servidores nuevos por prompt, sin cache de prompt, medianas):

| Version y archivo | prose 4K | code 4K | prose 32K | code 32K | prose 128K | code 128K | mediana |
|---|---:|---:|---:|---:|---:|---:|---:|
| Super Roc 0.26.2, archivo de diciembre (generacion) | 86,0 | 145,8 | 75,7 | 112,9 | 77,9 | 107,5 | 96,8 tok/s |
| Super Roc 0.27.0, nuevo w2 (generacion) | 109,4 | 177,5 | 107,7 | 174,9 | 95,0 | 182,8 | 142,2 tok/s |
| Super Roc 0.27.0, nuevo w2 (prompt processing) | 4.309 | 4.357 | 4.133 | 3.993 | 3.669 | 3.559 | 4.063 tok/s |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Todas las cifras anteriores son mediciones de velocidad y divergencia respecto al modelo completo, no puntuaciones de tareas.

## Requisitos de hardware

- VRAM/memoria necesaria: el archivo w2 ocupa 34,71 GB y el imatrix-hcq8-ssmf32 ocupa 34,5 GB; a ellos se suman el mmproj (0,9 GB) y el drafter MTP (1,73-1,75 GB) si se activa la decodificacion especulativa. El autor indica que, si la GPU tiene menos memoria que el modelo, algunas capas pueden quedar en memoria del sistema a menor velocidad.
- GPU medida: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada, ROCm 7.2.4.
- GPUs adicionales: preview build para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante Super Roc AMD Preview 1, sin velocidades publicadas.
- Cabe en GPU de consumo: los 34,7 GB de pesos no caben en GPUs consumer con 24 GB; si caben en sistemas con memoria unificada o agregada superior a 35 GB como el Ryzen AI Max+ 395. No hay datos de otras GPUs consumer.
- Opciones de despliegue: Super Roc 0.27.0 o posterior mediante `superroc serve llm --recipe auto`; los archivos son GGUF, por lo que el formato es compatible con carga de pesos GGUF, aunque el autor advierte que el archivo w2 exige Super Roc 0.27.0 o superior. Con versiones anteriores recomienda usar el archivo imatrix-hcq8-ssmf32 y la receta `superroc-recipe-0.26.9.json`.
- Latencia y throughput: mediana de 142,2 tok/s generando y 4.063 tok/s de prompt processing en el Ryzen AI Max+ 395 con Super Roc 0.27.0; en Super Roc 0.26.2 sobre el archivo de diciembre la mediana era 96,8 tok/s.
- Instalacion sugerida por el autor: descarga con `hf download` de los archivos w2, `mtp-Qwen4-35B-A3B-Q8_0-ROCmFP4-w2-head-compact512.gguf`, `mmproj-Qwen4-35B-A3B-BF16.gguf` y `superroc-recipe.json`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ROCmFP4-GGUF (este) | 35B / ~3B | 128K | Apache 2.0 | GGUF, 12.912 descargas, 4 likes | Cuantizacion ROCmFP4 para AMD, imatrix y MTP |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35B / ~3B | no disponible en la informacion | Apache 2.0 (segun base_model) | Hugging Face | Referencia de calidad; divergencia KL 0,0647 respecto a este formato |
| Archivo propio imatrix-hcq8-ssmf32.gguf | 35B / ~3B | 128K | Apache 2.0 | Mismo repo | 34,5 GB, KL 0,1151, 96,8 tok/s en Super Roc 0.26.2 |
| Qwen4-35B-A3B-DFlash2-Agent-Q4_K_M.gguf (agentionai) | no disponible | no disponible | no disponible | Hugging Face (referenciado en el README) | Usado en la receta de descarga del autor como drafter alternativo |

No se dispone de datos de otros modelos MoE comparables en la informacion proporcionada; los unicos terminos de comparacion concretos son las dos variantes de cuantizacion del propio repositorio y el BF16 de referencia.

## Limitaciones y advertencias

- Divergencia respecto al modelo completo: incluso el mejor archivo mantiene una divergencia KL de 0,0647 y un 89,63 % de coincidencia en el siguiente token, lo que implica errores respecto al BF16 en una fraccion no despreciable de posiciones.
- Compatibilidad de version: el archivo w2 requiere Super Roc 0.27.0 o superior; el archivo imatrix-hcq8-ssmf32 esta pensado para Super Roc 0.26.x. Usar el archivo con una version no prevista puede degradar el resultado.
- Hardware muy especifico: las cifras de rendimiento solo estan medidas en Ryzen AI Max+ 395 (gfx1151); el resto de GPUs AMD se ofrece como preview sin velocidades publicadas.
- Etiquetas de HF incorrectas: el autor advierte que Hugging Face no reconoce los tensor types de ROCmFP4, por lo que la etiqueta de cuantizacion del repositorio puede mostrar un valor distinto del real; los datos de bits son los extraidos de las cabeceras.
- Una peticion a la vez: las mediciones se realizaron con una unica peticion concurrente, tres servidores nuevos por prompt y sin cache de prompt; el rendimiento en produccion multi-cliente no esta caracterizado.
- Riesgo de alucinacion: no se han publicado benchmarks de tareas (MMLU, GSM8K, HumanEval) que permitan estimar la fiabilidad del modelo; solo existen metricas de divergencia y velocidad.
- Idiomas: no se especifican los idiomas soportados; no asumir cobertura multilingue amplia.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base Qwen/Qwen4-35B-A3B mantiene la misma licencia en la fecha de uso.
- Precision en escalas y normas: las normas y escalas se mantienen en FP32 y las embeddings en Q5_1 o Q8_0 segun archivo, lo que introduce pequenas diferencias frente al BF16.
- Riesgo de sesgo: no hay informacion sobre sesgos del modelo base en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Video de rendimiento: https://huggingface.co/kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF/resolve/main/media/qwen4-35b-a3b.mp4
- Drafter DFlash2 alternativo: https://huggingface.co/agentionai/Qwen4-35B-A3B-DFlash2-GGUF
