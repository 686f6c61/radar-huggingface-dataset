# kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF es una cuantizacion en 4 bits del modelo Mistral 5 Nano Preview (NemoChonk), una arquitectura de mezcla de expertos (MoE) desarrollada por Mistral AI con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token. La cuantizacion la publica el usuario kingjones777 y esta optimizada especificamente para GPUs AMD integradas en plataformas Ryzen AI Max+ ("Strix Halo", gfx1151) con 128 GiB de memoria unificada.

El modelo resuelve el problema de ejecutar un MoE de ~95B en hardware de consumo AMD sin GPU dedicada de gran VRAM, reduciendo el peso a 49,70 GiB mediante una combinacion de formatos propietarios: MXFP4 para los expertos, ROCmFP4 para atencion y capas densas, Q8_0 para embeddings y cabeza de salida, y FP32 para routers y capas recurrentes. La cuantizacion conserva el 91,6 % de coincidencia en el siguiente token mas probable frente al modelo en mayor precision (divergencia KL media de 0,038 sobre 10.240 posiciones).

Es relevante ahora porque demuestra inferencia local de un modelo de casi 100B en un SoC AMD con memoria unificada, alcanzando 77-88 tok/s de generacion y 2.400-2.700 tok/s de procesamiento de prompt, apoyandose en el bloque interno de prediccion multi-token (decodificacion especulativa). Requiere un motor personalizado (Super Roc) porque emplea el tipo de tensor GGUF 101 (ROCmFP4), no soportado por lectores GGUF estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer con capas recurrentes y bloque de prediccion multi-token |
| Parametros totales | 95,2 B (98.492.739.727 segun metadatos del Hub) |
| Parametros activos | 6,7 B |
| Longitud de contexto | No disponible explicitamente; se han medido prompts de hasta 46.000 tokens |
| Tipos de cuantizacion | MXFP4 (expertos), ROCmFP4 (atencion, expertos compartidos, feed-forward), Q8_0 (embeddings y cabeza de salida), FP32 (routers y capas recurrentes); 4,33 bits por peso de media |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (con tensores ROCmFP4 tipo 101 y MXFP4); proyector de vision separado en BF16 GGUF (3,34 GB) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview (NemoChonk), una mezcla de expertos de 95,2B parametros totales con 6,7B activos por token. Incluye routers que seleccionan expertos, capas recurrentes y un bloque interno de prediccion multi-token que actua como borrador especulativo generando dos tokens por paso. Mistral publica los expertos ya en MXFP4 y el resto de capas en BF16; esta cuantizacion mantiene los expertos en MXFP4 y reduce el resto a ROCmFP4 (4 bits, un escalar por cada 32 pesos), con embeddings y cabeza de salida en 8 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal de esta publicacion es el formato ROCmFP4, disenado para GPUs AMD, y la integracion del bloque de decodificacion especulativa nativo con el motor Super Roc, que permite procesar prompts a mas de 2.400 tok/s y generar a 77-92 tok/s en un Ryzen AI Max+ 395.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento ("chat with reasoning").
- Razonamiento de multiples pasos (multi-step reasoning) orientado a tareas de codigo y prosa.
- Decodificacion especulativa nativa mediante bloque de prediccion multi-token (dos tokens por paso).
- Soporte experimental de vision: existe un proyector BF16 separado (`mmproj-nemochonk-bf16.gguf`, 3,34 GB) y una guia de instalacion para Strix Halo (vision preview).
- Procesamiento de prompts largos: se han medido entradas de 3.200 a 46.000 tokens.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") para integracion en servidores de inferencia.
- No se documenta tool calling, function calling ni capacidades de audio.

## Casos de uso

- Asistente de codigo local en un Ryzen AI Max+ 395: el modelo mantiene 6,7B parametros activos y un bloque especulativo que permite 87,8 tok/s en peticiones cortas de programacion, suficiente para autocompletado y refactorizacion interactiva en un portatil o mini-PC sin GPU dedicada.
- Analisis de repositorios con prompts largos: con ventanas de hasta 46.000 tokens y 2.400-2.700 tok/s de procesamiento de prompt, se pueden pasar ficheros completos o diffs extensos para revision de codigo.
- Chat conversacional con razonamiento en local: el modelo expone modo de razonamiento y esta orientado a dialogo; es adecuado para un asistente de escritorio que prioriza privacidad al no requerir nube.
- Prototipado de agentes con decodificacion especulativa: la generacion multi-token nativa reduce el coste por paso, util en bucles agenticos cortos con ventanas de contexto amplias.
- Vision sobre texto (preview): el proyector BF16 permite tareas de lectura de imagenes con texto (documentos, capturas) cuando se empareja con el ejecutable Super Roc adecuado.
- Servidor de inferencia experimental en red local: gracias a la etiqueta endpoints_compatible y al contenedor Super Roc, se puede exponer el modelo en un endpoint HTTP para herramientas internas.
- Evaluacion comparativa de cuantizaciones: con 4,33 bits por peso y una divergencia KL media de 0,038 frente a mayor precision, sirve como banco de pruebas para medir el impacto de cuantizaciones extremas en modelos MoE.

## Benchmarks y rendimiento

Rendimiento medido en Ryzen AI Max+ 395 (gfx1151, 128 GB, Super Roc 0.27.1, ROCm 7.2.4 / 7.13, effort `low`, temperatura 0, cache vacia, mediana de dos arranques):

