# kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF

## Resumen

Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF es una cuantización de 8 bits en formato ROCmFPX del modelo multimodal Muse-Glimmer-30B (propiedad de meta-models), publicada por el usuario kingjones777. El paquete está específicamente optimizado para ejecutarse en hardware AMD Strix Halo (Ryzen AI Max+ 395, GPU Radeon 8060S, arquitectura gfx1151) mediante una bifurcación de llama.cpp denominada ROCmFPX, que añade tipos de tensor ROCmFP4 y el soporte de la arquitectura `muse-glimmer`, ausente del llama.cpp oficial.

El modelo base tiene 27.854.794.240 parámetros (~27,9 mil millones) y pipeline image-text-to-text, por lo que combina comprensión de imagen y generación de texto. La cuantización Q8_0_ROCMFPX ocupa 26,85 GiB con 8,28 bits por peso efectivos, partiendo de un GGUF BF16 de 55,7 GB. Su relevancia actual radica en que permite ejecutar un modelo multimodal de casi 28B en un equipo con memoria unificada de 128 GB sin GPU discreta de gran formato, algo impensable con cuantizaciones estándar en ese tipo de silicio.

La ficha describe únicamente el artefacto cuantizado y su ecosistema de ejecución; los detalles de entrenamiento del modelo original no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (no soportada en llama.cpp upstream; requiere fork ROCmFPX) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de ejecución) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (ggml ftype 111); 8,28 BPW efectivos |
| Idiomas soportados | inglés (`en`) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX) |

Datos adicionales del artefacto: tamaño del repo 32,7 GB; tamaño del archivo de modelo 26,85 GiB (28.826.594.688 bytes); fuente BF16 GGUF de 55.725.514.112 bytes; proyector multimodal `mmproj-muse-glimmer-30B-BF16.gguf`; pipeline image-text-to-text; descargas 1.453; creado 2026-08-16, actualizado 2026-12-21.

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B emplea la arquitectura `muse-glimmer`, que no forma parte del árbol oficial de llama.cpp y requiere un parche específico (20 archivos, 81.968 bytes) que implementa tres piezas: grafo de texto, proyector de visión y parser de chat. La cuantización se realizó desde el GGUF BF16 (revisión `a4e59da52a7bc87ae7251dd5545c0dd437c44b68`), con la cabeza de salida y los embeddings de tokens fijados explícitamente a q8_0 en lugar de heredar el tipo de bloque. El formato ROCmFPX es un formato de tensor en tiempo de ejecución que solo existe en la bifurcación ROCmFPX de llama.cpp (origen en charlie12345/ROCmFPX, extendida por kingjones30/ROCmFPX).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Como innovación técnica destacable en el artefacto, se incluye soporte de decodificación especulativa mediante DFlash (no MTP), que eleva la generación de 7,48 tok/s a 11,31 tok/s en prosa. También se documenta el uso de `-fa off` para que la visión funcione correctamente en la build medida.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat y parser limpio (sin fugas de tokens de control).
- Comprensión de imagen (pipeline image-text-to-text) mediante el proyector BF16; validado en una prueba de colocación 256×256 con `-fa off`.
- Modo de razonamiento opcional: desactivado por defecto en el comando de ejemplo, activable por petición con `chat_template_kwargs.enable_thinking` (etiquetas think).
- Soporte de tool calling: en las mediciones, 1/8 llamadas en modo required y 0/8 en modo auto.
- Decodificación especulativa con DFlash como cabeza drafter.
- Contexto largo: carga verificada de 131.072 tokens, con caché de prompt (4.864 de 4.896 tokens reutilizados en el segundo turno).
- Capacidades multilingües limitadas al inglés según los metadatos del Hub.

## Casos de uso

