# kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-ROCmFP4-GGUF es una cuantizacion de 4 bits en formato ROCmFP4 (tipo GGUF 101) del modelo denso meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario kingjones777. El modelo base es un transformer denso de 52 capas con 27.854.794.240 parametros, ventana de entrenamiento de 1M tokens y soporte de razonamiento, tool calling y entrada de texto e imagen. Esta build esta especificamente optimizada para las APU AMD "Strix Halo" (Ryzen AI Max+ 395, arquitectura gfx1151) con memoria unificada.

La relevancia de esta ficha radica en que el archivo emplea tipos tensoriales ROCmFP4 que el llama.cpp estandar no reconoce, por lo que requiere el runtime Super Roc (version 0.26.5 o superior) para servirse mediante un servidor HTTP compatible con OpenAI. Incluye tambien el drafter DFlash2 de Meta para decodificacion especulativa con verificacion exacta, el proyector de vision INT4 y una receta de configuracion (`superroc-recipe.json`) para el modo `--recipe auto`. El repositorio ocupa 18,4 GB y acumula 3.225 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (39 de sliding-window con ventana rodante de 2.048 tokens y 13 de atencion completa) |
| Parametros totales | 27.854.794.240 (etiquetado como 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) en Super Roc 0.26.9 o superior; versiones anteriores consumen 4 veces mas memoria KV |
| Tipos de cuantizacion | ROCmFP4 (GGUF type 101) en todas las matrices de pesos; normas en F32; drafter DFlash2 en INT4-Q4_K; proyector de vision en INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo 14,82 GB; drafter 1,88 GB; proyector de vision 1,66 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con atencion hibrida: 39 capas de sliding-window que mantienen una ventana rodante de 2.048 tokens y 13 capas de atencion completa que conservan todos los tokens. Esta combinacion reduce el consumo de memoria KV a 39.936 bytes por token (frente a 159.744 en versiones anteriores del runtime), lo que permite encajar el contexto completo de 1.048.576 tokens en un Ryzen AI Max+ 395 con 128 GiB de memoria unificada. El modelo fue entrenado con una ventana de contexto de 1M tokens.

La cuantizacion aplicada por kingjones777 convierte todas las matrices de pesos a ROCmFP4 (tipo GGUF 101) y mantiene las normas en F32. El repositorio incluye ademas el drafter DFlash2 de Meta sin modificar (revision `916bf4e673`), que habilita decodificacion especulativa con verificacion exacta: cada token propuesto se contrasta contra el siguiente token del propio modelo antes de aceptarse. El proyector de vision INT4 tambien procede del repositorio oficial de Meta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas no especificados.
- Razonamiento con modo de pensamiento activable y desactivable (etiquetas think), renderizado de forma nativa por Super Roc.
- Tool calling y function calling nativos.
- Razonamiento multi-paso y soporte para agentes.
- Entrada multimodal de imagen mediante el proyector de vision INT4 de Meta (2,9-4,3 s por imagen, incluyendo la respuesta).
- Decodificacion especulativa con el drafter DFlash2 (4 tokens de borrador) y verificacion exacta.
- Contexto largo de hasta 1M tokens con memoria KV reducida.
- Compatibilidad con endpoints OpenAI mediante el servidor HTTP de Super Roc.
- Cache de conversacion en RAM y en disco.

## Casos de uso

- Asistente local en Ryzen AI Max+ 395: el modelo cabe en 14,82 GB de memoria unificada y genera a 38-43 tok/s tras un prompt de 1K tokens, lo que permite un asistente conversacional privado sin GPU dedicada.
- Analisis de documentos extensos: con 1M tokens de contexto y 39.936 bytes/token de KV, se pueden procesar libros completos, bases de codigo o expedientes largos en una sola pasada; se ha verificado la recuperacion de hechos plantados a 131K, 524K y 1M tokens.
- Generacion de codigo asistida: el modelo soporta tool calling nativo y mantiene 22,7 tok/s a 32K tokens de contexto en tareas de codigo, adecuado para autocompletado y refactorizacion en IDE.
- Agentes autonomos multi-paso: la combinacion de razonamiento, tool calling y contexto largo permite cadenas de llamadas a herramientas con historial extenso sin truncar.
- Procesamiento de imagenes con descripcion textual: el proyector de vision INT4 procesa imagenes en 2,9-4,3 s, util para extraccion de informacion de capturas, diagramas o documentos escaneados.
- Servidor compatible con OpenAI en infraestructura AMD: Super Roc expone un endpoint HTTP compatible con OpenAI, lo que facilita integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI.
- Evaluacion de cuantizaciones ROCmFP4: el repositorio incluye receta y drafter para reproducir los benchmarks publicados en hardware Strix Halo.

