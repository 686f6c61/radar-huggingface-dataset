# alesha-pro/Mistral-5-Nano-95B-A7B-Uncensored-Strata

## Resumen

Mistral-5-Nano-95B-A7B-Uncensored-Strata es un paquete de inferencia publicado por el usuario alesha-pro que combina los pesos oficiales, sin modificar, de Mistral 5 Nano (95B-A7B, MoE nativo en MXFP4) con un vector de control NCV1 de 1 MB que permite activar o desactivar en tiempo de ejecución la eliminación de rechazos (abliteration). El modelo base es un Mixture of Experts de 95.000 millones de parámetros totales y 7.000 millones activos, distribuido en cuatro shards safetensors que suman unos 59 GiB.

La relevancia práctica del paquete es doble: por un lado, ofrece un despliegue "llave en mano" sobre GPUs Ampere de consumo (1 a 4 RTX 3090 sin NVLink, a través de PCIe 3.0) mediante un fork del motor Strata con kernels CUDA `sm_86` para MXFP4; por otro, mantiene los pesos upstream intactos y aplica el comportamiento sin censura como una proyección reversible en runtime, de modo que basta con omitir el flag `--cvec` para recuperar el comportamiento original sin coste adicional.

El paquete está orientado a desarrolladores que quieran ejecutar un MoE de 95B en hardware de gama consumer y a investigadores que necesiten estudiar o controlar el comportamiento de rechazo de forma reversible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; motor de inferencia Strata (`strata-nemochonk`, fork `sm_86`) |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | No disponible en la informacion proporcionada (los presets de lanzamiento usan `--ctx 8704`) |
| Tipos de cuantizacion | MXFP4 nativo en los pesos; cuantizacion adicional en runtime: `--dense-quant q6all`, `--cpu-q8` |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | Safetensors (4 shards, ~59 GiB), indice `consolidated.safetensors.index.json`, config `params.json`, tokenizer Tekken (`tekken.json`); vector de control en formato NCV1 (`.ncb`, 1,0 MB) |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts de 95B parámetros totales con 7B activos por token, publicado por Mistral AI como `mistralai/NemoChonk-Nano-95B-A7B-Preview` en revisión `734979ee6f2e51b194a223139ce58b00f7a6dde2`. Los pesos se distribuyen en formato MXFP4 nativo (4 bits de punto flotante con bloque de escala), lo que reduce el tamaño del repositorio a unos 59 GiB. Este paquete no modifica ni reentrena los pesos: cada shard copia byte a byte el original y se verifica con `SHA256SUMS`.

La capa de "uncensored" proviene de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (revisión `ebe02149e9b716be26b00563031bbeed35c69ba2`), que publica `abliteration_edit.safetensors` con direcciones de subespacio de rechazo en los bloques 8 a 35, de rango 3 y factor `s = 1.15`. alesha-pro convierte ese basis al formato NCV1 de Strata (`mistral5-nano-cvec-uncensored.ncb`, 1,0 MB) y lo calibra para `strata-nemochonk` con `--cvec-scale 0.7`. La innovación técnica principal es que la proyección se aplica en runtime sobre las activaciones, no sobre los pesos, por lo que el efecto es reversible y no altera el fichero en disco. El motor Strata incluye kernels MXFP4 nativos para `sm_86`, calentamiento de caché de prefill D2D en línea, offload asíncrono de carriles CPU con AVX2 y captura completa de CUDA Graph con TP=4 sin NVLink. No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con arquitectura MoE de 95B totales y 7B activos por token.
- Razonamiento y generación de código: el modelo base es de propósito general; no se publican evaluaciones específicas en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el tokenizer Tekken está incluido en el repositorio, pero no se listan idiomas.
- Modo "uncensored" activable y reversible mediante el vector de control NCV1 (`--cvec` con `--cvec-scale 0.7`); sin el flag, el modelo recupera el comportamiento original con logits idénticos al stock.
- Ejecución en GPUs Ampere de consumo (`sm_86`, RTX 3090) con offload a RAM y a CPU, y escalado a TP=4 sobre PCIe 3.0 sin NVLink.

## Casos de uso