| tok/s | prosa 4K | codigo 4K | prosa 32K | codigo 32K |
|---|---:|---:|---:|---:|
| Procesamiento de prompt | 2.318 | 2.456 | 2.587 | 2.533 |
| Generacion | 75,2 | 84,2 | 70,2 | 79,2 |

Otras mediciones publicadas por el autor:

| Metrica | Valor |
|---|---|
| Procesamiento de prompt en Lemonade (prompts 14K-20K, Super Roc 0.27.1) | 2.722 tok/s |
| Generacion en Lemonade (tres peticiones cortas de codigo, Super Roc 0.27.1) | 87,8 tok/s (rango 87,4-95,9) |
| Procesamiento de prompt (Super Roc 0.26.6, prompts 16K-32K, ROCm 10.2) | 2.639 tok/s |
| Generacion en Lemonade (Super Roc 0.26.6, mediana de tres peticiones) | 91,9 tok/s |
| Generacion directa en motor (greedy / sampling, Super Roc 0.26.6) | 79,5 / 79,8 tok/s |
| Procesamiento de prompt via Lemonade (14,6K-17,3K, ROCm 7.13) | 2.285 tok/s |
| Coincidencia del siguiente token vs. mayor precision | 91,6 % sobre 10.240 posiciones (KL media 0,038) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: el fichero ocupa 56,7 GB en el repositorio; la cuantizacion pesa 49,70 GiB (53,35 GB) y el proyector opcional de vision anade 3,34 GB. Se requiere un sistema con al menos ~64 GiB de memoria unificada; el autor lo ha validado en Ryzen AI Max+ 395 con 128 GiB.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151). Builds de vista previa para RDNA 3 (gfx1100/1101/1102/1103), otras RDNA 3.5 (gfx1150/1152) y RDNA 4 (gfx1200/1201) en la release "AMD Preview 1"; sin velocidades publicadas para esas chips.
- GPUs con memoria insuficiente: pueden mantener capas en memoria del sistema con menor rendimiento.
- Cabe en GPU de consumo: no en GPUs dedicadas de consumo (el modelo requiere ~50 GiB); si en plataformas integradas AMD de 128 GiB.
- Despliegue: motor Super Roc 0.26.6+ (contenedor `ghcr.io/kingjones30/superroc:0.26.6` o release Linux x86-64). No funciona con llama.cpp, Ollama, vLLM o TGI estandar porque el tipo de tensor ROCmFP4 (GGUF tipo 101) no esta soportado fuera de Super Roc.
- Latencia y throughput: prompt processing ~2.300-2.700 tok/s y generacion ~70-92 tok/s segun configuracion; con `--recipe auto`, effort `low`, temperatura 0 y cache vacia.

## Comparativa con modelos similares

| Aspecto | Este modelo | Mistral 5 Nano Preview (BF16/MXFP4 original) | Mixtral 8x7B (referencia historica) |
|---|---|---|---|
| Parametros totales | 95,2 B | 95,2 B | ~47 B |
| Parametros activos | 6,7 B | 6,7 B | ~13 B |
| Contexto | no disponible (medido hasta 46K) | no disponible | 32K |
| Precision | MXFP4 + ROCmFP4 + Q8_0 (4,33 bits/peso) | MXFP4 para expertos, BF16 resto | BF16/GGUF estandar |
| Licencia | mistral-5-ecosystem-open-weight-license | mistral-5-ecosystem-open-weight-license | Apache 2.0 |
| Hardware principal | AMD Strix Halo (memoria unificada) | GPU con ~190 GB BF16 | GPU con ~25 GB BF16 |
| Formato | GGUF con tensor tipo 101 (no estandar) | safetensors / GGUF oficial | GGUF estandar, safetensors |

No hay datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida: coincide con el siguiente token mas probable del modelo en mayor precision en el 91,6 % de las posiciones, con una divergencia KL media de 0,038; no es identica al modelo original.
- Compatibilidad restringida: depende de tensores ROCmFP4 (GGUF tipo 101), no cargables por lectores GGUF estandar (llama.cpp, Ollama, etc.). Requiere Super Roc 0.26.6 o superior.
- Hardware objetivo muy especifico (AMD Strix Halo); las builds para RDNA 3/4 son de vista previa sin metricas publicadas.
- La licencia "mistral-5-ecosystem-open-weight-license" es "other": hay que revisar el fichero LICENSE.md antes de uso comercial o despliegue en producto.
- No se documentan idiomas soportados ni sesgos conocidos.
- El modo de vision es un "preview" con proyector BF16 separado y puede no estar a la par con el modo texto.
- Riesgo de alucinacion inherente a modelos grandes, no cuantificado en la informacion disponible.
- No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) publicados, por lo que la calidad tarea a tarea no esta verificada de forma objetiva.
- El motor Super Roc y el modelo base son de autores distintos; la cuantizacion no es oficial de Mistral.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF
- Modelo base (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Super Roc (repositorio): https://github.com/kingjones30/superroc
- Release Super Roc 0.26.6: https://github.com/kingjones30/superroc/releases/tag/v0.26.6
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Guia de instalacion: https://github.com/kingjones30/superroc/blob/main/docs/INSTALL.md
- Issue de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Contenedor: ghcr.io/kingjones30/superroc:0.26.6
- Guia de vision (dentro del repo): vision/VISION.md
- Video de velocidad: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF/resolve/main/media/nemochonk-nano-95b-a7b.mp4
