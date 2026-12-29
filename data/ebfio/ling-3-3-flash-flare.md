# ebfio/Ling-3.3-flash-FLARE

## Resumen
Ling-3.3-flash-FLARE (`v2`, revisión `gb300-tp1-202612290124`) es un paquete de inferencia empaquetado publicado por el usuario `ebfio` que adapta el modelo InclusionAI Ling-3.3-flash a un core de ejecución Flare/HyperFlare para hardware NVIDIA DGX Station GB300 (arquitectura SM103). El modelo base es un backbone MoE de 72 capas (`4` capas densas KDA + `68` capas MoE con `512` expertos enrutados top-8 más experto compartido) con `560B` parámetros totales y `25B` activos, al que se añade una torre de visión `qwen3_moe_vit` de 27 capas residente en HBM y un drafter especulativo DSpark de 3 capas (`6,43B` parámetros) para decodificación especulativa.

El paquete resuelve un problema muy concreto: ofrecer inferencia multimodal (texto, imagen y vídeo H.264 mediante decodificador hardware NVDEC) con una ventana de contexto de `1.048.576` tokens que cabe íntegramente en HBM3e y ocupa `295,64 GiB` en un único equipo GB300, sin GPU RTX auxiliar. Su relevancia actual es doble: por una parte demuestra una pila de optimización singular (MoE NVFP4 4-over-6, MLA dispersa CSA además de KDA, multicast 2-CTA y stagers TMA); por otra, advierte de que los pesos están empaquetados para su runtime y no son cargables con Transformers, vLLM, SGLang ni llama.cpp.

Los pesos originales en BF16/FP8 deben obtenerse de `inclusionAI/Ling-3.3-flash` si se necesita un formato estándar. Este repositorio está pensado exclusivamente para despliegue sobre SM103 con el binario `flare` `aarch64` incluido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal: backbone MoE de 72 capas (`4` densas KDA + `68` MoE con `512` expertos enrutados top-8 y experto compartido, tipo `qwen3_moe`), atención lineal KDA y MLA dispersa CSA, más torre de visión `qwen3_moe_vit` de 27 capas y drafter DSpark de 3 capas |
| Parámetros totales | `560B` (backbone Ling-3.3-flash); `6,43B` adicionales en el drafter DSpark; tamaño del repositorio `320,6 GB` |
| Parámetros activos | `25B` (MoE top-8 sobre `512` expertos) |
| Longitud de contexto | `1.048.576` tokens (`8.192` páginas de `128` tokens, pool KV de `6,4 GiB` residente en HBM); ventana de características de imagen de `32.768` tokens y hasta `4.096` tokens de imagen por imagen |
| Tipos de cuantización | Pesos MoE en NVFP4 dinámico 4-over-6 (`68 × 512` expertos, `24.576` slots en HBM; el autor reporta `97,66 %` de tasa de acierto dinámica en HBM); el repositorio incluye kernels CUDA compilados para SM103, no cuantizaciones portables |
| Idiomas soportados | `en` y `zh` |
| Licencia | MIT |
| Formato de pesos | Core Flare/HyperFlare con pesos preparados, kernels CUDA compilados SM103 y grafos CUDA capturados; binario `aarch64` (`bin/linux-aarch64/flare`, SHA-256 `ee67dfb3...e32de3d`) y parche `recipe/ling33-inference-v2.patch`; no compatible con safetensors/GGUF estándar ni con Transformers, vLLM, SGLang o llama.cpp |

## Arquitectura y entrenamiento
El modelo base Ling-3.3-flash de InclusionAI es un transformer con mezcla de expertos: `72` capas, de las cuales `4` son densas con atención lineal KDA y `68` son capas MoE con `512` expertos enrutados (top-8) más un experto compartido. La pila de atención combina `63` capas KDA (`--flashinfer-kda-prefill`) con `9` capas CSA-MLA dispersas, lo que permite sostener el pool KV de `1.048.576` tokens en `6,4 GiB`. El core `v2` añade la torre visual `qwen3_moe_vit` de 27 capas con 5 grafos CUDA `VISION` capturados (capacidades de `64` a `16.384` parches), mRoPE 3D (`position_dimensions = 3`) y un decodificador de vídeo H.264/MP4 por NVDEC (post-procesado de vídeo a `2,0 fps`, `2–512` fotogramas, composición `timestamped_bracketed`). El encoder visual ocupa `1.024 MiB` de estado, con concurrencia de imagen de `4` ranuras, máximo de `4,19M` píxeles por imagen y `786K` por vídeo.

