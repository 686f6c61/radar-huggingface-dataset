# kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF es una cuantización en formato GGUF del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo multimodal de tipo image-text-to-text de aproximadamente 8.950 millones de parámetros, destilado sobre una base Qwen de 9B. La publica el usuario kingjones777 y está orientada específicamente a la inferencia en AMD Strix Halo (Ryzen AI Max+ 395, gfx1151, Radeon 8060S) mediante el motor Super Roc y los formatos ROCmFP4/ROCmFPX.

La relevancia de este repositorio no está en el modelo en sí, sino en la cuantización: aplica una matriz de importancia (imatrix) sobre dos niveles de cuantización ROCmFP4 (STRIX_LEAN y FAST) para hardware AMD con aceleración ROCm. El propio autor advierte de que la imatrix no mejora la perplejidad en wikitext-2 respecto a las compilaciones sin imatrix del repositorio hermano, por lo que estos ficheros existen principalmente para reproducibilidad y evaluación por parte de terceros. El modelo base es un destilado orientado a agentes y uso de herramientas, con soporte de visión y modo de razonamiento con etiquetas think.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen de 9B; cuantización GGUF para llama.cpp) |
| Parámetros totales | 8.953.803.264 (8,95 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según el comando de ejemplo de Super Roc) |
| Tipos de cuantizacion | ROCmFP4 en dos niveles: STRIX_LEAN (ftype 106) y FAST (ftype 103); tipos ggml 100-106 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamaño del fichero STRIX_LEAN | 5.251.552.672 bytes (5,25 GB) |
| Tamaño del fichero FAST | 4.771.354.016 bytes (4,77 GB) |
| Tamaño del repo | 10,0 GB |
| Pipeline | image-text-to-text (multimodal, visión) |
| Proyector multimodal | mmproj-MiMo-V2.6-Distill-Qwen-9B-F16.gguf (alojado en el repositorio hermano) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B en la información proporcionada. Por los metadatos y el nombre se infiere que es un destilado de 9B sobre una base Qwen, con capacidad multimodal (image-text-to-text) y modo de razonamiento opcional activable mediante chat_template_kwargs.enable_thinking. El repositorio en sí no documenta número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de este repositorio es la cuantización ROCmFP4 con matriz de importancia para GPUs AMD. El autor documenta que los cuantizadores ROCmFP4 sí consumen la información de importancia (rama `rocmfp4_quantize_row_q4_0_weighted` frente a la no ponderada), pero que el resultado medido en perplejidad de prosa empeora ligeramente. Se probaron dos calibraciones: v1 (calibration_datav3.txt, 0,3 MB, 16 chunks) y v2 (calibration_datav3 más wikitext-2 train, 11,2 MB, --chunks 200). La v2 es la publicada por ser metodológicamente más defendible, pese a dar peor número. El autor señala que la calibración v2 mezcla código y chat con prosa, por lo que una imatrix ponderada hacia código podría beneficiar tareas de código y tool-use aunque penalice la perplejidad en wiki, extremo que no se midió.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline conversational, plantilla Jinja con --jinja).
- Capacidad multimodal de visión: el modelo es image-text-to-text y requiere el fichero mmproj F16 del repositorio hermano para procesar imágenes.
- Modo de razonamiento opcional: activable por petición con chat_template_kwargs.enable_thinking; en el comando de ejemplo se desactiva con --think off.
- Soporte de tool calling / function calling: el autor reporta 5/8 llamadas correctas en modo required y 4/8 en modo auto.
- Uso agéntico y multi-paso: el modelo base es un destilado orientado a agentes y uso de herramientas.
- Caché de prompt: en la medición del autor, el segundo turno reutiliza 6.962 de 6.986 tokens de prompt.
- Contexto largo: carga con 131.072 tokens de ventana.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en AMD Strix Halo: el caso principal. Con Ryzen AI Max+ 395 y 128 GB de memoria, el modelo se carga en unos 2 segundos y genera a 41,48 tok/s con prompt de 1k, lo que permite asistentes conversacionales locales sin GPU dedicada.
- Procesamiento de documentos con imágenes: al ser image-text-to-text y soportar 131.072 tokens de contexto, puede usarse para extraer información de capturas, diagramas o páginas escaneadas junto con texto largo en una sola ventana.
- Agentes con uso de herramientas: el soporte de tool calling (5/8 en modo required) y el contexto de 128k lo hacen apto para flujos agénticos de varios pasos donde el modelo decide qué función invocar.
- Generación de código asistida: el autor mide 42,8 tok/s en generación de código (media de dos prompts), suficiente para autocompletado y generación de funciones en un entorno de desarrollo local.
- Chat conversacional multi-turno con caché de prompt: la reutilización de 6.962 de 6.986 tokens en el segundo turno reduce el coste de prompt en conversaciones largas, útil para atención al usuario o tutores interactivos.
- Evaluación y benchmarking de cuantizaciones: el repositorio existe para que terceros reproduzcan la comparación imatrix frente a sin imatrix con sus propios datos, especialmente en cargas de código y tool-use.
- Despliegue con Lemonade: integración documentada mediante `lemonade pull` y `lemonade chat` para usuarios que prefieran una interfaz de escritorio sobre el motor Super Roc.

