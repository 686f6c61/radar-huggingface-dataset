# kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF

## Resumen

Nex-N2.5-mini-ROCmFP4-GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal nex-agi/Nex-N2.5-mini, publicada por el usuario kingjones777. El modelo base es un transformer MoE de arquitectura Qwen3.5 con 34.660.610.688 parametros en pesos completos (el autor de la card indica 35.107.181.936 en BF16), 40 capas —30 de atencion lineal Gated DeltaNet y 10 de atencion completa—, 256 expertos enrutados con 8 activos y una ventana de contexto de 262.144 tokens. Es un modelo de texto e imagen orientado a razonamiento, conversacion y generacion de codigo.

La relevancia de esta ficha concreta no esta en el modelo base, sino en la cuantizacion: aplica los formatos ROCmFP4/ROCmFPX (4,25 y 4,5 bits por peso con una o dos escalas por cada 32 pesos) disenados para GPUs AMD, y esta calibrada y medida en un Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, arquitectura Strix Halo). El resultado son tres ficheros de 18,64 a 19,84 GB que permiten ejecutar un MoE de ~35.000 millones de parametros en una APU con memoria unificada, algo inviable con cuantizaciones convencionales de mayor tamano.

El autor publica cifras medidas con su motor Super Roc 0.20.0: 1801,9 tok/s de procesamiento de prompt (p1k), 73,98 tok/s de generacion y 73,3 tok/s en generacion de codigo, con un contexto cargado de 131.072 tokens. No existe GGUF publicado por el autor original del modelo, por lo que esta es una de las pocas vias para ejecutarlo localmente fuera de GPUs de gran memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido tipo Qwen3.5: 40 capas (30 de atencion lineal Gated DeltaNet + 10 de atencion completa), 256 expertos enrutados con 8 activos |
| Parametros totales | 34.660.610.688 segun metadatos del Hub; 35.107.181.936 en BF16 segun la model card del autor |
| Parametros activos | No disponible (8 expertos activos de 256, pero no se indica el numero de parametros activos) |
| Longitud de contexto | 262.144 tokens en el modelo base; 131.072 tokens cargados en la medicion publicada |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits por peso), Q6_K (6,56 bits) para el cabezal de salida y, en COHERENT, tambien para el embedding de entrada; routers en FP32; mmproj en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Super Roc); mmproj GGUF en BF16 de 0,9 GB |
| Tamano de los ficheros | 18,64 GB (FAST), 18,73 GB (STRIX_LEAN), 19,84 GB (COHERENT) |
| Bits por peso (media) | 4,3 (FAST), 4,32 (STRIX_LEAN), 4,58 (COHERENT) |
| Modalidad | Texto e imagen (pipeline image-text-to-text) |
| Libreria | gguf |
| Repositorio | 58,1 GB en total |
| Descargas / likes | 3742 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-09-17 / 2026-12-30 |

## Arquitectura y entrenamiento

El modelo base es un MoE con atencion hibrida: 30 de sus 40 capas emplean Gated DeltaNet, una atencion lineal recurrente, y solo 10 mantienen atencion completa. Esta mezcla es la que hace economicamente viable un contexto de 262.144 tokens, ya que la mayor parte del coste de atencion deja de crecer cuadraticamente con la longitud de la secuencia. El bloque MoE usa 256 expertos con 8 activos por token, lo que mantiene un coste de computo por token muy inferior al de un modelo denso de 34.000-35.000 millones de parametros.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF, DPO o refuerzo con verificadores. La arquitectura se etiqueta como Qwen3.5, lo que sugiere una relacion de linaje con esa familia, pero la ficha no detalla la receta de entrenamiento. El checkpoint incluye un proyector de vision (mmproj) funcional, verificado con un resultado "pass" en la prueba de vision del autor.

