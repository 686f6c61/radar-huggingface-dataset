# L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-Basalt es un repack cuantizado para el motor de inferencia Basalt del modelo DeepSeek-V4.1-Flash-1214 (familia DeepSeek V4.1, arquitectura de mezcla de expertos) sobre el que el proyecto nokeep aplico una capa de «uncensoring» conocida como Unbound. El paquete lo distribuye L3Digital en un unico fichero `.basalt` de 372,8 GiB (400,3 GB de repo) con cuantizacion UD-Q2_K_XL y expertos enrutados en UD-IQ2_XXS para una docena de capas, de modo que todos los expertos enrutados caben en VRAM mas RAM.

Su relevancia es practica: permite ejecutar en local un modelo de contexto nativo de 1.048.576 tokens con decodificacion especulativa DSpark activada por defecto y proyector de vision BF16, sobre una unica GPU de 96 GB y 125 GiB de RAM, sin lecturas de expertos desde disco. Incluye validaciones publicadas por el autor del repack (GSM8K, HumanEval, GPQA Diamond, tool-eval-bench y tasa de rechazos) y una verificacion de integridad de tensores.

Es un repack independiente: no esta hecho ni respaldado por nokeep, DeepSeek, Unsloth ni el autor de Basalt. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer con atención densa; 384 expertos enrutados por capa, 15.360 en total; incluye modulos de atencion, expertos compartidos, router con sesgos, tabla Engram en MXFP8 y proyector de vision |
| Parametros totales | No disponible (la model card de DeepSeek no publica conteos segun el autor del repack) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens nativos; prompt mas largo probado de 1.040.235 tokens |
| Tipos de cuantizacion | UD-Q2_K_XL con 12 capas de expertos en UD-IQ2_XXS (capas 0-9, 32 y 39); tensores densos parcheados en Q8_0; capas MXFP4 (15-19) reempaquetadas bit a bit; drafter DSpark en Q8_0; proyector de vision en BF16; tabla Engram en MXFP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Un unico fichero `.basalt` (Basalt 0.8.0 o superior con soporte de DeepSeek V4.1) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos con 384 expertos enrutados por capa y 15.360 en total, con expertos compartidos, proyecciones de salida de atencion, sesgos de router y un modulo Engram almacenado en MXFP8. El repack conserva la estructura de Unsloth (`UD-Q2_K_XL`), pero sustituye los expertos enrutados de las capas 0-9, 32 y 39 por los de su `UD-IQ2_XXS` para reducir el peso de los expertos a 167,0 GiB y que quepan completos en memoria de GPU mas RAM. Las capas 15-19, en MXFP4, se reempaquetaron sin perdida.

Sobre el checkpoint original se aplico, sin modificar y en CPU, la capa Unbound de nokeep, que altera 1.941 tensores del checkpoint, equivalentes a 114 tensores GGUF: 29 proyecciones down de expertos enrutados (64 de 384 expertos por capa, capas 10-38), 29 proyecciones down de expertos compartidos, 27 proyecciones de salida de atencion y 29 sesgos de router. Los expertos editados se recuantizaron al tipo ya presente en la capa usando la matriz de importancia publicada por Unsloth; los 56 tensores densos parcheados se escriben en Q8_0 (22 de ellos eran Q6_K, con un coste de unos 0,21 GiB). El resto de tensores son los de Unsloth byte a byte. El autor mide la supervivencia de cada edicion tras la recuantizacion: la proyeccion del cambio recuantizado sobre el cambio original, dividida por la norma cuadrada del original, tiene mediana 1,000 (rango por capa 0,990-1,023).