## Benchmarks y rendimiento

Perplejidad en wikitext-2 (medida por el autor):

| Fichero | Bytes | ftype | PPL wikitext-2 | Diferencia vs sin imatrix |
|---|---:|---:|---:|---:|
| STRIX_LEAN-imatrix | 5.251.552.672 | 106 | 8,3485 ±0,081 | +0,111 peor |
| FAST-imatrix | 4.771.354.016 | 103 | 8,7748 ±0,086 | +0,115 peor |
| STRIX_LEAN sin imatrix (otro repo) | 5.251.552.384 | 106 | 8,2378 ±0,079 | referencia |
| FAST sin imatrix (otro repo) | 4.771.353.728 | 103 | 8,6603 ±0,084 | referencia |
| BF16 de origen | 17.920.693.376 | — | 8,4921 ±0,084 | referencia |

Efecto de la calibración:

| Calibración | Corpus | PPL STRIX_LEAN | PPL FAST |
|---|---|---:|---:|
| ninguna | — | 8,2378 | 8,6603 |
| v1 | calibration_datav3.txt, 0,3 MB, 16 chunks | 8,3266 | 8,6764 |
| v2 (publicada) | calibration_datav3 + wikitext-2 train, 11,2 MB, --chunks 200 | 8,3485 | 8,7748 |

Rendimiento medido en Ryzen AI Max+ 395 (128 GB) con Super Roc 0.20.0, una petición a la vez, 2026-11-23:

| Métrica | Valor |
|---|---:|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1781,8 |
| Prompt tok/s (p8k) | 1786,0 |
| Generación tok/s (p1k) | 41,48 |
| Generación tok/s (p8k) | 39,22 |
| Generación de código tok/s | 42,8 (media de 2 prompts) |
| Tool calls (required / auto) | 5/8 / 4/8 |
| Caché de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero STRIX_LEAN ocupa 5,25 GB y el FAST 4,77 GB en disco; en memoria, el modelo completo más el contexto de 131.072 tokens requiere bastante más que el tamaño de los pesos. El autor indica que con menos memoria que el modelo se pueden dejar capas en memoria del sistema a menor velocidad.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151, Radeon 8060S). Las velocidades publicadas corresponden solo a este chip.
- Otras AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build AMD Preview 1 de Super Roc. No hay velocidades publicadas para estos chips.
- GPU NVIDIA: no soportada por estos ficheros, ya que los tipos de tensor ROCmFP4 (ggml 100-106) son rechazados por llama.cpp estándar.
- Despliegue: Super Roc 0.20.0 (motor propio para Strix Halo), llama.cpp compilado con soporte ROCmFP4, y Lemonade como interfaz. El repositorio no incluye el mmproj, que está en el repositorio hermano.
- Latencia y throughput: ver tabla de benchmarks; 41,48 tok/s de generación y 1781,8 tok/s de prompt processing en p1k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix (este) | 8,95 B | 131.072 tokens | GGUF ROCmFP4 | MIT | Imatrix; PPL 8,3485 (STRIX_LEAN) |
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4 (repositorio hermano) | 8,95 B | 131.072 tokens | GGUF ROCmFP4 | MIT | Sin imatrix; PPL 8,2378; incluye mmproj F16 |
| MiMo-V2.6-Distill-Qwen-9B (base BF16) | 8,95 B | no disponible | no disponible | MIT | Referencia; PPL 8,4921; 17,9 GB |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La imatrix empeora la perplejidad en wikitext-2 frente a las builds sin imatrix (+0,111 en STRIX_LEAN y +0,115 en FAST). El autor recomienda usar las builds sin imatrix del repositorio hermano para uso general.
- Solo se midió perplejidad de prosa en wikitext-2. No hay mediciones de rendimiento en código, tool-use o tareas agénticas, donde la imatrix podría comportarse de forma distinta.
- Los ficheros requieren un llama.cpp compilado con soporte ROCmFP4 (tipos ggml 100-106); llama.cpp estándar los rechaza.
- Las velocidades publicadas solo aplican a Strix Halo (gfx1151). En otras GPUs AMD el comportamiento es de vista previa y sin mediciones publicadas.
- El fichero mmproj necesario para visión no está en este repositorio; hay que descargarlo del repositorio hermano.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B.
- El nombre del repositorio indica 9B, pero el recuento exacto de parámetros del Hub es 8.953.803.264.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF
- Repositorio hermano con builds sin imatrix y mmproj: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
