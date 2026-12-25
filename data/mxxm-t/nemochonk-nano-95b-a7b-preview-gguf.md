# mxxm-t/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral, publicado en su version Preview el 17 de diciembre de 2026. Con 98.492.739.727 parametros totales y aproximadamente 7.000 millones de parametros activos por token (segun indica el sufijo A7B), esta disenado para ofrecer un equilibrio entre capacidad de razonamiento y eficiencia computacional en inferencia. Soporta entrada de imagen y texto (pipeline `image-text-to-text`), lo que lo convierte en un modelo multimodal dentro de la familia Mistral 5 Nano.

Esta ficha corresponde a la conversion a GGUF realizada por el usuario mxxm-t, que preserva los pesos en su formato original sin recuantizar: los expertos enrutados mantienen sus valores MXFP4 de 4 bits del checkpoint, mientras que el resto de matrices conservan BF16. El repositorio incluye ademas un codificador de vision en un archivo `mmproj` separado (BF16, 3,14 GiB) y el bloque MTP (multi-token prediction) embebido en el archivo GGUF principal.

La relevancia practica de esta publicacion reside en que permite ejecutar un modelo MoE de casi 100.000 millones de parametros en hardware de consumo o en GPU AMD mediante el runtime `llmx`, con un peso de 55,8 GiB y una ventana de contexto completa de 1.048.576 tokens (1M). Es un modelo base para desarrollo e investigacion, ya que la model card original no detalla datos de entrenamiento, benchmarks ni composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con bloque MTP; codificador de vision separado |
| Parametros totales | 98.492.739.727 (~98,5B) |
| Parametros activos | ~7B (segun el sufijo A7B del nombre; cifra exacta no disponible) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) + BF16 (resto de matrices); F32 en router, convoluciones cortas, proyeccion del indexador y vectores |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (license_name: mistral-5-ecosystem-open-weight-license) |
| Formato de pesos | GGUF (principal + mmproj para vision) |

Tamanos de los archivos del repositorio:

| Archivo | Tamano | Descripcion |
|---|---|---|
| `NemoChonk-Nano-95B-A7B-Preview-MXFP4_BF16.gguf` | 55,8 GiB | Modelo de texto con bloque MTP |
| `mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf` | 3,14 GiB | Codificador de vision en BF16 |
| `SHA256SUMS` | 304 bytes | Checksums de los GGUF y la licencia |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con enrutamiento por token, bloques MTP (multi-token prediction) integrados en el propio archivo de pesos y un codificador de vision independiente para tareas de imagen-texto. La model card del repositorio GGUF no describe la arquitectura interior mas alla de lo que se deduce del proceso de conversion: hay expertos enrutados almacenados en MXFP4, matrices BF16, un router, convoluciones cortas, una proyeccion de indexador y vectores en F32, ademas de "stream weights" y "decay rates" que llmx computa en aritmetica de 64 bits y redondea a F32.

No hay informacion publicada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF/DPO u otras tecnicas de alineacion, ni sobre innovaciones como decodificacion especulativa o atencion lineal. La conversion GGUF no modifica ningun peso: no se ha reentrenado ni afinado nada, y los valores se compararon contra el checkpoint original sin diferencias. Se excluyeron las tablas `qscale_weight` del checkpoint (usadas por el servidor de Mistral para redondear algunas matrices a 8 bits), de modo que llmx ejecuta esas matrices sin redondeo.

## Capacidades

- Generacion de texto y conversacion (tags `conversational`, pipeline `image-text-to-text`).
- Entrada multimodal imagen-texto (codificador de vision en `mmproj`; no obstante, llmx no lo usa todavia con este modelo).
- Razonamiento y generacion de codigo: no hay benchmarks publicados que lo confirmen, pero el sufijo "Nano" y la familia Mistral 5 indican un uso generalista de asistencia.
- Multi-token prediction (bloque MTP) integrado en el archivo de pesos.
- Soporte de contexto muy largo: hasta 1.048.576 tokens (1M), aunque llmx limita por defecto a 32k tokens si se usa `--kv-tokens` o reserva espacio para el contexto completo.
- Compatibilidad con API compatible con OpenAI mediante `llmx serve`.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.

## Casos de uso