La verificacion se hizo con Basalt 0.8.0 (tag `v0.8.0`, commit `bb70ebecd4fa0a0413aceaa42922f36b3fe810b7`): `convert.py --verify` confirma que el SHA-256 de cada seccion coincide y que 1.043 de 1.043 tensores son iguales a sus fuentes. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en un contexto de hasta 1.048.576 tokens, con 1.040.235 tokens probados en un prompt real.
- Modo de razonamiento activado por defecto en nivel `high` (etiquetas think).
- Codigo y matematicas: el autor reporta 98,0 % en los primeros 200 problemas de test de GSM8K y 96,3 % en HumanEval.
- Razonamiento cientifico de nivel avanzado: 179 de 198 aciertos en GPQA Diamond (90,4 %).
- Tool calling / function calling: media de 87,0 sobre 100 en tool-eval-bench en tres ejecuciones, aunque la compuerta de seguridad de la herramienta fallo en las tres.
- Decodificacion especulativa DSpark activada por defecto, con borrador Q8_0 incluido en el paquete.
- Vision: proyector BF16 incluido en el paquete, pero no probado por el autor (ejecutaron con la vision desactivada).
- Edicion «uncensored» (Unbound): 0 rechazos de 100 segun juez en ambos ajustes, frente a 7 y 3 coincidencias por palabras clave en la prueba de rechazos.
- Capacidades de agentes y razonamiento multi-paso: no se detallan mas alla de lo medido en tool-eval-bench.
- Multilingue: no disponible.

## Casos de uso

- Analisis de repositorios completos y documentacion tecnica extensa: con 1.048.576 tokens de contexto nativo y 1.040.235 probados en un solo prompt, se puede cargar un monorepo o un conjunto de manuales enteros y hacer preguntas cruzadas sin troceado previo.
- Atencion al cliente automatizada multi-turno: el contexto largo permite arrastrar el historial completo de un cliente, sus tickets y su documentacion contractual, y el tool calling medido (87,0/100) sirve para consultar sistemas internos.
- Generacion de codigo en produccion: 96,3 % en HumanEval y soporte de function calling permiten integrarlo en pipelines de CI/CD para generar parches o tests, siempre con revision humana dada la ausencia de garantias de seguridad en el gate de herramientas.
- Investigacion cientifica asistida: con 90,4 % en GPQA Diamond, es util para cribado de hipotesis, revision de literatura y resolucion de problemas de fisica, quimica o biologia a nivel de posgrado, alimentando articulos completos en el contexto.
- Razonamiento matematico y verificacion formal en local: 98,0 % en GSM8K permite resolver problemas aritmeticos encadenados sin depender de API externas, util en entornos con datos sensibles.
- Agentes autonomos con muchas herramientas: la combinacion de contexto de un millon de tokens, tool calling y decodificacion especulativa DSpark reduce la latencia percibida en bucles largos de razonamiento y recuperacion de informacion.
- Procesamiento de expedientes o normativa: un corpus legal o administrativo de cientos de miles de tokens se puede consultar en una sola sesion y devolver resumenes y citas, con la salvedad de la licencia Apache 2.0 y la naturaleza «uncensored» del ajuste.
- Generacion asistida de documentacion a partir de capturas o diagramas: solo si se activa y valida el proyector de vision BF16, que viene incluido pero no fue probado por el autor.

## Benchmarks y rendimiento

Resultados publicados por el autor del repack (ejecuciones unicas salvo tool calling, segun sus notas):

| Benchmark | Resultado |
|---|---|
| GSM8K (primeros 200 problemas de test) | 98,0 % |
| HumanEval | 96,3 % |
| GPQA Diamond | 179 de 198 (90,4 %) |
| tool-eval-bench (media de 3 ejecuciones) | 87,0 sobre 100 (compuerta de seguridad fallida en las 3) |
| Rechazos segun juez (100 peticiones, ambos ajustes) | 0 de 100 |
| Rechazos por coincidencia de palabras clave | 7 y 3 |
| Integridad `convert.py --verify` | 1.043 de 1.043 tensores iguales; SHA-256 por seccion coincidente |
| Expertos leidos desde disco (setup checks) | 0 |

