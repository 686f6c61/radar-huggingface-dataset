# kingjones777/Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Cyber-Tiel-Coder-35B-A3B (MTP) ROCmFP4 STRIX_LEAN es un checkpoint GGUF de un modelo de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, derivado de la arquitectura Qwen3.5-35B-A3B. Lo publica el usuario kingjones777 sobre dos modelos base: `peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP` (fuente del checkpoint MTP) y `huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated` (base sin censura). La versión que nos ocupa cuantiza el modelo a 4 bits con el formato ROCmFP4 de Super Roc y conserva el bloque MTP (multi-token prediction) en Q8_0, de forma que el propio modelo actúa como borrador especulativo sin necesidad de un archivo draft aparte.

El modelo está pensado para ejecución local en GPUs AMD, en particular Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S, gfx1151). Según las mediciones publicadas, alcanza 1.750 tok/s de procesamiento de prompt y 91,6 tok/s de generación tras un prompt de 1.566 tokens, y 119,6 tok/s en generación de código con decodificación especulativa MTP. Incluye un proyector de visión BF16 (`mmproj-BF16.gguf`) para entrada de imagen. Es relevante por ser uno de los pocos GGUF optimizados para ROCm con cuantización sub-5 bits y cabecera MTP integrada, y por publicar métricas de perplexidad y velocidad verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer de 40 capas, tipo `qwen35moe` (Qwen3.5-35B-A3B) |
| Parametros totales | 35B (denominación del autor) |
| Parametros activos | 3B (denominación del autor) |
| Longitud de contexto | 131.072 tokens (usado en el comando de ejemplo) |
| Tipos de cuantizacion | ROCmFP4 (4,25-4,5 bits/peso), Q8_0 (cabecera MTP), Q6_K (cabeza de salida), Q5_K (embeddings de entrada), FP32 (routers y capas recurrentes); media 4,4235 bits/peso |
| Idiomas soportados | Ingles, chino |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo de 19,64 GB y `mmproj-BF16.gguf` de 0,9 GB) |

Datos adicionales de cuantización (leídos de las cabeceras del archivo):

| Parte del modelo | Almacenada como | Bits/peso | Tamano |
|---|---|---:|---:|
| Expertos, atención, capas recurrentes, expertos compartidos | ROCmFP4 | 4,25 a 4,5 | 17,88 GB |
| Cabecera draft integrada | Q8_0 | 8,5 | 0,90 GB |
| Cabeza de salida | Q6_K | 6,56 | 0,42 GB |
| Embedding de entrada | Q5_K | 5,5 | 0,35 GB |
| Routers, capas recurrentes, cabecera draft | FP32 | 32 | 91 MB |

## Arquitectura y entrenamiento

La arquitectura es `qwen35moe`, una mezcla de expertos de 40 capas con 35B parámetros totales y 3B activos. El checkpoint integra un bloque MTP (multi-token prediction) almacenado a precisión Q8_0 que actúa como borrador especulativo. Según el autor, los routers que seleccionan expertos y las capas recurrentes se almacenan en FP32 para preservar la fidelidad de la selección y de la recurrencia.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La cuantización se realizó con la herramienta `superroc-quant` en modo `ROCmFP4 STRIX_LEAN`, con precisión media de 4,4235 bits/peso sobre 753 tensores. ROCmFP4 es un formato de 4 bits para GPU AMD: 4,25 bits/peso con una escala por cada 32 pesos y 4,5 bits/peso con dos escalas por cada 32 pesos. La cabecera de salida se cuantizó a Q6_K y los embeddings a Q5_K.

## Capacidades

- Generación de texto, razonamiento y generación de código, en ingles y chino.
- Entrada multimodales de imagen mediante el proyector BF16 `mmproj-BF16.gguf` (el pipeline declarado es `image-text-to-text`).
- Tool calling y function calling: el autor reporta 7/7 llamadas correctas con `tool_choice` en modo `required` y en modo `auto`, con y sin borrador especulativo.
- Decodificación especulativa con el borrador MTP integrado (opciones `-d 2` y `-d 3`), sin archivo draft externo.
- Modo de razonamiento con la etiqueta de think desactivable (`--think off`).
- Reutilización con prompt lookup y caché de prefijo (97,8 % de reutilización medida en dos turnos).
- Cabeza MTP integrada para generación multi-token predictiva.

## Casos de uso

- Asistente de programación en local sobre estación de trabajo con GPU AMD: con generación de 119,6 tok/s en código y tool calling 7/7 correcto, el modelo puede integrarse en un flujo de edición guiada o un asistente de terminal sin salir del equipo.
- Generación de código con contexto de repositorio completo: la ventana de 131.072 tokens permite pasar archivos completos y documentación de proyecto; el autor midió 75,5 tok/s de generación tras un prompt de 13.384 tokens.
- Agentes multi-paso con herramientas: el soporte de tool calling y la decodificación especulativa reducen la latencia en cadenas de llamadas a herramientas, útil para agentes de I+D que ejecutan scripts locales.
- Razonamiento con imágenes: el proyector BF16 permite input visual, útil para diagramas de arquitectura, capturas de UI o esquemas de código en tareas de análisis.
- Evaluación de modelos cuantizados: el repositorio publica perplexidad (8,28668 frente a 8,21256 del checkpoint fuente) y velocidad, lo que lo convierte en un caso de estudio para validar formatos sub-4 bits en ROCm.
- Prototipado de flujos conversacionales en ingles y chino: el modelo cubre ambos idiomas, útil para pruebas de sistemas de atención o documentación bilingües.
- Experimentación con decodificación especulativa propia: la cabecera MTP integrada sirve para medir aceptación de borradores (80,0 % de tokens aceptados con `-d 2`) en flujos de IA generativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos públicos son métricas de sistema y de calidad de cuantización:

| Metrica | Valor |
|---|---|
| Procesamiento de prompt, 1.566 tokens | 1.750,5 tok/s (MTP `-d 2`) |
| Generación tras prompt de 1.566 tokens | 91,6 tok/s (`-d 2`), 88,4 (`-d 3`), 75,8 (sin borrador) |
| Procesamiento de prompt, 13.384 tokens | 1.815,5 tok/s (`-d 2`) |
| Generación tras prompt de 13.384 tokens | 75,5 tok/s (`-d 2`), 80,2 (`-d 3`), 68,5 (sin borrador) |
| Procesamiento de prompt, 26.821 tokens | 1.769,5 tok/s (`-d 2`) |
| Generación tras prompt de 26.821 tokens | 79,5 tok/s (`-d 2`), 78,8 (`-d 3`), 63,1 (sin borrador) |
| Generación de código, 6 prompts hasta 256 tokens | 119,6 tok/s de media (rango 117,0-122,6) con `-d 2`; 75,7 sin borrador |
| Tokens borrador aceptados | 934/1167 (80,0 %) con `-d 2`; 1007/1455 (69,2 %) con `-d 3` |
| Tool calls correctas (`tool_choice` required/auto) | 7/7 / 7/7 |
| Perplexidad `long6k` (`n_ctx` 4096, 4.094 tokens) | 8,28668 (delta +0,07412, +0,90 % vs fuente Q8_K_XL) |
| Reutilización de caché de prefijo, dos turnos | 1.090/1.115 tokens (97,8 %) |
| Identidad byte a byte con/sin especulación | 12/12 prompts a temperatura 0 |

Condiciones de las mediciones: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB de memoria, ROCm 7.2.4, Super Roc 0.22.8, una petición a la vez, temperatura 0 y caché de prompt frío.

## Requisitos de hardware

- VRAM para inferencia: el archivo principal ocupa 19,64 GB (18,29 GiB); con el proyector de visión, 0,84 GiB adicionales.
- GPU de referencia con resultados publicados: Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) con 128 GB de memoria unificada.
- Vista previa para otras GPU AMD: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1; no hay velocidades publicadas para estos chips.
- Memoria insuficiente: si la GPU tiene menos memoria que el modelo, algunas capas pueden mantenerse en memoria del sistema a costa de menor velocidad.
- GPU consumer: el tamaño de 18,29 GiB encaja en tarjetas con 24 GB o más, aunque no hay mediciones publicadas en GPU de NVIDIA; el formato ROCmFP4 está orientado a AMD.
- Despliegue: servidor `superroc serve` (ejemplo con `--context 131072 --think off --speculative mtp -d 2 --min-draft-tokens 1 --prompt-lookup`); el repositorio declara `endpoints_compatible`.
- Latencia y throughput: throughput de generación de 63,1 a 91,6 tok/s según el borrador y el contexto; throughput de procesamiento de prompt en torno a 1.750-1.860 tok/s; no se publican latencias por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-35B-A3B ROCmFP4 STRIX_LEAN | 35B total / 3B activos | 131.072 tokens | 91,6 tok/s gen., 119,6 tok/s código, perplejidad 8,28668 | MIT | GGUF en Hugging Face |
| Cyber-Tiel-Coder-35B-A3B MTP UD-Q8_K_XL (fuente) | 35B total / 3B activos | no disponible | perplejidad 8,21256 | MIT | GGUF, repositorio `peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP` |
| Huihui-Ornith-1.5-35B-A3B-abliterated (base) | 35B total / 3B activos | no disponible | no disponible | MIT | Hugging Face, `huihui-ai` |
| Modelos comparables de la misma categoría MoE 35B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo deriva de una versión `abliterated`, lo que implica que se ha reducido la censura y puede producir contenido sensible; conviene revisar las salidas en producción.
- El formato ROCmFP4 no está soportado nativamente por las herramientas de Hugging Face; etiquetas de tamaño o de cuantización en la plataforma pueden no reflejar la precisión real del archivo.
- Solo se declaran ingles y chino; el rendimiento en castellano no está medido.
- La pérdida de perplejidad frente al checkpoint Q8_K_XL fuente es de +0,90 %, pero no se han publicado evaluaciones de calidad en tareas (razonamiento, código o matemáticas) para cuantificar el impacto.
- La decodificación especulativa y el servidor Super Roc son software del autor; las velocidades publicadas corresponden a versiones concretas (0.22.8, ROCm 7.2.4) y no se garantizan en otras configuraciones.
- En GPUs AMD distintas de gfx1151, la ejecución está en fase de vista previa y sin métricas publicadas; puede haber errores o caídas de velocidad.
- La cabecera MTP añade 0,90 GB de peso a Q8_0; las métricas de aceptación dependen de la tarea (80 % en código, no hay datos para otras tareas).
- Los datos de entrenamiento, sesgos y metodología de alineación no están documentados en la información disponible.
- El aviso de Hugging Face indica que el recuento de parámetros no está verificado; las cifras de 35B/3B proceden de la model card del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Cyber-Tiel-Coder-35B-A3B-MTP-ROCmFP4-STRIX_LEAN-GGUF
- Modelo fuente del checkpoint MTP: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Release de vista previa AMD de Super Roc: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super Roc para otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Repositorio de Super Roc (referencia en la model card): https://github.com/kingjones30/superroc
