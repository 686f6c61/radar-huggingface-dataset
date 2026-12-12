# loom-fun-staging/bartowski-Ornith-1.5-122B-loom

## Resumen

Ornith-1.5-122B es un modelo de lenguaje multimodal (image-text-to-text) de 122.000 millones de parámetros, distribuido originalmente en formato GGUF por bartowski a partir del checkpoint oficial de Ornith-1.5-122B. Este paquete concreto, publicado por `loom-fun-staging`, no contiene pesos nuevos: es un empaquetado `.loom` (programas `.loom` más un `model.json`) del GGUF `Ornith-1.5-122B-Q4_K_M` sin modificar, pensado para ejecutarse con el runtime Loom sobre GPUs AMD.

La relevancia del artefacto es de infraestructura más que de modelado: demuestra cómo servir un modelo de 122B cuantizado a Q4_K_M en hardware AMD de consumo profesional (Ryzen AI Max+ 395 "Strix Halo", gfx1151, y Radeon AI PRO R9700, gfx1201, 32 GB) con decodificación especulativa DFlash y un backend ROCm propio. Según la model card, Loom alcanza 27,9 tok/s de decodificación en contexto corto frente a 10,2 tok/s de llama.cpp ROCm en el mismo GGUF y el mismo equipo, es decir, un +174 %.

El modelo base es un transformer multimodal con ventana de contexto gestionada hasta 65.536 tokens en la configuración de servidor documentada, licencia MIT y etiquetas que indican soporte de visión y de modo de razonamiento opcional (etiquetas think). No se dispone de información sobre el desarrollador original del modelo Ornith ni de detalles de su entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 122.000 millones (122B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en la configuración de servidor documentada (`-c 65536`); máximo nativo no disponible |
| Tipos de cuantización | Q4_K_M (GGUF empaquetado); otras cuantizaciones del base no detalladas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M, shards `-00001-of-00002` y `-00002-of-00002`), empaquetado como programa `.loom` + `model.json` |
| Pipeline | image-text-to-text |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | Loom (`hrx-loom[hf]==0.3.0`) |
| Decodificación especulativa | DFlash, con modelo draft `kaivoss/Ornith-1.5-122B-DFlash2-GGUF` (Q4_K_M) |
| Cabezas MTP | Presentes en el GGUF (expertos NextN q4_0), no soportadas aún por Loom |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo Ornith-1.5-122B en la documentación proporcionada: ni composición de capas, ni tipo de atención, ni si emplea mezcla de expertos. Lo que sí se deduce del artefacto es que se trata de un modelo multimodal con entrada de imagen y texto (pipeline `image-text-to-text`), con soporte de plantilla de chat que incluye un modo de razonamiento opcional controlable mediante `chat_template_kwargs.enable_thinking`, y con cabezas de predicción multi-token (MTP, expertos NextN en q4_0) presentes en el checkpoint aunque no explotadas por el runtime Loom.

