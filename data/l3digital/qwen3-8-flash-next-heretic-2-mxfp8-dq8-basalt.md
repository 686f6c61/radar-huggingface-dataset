# L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt

## Resumen

Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt es un pack cuantizado para el motor de inferencia Basalt del modelo Qwen3.8-Flash-Next-heretic-2 de trohrbaugh, una edición "decensored" (mediante la herramienta Heretic) del Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) del equipo Qwen que procesa texto e imágenes. El pack lo publica L3Digital como conversión independiente y no está respaldado por el equipo Qwen, trohrbaugh, Inco AI ni el autor de Basalt.

La conversión parte directamente de los pesos BF16 del checkpoint original (cada peso se redondea una sola vez) y coloca los expertos enrutados en MXFP8, mientras que casi todas las demás matrices grandes quedan en Q8_0. El modelo tiene 125.000 millones de parámetros totales con 6.000 millones activos, 48 capas con 512 expertos cada una, una tabla de n-gramas de 51.000 millones de parámetros y una ventana de contexto nativa de 262.144 tokens. El archivo único ocupa 176,9 GiB (189,9 GB) e incluye el codificador de visión y dos drafters.

Su relevancia es limitada y experimental: requiere una GPU NVIDIA Blackwell, no cabe en una tarjeta de 96 GB (parte de los expertos permanece en RAM del sistema) y el drafter DFlash 2 incluido necesita cambios de motor no publicados todavía. Además, el pack se publicó con las pruebas de velocidad y estabilidad aún en curso y sin benchmarks de tareas ejecutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 512 expertos por capa), con codificador de visión y tabla de n-gramas de 51B parámetros |
| Parametros totales | 125B (más 51B de la tabla de n-gramas) |
| Parametros activos | 6B |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MXFP8 para expertos enrutados; Q8_0 para casi todas las demás matrices grandes; caché FP16 en las mediciones |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | Basalt pack (`.basalt`), archivo único de 189.892.663.539 bytes |
| Tamaño del repo | 189,9 GB (176,9 GiB) |
| Pipeline | image-text-to-text |
| Modelo base | trohrbaugh/Qwen3.8-Flash-Next-heretic-2 (BF16) |
| Librería / motor | basalt (Basalt 0.10.0) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 125B parámetros totales con 6B activos, organizado en 48 capas con 512 expertos por capa, según los datos de la model card. Incluye un codificador de visión que habilita la entrada de imágenes junto con texto y una tabla de n-gramas de 51B parámetros. La edición "heretic" (abliterated/uncensored) la realizó trohrbaugh sobre el Qwen3.8-Flash-Next original; la model card no detalla la metodología de esa edición ni los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible).

La conversión de L3Digital toma todos los pesos del checkpoint BF16 original (lenguaje, codificador de visión y drafter MTP), sin partir de archivos ya cuantizados, de modo que cada peso se redondea una sola vez. Los expertos enrutados pasan a MXFP8 y el resto de matrices grandes a Q8_0. El pack incluye dos drafters para decodificación especulativa: el MTP propio del modelo y el DFlash 2 de Inco AI (este último creado para el Qwen3.8-Flash-Next sin editar). La fidelidad medida frente a los pesos BF16 es de una divergencia KL media de 0,0257 (intervalo del 95 %: 0,0238 a 0,0277) y coincide en el token más probable en el 94,6 % de las posiciones. La variante Q8_0 del mismo pack obtiene 0,0202 de KL media y 95,4 % de coincidencia, siendo algo más fiel pero 3,8 GB más grande.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (thinking) activable y desactivable.
- Entrada de imágenes (image-text-to-text) mediante el codificador de visión incluido.
- Soporte de herramientas (tools / function calling): las 22 comprobaciones de capacidades pasaron en Basalt 0.10.0.
- Capacidades multilingües: inglés, chino y multilingüe.
- Contexto largo: se localizaron tres hechos ocultos en prompts de hasta 257.474 tokens en la compilación propia del autor.
- Decodificación especulativa mediante el drafter MTP del modelo en Basalt 0.10.0; el drafter DFlash 2 solo funciona en la compilación no pública de L3Digital.
- Vídeo: no probado.
- Edición "decensored" (abliterated): el modelo está modificado para reducir rechazos, aunque no se han ejecutado pruebas de refusals.

## Casos de uso

- Procesamiento de documentos largos con imágenes: análisis de informes, contratos o manuales de hasta 262.144 tokens combinando texto y capturas, aprovechando la ventana nativa y el codificador de visión.
- Atención al cliente multilingüe (inglés y chino): conversaciones multi-turno con contexto extenso y soporte de tool calling para consultar sistemas internos.
- Automatización de agentes con herramientas: el soporte verificado de tools y el modo thinking permiten flujos multi-paso, siempre que se ejecute en el hardware Blackwell requerido.
- Investigación sobre modelos sin censura: evaluación de comportamiento de modelos abliterated en tareas de red teaming o estudios de alineación, con la advertencia de que no hay benchmarks de refusals.
- Extracción de información de prompts muy largos: recuperación de hechos enterrados en contextos de más de 250.000 tokens, validada por el autor en pruebas propias.
- Inferencia en servidor con GPU Blackwell y RAM abundante: despliegue en un nodo con RTX PRO 6000 (96 GB) y al menos 125 GiB de RAM del sistema, donde el motor reparte expertos entre VRAM y RAM.
- Evaluación de cuantización MXFP8 frente a Q8_0: comparación de fidelidad y consumo de memoria entre los dos packs publicados por L3Digital.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la información disponible. La model card indica explícitamente que GSM8K, HumanEval, GPQA Diamond, tool-eval-bench y refusals no se han ejecutado, y que la velocidad y la estabilidad no están medidas. Los únicos datos numéricos publicados son de fidelidad frente a los pesos BF16:

