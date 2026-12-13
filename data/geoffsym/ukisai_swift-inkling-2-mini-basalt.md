# geoffsym/ukisai_Swift-Inkling-2-Mini-basalt

## Resumen

Swift Inkling 2 Mini para Basalt es un empaquetado de cuantización del modelo ukisai/Swift-Inkling-2-Mini, un fine-tune de thinkingmachines/Inkling-2-Mini, preparado específicamente para el motor de inferencia Basalt. El autor del pack es geoffsym, y sigue la misma receta de conversión empleada en jesdga/Inkling-2-Mini-Basalt. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mixture of experts), orientado a tareas de generación de texto con entrada de imagen y contexto largo.

El pack emplea cuantizaciones nativas NVFP4 y MXFP8 en los expertos enrutados, proyecciones de atención en Q8_0 y una torre de visión en BF16, además de incluir un drafter DSpark nativo en el fichero `mtp.safetensors` para decodificación especulativa. El artefacto ocupa 18,26 GiB (19.606.374.332 bytes) y está pensado para ejecutarse con Basalt 0.6.0 o superior sobre GPUs NVIDIA Blackwell (sm_120).

Su relevancia radica en que permite servir un modelo MoE multimodal con ventana de contexto de hasta 262.144 tokens en hardware de consumo, como demuestra el benchmark del autor sobre una RTX 5060 Ti de 16 GB. La licencia Apache 2.0 facilita su uso comercial, aunque la dependencia del motor Basalt y de arquitectura Blackwell limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal image-text-to-text; fine-tune de thinkingmachines/Inkling-2-Mini |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (max-context configurado en el ejemplo de serving) |
| Tipos de cuantizacion | Expertos enrutados en NVFP4/MXFP8 nativos; proyecciones de atención en Q8_0; torre de visión en BF16; KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (NOTICE upstream retenido) |
| Formato de pesos | Pack propietario `.basalt` (no safetensors ni GGUF); incluye `mtp.safetensors` para el drafter DSpark |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE multimodal (image-text-to-text) derivado de thinkingmachines/Inkling-2-Mini mediante un fine-tune realizado por ukisai. La información disponible no detalla el número de parámetros totales ni activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica la innovación arquitectónica interna más allá de su naturaleza MoE y de la presencia de una torre de visión.

La contribución técnica de este pack concreto es la conversión a formatos cuantizados nativos para el motor Basalt: expertos enrutados en NVFP4/MXFP8, atención en Q8_0, visión en BF16 y un drafter DSpark (`mtp.safetensors`) que habilita decodificación especulativa. El benchmark del autor reporta una tasa de aceptación del drafter del 50,3 %, lo que contribuye a las 98,0 t/s de decodificación observadas. La conversión se realizó con `tools/convert/convert.py` de Basalt 0.7.3.175.g000b22f0e.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Procesamiento de contexto largo: ventana configurable de hasta 262.144 tokens.
- Decodificación especulativa nativa mediante el drafter DSpark incluido en el pack.
- Soporte de visión con modo `--vision dynamic` en el motor Basalt.
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar hasta 262.144 tokens de contexto, lo que permite ingerir informes extensos, contratos o manuales junto con sus figuras y tablas en una sola pasada.
- Atención al cliente con soporte visual: al aceptar entradas image-text-to-text, puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o fotos de productos.
- Extracción de información de facturas y formularios: combinando visión y contexto largo, resulta adecuado para pipelines de digitalización documental que requieren comprender estructura y texto.
- Asistencia en investigación sobre corpus extensos: la ventana de 256K tokens permite resumir y responder preguntas sobre colecciones de papers o informes con figuras intercaladas.
- Despliegue en estaciones de trabajo con GPU de consumo: el pack cabe en 14,10 GiB de VRAM en una RTX 5060 Ti de 16 GB, lo que habilita prototipado local de aplicaciones multimodales sin infraestructura de centro de datos.
- Generación aumentada por recuperación (RAG) multimodal: la combinación de contexto largo y visión permite inyectar múltiples fragmentos documentales con imágenes como contexto para respuestas fundamentadas.
- Servicio de inferencia de baja latencia en Blackwell: con 98,0 t/s de decodificación y 1342,7 t/s de prefill a 2.048 tokens de profundidad, es viable para aplicaciones interactivas en hardware sm_120.

## Benchmarks y rendimiento

Datos medidos por el autor sobre una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.3.175.g000b22f0e:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp8 | 2.048 | 1342,7 | 98,0 | 50,3 % | 14,10 | 14,18 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,10 GiB con contexto de 262.144 tokens, KV en FP8 y visión dinámica (medición del autor).
- RAM del sistema: 14,18 GiB en la misma configuración.
- GPU recomendadas: NVIDIA Blackwell (sm_120) por requisito del motor Basalt 0.6.0+; el benchmark se realizó en una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: sí, al menos en RTX 5060 Ti de 16 GB; no hay datos para otras GPU de consumo.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 1342,7 t/s de prefill a 2.048 tokens de profundidad y 98,0 t/s de decodificación en la configuración medida.
- Comando de ejemplo: `basalt-inference serve ukisai_Swift-Inkling-2-Mini-NVFP4-MX8.basalt --alias swift-inkling-2-mini-nvfp4-mx8-256k --max-context 262144 --kv fp8 --vision dynamic --vram-reserve-mib 1024`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| geoffsym/ukisai_Swift-Inkling-2-Mini-basalt (este) | no disponible | 262.144 | Apache 2.0 | `.basalt` | Requiere Basalt 0.6.0+ y NVIDIA Blackwell |
| ukisai/Swift-Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | no disponible | Modelo original sin cuantizar; fine-tune de Inkling-2-Mini |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Apache 2.0 | no disponible | Modelo upstream original |
| jesdga/Inkling-2-Mini-Basalt | no disponible | no disponible | no disponible | `.basalt` | Misma receta de conversión sobre el modelo upstream |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Dependencia de hardware: requiere NVIDIA Blackwell (sm_120) y Basalt 0.6.0 o superior; no funciona en GPUs anteriores ni en otros motores de inferencia.
- Formato propietario: el pack `.basalt` no es compatible con safetensors, GGUF ni herramientas estándar del ecosistema Hugging Face.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe ni evaluar su calidad.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un modelo generativo, persiste el riesgo habitual, especialmente en tareas de extracción documental.
- Sin benchmarks de calidad publicados: solo se reportan métricas de rendimiento del motor, no de exactitud en tareas.
- Uso comercial: permitido por Apache 2.0, pero sujeto a las condiciones del modelo upstream y del motor Basalt.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Fecha de creación futura (2026-12-13) en los metadatos de Hugging Face; conviene verificar la integridad del artefacto mediante el SHA-256 indicado.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/ukisai_Swift-Inkling-2-Mini-basalt
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Inkling 2 Mini: https://github.com/jesdga95/basalt/blob/main/docs/models/inkling2.md
