# batschu/Qwen4-35B-A3B-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-Basalt es un paquete de pesos preconvertidos del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetado por el usuario batschu en el formato propietario `.basalt` del motor de inferencia Basalt. Se trata de una conversión del checkpoint FP8 oficial a un formato mixto que combina expertos enrutados en NVFP4, pesos densos en Q6_K/Q8_0 y un drafter MTP en Q2_0, pensado para ejecutarse íntegramente en GPU Blackwell de consumo con 24 GB de VRAM.

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. Incorpora decodificación especulativa mediante un módulo MTP (multi-token prediction) integrado, visión dinámica y una ventana de contexto verificada de hasta 989.000 tokens.

La relevancia de este paquete es de ingeniería de despliegue: demuestra que un MoE de 35B puede residir al 100 % en una RTX 5090 Laptop de 24 GB gracias a que más de la mitad del archivo (la tabla PLE de n-gramas de 10 millones de filas) se lee por streaming desde NVMe en lugar de cargarse en VRAM. El autor reporta 304 tok/s de decodificación media y 557 tok/s agregados con ocho flujos concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP (multi-token prediction) y encoder de visión |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens configurados; 989K verificados en needle-in-a-haystack |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q6_K/Q8_0 (densos), Q8_0 (tabla PLE), Q2_0 (drafter MTP y encoder de visión) |
| Idiomas soportados | no disponible (la model card no detalla idiomas; se midió prosa en alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (42,26 GiB / 45,37 GB), convertible desde safetensors FP8 |
| Expertos enrutados | 10.240 (16,88 GiB en NVFP4) |
| Slots KV | 8 slots elásticos preparados para 1M de contexto, KV en int8 |
| VRAM en inferencia | 22,15 GiB residentes en RTX 5090 Laptop (1.928 MiB libres) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con enrutamiento disperso: 35B parámetros totales de los que solo ~3B se activan por token, lo que reduce el coste computacional por paso a costa de un mayor footprint de memoria. El paquete Basalt conserva 10.240 expertos enrutados en NVFP4 y mantiene los pesos densos en Q6_K/Q8_0, además de un drafter MTP cuantizado a Q2_0 que habilita decodificación especulativa nativa dentro del motor.

La innovación de despliegue es la tabla PLE (Per-Layer n-gram Embedding) de 10 millones de filas en Q8_0, que constituye más de la mitad del archivo y se sirve por streaming desde NVMe sin ocupar VRAM. El motor Basalt usa CUDA graphs con "zero-doorbell" para minimizar la latencia de lanzamiento de kernels, y la visión opera en modo dinámico: el encoder toma prestados slots de caché solo durante la codificación y no retiene VRAM de forma permanente. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens procesados ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modos de razonamiento conmutables (`none`, `low`, `high`) y separación limpia del campo `reasoning_content`.
- Generación de código y JSON estructurado, con decodificación medida de 342 tok/s en Python y 326 tok/s en JSON.
- Tool calling nativo con encoder `qwen4`: el autor reporta 0 llamadas espurias y argumentos JSON exactos en 339 ms.
- Capacidades de agente y razonamiento multi-paso, apoyadas por el contexto de hasta 1M de tokens.
- Visión imagen-texto con modo dinámico (355 ms medidos, sin retención permanente de VRAM).
- Decodificación especulativa MTP integrada para acelerar la generación.
- Capacidades multilingües: la model card solo documenta mediciones en prosa alemana (245 tok/s); el resto de idiomas no está detallado.

## Casos de uso

- Análisis de documentos extensos: con 989K tokens de contexto verificados, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada, manteniendo 89 tok/s de decodificación incluso a máxima longitud.
- Asistencia de código en local: los 342 tok/s en Python y el soporte de tool calling permiten integrarlo en editores o pipelines de CI/CD para generación y revisión de código sin salir de una GPU de consumo.
- Agentes autónomos multi-paso: el contexto de 1M tokens y el tool calling con argumentos JSON exactos lo hacen adecuado para agentes que encadenan decenas de llamadas a herramientas conservando el historial completo.
- Procesamiento de imágenes en flujos documentales: el modo de visión dinámica permite alternar entre texto e imagen sin reservar VRAM permanentemente, útil para OCR, descripción de capturas o extracción de datos de formularios.
- Servicio concurrente de bajo coste: con 8 flujos simultáneos y 557 tok/s agregados en una única RTX 5090 Laptop, puede atender un pequeño equipo de desarrollo o un prototipo de producto.
- Razonamiento con presupuesto ajustable: los modos `none`/`low`/`high` permiten degradar la profundidad de razonamiento según la latencia objetivo en tareas de clasificación, extracción o resumen.
- Despliegue en hardware de consumo: al caber en 24 GB de VRAM, sirve para prototipado e investigación local sin depender de clústeres.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5090 Laptop (24 GB, ~153 W, Olares One):

| Carga de trabajo | Resultado | Notas |
|---|---|---|
| Decodificación media (3 prompts, t=1.0) | 304,3 tok/s | 342,1 Python · 325,8 JSON · 245,0 prosa alemana |
| Pico de decodificación en Python | 346,0 tok/s | acc=80 %, dl=2.5 |
| Modos de razonamiento (none/low/high) | 335 / 329 / 321 tok/s | Separación limpia de `reasoning_content` |
| Needle-in-a-haystack 63K | PASS · 8.169 tok/s prefill | 7,81 s TTFT · 243,5 tok/s decode |
| Needle-in-a-haystack 257K | PASS · 7.492 tok/s prefill | 34,8 s TTFT · 191,7 tok/s decode · 99,8 % cache hit |
| Needle-in-a-haystack 515K | PASS · 6.444 tok/s prefill | 81,6 s TTFT · 144,4 tok/s decode · 97,8 % cache hit |
| Needle-in-a-haystack 989K | PASS · 5.057 tok/s prefill | 198,9 s TTFT · 89,0 tok/s decode · 85,8 % cache hit · 68 °C |
| Concurrencia 8 flujos | 557,3 tok/s agregados | 69,7 tok/s por flujo a 153 W / 59 °C |
| Visión dinámica | PASS · 355 ms | Sin retención permanente de VRAM |
| Tool calling (encoder `qwen4`) | PASS · 0 llamadas espurias | Argumentos JSON exactos en 339 ms |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 22,15 GiB residentes en el escenario medido (RTX 5090 Laptop, 24 GB), con 1.928 MiB libres. Requiere GPU Blackwell (`sm_120`).
- El paquete completo ocupa 42,26 GiB en disco, pero más de la mitad (tabla PLE) se lee por streaming desde NVMe, por lo que se recomienda SSD NVMe rápido.
- GPU recomendadas: RTX 5090 (escritorio o portátil) como objetivo principal; cualquier GPU Blackwell con al menos 24 GB. No se documenta soporte para A100, H100 ni generaciones anteriores.
- No cabe en GPUs de consumo con menos de 24 GB ni en arquitecturas no Blackwell.
- Despliegue mediante el motor Basalt (`basalt serve`), con flags `--vision dynamic`, `--kv int8`, `--max-running 8`, `--resident-experts` y `--conversation-cache-mib 16384`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 304 tok/s de decodificación media, 557 tok/s agregados con 8 flujos, prefill de hasta 8.169 tok/s en contextos cortos y 5.057 tok/s a 989K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Basalt | 35B totales / ~3B activos | 1M (989K verificados) | Apache 2.0 | Basalt, GPU Blackwell 24 GB |
| Qwen4-35B-A3B (FP8 oficial) | 35B totales / ~3B activos | no disponible en esta ficha | Apache 2.0 | Motores estándar, mayor VRAM |
| Qwen4-35B-A3B (base BF16) | 35B totales / ~3B activos | no disponible en esta ficha | Apache 2.0 | Requiere ~70 GB, no cabe en consumo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Paquete de conversión de terceros: no es un modelo oficial de Qwen; la calidad de la cuantización NVFP4/Q2_0 del drafter y del encoder de visión no está validada de forma independiente.
- Dependencia total del motor Basalt y del formato `.basalt`: no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración en stacks existentes.
- Requiere GPU Blackwell (`sm_120`) y al menos 24 GB de VRAM; no funciona en generaciones anteriores ni en GPUs de menor capacidad.
- El rendimiento depende críticamente de la velocidad del NVMe por el streaming de la tabla PLE; un disco lento degradará el throughput.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la model card.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no detallados; solo hay mediciones en inglés y alemán.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del motor Basalt por separado.
- Los benchmarks son mediciones del autor en un único dispositivo (RTX 5090 Laptop, ~153 W); no han sido replicados de forma independiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/batschu/Qwen4-35B-A3B-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Guía y benchmarks del autor: https://batschu.com/recipes/qwen4-35b-a3b-rtx5090m/
- Configuraciones y scripts de producción: https://github.com/batschu/Qwen4-35B-A3B-RTX5090M-Basalt