El paquete no modifica los pesos: aplica el GGUF Q4_K_M de bartowski tal cual. La innovación técnica relevante está en el runtime: Loom sirve el modelo con decodificación especulativa DFlash (modelo draft de 122B-DFlash2 en Q4_K_M, profundidad de borrador 1 frente a `--spec-draft-n-max 15` en llama.cpp), con un 85 % de tokens borrador aceptados según la medición de la model card, y con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) más espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). No hay datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat compatible con la API de OpenAI (`/v1/chat/completions`).
- Entrada de imagen junto a texto (image-text-to-text): descripción, respuesta a preguntas visuales y tareas que combinen imagen y contexto textual.
- Modo de razonamiento opcional, activable o desactivable por petición mediante `enable_thinking` (etiquetas think en la plantilla).
- Contexto largo de hasta 65.536 tokens en la configuración de servidor documentada, útil para documentos extensos o historiales largos.
- Decodificación especulativa integrada en el runtime, con aceptación de borradores del 85 % medida en Strix Halo.
- Servicio concurrente: la configuración de 4 streams agrega 54,5 tok/s de decodificación en Strix Halo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo thinking es el único indicio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional autoalojado con contexto largo: desplegado con `loom-serve` en una Strix Halo o R9700, el modelo mantiene conversaciones multi-turno de hasta 65k tokens con 25,8 tok/s de decodificación tras un contexto de 2k, suficiente para atención al cliente con historial extenso sin salir del hardware local.
- Análisis de documentos e imágenes en local: al ser image-text-to-text, permite extraer información de capturas, diagramas o documentos escaneados combinados con instrucciones textuales, con prefill de 955 tok/s en documentos de 8k tokens.
- Procesamiento por lotes de prompts largos: el prefill de 773 a 955 tok/s en documentos de 8k a 32k tokens hace viable clasificar, resumir o extraer datos de lotes de documentos en una sola GPU de 32 GB.
- Servicio interno para equipos de desarrollo: la API compatible con OpenAI permite apuntar clientes existentes (SDK de OpenAI, LangChain, etc.) a `http://127.0.0.1:8080/v1` sin cambios de código, con licencia MIT para uso comercial interno.
- Prototipado de aplicaciones multimodales en hardware AMD: el paquete `.loom` se instala con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`, lo que permite validar flujos de visión y lenguaje en GPUs Radeon sin depender de CUDA.
- Evaluación comparativa de runtimes: el mismo GGUF y el mismo modelo draft DFlash permiten medir Loom frente a llama.cpp ROCm y Vulkan con prompts idénticos, útil para decidir el stack de inferencia en un despliegue AMD.
- Chat con razonamiento controlado: desactivando `enable_thinking` se obtienen respuestas directas de baja latencia; activándolo, se habilita el modo de razonamiento para tareas que lo requieran, todo en el mismo servidor.

## Benchmarks y rendimiento

Resultados publicados en la model card para Strix Halo (gfx1151), GGUF Q4_K_M, decodificación especulativa DFlash en las filas de 1 stream. Medianas de 3 sesiones (2 en el caso de 4 streams).

| Métrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 10,2 | 27,9 | +174 % | 34,9 | 80 % | 6,0 |
| Decode tok/s, contexto 2k | 10,1 | 25,8 | +156 % | 34,7 | 74 % | 5,8 |
| Decode tok/s, contexto 32k | 9,3 | 19,0 | +104 % | 31,0 | 61 % | 5,8 |
| Prefill tok/s, documento 1k | 398,5 | 793,8 | +99 % | 2568,4 | 31 % | 289,8 |
| Prefill tok/s, documento 2k | 420,0 | 910,0 | +117 % | 2539,1 | 36 % | 315,3 |
| Prefill tok/s, documento 8k | 426,3 | 955,3 | +124 % | 2376,6 | 40 % | 329,0 |
| Prefill tok/s, documento 16k | 400,4 | 869,2 | +117 % | 2189,7 | 40 % | 309,1 |
| Prefill tok/s, documento 32k | 355,9 | 773,4 | +117 % | 1892,2 | 41 % | 278,9 |
| 4 streams, decode agregado tok/s | 47,9 | 54,5 | +14 % | 110,9 | 49 % | 45,6 |
| Tokens borrador aceptados (especulativa) | — | 85 % | — | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores miden rendimiento del runtime, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada: el checkpoint es Q4_K_M de 122B, empaquetado en dos shards; la configuración de servidor documentada usa `-c 65536` y pool de memoria fijo. La cifra exacta de VRAM no se indica en la model card; debe consultarse en el `model.json` del paquete.
- GPUs objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- GPU de consumo: no se documenta soporte para GPUs de consumo tipo Radeon RX o NVIDIA GeForce; el paquete está generado específicamente para los dos aceleradores AMD citados.
- Despliegue: runtime Loom mediante `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el paquete y `loom-serve` para servir la API compatible con OpenAI en el puerto 8080. Alternativa medida: llama.cpp ROCm (`llamacpp-rocm/b1374`) y llama.cpp Vulkan (`llamacpp-vulkan/b12211`) con el mismo GGUF.
- Modelo draft para decodificación especulativa: `kaivoss/Ornith-1.5-122B-DFlash2-GGUF` (Q4_K_M), cargado junto al modelo principal en las filas de 1 stream.
- Throughput medido: 27,9 tok/s de decode en contexto corto y 955 tok/s de prefill en documentos de 8k en Strix Halo con Loom; 54,5 tok/s agregados con 4 streams.
- Latencia: no se publican cifras de latencia por token (TTFT) en la información disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (122B multimodales) en la documentación proporcionada. La comparativa disponible es de motores de inferencia sobre el mismo modelo y hardware:

| Motor | Decode corto (tok/s) | Decode 32k (tok/s) | Prefill 8k (tok/s) | 4 streams (tok/s) | Especulativa |
|---|---|---|---|---|---|
| Loom 0.3.0 | 27,9 | 19,0 | 955,3 | 54,5 | DFlash, profundidad 1, 85 % aceptación |
| llama.cpp ROCm b1374 | 10,2 | 9,3 | 426,3 | 47,9 | DFlash, `--spec-draft-n-max 15` |
| llama.cpp Vulkan b12211 | 6,0 | 5,8 | 329,0 | 45,6 | DFlash, `--spec-draft-n-max 15` |

Comparativa de modelos alternativos: no disponible.

## Limitaciones y advertencias

- El paquete es un empaquetado de inferencia, no un modelo nuevo: cualquier limitación de calidad, sesgo o alucinación del Ornith-1.5-122B original se hereda sin cambios.
- No hay información sobre sesgos conocidos, datos de entrenamiento ni evaluación de seguridad del modelo base en la documentación proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para este checkpoint.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento aceptable fuera de los idiomas con los que se entrenó el modelo original.
- El contexto máximo está documentado como 65.536 tokens en la configuración de servidor; no se confirma un máximo nativo superior ni el comportamiento más allá de esa ventana.
- Las cabezas MTP presentes en el GGUF no están soportadas por Loom, por lo que parte del potencial de decodificación especulativa del checkpoint queda sin explotar.
- El soporte de hardware está limitado a Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no se documenta funcionamiento en otras GPUs AMD, NVIDIA o CPU.
- Las cifras de rendimiento proceden de runners de AMD DevLab y sesiones distintas para llama.cpp (2026-11-13) y Loom (2026-12-01); los runners difieren entre sesiones y llama.cpp no se volvió a medir para este paquete, por lo que los márgenes deben tomarse con cautela.
- La licencia MIT del paquete no sustituye a la licencia del modelo base: debe verificarse la del checkpoint Ornith-1.5-122B original antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el espacio `loom-fun-staging` sugiere un estado de preproducción: no se recomienda para entornos de producción sin validación propia.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun-staging/bartowski-Ornith-1.5-122B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Ornith-1.5-122B-GGUF
- Modelo draft DFlash: https://huggingface.co/kaivoss/Ornith-1.5-122B-DFlash2-GGUF
- Runtime Loom: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de referencia llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43392400146/job/131775276661
- Ejecución de referencia Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46577590987
