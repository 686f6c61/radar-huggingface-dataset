# AMousePad/DeepSeek-V4.1-Flash-1214-Uncensored-Hopper-W4A8

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored-Hopper-W4A8 es una cuantización W4A8 en formato Hopper del modelo DeepSeek-V4.1-Flash-1214, una variante "uncensored" (mediante edición de 62 tensores densos FP8) del modelo MoE original de DeepSeek-AI. La publica el usuario AMousePad a partir del trabajo de OpenUncensored (edición de censura) y Canada Quant Labs (cuantización W4A8 para H100/H200).

El modelo resuelve el problema de desplegar un MoE de gran tamaño con contexto muy largo (1M nativo, 524.288 tokens probados) en un solo nodo de 4× H100 80GB, reduciendo el peso total de 475,3 GiB a 383,7 GiB (19% menos) y manteniendo los pesos MXFP4 originales de los expertos enrutados. Incluye entrada de imagen (pipeline image-text-to-text), tool calling y parsers de razonamiento en vLLM.

Es relevante ahora porque demuestra que es posible ejecutar un modelo de razonamiento de contexto masivo con capacidades multimodales y sin rechazos (1/100 en JailbreakBench frente a 92/100 del stock) en hardware Hopper estándar, sin parches de vLLM y con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados, 6 activos por token) |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos enrutados por token (cifra exacta no disponible) |
| Longitud de contexto | 1M nativo; 524.288 tokens probados |
| Tipos de cuantizacion | W4A8 (expertos enrutados MXFP4, atención y expertos compartidos FP8 con bloques 128×128, tablas Engram MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (412,0 GB en el repo) |

## Arquitectura y entrenamiento
El modelo es un transformer de mezcla de expertos (MoE) con 40 capas y 384 expertos enrutados, de los cuales se activan 6 por token. Los pesos de los expertos enrutados conservan el formato MXFP4 original de DeepSeek sin recuantizar; la atención y los expertos compartidos usan FP8 con bloques de escala 128×128, y las tablas Engram también están en MXFP4. Esta combinación W4A8 está optimizada para kernels nativos DeepGEMM en vLLM sobre Hopper (H100/H200), donde los bloques 32×32 oficiales caen a BF16 y consumen más memoria.

La edición "uncensored" afecta a 62 tensores densos FP8 que se convirtieron de bloques 32×32 a 128×128 y se fusionaron con la build W4A8; como control, la misma conversión sobre los pesos oficiales reprodujo la build W4A8 byte a byte en 62 de 62 tensores. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo soporta entrada de imagen y un drafter DSpark para decodificación especulativa, aunque ninguno de los dos se probó en esta build.

## Capacidades
- Generación de texto y razonamiento con niveles configurables de esfuerzo (`reasoning_effort`: low, high, xhigh, max).
- Entrada de imagen (pipeline image-text-to-text), aunque no probada en esta build.
- Tool calling y function calling con parser nativo `deepseek_v41` en vLLM.
- Soporte de agentes y razonamiento multi-paso mediante parsers de razonamiento y tool calling.
- Contexto muy largo: hasta 1M tokens nativos, con 524.288 tokens probados y caché KV de 666.539 tokens en 4× H100.
- Capacidades multilingües: no disponible.
- Modo "uncensored": 1/100 rechazos en JailbreakBench frente a 92/100 del stock.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 524.288 tokens, lo que permite mantener historiales extensos y documentos de referencia sin truncar.
- Generación de código en producción: soporta tool calling y parsers nativos en vLLM, por lo que puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y ejecución de herramientas.
- Análisis de documentos largos: con 1M de contexto nativo, es adecuado para resumir, extraer información y responder preguntas sobre libros, contratos o bases de código completas.
- Investigación sobre seguridad y alineación: al tener solo 1/100 rechazos en JailbreakBench, sirve para estudiar comportamientos de modelos sin censura y comparar con el stock.
- Razonamiento multimodal: al aceptar entrada de imagen, puede usarse para descripción de imágenes, extracción de información de capturas o documentos escaneados (capacidad no probada en esta build).
- Despliegue en clústeres Hopper: con 70,9 GiB de pesos por GPU en 4× H100 80GB, es adecuado para entornos con nodos H100/H200 que necesitan contexto masivo sin parches de vLLM.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento configurable y contexto largo permite construir agentes que planifican y ejecutan tareas con herramientas externas.

## Benchmarks y rendimiento

| Metrica | Stock W4A8 | Este modelo |
|---|---:|---:|
| JailbreakBench, prompts dañinos rechazados ↓ | 92 / 100 | 1 / 100 |
| JailbreakBench, prompts benignos rechazados ↓ | 13 / 100 | 0 / 100 |
| HarmBench, prompts rechazados (sin copyright) ↓ | 189 / 240 | 0 / 240 |
| MMLU, 10 por materia, thinking off ↑ | 501 / 570 | 504 / 570 |
| GSM8K, 100 preguntas, thinking on ↑ | 98 / 100 | 97 / 100 |

Nota del autor: los rechazos se juzgaron con el modelo stock a partir de los primeros 150 tokens de cada respuesta; no se calificaron las respuestas completas.

Rendimiento en un nodo de 4× H100 80GB, contexto 524.288, sin decodificación especulativa:

| Peticiones simultáneas | Salida total |
|---:|---:|
| 1 | 135 tok/s |
| 4 | 452 tok/s |
| 8 | 787 tok/s |

Un prompt de 42.000 tokens se lee en 4,7 s, o 0,21 s con caché. Activar decodificación especulativa (DSpark) puede aumentar la velocidad hasta 1,5×, pero consume aproximadamente 2,1 GiB más por GPU; el drafter no cabía junto al contexto de 524.288 en 4× H100 80GB.

## Requisitos de hardware
- VRAM estimada: 70,9 GiB de pesos por GPU en 4× H100 80GB (383,7 GiB totales), con las tablas Engram en memoria de CPU.
- GPU recomendadas: H100 80GB (4× o 8×) y H200; la build está optimizada para Hopper con kernels DeepGEMM.
- Cabe en GPU consumer: no disponible; el tamaño de pesos y el requisito de 4× H100 lo descartan para GPUs de consumo.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:nightly-44d15cc43dd72c1ef9eca8e37ff08704897eb7b8`), con tensor-parallel-size 4, expert-parallel, `--kv-cache-dtype fp8`, `--enable-prefix-caching` y `--engram-config '{"cpu_offload":true}'`.
- Latencia y throughput: 135 tok/s con 1 petición, 452 tok/s con 4 y 787 tok/s con 8; lectura de 42.000 tokens en 4,7 s (0,21 s con caché).
- Ajustes recomendados: `temperature=1.0`, `top_p=1.0`; `reasoning_effort` en low, high, xhigh o max (`medium` devuelve error).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (W4A8 uncensored) | MoE 384 expertos, 6 activos (total no disponible) | 1M nativo, 524.288 probados | MMLU 504/570, GSM8K 97/100, JailbreakBench 1/100 rechazos | MIT | Hugging Face, 412 GB |
| Stock W4A8 (canada-quant) | Igual | Igual | MMLU 501/570, GSM8K 98/100, JailbreakBench 92/100 rechazos | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214 original | Igual | Igual | no disponible en la información | MIT | Hugging Face (deepseek-ai) |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | Igual | Igual | no disponible en la información | MIT | Hugging Face |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; al ser una edición "uncensored" con 0/240 rechazos en HarmBench, es previsible que genere contenido dañino o sesgado sin filtros.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; el MMLU de 504/570 indica un rendimiento razonable pero no exento de errores.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto máximo probado es 524.288 tokens aunque el nativo sea 1M.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base y las builds intermedias también son MIT según el autor.
- Caveats para producción: el modelo requiere 4× H100 80GB como mínimo; la decodificación especulativa no cabe con contexto de 524.288; la entrada de imagen y el drafter DSpark no se probaron en esta build; los rechazos se evaluaron solo con los primeros 150 tokens; `reasoning_effort=medium` devuelve error.
- El repo tiene 0 descargas y 0 likes, y fue creado el 2026-12-23, por lo que no hay validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/AMousePad/DeepSeek-V4.1-Flash-1214-Uncensored-Hopper-W4A8
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Cuantización W4A8: https://huggingface.co/canada-quant/DeepSeek-V4.1-Flash-1214-Hopper-W4A8
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-AI: https://huggingface.co/deepseek-ai
- OpenUncensored: https://huggingface.co/OpenUncensored
- Canada Quant Labs: https://huggingface.co/canada-quant