- Asistencia conversacional local en inglés sobre un equipo Strix Halo: el modelo gestiona diálogos multi-turno con 131K de contexto y caché de prompt, adecuado para un asistente personal o de desarrollo sin depender de la nube.
- Análisis de imágenes con preguntas en lenguaje natural: gracias al proyector BF16 y al pipeline image-text-to-text, puede describir o razonar sobre capturas, diagramas o documentos escaneados en un flujo local.
- Agentes con tool calling en pipelines internos: aunque la tasa medida es baja (1/8 en modo required), el soporte existe y permite integrar llamadas a funciones en flujos controlados donde la latencia no es crítica.
- Generación de código asistida en local: con ~7,4 tok/s en prompts de código y 131K de contexto, es viable para autocompletado y revisión de fragmentos en entornos sin conexión.
- Prototipado de aplicaciones multimodales en AMD: el paquete sirve como referencia reproducible para desarrolladores que quieran validar el stack ROCmFPX + llama.cpp en gfx1151 antes de desplegar en producción.
- Investigación sobre cuantización de 8 bits en memoria unificada: el artefacto documenta métricas de BPW efectivo (8,28), tiempos de carga (19 s) y throughput, útil para estudios de eficiencia en hardware AMD.
- Evaluación comparativa de decodificación especulativa: el soporte de DFlash permite medir la ganancia (7,48 → 11,31 tok/s) en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se documentan métricas de ejecución medidas en Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.2 (2026-11-24, una petición a la vez):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 19 s |
| Prompt tok/s (p1k) | 247,1 |
| Prompt tok/s (p8k) | 257,8 |
| Generación tok/s (p1k) | 6,76 |
| Generación tok/s (p8k) | 5,68 |
| Generación de código tok/s | 7,4 (media de 2 prompts) |
| Decode sin draft head | 7,48 tok/s (mediana de 3: 7,54 / 7,48 / 7,35) |
| Decode con DFlash (prosa) | 11,31 tok/s |
| Tool calls (required / auto) | 1/8 / 0/8 |
| Caché de prompt turno 2 | 4.864 / 4.896 tokens |
| Contexto cargado | 131.072 tokens |
| Corrección | 3/3 (391 / Tokyo / 366) |
| Visión (256×256) | pasa, requiere `-fa off` |
| Parser de chat | limpio, sin fugas de tokens de control |

## Requisitos de hardware

- VRAM/memoria: 26,85 GiB para el modelo Q8_0_ROCMFPX más el proyector BF16; con memoria unificada de 128 GB en Ryzen AI Max+ 395 hay margen sobrado.
- Hardware probado: AMD Ryzen AI Max+ 395 (Strix Halo), GPU Radeon 8060S, gfx1151.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100/1101/1102/1103), RDNA 3.5 (gfx1150/1152) y RDNA 4 (gfx1200/1201); sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas pueden quedar en memoria del sistema a menor velocidad.
- No cabe en GPU de consumo con 24 GB (RTX 4090, etc.) en esta cuantización de 8 bits; haría falta una cuantización de 4 bits o descarga parcial a RAM.
- Despliegue: fork ROCmFPX de llama.cpp (compilación con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`), Super Roc (servidor local para Strix Halo), Lemonade (cliente con `llamacpp.rocm_bin` apuntando a la build de Super Roc). No funciona con llama.cpp oficial ni con Ollama estándar sin el parche.
- Latencia y throughput: ver tabla de benchmarks; generación de 5,7–7,5 tok/s sin drafter y hasta 11,3 tok/s con DFlash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-ROCmFPX-Q8_0 (este) | ~27,9B | 131.072 | other | GGUF ROCmFPX, solo fork ROCmFPX | Multimodal, optimizado para gfx1151 |
| Muse-Glimmer-30B (base BF16) | ~27,9B | no disponible | other | GGUF BF16 (55,7 GB) | Fuente de la cuantización; requiere hardware con más memoria |
| Cuantizaciones Q4 de Muse-Glimmer-30B | ~27,9B | no disponible | other | GGUF (mencionadas en la model card) | Menor tamaño, mayor velocidad; la card sugiere usarlas si se busca velocidad |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere una bifurcación específica de llama.cpp (kingjones30/ROCmFPX) con el parche `muse-glimmer-complete.patch`; el llama.cpp oficial no carga el archivo.
- La licencia es `other` sin texto explícito en la información disponible; conviene revisar los términos del modelo base antes de uso comercial.
- Idiomas: solo inglés según el Hub; no hay soporte multilingüe documentado.
- Tool calling con tasa de éxito baja en las mediciones (1/8 required, 0/8 auto); no es fiable como agente autónomo sin validación adicional.
- La visión está marcada como "unsupported by this build" en la tabla de Super Roc 0.20.2, aunque la prueba puntual con `-fa off` pasa; el comportamiento puede variar según la build.
- Riesgo de alucinación no cuantificado; no hay benchmarks de razonamiento o matemáticas publicados.
- Rendimiento de generación modesto (5,7–7,5 tok/s sin drafter) para un uso interactivo intensivo.
- El modelo base no documenta datos de entrenamiento, sesgos ni alineación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFPX-Q8_0-GGUF
- Fork ROCmFPX con soporte `muse-glimmer`: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia para Strix Halo): https://github.com/kingjones30/superroc
- Guía de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
