# BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-dense6bpw-mcg es una cuantización EXL3 de precisión mixta del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario BobClawblaw. No es un modelo entrenado desde cero, sino un checkpoint cuantizado con códecs `mcg` y `mul1` que reduce el peso de los expertos enrutados del MoE a 2,0 bits por peso (bpw) y las proyecciones densas a 6,0 bpw, manteniendo sin modificar embeddings, normas, routers, torre de visión y las cabezas DSpark de decodificación especulativa.

El objetivo declarado es ejecutar el modelo en Apple Silicon de 192 GB y 256 GB (M2/M3/M5 Ultra, M5 Max de 192 GB o más) mediante TensorFold con kernels Metal 4 NAX, con una ventana de contexto de 1.048.576 tokens y tablas Engram externas transmitidas desde SSD sin ocupar RAM cableada. El checkpoint ocupa 143,7 GiB (135,7 GiB de pesos cableados) frente a los 475,3 GiB del formato nativo FP8+FP4, lo que permite inferencia local de un MoE de gran escala en hardware de consumo profesional de Apple.

La relevancia actual radica en que demuestra una cuantización de expertos MoE a 2,0 bpw con un cuantizador Viterbi exacto de 65.536 estados sobre SRAM de threadgroup, con una pérdida de perplejidad del +3,232 % en evaluación held-out de vocabulario completo respecto al modelo nativo. La licencia es MIT y el repo pesa 154,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1) con expertos enrutados, expertos compartidos, torre de visión y módulos DSpark de decodificación especulativa |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere tamaño a partir de él) |
| Parametros activos | no disponible (top-6 de 384 expertos enrutados según la model card) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 con códec `mcg`: 2,0 bpw en expertos enrutados (`halves=4`, `mcg_4`), 6,0 bpw en proyecciones densas (`halves=12`, `mcg_12`), 8,0 bpw en `lm_head` (`halves=16`, `mul1_16`) |
| Idiomas soportados | no disponible (la calibración incluye Wikipedia EN/ZH y código multilingüe, pero no hay lista oficial de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), con tablas Engram empaquetadas externas en `model-00047/00048-of-00048.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 384 expertos enrutados y top-6 activos por token, expertos compartidos, proyecciones de atención densas y una torre de visión nativa. El checkpoint cuantizado conserva sin modificar las embeddings, las normas, los routers, la torre de visión y los módulos `mtp.0..2` de DSpark (decodificación especulativa con paridad greedy bit-exacta 4/4). Las tablas Engram externas (`L1`, `L14`) se mantienen en su formato nativo empaquetado y se transmiten desde SSD, ocupando 0 GiB de RAM cableada.

La cuantización se realizó con Hessianos completos en cascada sobre un conjunto de calibración nuevo de 384 x 2048 (786.432 tokens) generado con la plantilla de chat nativa de DeepSeek-V4.1, que incluye trazas de razonamiento con etiquetas think, llamadas a herramientas DSML, JSON estructurado, código multilingüe, matemáticas STEM y prosa educativa. Los expertos enrutados de las 40 capas se cuantizaron con un solucionador Viterbi exacto de 65.536 estados en SRAM de threadgroup de 32 KiB y 1.024 hilos, declarado 11,4 veces más rápido que la búsqueda por haz y con +0,326 dB de SNR y -5,0 % de error de proxy Hessiano, alcanzando una SNR de 10,24-10,54 dB en los expertos enrutados. La evaluación se hizo contra un conjunto held-out disjunto de 64 x 1024.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento nativo (etiquetas think).
- Llamada a herramientas y function calling mediante el formato DSML nativo de DeepSeek-V4.1.
- Razonamiento multi-paso y uso en agentes, con soporte de JSON estructurado.
- Capacidades de visión con múltiples imágenes de forma nativa (torre de visión sin cuantizar).
- Contexto largo de hasta 1.048.576 tokens, con pool KV de 8,7 GiB para 1M en el runtime de referencia.
- Decodificación especulativa DSpark integrada con paridad greedy bit-exacta 4/4.
- Generación de código y matemáticas, con calibración específica en ambos dominios.
- Capacidades multilingües parciales (calibración con Wikipedia EN/ZH y código multilingüe); lista oficial de idiomas no disponible.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: el modelo puede generar y revisar código con tool calling DSML e integrarse en flujos de edición asistida, aprovechando la ventana de 1M tokens para cargar repositorios completos en contexto.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto y un pool KV de 8,7 GiB, es adecuado para resumir o consultar libros técnicos, expedientes o bases de conocimiento completas sin troceado agresivo.
- Agentes autónomos multi-paso: el soporte de function calling nativo y el modo de razonamiento permiten orquestar herramientas externas en tareas de varios pasos con trazas verificables.
- Atención al cliente con contexto largo: conversaciones multi-turno con historial extenso e imágenes adjuntas, gracias a la torre de visión nativa y al contexto de 1M.
- Procesamiento de imágenes y documentos escaneados: extracción estructurada a JSON combinando visión nativa y salida estructurada.
- Investigación y evaluación de cuantización: el checkpoint sirve como referencia reproducible para estudiar el impacto de EXL3 a 2,0 bpw en MoE, con métricas de perplejidad y KL publicadas.
- Inferencia privada en estación de trabajo: despliegue local en Mac de 192 GB o 256 GB sin dependencia de la nube, con ~34 GiB libres en 192 GB y ~98 GiB libres en 256 GB según la model card.

## Benchmarks y rendimiento

Evaluación de logits held-out en FP64 sobre 65.472 tokens disjuntos (64 x 1024) y vocabulario completo de 129.280 tokens, comparando la cuantización 2,0 bpw mcg con el modelo nativo FP8+FP4:

| Split | PPL nativo | PPL 2.0 bpw mcg | Delta PPL | KL FP64 | Rev KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Overall | 3,248 | 3,353 | +3,232 % | 0,0952 | 0,1054 | 91,12 % | 99,20 % |
| Thinking (etiquetas think) | 2,593 | 2,560 | -1,288 % | 0,0560 | 0,0582 | 94,02 % | 99,57 % |
| Code | 1,709 | 1,769 | +3,557 % | 0,0663 | 0,0742 | 95,44 % | 99,57 % |
| Math | 3,645 | 3,841 | +5,385 % | 0,1171 | 0,1341 | 89,17 % | 98,95 % |
| Wiki / Web | 6,892 | 7,266 | +5,424 % | 0,1415 | 0,1553 | 85,87 % | 98,73 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona una puerta lógica de 10 preguntas y una prueba de prefill de 128K en enlaces externos, pero sin resultados numéricos en el texto proporcionado.

## Requisitos de hardware

- Huella del runtime de referencia en Apple M5 Ultra de 256 GB: 157,9 GiB cableados en total (135,7 GiB de pesos, 8,7 GiB de pool KV para 1M, 8,1 GiB de DSpark, 5,4 GiB de NAX).
- Memoria libre estimada: ~34 GiB en Mac de 192 GB y ~98 GiB en Mac de 256 GB.
- Hardware objetivo: Apple Silicon de 192 GB y 256 GB (M2/M3/M5 Ultra, M5 Max de 192 GB o más). No está previsto para GPU NVIDIA ni AMD en la documentación proporcionada.
- Despliegue: TensorFold con kernels Metal 4 NAX (`dsv41_metal`) y packer de tablas Engram; las tablas Engram se transmiten desde SSD y requieren apuntar `TF_DSV41_ENGRAM_DIR` o `TF_DSV41_ASSETS` al directorio empaquetado.
- VRAM para GPU discreta: no disponible.
- Latencia y throughput: no disponibles en los datos proporcionados; la model card enlaza un dossier de telemetría en vivo y una prueba de prefill de 128K sin cifras en el texto.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño en disco | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (nativo) | FP8 denso + FP4 expertos | 475,3 GiB | no disponible en esta ficha | no disponible en esta ficha | Servidores con GPU de gran memoria |
| DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-dense6bpw-mcg | EXL3 2,0 bpw expertos / 6,0 bpw denso | 143,7 GiB (154,3 GB de repo) | 1.048.576 tokens | MIT | Apple Silicon 192-256 GB |
| Alternativas de cuantización del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otras cuantizaciones del mismo modelo base ni de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: +3,232 % de perplejidad global y hasta +5,424 % en Wiki/Web y +5,385 % en matemáticas respecto al modelo nativo.
- Los expertos enrutados a 2,0 bpw son el componente más agresivo; dominios sensibles como matemáticas y texto web muestran mayor pérdida de fidelidad.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Requiere tablas Engram empaquetadas específicas de la revisión `1214` (distintas de `1017`); usar tablas incorrectas o no configurar `TF_DSV41_ENGRAM_DIR` / `TF_DSV41_ASSETS` impide la ejecución correcta.
- Depende de TensorFold con kernels Metal 4 NAX y de una revisión concreta de pesos (`daf74f3da88c415dbce3e577bb76082f343515dd`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- La licencia MIT del checkpoint no exime de verificar las condiciones del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuya licencia no se detalla en la información disponible.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de seguridad, sesgos ni tasas de alucinación en la información disponible.
- Lista oficial de idiomas no disponible; el soporte multilingüe solo está respaldado por la composición de la calibración.
- El checkpoint está orientado a Apple Silicon; su uso en otras plataformas no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta turnkey: https://recipes.c21r.com/recipe/deepseek-v41-flash-1214-exl3-m5-ultra/
- Repositorio GitHub de la receta: https://github.com/BobClawblaw/deepseek-v41-flash-1214-exl3-m5-ultra
- Dossier de telemetría en vivo: https://recipes.c21r.com/target/dsv41-1214-exl3-2bpw-mcg-m5/20261215-183701-quick/
- Prueba de prefill de 128K: https://recipes.c21r.com/target/dsv41-1214-exl3-2bpw-mcg-m5/20261215-182748-prefill/
- Puerta lógica de 10 preguntas: https://recipes.c21r.com/logic/dsv41-1214-exl3-2bpw-mcg-m5/
- Espejo de recetas: https://recipes.c21r.com/
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
- Commit de TensorFold verificado: https://github.com/BobClawblaw/TensorFold/commit/a72350817e8ae7993e8ea50fa54e1e90f4d55a09
- Commit del cuantizador Viterbi: https://github.com/BobClawblaw/TensorFold/commit/156561bb45
- Commit de kernels mcg_4: https://github.com/BobClawblaw/TensorFold/commit/68e28fe444
- Espejo de TensorFold: https://recipes.c21r.com/BobClawblaw/TensorFold/
