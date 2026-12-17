# dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP es una conversion al formato MLX de Apple del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un transformer de mezcla de expertos (MoE) de 95.000 millones de parametros totales con 7.000 millones activos por token. El autor de la conversion es dsif2012, mientras que el modelo base esta atribuido a Mistral bajo la licencia Mistral 5 Ecosystem Open-Weight License. Es una variante "uncensored", es decir, con el ajuste de rechazo reducido o eliminado respecto al modelo original.

La relevancia de esta ficha radica en que preserva sin perdida los pesos nativos MXFP4 de los expertos enrutados (512 expertos, 10 activos) y los pesos MXFP8 de las proyecciones densas, GDP, DSA y LM-head, con un tamano de repositorio de 55,7 GB. Ademas, conserva los pesos nativos de Multi-Token Prediction (MTP, profundidad 3) que permiten decodificacion especulativa nativa con el runtime oMLX, con una mejora medida de aproximadamente 1,3 a 1,4 veces en velocidad de decodificacion sobre Apple M5 Max de 128 GB.

Es un modelo exclusivamente de texto (el codificador de vision se ha omitido) orientado a inferencia en Apple Silicon mediante MLX, no a despliegue en GPU NVIDIA. El checkpoint fue creado el 17 de diciembre de 2026 y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Multi-Token Prediction (MTP, profundidad 3) y DSA |
| Parametros totales | 95B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 7B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, 512 expertos, 10 activos), MXFP8 (proyecciones densas, GDP, DSA y LM-head) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | Safetensors en formato MLX (repo de 55,7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 512 expertos enrutados y 10 activos por token, lo que da una relacion de activacion de aproximadamente 7B parametros activos sobre 95B totales. Incluye proyecciones densas, GDP (probablemente grouped-query/grouped projection), DSA (Deep Sparse Attention o similar) y una LM-head, todas ellas en precision MXFP8 nativa, mientras que los expertos enrutados se mantienen en MXFP4 nativo sin perdida. El checkpoint conserva ademas los pesos de Multi-Token Prediction (`mtp.*`, cabeza MoE+DSA de profundidad 3) que habilitan decodificacion especulativa nativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. El autor del modelo base es Mistral, y la variante "Uncensored" sugiere un ajuste posterior para reducir los rechazos, pero no se documentan los detalles de ese ajuste. La innovacion tecnica destacable de esta conversion es la preservacion sin perdida de los formatos MXFP4/MXFP8 nativos y de los pesos MTP, que el runtime estandar `mlx-lm` ignora por defecto via `sanitize()` pero que `oMLX` aprovecha para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional y causal LM (pipeline text-generation).
- Razonamiento y generacion de codigo presumiblemente, dado el tamano y la arquitectura, aunque no se documentan capacidades especificas.
- Decodificacion especulativa nativa mediante MTP de profundidad 3 (solo con runtime oMLX).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision: no soportada (el codificador de vision se ha omitido; es un modelo solo de texto).
- Modo "thinking" o etiquetas think: no disponible.
- Capacidad "uncensored": ajuste de rechazo reducido, segun el nombre del modelo.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion MXFP4/MXFP8 permiten ejecutar un modelo de 95B con 7B activos en un Mac con 128 GB de memoria unificada, a unas 64-92 tokens por segundo segun el modo.
- Decodificacion especulativa acelerada: con oMLX y los pesos MTP conservados se obtiene un 1,3-1,4x de velocidad de decodificacion sobre M5 Max, util en aplicaciones interactivas donde la latencia importa.
- Generacion de texto conversacional de larga duracion: la arquitectura MoE con 7B activos reduce el coste por token respecto a un modelo denso de 95B, adecuado para asistentes conversacionales.
- Prototipado de investigacion en modelos MoE: la preservacion sin perdida de expertos MXFP4 permite estudiar el enrutamiento y el comportamiento de los 512 expertos sin artefactos de cuantizacion adicional.
- Aplicaciones que requieren contenido sin filtros de rechazo: la variante "Uncensored" es adecuada para escenarios donde el ajuste de rechazo del modelo base es demasiado restrictivo, con las advertencias legales y eticas correspondientes.
- Evaluacion de decodificacion especulativa con MTP: los pesos `mtp.*` de profundidad 3 permiten comparar el rendimiento de la decodificacion especulativa nativa frente a la generacion autoregresiva estandar en un mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento medido es de velocidad de decodificacion en Apple M5 Max de 128 GB:

| Modo | Velocidad de decodificacion | Memoria Metal pico |
|---|---:|---:|
| Baseline (`mlx-lm`) | ~64 tok/s | ~52,2 GiB |
| MTP nativo (`oMLX`, profundidad 2) | ~90-92 tok/s | ~52,2 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 52,2 GiB de memoria Metal pico en Apple M5 Max con 128 GB, segun la medicion del autor.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M5 Max de 128 GB medido). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Cabe en consumer GPU: no en GPU NVIDIA de consumo por el formato MLX; en Apple Silicon requiere al menos 64 GB de memoria unificada para el checkpoint de ~52 GiB, recomendandose 128 GB.
- Opciones de despliegue: `mlx-lm` (estandar, ignora los pesos MTP) y `oMLX` (aprovecha los pesos MTP para decodificacion especulativa). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~64 tok/s en baseline y ~90-92 tok/s con MTP nativo (profundidad 2) en Apple M5 Max 128 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored es la alternativa directa (mismo modelo, formato distinto), y esta conversion MLX se distingue por preservar MXFP4/MXFP8 nativos y los pesos MTP. No se puede comparar rendimiento con otros modelos MoE de tamano similar (por ejemplo, Mixtral o variantes de Mistral) sin datos publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una variante "Uncensored", puede producir contenido que el modelo base rechazaria, con implicaciones legales y eticas.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de calidad publicados.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License; es necesario revisar `LICENSE.md` para confirmar las condiciones de uso comercial y las restricciones de atribucion.
- Solo texto: el codificador de vision se ha omitido, por lo que no soporta tareas multimodales.
- Formato MLX: no es directamente desplegable en GPU NVIDIA ni en runtimes estandar como vLLM o llama.cpp; requiere Apple Silicon y `mlx-lm` u `oMLX`.
- Los pesos MTP solo se aprovechan con `oMLX`; con `mlx-lm` estandar se ignoran y se pierde la aceleracion especulativa.
- El recuento de parametros (95B totales, 7B activos) no esta verificado y procede del nombre del modelo; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- El checkpoint no registra descargas ni "likes", lo que limita la evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