- **Analisis de documentos muy extensos**: con 1M de tokens de contexto, el modelo puede ingerir libros tecnicos completos, contratos o expedientes y responder preguntas sobre ellos sin fragmentar; util para busqueda semantica y resumen.
- **Asistente de codigo en CI/CD**: integrado via `llmx serve` con API OpenAI-compatible, puede recibir diffs y ejecutar revisiones de codigo multiplenguaje en pipelines automatizados.
- **Generacion multimodal offline**: al disponer de codificador de vision separado (aunque llmx aun no lo use), permite experimentar con tareas de descripcion de imagenes y VQA en entornos locales sin depender de la nube.
- **Investigacion sobre modelos MoE en GPU AMD**: gracias a la ejecucion con ROCm en cuatro MI50 32 GB, sirve como banco de pruebas para estudiar el rendimiento de MoE en hardware no NVIDIA.
- **Chat conversacional con contexto largo**: para atencion al cliente o soporte tecnico con historiales largos (hasta 32k tokens en llmx por defecto, 1M en teoria) donde la ventana extendida evita perder informacion.
- **Extraccion estructurada de informacion**: con pipeline `image-text-to-text`, puede extraer campos de documentos escaneados y formularios cuando el codificador de vision este soportado.
- **Prototipado de sistemas de agentes**: como base para construir agentes multi-paso que necesiten contexto amplio y generacion rapida de respuestas (40 tok/s en MI50).
- **Evaluacion comparativa de cuantizaciones MXFP4**: al preservar los pesos originales sin re-cuantizar, permite medir el impacto real de MXFP4 frente a BF16 con el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni otros).

Datos de rendimiento de la conversion GGUF (llmx en ROCm, cuatro AMD MI50 32 GB, division por capas, precision por defecto, una peticion, decodificacion greedy, mediana de tres rondas):

| Prompt | Lectura del prompt | Escritura de la respuesta |
|---|---:|---:|
| 512 tokens | 861 tok/s | 40,3 tok/s (128 tokens) |
| 1983 tokens | 1025 tok/s | 40,4 tok/s (256 tokens) |

Precision de la conversion: llmx en CPU (F32) frente a una implementacion PyTorch de referencia coincide en el token mas probable en 709 de 709 posiciones; la log-loss media difiere como maximo en 3,3e-07 (umbral permitido 0,02).

## Requisitos de hardware

- **VRAM estimada**: los pesos ocupan 55,8 GiB (o 55,8 GiB de memoria sistema en CPU). El contexto anade aproximadamente 8 KiB por token; con `--kv-tokens 32k` se reservan unos 0,25 GiB extra, y sin esa opcion se reservan unos 8 GiB para el contexto completo de 1.048.576 tokens.
- **GPU recomendadas**: probado en cuatro AMD MI50 de 32 GB con ROCm. No hay datos de NVIDIA publicados en la model card, pero el modelo usa llmx, que soporta CPU, Vulkan y ROCm (no Metal ni CUDA segun la informacion disponible).
- **Consumer GPU**: no cabe en una GPU de consumo individual (24 GiB o similar) por los 55,8 GiB de pesos; requeriria al menos dos GPU de 32 GB o una workstation con 64 GB+ de VRAM, o bien ejecucion en CPU con 56 GB+ de RAM.
- **Opciones de despliegue**: `llmx` (runtime propio del autor de la conversion), con comandos `llmx pull`, `llmx generate`, `llmx chat` y `llmx serve` (API OpenAI-compatible en `http://127.0.0.1:8080/v1`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- **Latencia y throughput estimados**: 861-1025 tok/s de lectura de prompt y ~40 tok/s de generacion en cuatro MI50 (ROCm). En CPU no hay cifras de rendimiento publicadas.
- **Requisito software**: necesita una build nightly de llmx posterior al 2026-12-24 (commit `e0b9b4593`); la version 0.3.0 no ejecuta el modelo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria ni benchmarks que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- **Version Preview**: es un modelo prefinal (Preview) liberado el 2026-12-17; puede cambiar o ser reemplazado por versiones estables.
- **Licencia restrictiva**: la Mistral 5 Ecosystem Open Weight License, etiquetada como `other`, no es una licencia open source estandar; revisar sus terminos antes de uso comercial.
- **Soporte experimental en llmx**: requiere nightly build, no la version estable 0.3.0. No hay soporte de CUDA, Metal ni Vulkan documentado en la informacion proporcionada.
- **Vision no operativa**: aunque se distribuye el `mmproj` BF16, llmx aun no lo usa con este modelo, por lo que las capacidades de imagen no estan disponibles en la practica.
- **Contexto**: el modelo declara 1M tokens, pero en la practica llmx limita a 32k en los ejemplos y el contexto completo consume ~8 GiB adicionales de memoria.
- **Idiomas y sesgos**: no hay informacion publicada sobre idiomas soportados ni sesgos conocidos.
- **Riesgo de alucinacion**: sin datos de benchmarks ni evaluations de seguridad en la informacion proporcionada; debe asumirse el riesgo habitual de los modelos de lenguaje sin alineacion documentada.
- **No afiliado a Mistral**: este repositorio es una conversion comunitaria, no esta hecho ni respaldado por Mistral.
- **Estado de la conversion**: los valores fueron verificados contra el checkpoint sin diferencias, pero la opcion `--base-model` del convertidor aun no esta en la rama principal de llmx.

## Enlaces

- Hugging Face (conversion GGUF): https://huggingface.co/mxxm-t/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime llmx: https://github.com/mxxm-t/llmx
- Release nightly de llmx: https://github.com/mxxm-t/llmx/releases/tag/nightly
- Script de conversion: https://github.com/mxxm-t/llmx/blob/main/tools/nemochonk_convert.py