En la parte de optimización, el paquete usa MoE con multicast `512×16_2×1` de 2 CTAs, lookahead en sombra Slab-3, un stager TMA selectivo de 8 SM para prefill (`prefill_stager_rows = 86`) y un drafter DSpark de 3 capas con `block_size = 5` para decodificación especulativa. El autor reporta además `4` grafos `SCORED_PREFILL` para probabilidades logarítmicas de prompt y coexistencia sin bloqueo del decodificador NVDEC con el motor de 8 SM.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni el proceso de alineación de Ling-3.3-flash. Los datos de entrenamiento no se detallan en la model card; lo que se describe es la adaptación de inferencia, no un entrenamiento nuevo.

## Capacidades
- Generación de texto y razonamiento, con modo de pensamiento (la card menciona etiquetas think) y salida de probabilidades logarítmicas de prompt mediante grafos `SCORED_PREFILL`.
- Comprensión de imagen: texto-imagen-a-texto con hasta `4` imágenes concurrentes, `4.096` tokens de imagen por imagen y `4,19M` píxeles.
- Comprensión de vídeo: decodificación hardware H.264/MP4 con NVDEC, de `2` a `512` fotogramas a `2,0 fps` y `786K` píxeles, con chequeos de OCR y escenas cronológicas validados.
- Mezcla de idiomas `en` y `zh`.
- Soporte de tool calling / function calling con gramática estricta (`GLM_ARGUMENT_TAGS`).
- Generación de código y matemáticas (el autor reporta `182,1 tok/s` en decodificación de código con `C = 1`).
- Decodificación especulativa de 3 capas que eleva el agregado a `427,0 ± 7,0 tok/s` con `C = 4`.
- Contexto largo de hasta `1M` tokens con prefill frío estable de aproximadamente `10.000 tok/s` entre `20K` y `321K` tokens.

## Casos de uso
- Análisis de documentos largos con imágenes integradas: contratos, informes técnicos o expedientes con hasta un millón de tokens y figuras; el pool KV completo en HBM evita compensaciones fuera de memoria y el encoder visual procesa hasta `4.096` tokens por imagen.
- Procesamiento de vídeo para revisión de contenido y QA sobre escenas: el decodificador NVDEC permite extraer hasta `512` fotogramas a `2,0 fps` y responder preguntas cronológicas sobre el flujo, algo útil en inspección de líneas de producción o verificación de material audiovisual.
- OCR y extracción estructurada de capturas o fotogramas: con `4,19M` píxeles por imagen y tool calling con gramática estricta, se puede emitir JSON validado con los campos extraídos.
- Asistentes de código dentro de un flujo de desarrollo: el caracter híbrido atiende llamadas a funciones y el throughput de código medido (`182,1 tok/s` con `C = 1`) es suficiente para autocompletado y generación de parches sobre repositorios grandes.
- Servicio multiusuario de alto rendimiento: con `C = 4` agregado a `427,0 tok/s`, la ventana de `1M` tokens y el prefill cercano a `10.000 tok/s`, se puede atender un pequeño número de sesiones concurrentes sobre un único nodo GB300.
- Investigación en lenguas chino-inglés sobre corpus bilingües con material visual: el soporte `en`/`zh` y la ventana de `1M` permiten resumir y comparar grandes volúmenes de texto y figuras en ambos idiomas.
- Evaluación reproducible de técnicas de cuantización MoE: la métrica de acierto dinámico en HBM (`97,66 %`) y el presupuesto de memoria (`295,64 GiB` totales, `~19,6 GiB` libres) son datos de referencia útiles para calibrar configuraciones NVFP4.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento que aporta el autor son de inferencia del core `v2`, y se recogen a continuación:

| Métrica | Valor reportado |
|---|---|
| Prefill frío `20,2K` tokens | `9.994 tok/s` |
| Prefill frío `40,2K` tokens | `9.972 tok/s` |
| Prefill frío `80,3K` tokens | `10.047 tok/s` |
| Prefill frío `160,6K` tokens | `10.145 ± 2 tok/s` |
| Prefill frío `321,1K` tokens | `9.931 ± 8 tok/s` (`32,33 s` de pared) |
| Decodificación `C = 1`, código | `182,1 tok/s` |
| Decodificación agregada `C = 4` | `427,0 ± 7,0 tok/s` |
| Acierto dinámico en HBM del MoE | `97,66 %` |
| Memoria ocupada en HBM | `295,64 GiB` de `250,7 GiB` HBM3e más `496 GiB` LPDDR5X del sistema GB300 |
| Margen libre de VRAM | `~19,6 GiB` |
| Smoke tests multimodal | `3/3` (imagen única, multi-imagen y vídeo H.264 MP4) en `0,91–1,15 s` en caliente y `2,24–5,26 s` en frío |