| Metrica | MXFP8 (este pack) | Q8_0 (pack hermano) |
|---|---|---|
| Descarga | 176,9 GiB | 180,4 GiB |
| Divergencia KL media vs BF16 (menor es mejor) | 0,0257 (IC 95 %: 0,0238-0,0277) | 0,0202 |
| Mismo token más probable que el padre | 94,6 % | 95,4 % |
| VRAM en pico (262.144 tokens, caché FP16, 1 petición) | 96.498 MiB | 96.498 MiB |
| Pesos en RAM junto a GPU de 96 GB | 58,6 GiB | 55,3 GiB |
| Velocidad | no medida | no medida |

## Requisitos de hardware

- GPU: NVIDIA Blackwell obligatoria; en las pruebas se usó una RTX PRO 6000 Blackwell de 96 GB.
- VRAM en pico medida: 96.498 MiB con contexto de 262.144 tokens, caché FP16 y una petición a la vez. El motor llena la tarjeta disponible, por lo que esta cifra no es un mínimo.
- RAM del sistema: 58,6 GiB de pesos quedaron en RAM junto a la tarjeta de 96 GB; el entorno de prueba tenía 125 GiB de RAM y quedaron 49.983 MiB libres tras la carga. Tarjetas más pequeñas y menos RAM no están probadas.
- No cabe en una GPU de 96 GB completa; no hay datos sobre GPUs de consumo (RTX 4090, etc.).
- Motor: Basalt 0.10.0 con el argumento `--drafter mtp` (o `--spec 0` para desactivar el drafting). Sin `--drafter mtp`, Basalt 0.10.0 falla con el error `dflash2: meta.dflash2 lacks a setting`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato `.basalt`.
- Latencia y throughput: no medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Heretic-2 MXFP8) | 125B totales, 6B activos | 262.144 | Basalt, MXFP8 + Q8_0 | qwen-community-1.0 | Edición decensored; requiere Blackwell; 176,9 GiB |
| L3Digital Heretic-2 Q8_0 | 125B totales, 6B activos | 262.144 | Basalt, Q8_0 | qwen-community-1.0 | Más fiel (KL 0,0202), 180,4 GiB, más RAM libre |
| jesdga/Qwen3.8-Flash-Next-Basalt | 125B totales, 6B activos | 262.144 | Basalt, varios tamaños desde 65,6 GiB | qwen-community-1.0 | Modelo sin editar, publicado por el autor de Basalt |
| trohrbaugh/Qwen3.8-Flash-Next-heretic-2 | 125B totales, 6B activos | no disponible | BF16 | qwen-community-1.0 | Checkpoint base de esta conversión |

No hay datos de rendimiento en tareas para ninguno de los packs, por lo que la comparativa se limita a tamaño, fidelidad y requisitos.

## Limitaciones y advertencias

- El pack se publicó con las pruebas de velocidad y estabilidad sin terminar; no hay benchmarks de respuestas (GSM8K, HumanEval, GPQA Diamond, tool-eval-bench, refusals).
- El drafter DFlash 2 incluido no funciona en ninguna versión pública de Basalt; requiere cambios de motor no publicados. Sin `--drafter mtp` o `--spec 0`, Basalt 0.10.0 falla al cargar.
- Requiere GPU NVIDIA Blackwell y mucha RAM del sistema; no cabe en una tarjeta de 96 GB y las configuraciones con menos recursos no están probadas.
- La edición "heretic" (abliterated/uncensored) reduce los rechazos del modelo original: riesgo elevado de generar contenido inapropiado o inseguro en producción, sin pruebas de refusals publicadas.
- Riesgo de alucinación no evaluado; la fidelidad KL mide la cercanía a los pesos originales, no la precisión en tareas.
- La licencia qwen-community-1.0 impone condiciones de uso comunitario; conviene revisar el archivo LICENSE antes de un uso comercial.
- La tabla de n-gramas de 51B parámetros y el tamaño total (189,9 GB) complican el despliegue en entornos con almacenamiento o ancho de banda limitados.
- Es una conversión independiente: no está respaldada por el equipo Qwen, trohrbaugh, Inco AI ni el autor de Basalt.
- El vídeo no está probado y el soporte multilingüe se limita a inglés, chino y multilingüe genérico según las etiquetas.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-MXFP8-DQ8-Basalt
- Pack hermano Q8_0: https://huggingface.co/L3Digital/Qwen3.8-Flash-Next-Heretic-2-Q8_0-Basalt
- Modelo base (BF16, heretic-2): https://huggingface.co/trohrbaugh/Qwen3.8-Flash-Next-heretic-2
- Pack sin editar de jesdga: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Colección de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Motor Basalt: https://github.com/jesdga95/basalt