En el lado de la cuantizacion, ROCmFP4 es un formato de 4 bits especifico para GPUs AMD: 4,25 bits por peso con una escala por cada 32 pesos, o 4,5 bits por peso con dos escalas por cada 32 pesos. Los routers se mantienen en FP32 para no degradar el enrutamiento de expertos, y el cabezal de salida se conserva en Q6_K en las tres variantes. La variante COHERENT sube tambien el embedding de entrada a Q6_K. Un dato importante: aunque `config.json` declara `mtp_num_hidden_layers: 1`, el checkpoint no incluye pesos `mtp.*`, por lo que no hay decodificacion especulativa disponible en estos ficheros.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat.
- Razonamiento explicito con modo think activable por peticion mediante `chat_template_kwargs.enable_thinking`; el autor lo desactiva por defecto en el comando de ejemplo con `--think off`.
- Generacion y edicion de codigo, con 73,3 tok/s medidos en dos prompts de codigo.
- Tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en modo automatico.
- Comprension de imagenes (image-text-to-text) mediante el proyector mmproj en BF16.
- Contexto extenso: 262.144 tokens en el modelo base, con 131.072 cargados y funcionando en las mediciones, y cache de prompt verificada (6962 de 6986 tokens reutilizados en el segundo turno).
- Capacidades matematicas y de razonamiento de varios pasos: no verificadas con benchmarks en esta ficha.
- Capacidades multilingues: no disponible; el repo no declara idiomas.

## Casos de uso

- Asistente de programacion local en una APU Strix Halo: con 18,7 GB de pesos y 73,3 tok/s de generacion de codigo, un Ryzen AI Max+ 395 con 128 GB puede mantener un asistente que completa y revisa codigo sin GPU dedicada, reutilizando la cache de prompt entre turnos de edicion.
- Atencion al cliente automatizada con contexto largo: los 262.144 tokens del modelo base permiten incorporar manuales, historial de tickets y politicas internas en el mismo prompt, y el modo think permite activar razonamiento solo en consultas complejas.
- Analisis de documentos con imagenes: al incluir el proyector de vision, el modelo puede extraer datos de capturas, diagramas y facturas escaneadas y responder preguntas sobre ellos combinando texto e imagen.
- Agentes con tool calling en local: el soporte de function calling (7/8 en las pruebas del autor) permite construir flujos de varios pasos que consultan APIs internas o ejecutan comandos, sin enviar datos a la nube.
- Generacion de codigo en pipelines internos: el binario de Super Roc expone un servidor compatible con la API de chat, por lo que puede actuar como backend de herramientas de revision de codigo o de generacion de tests en un entorno aislado.
- Investigacion sobre cuantizacion de MoE: los tres niveles (FAST, STRIX_LEAN, COHERENT) con distintos bits por peso y distinto tratamiento del cabezal de salida y del embedding permiten estudiar la relacion entre precision y calidad percibida en un mismo modelo.
- Despliegue en portatiles o estaciones con RDNA 3, RDNA 3.5 y RDNA 4: existe una compilacion de vista previa (AMD Preview 1) para gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200 y gfx1201, con la advertencia de que las capas que no quepan en VRAM pasan a memoria del sistema a menor velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de rendimiento de inferencia y pruebas funcionales, medidas en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, Super Roc 0.20.0, una peticion a la vez, el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1801,9 |
| Prompt tok/s (p8k) | 1883,0 |
| Generacion tok/s (p1k) | 73,98 |
| Generacion tok/s (p8k) | 67,45 |
| Generacion de codigo tok/s | 73,3 (media de 2 prompts) |
| Llamadas a herramientas (requeridas / automaticas) | 7/8 / 7/8 |
| Cache de prompt en turno 2 (tokens cacheados / prompt) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter (decodificacion especulativa) | desactivado |

El autor menciona tambien una comparativa de variantes (FAST, STRIX_LEAN y COHERENT) medida con `llama-server` no parcheado en el commit `d3ca537`, ROCm 7.2.4, contexto de 65536, decodificacion greedy y 256 tokens fijos tras un prompt de codigo de 7094-7102 tokens; sin embargo, en la informacion disponible la tabla de resultados de esa comparativa aparece truncada y no puede reproducirse integra.

## Requisitos de hardware

