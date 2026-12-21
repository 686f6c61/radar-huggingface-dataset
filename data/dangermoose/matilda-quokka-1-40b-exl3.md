# dangermoose/Matilda-Quokka-1-40B-EXL3

## Resumen

Matilda-Quokka-1-40B-EXL3 es una cuantización en formato EXL3 (ExLlamaV3) del modelo multimodal Maincode/Matilda-Quokka-1-40B, publicada por el usuario dangermoose. El modelo original es un modelo de 40B de parámetros con capacidad de visión (pipeline `image-text-to-text`), y esta versión lo comprime a 5,0 bits por peso (bpw) con un codebook `mul1` y `head_bits=16`, reduciendo el tamaño a 28 GiB en la rama principal `main`.

La cuantización preserva en precisión completa (BF16) la torre de visión nativa (`model.visual.*`) y el adaptador de unión en FP32 (`model.relay`), lo que permite mantener capacidades multimodales con una fidelidad medida de 0,00691 nats de KL en texto generado por el asistente y un 97,14% de acuerdo Top-1 frente al modelo BF16 original. Existe también una rama alternativa de 4,5 bpw (25 GiB) con mayor degradación (0,01105 nats de KL, 96,48% Top-1).

El interés de esta ficha radica en que documenta una receta de cuantización multimodal con métricas de fidelidad verificables y un stack de servicio específico (NVIDIA HyperFlare, FlashInfer, decodificación especulativa con un drafter DFlash2), orientado a despliegues en GPU Blackwell PRO 6000. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con torre de visión y adaptador `relay`) |
| Parámetros totales | 14.482.236.912 (según metadatos del Hub); el nombre indica 40B, discrepancia no aclarada en la información disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 5,0 bpw (rama `main`, 28 GiB) y 4,5 bpw (rama `4.5bpw`, 25 GiB); codebook `mul1`, `head_bits=16`; torre de visión en BF16 y adaptador `relay` en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Maincode/Matilda-Quokka-1-40B (tipo de transformer, número de capas, atención, etc.). Lo que sí se documenta es que se trata de un modelo multimodal con una torre de visión nativa (`model.visual.*`) y un adaptador de unión denominado `relay`, ambos mantenidos en precisión completa durante la cuantización. El pipeline declarado es `image-text-to-text`, lo que confirma entrada de imagen y texto y salida de texto.

La cuantización se realizó con ExLlamaV3 versión 1.6.7.post1 usando una calibración de 120 × 2048. Se emplea un codebook `mul1` y `head_bits=16`. La fidelidad se midió frente al modelo BF16 genuino de Hugging Face con un vocabulario de 248.077 tokens y modo de chat `xhigh`, con un suelo de ruido de repetición BF16 de 0,00092 nats. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Comprensión de imagen y texto (`image-text-to-text`, capacidades de visión).
- Razonamiento multimodal con la torre de visión activada por defecto ("Vision Always ON").
- Modo de chat `xhigh` (nivel de esfuerzo de razonamiento alto, según la evaluación de fidelidad).
- Decodificación especulativa mediante un drafter complementario DFlash2 (`W=8`).
- Caché de prefijos en RAM del host (Selene) y en NVMe persistente (L3).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de visión en producción con GPU Blackwell: el modelo puede desplegarse con el stack HyperFlare en configuraciones TP1, TP2, TP4 y TP1 con paralelismo de datos, manteniendo la torre de visión en BF16 para tareas de descripción de imágenes y VQA con fidelidad cercana al modelo original.
- Atención al cliente multimodal: conversaciones multi-turno con entrada de imágenes (capturas, documentos, fotos de producto), aprovechando el modo conversacional y la caché de prefijos en RAM/NVMe para reducir latencia en sesiones largas.
- Extracción de información de documentos escaneados: el modelo recibe imagen y texto y devuelve texto estructurado; la preservación del adaptador `relay` en FP32 evita degradar la alineación visión-lenguaje.
- Despliegue con decodificación especulativa: combinado con el drafter DFlash2 (`W=8`), adecuado para entornos donde el throughput importa y se dispone de memoria para el modelo auxiliar.
- Evaluación comparativa de cuantizaciones: la rama 4,5 bpw (25 GiB) permite desplegar en GPUs con menos VRAM aceptando una pérdida medible de fidelidad (0,01105 nats de KL frente a 0,00691 nats de la rama principal).
- Caché de prefijos persistente en NVMe: escenarios con prompts de sistema largos y repetidos (L3 de hasta 192 GiB configurable) donde reutilizar el prefijo evita recalcular la atención sobre el contexto inicial.
- Investigación sobre cuantización multimodal: el informe de fidelidad con KL por rama y gate de visión (4/4 PASS) sirve como referencia metodológica para evaluar cuantizaciones de modelos con torre visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de fidelidad de la cuantización frente al modelo BF16:

| Rama | Precisión | Tamaño | KL texto asistente | Acuerdo Top-1 | Tokens >0,10 nats (Top-1) | Gate de visión |
|---|---|---:|---:|---:|---:|---|
| `main` (recomendada) | 5,0 bpw | 28 GiB | 0,00691 nats (0,00901 C / 0,00481 P) | 97,14% | 2/1.536 (2/2) | 4/4 PASS (0,00662 nats, 100% Top-1) |
| `4.5bpw` | 4,5 bpw | 25 GiB | 0,01105 nats (0,01371 C / 0,00840 P) | 96,48% | 17/1.536 (13/17) | 4/4 PASS |

Suelo de ruido de repetición BF16: 0,00092 nats. Evaluación con vocabulario de 248.077 tokens y modo de chat `xhigh`.

## Requisitos de hardware

- VRAM estimada para inferencia: 28 GiB para la rama 5,0 bpw y 25 GiB para la rama 4,5 bpw, solo para los pesos; hay que añadir la caché KV y el overhead del runtime.
- GPU recomendadas: NVIDIA Blackwell PRO 6000, con configuraciones probadas de 1× TP1, 2× TP2, 4× TP4 y 4× TP1 con paralelismo de datos.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: ExLlamaV3 (formato EXL3), stack NVIDIA HyperFlare (`ignition export` y `flare run`), FlashInfer / `b12x` con los parches del repositorio `hughmadden/flashinfer@quokka-exl3`.
- Caché de prefijos: Selene en RAM del host (ejemplo de 64G) y caché L3 persistente en NVMe (límite de 192G en el ejemplo, con drenado al apagar de 90s).
- Decodificación especulativa: drafter complementario `dangermoose/Matilda-Quokka-1-40B-DFlash2` con `W=8`.
- Latencia y throughput: no disponibles en la información proporcionada; el informe de servicio enlazado contiene los benchmarks completos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-EXL3 (5,0 bpw) | 14.482.236.912 según metadatos | no disponible | KL 0,00691 nats, 97,14% Top-1 vs BF16 | Apache 2.0 | Hugging Face |
| Matilda-Quokka-1-40B-EXL3 (4,5 bpw) | 14.482.236.912 según metadatos | no disponible | KL 0,01105 nats, 96,48% Top-1 vs BF16 | Apache 2.0 | Hugging Face (rama `4.5bpw`) |
| Maincode/Matilda-Quokka-1-40B (BF16) | no disponible | no disponible | referencia (suelo de ruido 0,00092 nats) | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de 5,0 bpw: introduce una degradación medible frente al BF16 (0,00691 nats de KL y 2,86% de desacuerdo Top-1 en la rama principal), que puede acumularse en tareas de razonamiento largo.
- La rama 4,5 bpw degrada más la fidelidad (0,01105 nats de KL, 17 tokens por encima de 0,10 nats frente a 2 en la rama principal); no es intercambiable sin reevaluar.
- Discrepancia entre el nombre del modelo (40B) y los parámetros de pesos declarados en el Hub (14.482.236.912); conviene verificar el modelo base antes de planificar recursos.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del inglés; el modelo base no documenta composición de datos.
- Riesgo de alucinación: no evaluado en la información disponible; el modo `xhigh` de razonamiento no garantiza veracidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Maincode/Matilda-Quokka-1-40B, no documentada aquí.
- Requiere código personalizado (`custom_code` en los tags) y el stack HyperFlare/ExLlamaV3; no es un safetensors estándar cargable en cualquier runtime.
- El despliegue documentado se limita a NVIDIA Blackwell PRO 6000; no hay garantías de funcionamiento en otras arquitecturas de GPU.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dangermoose/Matilda-Quokka-1-40B-EXL3
- Rama 4,5 bpw: https://huggingface.co/dangermoose/Matilda-Quokka-1-40B-EXL3/tree/4.5bpw
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Drafter DFlash2: https://huggingface.co/dangermoose/Matilda-Quokka-1-40B-DFlash2
- Informe de servicio: https://turquoisebay.ai/share/quokka-exl3-sm120/
- Recetas HyperFlare: https://github.com/hughmadden/hyperflare-recipes/tree/quokka-exl3
- FlashInfer (rama quokka-exl3): https://github.com/hughmadden/flashinfer/tree/quokka-exl3
- HyperFlare inference: https://github.com/hughmadden/hyperflare-inference/tree/quokka-exl3
