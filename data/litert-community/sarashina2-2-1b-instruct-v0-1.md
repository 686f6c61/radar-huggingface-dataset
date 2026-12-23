# litert-community/sarashina2.2-1b-instruct-v0.1

## Resumen

`sarashina2.2-1b-instruct-v0.1` en formato LiteRT-LM es una conversión del modelo japonés de SB Intuitions (`sbintuitions/sarashina2.2-1b-instruct-v0.1`) realizada por la comunidad `litert-community`, empaquetada en archivos `.litertlm` para ejecutarse en dispositivos locales (móviles, portátiles, equipos de sobremesa) mediante el runtime LiteRT-LM de Google AI Edge. El objetivo es ofrecer chat en japonés sin conexión a red, con latencias de decodificación de decenas de tokens por segundo en GPU móvil.

El modelo base es un transformer denso de tipo Llama con 24 capas, dimensión oculta 1792, atención GQA con proporción 16:8 y vocabulario de 102 400 tokens sin pesos atados (untied). Es un modelo de chat generalista sin canal de razonamiento (no emplea etiquetas think). Se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integración en aplicaciones de borde.

La relevancia actual radica en que demuestra que un modelo de 1 000 millones de parámetros puede cuantizarse a int8 (1 506 MB) o int4 (906 MB) manteniendo la precisión del bf16 original en tareas de sentido común en japonés (JCommonsenseQA: 76/100 en int8 frente a 75/100 en bf16), y ejecutarse íntegramente en un smartphone con delegación completa de operadores a GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama (24 capas, hidden 1792, GQA 16:8, vocabulario 102 400 untied) |
| Parametros totales | 1 000 millones (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4 096 tokens (límite de KV cache declarado en el bundle); problemas conocidos con prompts superiores a ~2 048 tokens en GPU con configuración por defecto |
| Tipos de cuantizacion | int8 dynamic (capas lineales + embeddings) y int4 blockwise-32 + OCTAV (capas lineales) con embeddings int8 |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base en Hugging Face usa safetensors |

Tamaños de archivo:

| Archivo | Cuantizacion | Tamano |
|---|---|---|
| `sarashina2.2-1b-instruct-v0.1_int8.litertlm` | int8 dynamic | 1 506 MB |
| `sarashina2.2-1b-instruct-v0.1_int4.litertlm` | int4 blockwise-32 + OCTAV | 906 MB |

## Arquitectura y entrenamiento

El modelo base `sarashina2.2-1b-instruct-v0.1` es un transformer denso de arquitectura Llama con 24 capas, dimensión oculta 1792, atención con query grouping (GQA) en proporción 16:8 y un vocabulario de 102 400 tokens con embeddings y cabeza de salida no atados. Fue preentrenado y ajustado por instrucciones por SB Intuitions específicamente para japonés. No dispone de canal de razonamiento ni de modo de pensamiento extendido; es un modelo de chat generalista.

La conversión a LiteRT-LM la realiza `litert-community` mediante `litert-torch` (commit `bf0d0e8` para la versión int4). Los bundles incorporan la plantilla de chat oficial del modelo (`<|user|>…</s><|assistant|>…</s>`, con `<|system|>…</s>` para el mensaje de sistema) como plantilla estructurada, declaran el token de parada `</s>` (id 2) y limitan la KV cache a 4 096 tokens. El prefill se expone en 11 firmas de tamaño (de 1 a 1 024 tokens). En GPU móvil, todos los grafos (prefill y decode) se delegan íntegramente a LITERT_CL, sin retorno a XNNPack.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno en japonés e inglés (se verificaron 3 turnos en japonés sin respuestas vacías ni fugas de tokens especiales).
- Razonamiento básico y sentido común en japonés (JCommonsenseQA, cálculo, capitales, antónimos, días de la semana, traducción, multiplicaciones, comparación de decimales).
- Traducción japonés-inglés e inglés-japonés en tareas sencillas.
- Tokenización fiel al tokenizer de Hugging Face: coincidencia exacta de IDs en 7 tipos de cadenas de prueba (tokens especiales, japonés, mixto, emojis/variantes, Latin-1, espacios, símbolos como ①㈱〒).
- Streaming correcto con emojis y caracteres variantes (sin aparición de U+FFFD en decodificación token a token).
- No dispone de modo de razonamiento extendido (sin etiquetas think), ni de visión, audio, tool calling ni capacidades de agente verificadas en la información disponible.

## Casos de uso

- Chat en japonés sin conexión en smartphones: el modelo se ejecuta en GPU móvil (por ejemplo, Galaxy S26 con LiteRT-LM v0.19.0 a 37,8 tok/s en int8) y responde a preguntas como "¿Dónde está la capital de Japón?" con "Tokio", sin necesidad de red.
- Asistentes de borde para dispositivos de consumo: integrado mediante LiteRT-LM en aplicaciones Android o de escritorio, con KV cache de 4 096 tokens, adecuado para conversaciones cortas y consultas puntuales.
- Traducción japonés-inglés en local: útil en entornos sin conectividad o con requisitos de privacidad, con la advertencia de que en tareas de traducción de palabras aisladas puede ofrecer respuestas imprecisas (en las pruebas, int4 en CPU falló en "thank you" al francés).
- Procesamiento de texto japonés en el dispositivo (resúmenes, reescritura, respuestas a preguntas): el modelo maneja japonés nativo y tokenización fiel al tokenizer oficial, lo que reduce errores de segmentación en texto mixto.
- Demostraciones web en el navegador: el repositorio ofrece un demo con WebGPU que carga `sarashina2.2-1b-instruct-v0.1_int4.litertlm` (904 MB) desde la rama `web`, útil para pruebas rápidas sin instalación.
- Evaluación de cuantizaciones en pipelines de borde: el bundle permite comparar int8 frente a int4 en precisión (JCommonsenseQA) y rendimiento (tok/s, TTFT) en el mismo dispositivo, como base para elegir la variante en producción.
- Prototipado de modelos japoneses pequeños en investigación: al ser MIT y de 1 000 millones de parámetros, sirve como referencia para estudiar cuantización blockwise y delegación de operadores a GPU en runtime LiteRT-LM.

## Benchmarks y rendimiento

Precisión en JCommonsenseQA (JGLUE v1.3 valid, primeras 100 preguntas, greedy, harness propio del autor de la conversión; solo comparable dentro de ese harness):

| Configuracion | Aciertos |
|---|---|
| PyTorch bf16 (referencia, MPS) | 75/100 |
| LiteRT int8 (CPU) | 76/100 |
| LiteRT int4 block-32 (CPU) | 77/100 |

Rendimiento medido en dispositivo (archivos anteriores, LiteRT-LM 0.16.0):

| Dispositivo y backend | Cuantizacion | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|
| Galaxy S26, GPU | int4 | 27,4 | 592 | 580 ms |
| Galaxy S26, GPU | int8 | 23,7 | 586 | 590 ms |
| Galaxy S26, CPU | int4 | 13,5 | 84 | 3,90 s |
| Galaxy S26, CPU | int8 | 13,3 | 168 | 1,99 s |
| Mac Studio M4 Max, GPU | int4 | 159,4 | 3 578 | 88 ms |
| Mac Studio M4 Max, GPU | int8 | 146,4 | 3 554 | 90 ms |

Mediciones posteriores (LiteRT-LM v0.19.0, Galaxy S26, GPU, archivos anteriores a 2026-12-14): int8 a 37,8 tok/s con prefill de 714 tok/s para 1 024 tokens; int4 a 50,5 tok/s.

Precisión en tareas de 8 preguntas (Mac, litert-lm 0.16, greedy): inglés 8/8 e japonés 8/8 para int8 e int4 en CPU y GPU; la referencia bf16 en PyTorch obtuvo 8/8 en inglés y 7/8 en japonés. Tras la reescritura de archivos (2026-11-14/15), Mac GPU 8/8 en ambos; CPU int8 8/8 e int4 7/8; Pixel 11 Pro GPU 8/8 y Galaxy S26 GPU 8/8.

No se han publicado en la información disponible resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K). La model card del modelo base cita Elyza-tasks-100 2,88 y Japanese MT Bench 5,09.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,5 GB para int8 y ~0,9 GB para int4 (tamaño de archivo), más overhead del runtime y KV cache de hasta 4 096 tokens.
- GPU recomendadas: no se especifican modelos de escritorio; se han verificado Apple M4 Max (GPU) y GPU Adreno de Galaxy S26 y Pixel 11 Pro.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~2 GB de memoria libre; también en CPU de portátiles y móviles.
- Opciones de despliegue: LiteRT-LM (`litert-lm run`), runtime Android de LiteRT-LM, demo web con WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks (hasta 159,4 tok/s en M4 Max GPU con int4; 13-27 tok/s en Galaxy S26 según backend y cuantización).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| sarashina2.2-1b-instruct-v0.1 (LiteRT-LM, este) | 1 000 M | 4 096 | MIT | `.litertlm`, LiteRT-LM | Japonés e inglés, on-device, int8/int4 |
| sbintuitions/sarashina2.2-1b-instruct-v0.1 | 1 000 M | no disponible | MIT | safetensors (PyTorch) | Modelo base original; referencia bf16 |
| Alternativas de 1B para japonés | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se han publicado en la información disponible comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Riesgo de alucinación y errores en tareas de conocimiento general; el modelo es de 1 000 millones de parámetros y no tiene modo de razonamiento.
- Problema conocido (no testeado en estos archivos concretos) en GPU con configuración por defecto cuando el prompt supera ~2 048 tokens (incluyendo sistema e historial): puede transcribir mal números largos o repetir caracteres/palabras sin emitir error. Se recomienda CPU para prompts largos.
- En CPU, el prefill de int4 es más del doble de lento que el de int8 en archivos anteriores; int8 es la opción recomendada para CPU y para máxima fidelidad.
- En traducción de palabras aisladas, int4 en CPU puede fallar (por ejemplo, "thank you" al francés) y en GPU móvil puede anteponer palabras de significado distinto a "Merci".
- El modelo base en bf16 también falla en alguna tarea de rima en inglés ("merci"), por lo que ciertos errores son del modelo original, no de la cuantización.
- Soporte lingüístico limitado a japonés e inglés; no se garantiza calidad en otros idiomas.
- La licencia MIT permite uso comercial, pero el modelo base es de SB Intuitions y conviene revisar sus términos adicionales si los hubiera.
- El harness de JCommonsenseQA es propio y sus puntuaciones no son comparables con las de JGLUE publicadas.
- La información sobre datos de entrenamiento, sesgos y composición del dataset del modelo base no está disponible en la documentación consultada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/litert-community/sarashina2.2-1b-instruct-v0.1
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-1b-instruct-v0.1
- LiteRT-LM (repositorio): https://github.com/google-ai-edge/litert-lm
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/sarashina2.2-1b-instruct-v0.1
- Registro de mediciones edge-compat (int4): https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-1b-instruct-v0.1-int4/CARD.md
- Registro de mediciones edge-compat (int8): https://github.com/john-rocky/edge-compat/blob/main/cards/sarashina2.2-1b-instruct-v0.1-int8/CARD.md