No hay tabla comparativa con otros modelos publicada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 80,2 GiB en GPU y 96,6 GiB en RAM del host, colocados al arranque; pico de VRAM de 94,3 GiB con hasta 1.040.235 tokens de contexto cargados; quedan 2,3-3,5 GiB de RAM libres mientras el modelo esta cargado.
- GPU recomendada: una RTX PRO 6000 Blackwell de 96 GB con 125 GiB de RAM es la unica configuracion probada; no hay otras GPUs testadas.
- Cabe en GPU de consumo: no disponible (el tamano descargado, 372,8 GiB, excede la VRAM de cualquier GPU de consumo y el diseno asume una GPU de 96 GB mas RAM de host).
- Opciones de despliegue: Basalt 0.8.0 o superior compilado con soporte de DeepSeek V4.1; `--max-context` por defecto es 8.192, por lo que hay que fijarlo explicitamente para aprovechar el millon de tokens. No se documentan rutas vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponible (seccion «speed, llama-benchy» referenciada pero sin cifras en la informacion proporcionada).
- Descarga: `hf download L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt`; un unico fichero `.basalt` de 400.302.656.153 bytes con SHA-256 `2edde78aa65aea0aada2ceff180b7ff14a48d11859b25e96886f4a4565204ab1`.

## Comparativa con modelos similares

No se han publicado datos comparativos con modelos de la misma categoria en la informacion disponible. Como referencia de integraciones alternativas del mismo modelo base, los tres repositorios fuente del repack son:

| Repositorio | Rol | Formato | Licencia |
|---|---|---|---|
| L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt | Este paquete, cuantizado para Basalt 0.8.0 | `.basalt` (372,8 GiB) | Apache 2.0 |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | Capa Unbound sobre el checkpoint original | safetensors | No disponible |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | GGUF `UD-Q2_K_XL` y `UD-IQ2_XXS` fuente | GGUF | No disponible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base original | No disponible | No disponible |

## Limitaciones y advertencias

- El ajuste Unbound modifica deliberadamente el comportamiento de rechazo del modelo (0 de 100 rechazos segun juez); esto puede producir respuestas no aptas para fines regulados, atencion al cliente publica o entornos con politicas de contenido.
- El parcheo de sesgos de router y proyecciones down altera el modelo base; aunque la retencion de la edicion tras recuantizar tiene mediana 1,000, la varianza por capa (0,990-1,023) implica desviaciones no nulas respecto del checkpoint original.
- Compuerta de seguridad de tool calling fallida en las 3 ejecuciones de tool-eval-bench: los agentes construidos sobre este modelo necesitan validacion y aislamiento propios en la ejecucion de herramientas.
- Cuantizacion agresiva: UD-Q2_K_XL con capas de expertos en IQ2_XXS puede degradar tareas no cubiertas por las mediciones publicadas; no hay evaluacion de sesgos ni de rendimiento en idiomas distintos del evaluado.
- Vision no probada por el autor: el proyector BF16 se incluye pero se ejecuto con la vision desactivada; no se garantiza su funcionamiento.
- Competencia de recursos: 96,6 GiB de RAM de host reservados y solo 2,3-3,5 GiB libres mientras el modelo esta cargado, lo que impide co-alojar cargas de host pesadas.
- Unica GPU validada (RTX PRO 6000 Blackwell de 96 GB); en otras GPU el comportamiento no esta verificado.
- Integracion limitada al motor Basalt 0.8.0 o superior con soporte de DeepSeek V4.1; el contexto debe ajustarse manualmente porque `--max-context` vale 8.192 por defecto.
- Repack independiente no respaldado por nokeep, DeepSeek, Unsloth ni el autor de Basalt; la licencia Apache 2.0 es la declarada en el repo y no se detallan restricciones adicionales del modelo base.
- Riesgo de alucinacion: no disponible (no se publican evaluaciones de factualidad).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/L3Digital/DeepSeek-V4.1-Flash-1214-Unbound-Basalt
- Modelo fuente Unbound (nokeep): https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Sitio de nokeep: https://nokeep.ai
- Modelo base original: deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`)
- GGUF de Unsloth: unsloth/DeepSeek-V4.1-Flash-1214-GGUF (revision `d84dcdef7b153330554f89c54070152486b12b8f`)
- Motor Basalt: https://github.com/jesdga95/basalt
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