- VRAM/memoria estimada: entre 18,64 y 19,84 GB para los pesos segun variante, mas 0,9 GB del proyector mmproj en BF16. Con contexto de 131.072 tokens hay que anadir la memoria de las caches KV y de los estados recurrentes de las capas Gated DeltaNet, no cuantificada en la card.
- Hardware objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) y 128 GB de memoria unificada. Super Roc esta afinado para ese chip.
- Otras GPUs AMD: compilacion de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). El autor no publica velocidades para esos chips y pide reportes en el issue 4 del repositorio.
- GPUs NVIDIA: no disponible; el formato ROCmFP4 esta pensado para GPUs AMD y la card no menciona compatibilidad con CUDA.
- Si una GPU tiene menos memoria que el modelo, algunas capas pueden quedarse en memoria del sistema, con la consiguiente perdida de velocidad.
- Opciones de despliegue: Super Roc (motor propio del autor), llama.cpp (`llama-server` es la base de las mediciones) y Lemonade, que puede configurarse con el binario de Super Roc mediante `llama

cpp.rocm_bin` y descargar el modelo con `lemonade pull Nex-N2.5-mini-ROCmFP4`.
- Latencia y throughput: 73,98 tok/s de generacion con prompt de 1k tokens y 67,45 tok/s con 8k; 1801,9 tok/s de procesamiento de prompt, con una sola peticion concurrente. No hay datos de concurrencia ni de latencia extremo a extremo bajo carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF (esta ficha) | 34.660.610.688 (metadatos Hub) / ~35,1 B BF16 | 262.144 (base); 131.072 cargados | GGUF con ROCmFP4 4,25-4,5 bits, 18,64-19,84 GB | 1801,9 tok/s prompt, 73,98 tok/s generacion en Ryzen AI Max+ 395 | Apache 2.0 |
| julianmb/Nex-N2.5-mini-ROCmFP4-GGUF | Mismo modelo base | Igual que el base | GGUF ROCmFP4 con `output.weight` en Q4_0_ROCMFP4_FAST | No disponible | Apache 2.0 (heredada del base) |
| kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF | Mismo modelo base | Igual que el base | GGUF ROCmFP4 con calibracion imatrix, tres niveles de 4 bits | No disponible | Apache 2.0 (heredada del base) |
| nex-agi/Nex-N2.5-mini | ~35,1 B BF16 | 262.144 | Pesos de origen sin GGUF publicado por el autor | No disponible | Apache 2.0 |

No se dispone de modelos comparables de la misma categoria (MoE multimodal de ~35.000 millones de parametros y 256.000 tokens de contexto) con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados: no se conoce la perdida de exactitud de ROCmFP4 frente al BF16 en tareas de razonamiento, codigo o vision, mas alla de las pruebas funcionales del autor.
- Sin decodificacion especulativa: el checkpoint no trae pesos `mtp.*` aunque `config.json` lo declare, de modo que no se puede acelerar con un drafter MTP.
- Etiquetas de razonamiento: el modelo usa etiquetas think y el modo think se activa por peticion; conviene desactivarlo en produccion si se necesita baja latencia, como hace el autor en el comando de ejemplo.
- ROCmFP4 es un formato no estandar: Hugging Face no reconoce aun esos tipos de tensor, por lo que la etiqueta del repositorio puede mostrar cifras distintas a las de la tabla de precision. Hace falta soporte especifico en el runtime (Super Roc o builds de llama.cpp con ROCmFPX).
- Compatibilidad limitada: las mediciones son exclusivamente sobre Strix Halo (gfx1151). En otras GPUs AMD solo hay vista previa y sin velocidades publicadas; en NVIDIA el formato no tiene soporte declarado.
- Vision y contexto largo consumen memoria adicional: la card no cuantifica la memoria necesaria para caches KV ni estados recurrentes con 131.072 tokens; en configuraciones de menor memoria puede haber desbordamiento a memoria del sistema y caida de rendimiento.
- Llamadas a herramientas imperfectas: 7 de 8 en las pruebas del autor, tanto en modo requerido como automatico, lo que desaconseja flujos criticos sin validacion.
- Datos del modelo base ausentes: se desconocen composicion del dataset, idiomas soportados y sesgos; el repo no declara ninguna lista de idiomas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero requiere atribucion y conservacion de avisos; conviene revisar tambien las condiciones del modelo base nex-agi/Nex-N2.5-mini.
- La cuantizacion introduce riesgo adicional de alucinacion respecto al BF16, especialmente con bits por peso de 4,3, aunque no hay evaluacion cuantitativa disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Build alternativa de otro autor con ROCmFP4: https://huggingface.co/julianmb/Nex-N2.5-mini-ROCmFP4-GGUF
- Build con calibracion imatrix del mismo autor: https://huggingface.co/kingjones777/Nex-N2.5-mini-ROCmFP4-imatrix-GGUF
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Compilacion de vista previa para otras GPUs AMD (AMD Preview 1): https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentacion de integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX (formatos ROCm-FP4 y trabajo sobre llama.cpp): https://github.com/charlie12345/ROCmFPX
