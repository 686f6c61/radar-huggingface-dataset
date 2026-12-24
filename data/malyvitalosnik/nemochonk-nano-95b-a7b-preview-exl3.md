# MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3

## Resumen

NemoChonk-Nano-95B-A7B-Preview EXL3 es una cuantización no oficial de tipo Mixture of Experts (MoE) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (95B parámetros totales, unos 6,7B activos por token), publicada por el usuario MalyVitalosnik en formato EXL3/Shelf. El objetivo de esta ficha es ofrecer versiones de baja precisión (2,1 bpw y 4,6 bpw) capaces de ejecutarse en GPUs ROCm consumer/prosumer de 32 GB, algo imposible con los pesos originales de mayor precisión.

La relevancia de estas builds radica en que mantienen el formato MXFP4 original de los expertos enrutados y de la capa MTP en la versión de 4,6 bpw, mientras que la versión de 2,1 bpw permite cargar el modelo completo en una sola tarjeta de 32 GB con hasta 393 216 tokens de contexto por petición usando KV cache FP8. Ambas son únicamente de texto y omiten el codificador de visión del modelo original.

El modelo está pensado para despliegues locales sobre hardware ROCm (gfx1201, Radeon AI PRO R9700), no requiere servicio en la nube y se integra mediante el motor Shelf (fork de ExLlamaV3 orientado a modelos Mistral 5). La licencia es mistral-5-ecosystem-open-weight-license, con restricciones comerciales que deben revisarse antes de producción.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), cuantización EXL3/Shelf |
| Parámetros totales | 95B |
| Parámetros activos | ~6,7B por token |
| Longitud de contexto | 2,1 bpw: 393 216 tokens (una petición); 4,6 bpw: 524 288 tokens por petición, hasta 2 concurrentes |
| Tipos de cuantización | EXL3; decodificador a 2,13 bpw y 4,62 bpw; embeddings y output head en int8; expertos enrutados y MTP en MXFP4 en la versión 4,6 bpw |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other") |
| Formato de pesos | safetensors (EXL3/Shelf), con `meta.yaml` y `SHA256SUMS` |

Tamaños disponibles:

| Carpeta | bpw decodificador | VRAM | Contexto | Pesos (GB) |
|---|---:|---:|---:|---:|
| 2.1bpw | 2,13 | 1 x 32 GB probado | 393 216 tokens, una petición | 26,66 |
| 4.6bpw | 4,62 | 2 x 32 GB probado | 2 x 524 288 tokens | 57,73 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE con 95B parámetros totales y aproximadamente 6,7B activos por token, etiquetado en la metadata del repositorio como "mistral5" y "moe". La cuantización EXL3 reduce los pesos del decodificador a 2,13 o 4,62 bpw según la build. En la versión 4,6 bpw, los expertos enrutados y la capa MTP (multi-token prediction, usada para decodificación especulativa) se mantienen en MXFP4 original, mientras que los embeddings y la output head se almacenan en int8 en ambas builds.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, composición del corpus ni si el modelo base utilizó RLHF, DPO u otros métodos de alineación. La model card indica que estas builds son no oficiales, producidas por Shelf y no avaladas ni por Mistral ni por los autores de Shelf. El modelo base sí parece incluir un codificador de visión en su configuración (`config.json` conserva los ajustes upstream), pero estas builds lo omiten explícitamente.

## Capacidades