## Requisitos de hardware
- Hardware objetivo único: NVIDIA DGX Station GB300 con arquitectura SM103, `250,7 GiB` de HBM3e y `496 GiB` de LPDDR5X Grace sobre NVLink-C2C; se requiere además procesador `aarch64` para el binario `flare` incluido.
- El paquete ocupa `295,64 GiB` de memoria, de los que `222,77 GiB` son pesos cargados, `6,4 GiB` el pool KV y `1.024 MiB` el estado del encoder de visión; el margen libre reportado es de aproximadamente `19,6 GiB`.
- No cabe en GPU de consumo (RTX 4090, 5090) ni en A100/H100 de 80 GiB: la memoria de pesos excede ampliamente esas capacidades. Tampoco está previsto para pipelines multi-GPU convencionales.
- No es posible desplegar con vLLM, SGLang, TGI, Ollama, llama.cpp ni Transformers: el formato de pesos y los kernels compilados son específicos del runtime Flare (`NVIDIA/hyperflare-inference@749991ba`, con parche local `recipe/ling33-inference-v2.patch`).
- Opciones de despliegue: el binario autónomo `bin/linux-aarch64/flare` con la revisión `--revision gb300`; las instalaciones estándar sobre Ling-3.3-flash en BF16/FP8 deben recurrir al repositorio original `inclusionAI/Ling-3.3-flash` y a su propio stack (no detallado aquí).
- Throughput y latencia reportados: prefill frío en torno a `10.000 tok/s` hasta `321K` tokens; decodificación de `182,1 tok/s` para una clave de código y `427,0 tok/s` agregados con `C = 4`; pruebas multimodales individuales en `0,91–1,15 s` en caliente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Ling-3.3-flash-FLARE `v2` (este repo) | `560B` totales / `25B` activos, más drafter `6,43B` | `1.048.576` tokens | Core Flare NVFP4 4-over-6 y kernels SM103 | MIT | Inferencia multimodal optimizada solo sobre GB300 SM103 |
| `inclusionAI/Ling-3.3-flash` (modelo base) | `560B` totales / `25B` activos según el autor | no disponible en el paquete de información | Checkpoint estándar BF16/FP8 | no disponible en esta ficha | Cargable en stacks convencionales; no incluye las optimizaciones Flare |
| `inclusionAI/Ling-3.3-flash-dspark` | `6,43B` (drafter) | no disponible | Checkpoint del drafter | no disponible en esta ficha | Solo tiene sentido junto al backbone para decodificación especulativa |

No hay información disponible sobre resultados comparativos con otros modelos de la misma categoría (por ejemplo, MoE multimodales de tamaño similar) en el material proporcionado.

## Limitaciones y advertencias
- Compatibilidad casi nula con herramientas habituales: el propio autor avisa de que Transformers, vLLM, SGLang y llama.cpp no pueden cargar estos ficheros.
- Dependencia muy estricta de hardware: solo GPU SM103 (GB300) y CPU `aarch64`; de lo contrario no arranca el core ni los kernels compilados.
- Formato binario opaco y de gran tamaño (`320,6 GB`), con grafos CUDA capturados; auditar su comportamiento o reproducirlo fuera del entorno descrito es complejo.
- Licencia MIT del paquete, pero conviene verificar también la licencia y las condiciones del modelo base `inclusionAI/Ling-3.3-flash` antes de producción comercial.
- Cobertura lingüística limitada a inglés y chino; para otras lenguas no hay garantías.
- Riesgo de alucinación propio de un modelo generativo de gran tamaño; no se han publicado evaluaciones de fiabilidad ni tasas de alucinación.
- El contexto de `1M` tokens depende de aproximaciones: KDA es una atención lineal y CSA-MLA es dispersa, por lo que la calidad en la zona lejana del contexto puede degradarse.
- No se dispone de datos de entrenamiento, dataset, alineación ni sesgos conocidos.
- La captura de vídeo está restringida a H.264/MP4 y a `2,0 fps` con un máximo de `512` fotogramas y `786K` píxeles, lo que condiciona su uso con formatos o resoluciones distintas.
- La decodificación especulativa con el drafter DSpark requiere `6,43B` parámetros adicionales y configuración específica; sin ella no se alcanzan las cifras reportadas.
- El repositorio tiene pocas métricas de comunidad (0 descargas, 0 likes al consultarlo), por lo que el soporte y la validación independiente son limitados.

## Enlaces
- Hugging Face: https://huggingface.co/ebfio/Ling-3.3-flash-FLARE
- Rama de ejecución `gb300`: https://huggingface.co/ebfio/Ling-3.3-flash-FLARE/tree/gb300
- Binario `flare` `aarch64`: https://huggingface.co/ebfio/Ling-3.3-flash-FLARE/tree/main/bin/linux-aarch64
- Parche de inferencia: https://huggingface.co/ebfio/Ling-3.3-flash-FLARE/blob/main/recipe/ling33-inference-v2.patch
- Runtime HyperFlare de NVIDIA: https://github.com/NVIDIA/hyperflare-inference
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter base: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Revisión del modelo base citada en la card: `dc830a57e4d00d675978946b7a48f33115a6af6c`
- Revisión del drafter citada en la card: `75169994ab632375fed7c84011b090390ab04abc`