- Despliegue de un MoE de 95B en hardware de gama consumer: con una sola RTX 3090 (24 GB) más offload a RAM y CPU, el preset incluido alcanza hasta 108,5 tok/s en modo stock; con cuatro RTX 3090 sin NVLink se reportan 346,3 tok/s. Es adecuado para equipos que quieran probar un modelo de 95B sin infraestructura de centro de datos.
- Investigación sobre alineación y rechazos: el vector NCV1 permite activar y desactivar la proyección de rechazo en runtime sin reescribir 59 GiB de pesos, lo que facilita estudios comparativos de comportamiento con y sin abliteration sobre el mismo checkpoint.
- Evaluación de cuantización MXFP4 en producción: el paquete permite medir latencia, throughput y calidad con pesos nativos MXFP4 y comparar con cuantizaciones adicionales (`--dense-quant q6all`, `--cpu-q8`) sobre el mismo modelo.
- Servicio de generación de texto en entornos con restricciones de presupuesto: el modelo cabe en 1 a 4 GPUs de segunda mano y el motor soporta TP=4 sobre PCIe 3.0, por lo que se puede montar un endpoint de inferencia sin interconexión NVLink.
- Experimentación con agentes y pipelines de código: al ser un modelo de propósito general con tokenizer Tekken y contexto configurable en los presets (por ejemplo, 8704 tokens), puede integrarse en flujos de generación de código y resúmenes técnicos; no obstante, no se documenta soporte explícito de tool calling.
- Reproducibilidad y auditoría: los checksums `SHA256SUMS` y la copia byte a byte de los pesos upstream permiten verificar que el comportamiento observado corresponde al modelo oficial más una proyección de 1 MB, útil en entornos que exigen trazabilidad de artefactos.

## Benchmarks y rendimiento

La información disponible incluye datos de rendimiento del motor, no de benchmarks de calidad del modelo:

| Metrica | Valor |
|---|---|
| Throughput, 1x RTX 3090 (24 GB VRAM + offload a RAM), modo stock | Hasta 108,5 tok/s |
| Throughput, 4x RTX 3090 sin NVLink (PCIe 3.0), modo stock | 346,3 tok/s |
| Rechazos en Harmful-Val | 0/64 rechazos (con vector de control activo) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan unos 59 GiB en MXFP4; con 24 GB de VRAM (1x RTX 3090) es obligatorio el offload a RAM y CPU, y con 4x RTX 3090 (96 GB) los pesos caben íntegramente en VRAM.
- GPUs recomendadas: RTX 3090 (arquitectura `sm_86`, objetivo principal del fork); el README indica compilar con `-DCMAKE_CUDA_ARCHITECTURES=89` para RTX 4090 y `120` para RTX 5090.
- Cabe en GPU consumer: sí, en 1 a 4 RTX 3090; el preset de 1 GPU requiere offload a RAM y CPU (`--placement split --split-fast --cpu-q8 --cpu-threads 24`).
- Opciones de despliegue: motor Strata (`strata-nemochonk`, fork `alesha-pro/Strata` rama `mistral5-nano-sm86`), compilado con CMake y CUDA 12.6 o superior. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: hasta 108,5 tok/s con 1x RTX 3090 y 346,3 tok/s con 4x RTX 3090 sin NVLink, en modo stock. No se reportan latencias por token ni tiempos de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Uncensored-Strata | 95B totales / 7B activos (MoE) | No disponible | Hasta 346,3 tok/s en 4x RTX 3090 (motor Strata) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (MoE) | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, modelo upstream oficial |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos (MoE) | No disponible | No disponible | No disponible | Hugging Face, publica `abliteration_edit.safetensors` |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al tratarse de un modelo con abliteration activable, el comportamiento puede diferir del modelo alineado original.
- Riesgo de alucinación: no cuantificado en la información disponible; no se publican evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: no se documentan la longitud máxima de contexto ni los idiomas soportados; los presets de lanzamiento usan `--ctx 8704`, que puede ser un valor de ejemplo y no el máximo del modelo.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License (`license: other`); es necesario revisar `LICENSE.md` antes de cualquier uso comercial. El paquete redistribuye pesos de Mistral AI y un vector derivado de un modelo de terceros, por lo que pueden aplicarse condiciones adicionales.
- El modelo "uncensored" elimina rechazos por diseño (0/64 rechazos en Harmful-Val con el vector activo); no es adecuado para despliegues públicos sin filtros de contenido adicionales.
- Dependencia de un motor no estándar: el despliegue requiere compilar el fork `alesha-pro/Strata` rama `mistral5-nano-sm86` con CUDA 12.6 o superior; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado evaluaciones independientes de calidad.
- El preset de 1 GPU depende de offload a RAM y CPU, por lo que el throughput real dependerá del ancho de banda de memoria del sistema y del número de hilos de CPU configurados.

## Enlaces

- Hugging Face: https://huggingface.co/alesha-pro/Mistral-5-Nano-95B-A7B-Uncensored-Strata
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo con abliteration: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Motor Strata (fork `mistral5-nano-sm86`): https://github.com/alesha-pro/Strata/tree/mistral5-nano-sm86
- Documentación técnica del motor: https://github.com/alesha-pro/Strata/blob/mistral5-nano-sm86/engine/src/nemochonk/SM86_FINAL.md
- Motor Strata upstream: https://github.com/d0rc/Strata