- Generación de texto en modo solo texto (sin visión, aunque el modelo base la contemple).
- Razonamiento y respuesta a preguntas de alta exigencia; el autor reporta un 87,3% en 166 preguntas de GPQA Diamond con la build de 4,6 bpw.
- Capacidad MoE con activación dispersa: ~6,7B parámetros activos para inferencia rápida con 95B de conocimiento total.
- Contexto largo (hasta 393K en una tarjeta o 524K por petición en dos tarjetas) con KV cache en FP8.
- Decodificación especulativa mediante la capa MTP nativa de Mistral 5 (solo en la build de 4,6 bpw).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Razonamiento científico y respuesta a preguntas tipo GPQA en local: la build de 4,6 bpw reporta 87,3% en GPQA Diamond, lo que permite usarla como evaluador o asistente experto en dominios STEM en un entorno sin salida a Internet.
- Análisis de documentos legales o contractuales de gran extensión: la ventana de 524K tokens con KV cache FP8 permite ingerir libros o expedientes completos en una única petición con dos tarjetas de 32 GB.
- Generación de código asistida en local: el modelo base es un MoE de 95B con 6,7B activos, lo que ofrece calidad de modelo grande con latencia de modelo mediano cuando se ejecuta en dos GPU.
- Chat multi-turno con contexto persistente: la build de 2,1 bpw permite atender hasta 393 216 tokens en un solo request con 29,95 GB de VRAM pico, adecuado para conversaciones de horas sobre un mismo tema.
- Despliegue offline en estaciones con GPU AMD Radeon AI PRO R9700: cubre entornos con hardware ROCm que no pueden acceder a GPUs NVIDIA ni a servicios cloud.
- Investigación de cuantización y benchmarking: ofrece dos configuraciones comparables (2,1 y 4,6 bpw) para analizar degradación de calidad frente al modelo base en Shelf.
- Prototipado de agentes de razonamiento multi-paso con MTP: la build 4,6 bpw incluye decodificación especulativa con 3 borradores, reduciendo latencia de salida en tareas encadenadas.
- Servicio interno con API HTTP compatible con OpenAI: `shelf-server` expone un servidor en loopback, útil como backend de pruebas para integraciones de IDE o pipelines internos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuración |
|---|---:|---|
| GPQA Diamond (166 preguntas) | 87,3% | Build 4,6 bpw |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni comparativas con modelos similares) en la información disponible. La model card menciona comparaciones contra el modelo original en Shelf pero los valores concretos no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - 2,1 bpw: 26,66 GB de pesos; VRAM pico medida 29,95 GB con KV cache FP8 y contexto de 393 216 tokens (4,25 GB libres en tarjeta de 32 GB).
  - 4,6 bpw: 57,73 GB de pesos; VRAM pico medida 33,54 GB y 33,51 GB por tarjeta en configuración de 2 x 32 GB con dos peticiones de 524 288 tokens.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB) con arquitectura gfx1201; probado únicamente en ROCm 7.2.4. No se han probado GPUs NVIDIA en estas builds.
- Cabe en GPU consumer/prosumer de 32 GB: sí, la build 2,1 bpw en una tarjeta; la 4,6 bpw en dos tarjetas de 32 GB.
- Opciones de despliegue: motor Shelf (commit `eecc10e745ab7da4465fd98f9ac83b0c9a5293e0`) con `shelf-server` (HTTP) o `shelf-compute` (stdio JSON lines). ExLlamaV3, TabbyAPI, Transformers, vLLM y llama.cpp no han sido probados y la model card advierte de que no se espere que carguen estos ficheros.
- Latencia y throughput: no disponible. La MTP de la build 4,6 bpw usa 3 borradores por paso (decodificación especulativa), pero no se reportan cifras de throughput.
- Requisitos adicionales: `memlock` ilimitado en los contenedores de prueba (límite de memoria 46 GB para 2,1 bpw y 60 GB para 4,6 bpw); en máquinas NUMA se recomienda el preload `mempol.so` para evitar timeouts de P2P barrier.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview EXL3 (2,1 bpw) | 95B (6,7B activos) | 393 216 tokens | GPQA Diamond 87,3% no reportado para esta build | mistral-5-ecosystem-open-weight-license | Hugging Face (MalyVitalosnik) |
| NemoChonk-Nano-95B-A7B-Preview EXL3 (4,6 bpw) | 95B (6,7B activos) | 524 288 tokens x 2 | GPQA Diamond 87,3% | mistral-5-ecosystem-open-weight-license | Hugging Face (MalyVitalosnik) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B (6,7B activos) | no disponible | referencia para las builds | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral) |

No se dispone de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Builds no oficiales: ni Mistral ni los autores de Shelf han fabricado ni respaldado estos pesos.
- Solo texto: no incluye el codificador de visión del modelo original; `config.json` conserva ajustes de visión que no se usan.
- Compatibilidad restringida: solo Shelf con el commit indicado, compilado para gfx1201 y ROCm 7.2.4; no se ha verificado en vLLM, llama.cpp, Transformers, ExLlamaV3 ni TabbyAPI.
- Pérdida de precisión: la model card reconoce "una pequeña pérdida de precisión probable" en la build de 2,1 bpw respecto al original.
- Gestión NUMA: sin el preload `mempol.so` pueden producirse timeouts de P2P barrier y ralentizaciones por el escaneo automático de memoria del kernel.
- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license` no es una licencia permisiva estándar; es obligatorio revisar los términos comerciales antes de desplegar.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación para estas builds.
- Sesgos: no disponibles.
- Soporte multilingüe no documentado: los idiomas del modelo base no se han detallado en la información proporcionada.
- Estado preliminar: el modelo tiene etiqueta "Preview" y descargas/likes nulos en el momento de redactar esta ficha; no hay historial de estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Carpeta 2.1bpw: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/main/2.1bpw
- Carpeta 4.6bpw: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/main/4.6bpw
- Índice de tamaños: https://huggingface.co/MalyVitalosnik/NemoChonk-Nano-95B-A7B-Preview-exl3/blob/main/meta.yaml
- Motor Shelf: https://github.com/kusuriya-labs/shelf
- Documentación de estadísticas de descargas de Hugging Face: https://huggingface.co/docs/hub/models-download-stats