## Benchmarks y rendimiento

Rendimiento medido en un Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB) con Super Roc 0.26.5 y `--recipe auto`:

Procesamiento de prompt (media de 3 ejecuciones, cache fria):

| Tokens de prompt | 2.786 | 10.312 | 30.612 |
|---|---:|---:|---:|
| tok/s | 719,4 | 672,2 | 631,4 |

Generacion (256 tokens generados, drafter DFlash2 con 4 tokens de borrador, media de 3 ejecuciones):

| Contenido | 1K | 8K | 16K | 32K |
|---|---:|---:|---:|---:|
| Codigo | 42,9 | 24,6 | 25,9 | 22,7 |
| Prosa | 38,1 | 29,6 | 26,8 | 22,3 |

Comparativa con otros motores en el mismo chip (modelo Muse Glimmer 1.0, no comparable directamente por version):

| Motor, archivo, fecha | Prompt 2K | Prompt 8K | Generacion prompt corto | Generacion 32K |
|---|---:|---:|---:|---:|
| Otro motor, Q4_K_M + DFlash2 (profundidad 3), 2026-12-01 | 526,6 | 524,2 | 28,2 | 23,3 |
| llama.cpp ROCm, Q4_K_M + DFlash2, 2026-11-13 | 369,7 | 379,2 | 21,0 | 21,0 |
| llama.cpp ROCm b10362, cuantizacion 17 GB, 2026-08-11 | 427,9 | No disponible | 12,4 (sin drafter) | No disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 14,82 GB para el modelo, 1,88 GB para el drafter DFlash2 y 1,66 GB para el proyector de vision; total aproximado de 18,4 GB mas la memoria KV (39.936 bytes por token en Super Roc 0.26.9 o superior).
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GiB de memoria unificada, donde se han medido todos los datos de rendimiento.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas.
- GPU con menos memoria que el modelo puede mantener algunas capas en memoria del sistema a menor velocidad.
- No cabe en GPU de consumo convencionales con 16 GB o menos sin offloading a memoria del sistema.
- Despliegue: exclusivamente Super Roc 0.26.5 o superior, que ofrece servidor HTTP compatible con OpenAI, cache de conversacion y decodificacion especulativa. llama.cpp estandar no reconoce el tipo GGUF 101.
- Latencia: 2,9-4,3 s por imagen con el proyector de vision, incluyendo la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-ROCmFP4-GGUF | 27,85B (30B) | 1M | Apache-2.0 | GGUF ROCmFP4 | Optimizado para Strix Halo; requiere Super Roc |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 30B | 1M | Apache-2.0 | GGUF | Version oficial de Meta; incluye drafter y proyector de vision |
| Muse Glimmer 1.0 (30B) | 30B | No disponible | No disponible | GGUF Q4_K_M | Version anterior; referencia de rendimiento en el mismo chip |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Super Roc 0.26.5 o superior; llama.cpp estandar no puede cargar el archivo por el tipo GGUF 101 (ROCmFP4).
- El contexto completo de 1M tokens solo funciona con Super Roc 0.26.9 o superior; versiones anteriores consumen 4 veces mas memoria KV.
- Las velocidades publicadas corresponden exclusivamente a Strix Halo (gfx1151); no hay datos para otras GPU AMD.
- El soporte para RDNA 3, RDNA 3.5 y RDNA 4 es de vista previa y no tiene velocidades verificadas.
- Los benchmarks comparativos se refieren a Muse Glimmer 1.0, no al modelo 1.5, y no constituyen una comparacion equiparable.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni composicion del dataset de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el runtime Super Roc y las condiciones de Meta para el modelo base deben verificarse por separado.
- El repositorio tiene 0 likes y 3.225 descargas en el momento de la consulta, lo que indica una adopcion limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Runtime Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte para otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Medicion publicada de llama.cpp en Strix Halo: https://www.soothill.io/blog/2026/08/11/muse-glimmer-30b-strix-halo-rocm-vulkan/
- Video de velocidad: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF/resolve/main/media/muse-glimmer-1.5-30b.mp4
