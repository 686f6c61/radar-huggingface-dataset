# jakeatx/Inkling-2-Mini-ATX-SmallCard-GGUF

## Resumen

Inkling 2 Mini ATX SmallCard GGUF es una cuantización comunitaria del modelo multimodal Inkling 2 Mini de Thinking Machines, publicada por el usuario jakeatx y optimizada específicamente para tarjetas gráficas NVIDIA Ampere (RTX 30-series) con 8, 10 o 12 GB de VRAM. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26.070.389.248 parámetros totales y capacidad image-text-to-text, es decir, acepta entradas de imagen y texto y genera respuestas conversacionales.

La particularidad de esta publicación no es el modelo en sí, sino el motor de inferencia: los ficheros GGUF requieren llamAmpere v0.7.4.1 o superior, un fork de llama.cpp que mantiene los expertos del MoE en RAM del sistema y cachea en VRAM los más utilizados, con un tamaño de caché calculado automáticamente a partir del VRAM libre. El KV cache usa un formato de 4 bits (K 4-bit, V 4-bit). Los ficheros no cargan en llama.cpp estándar.

Es relevante porque demuestra que un MoE de 26B parámetros puede ejecutarse en tarjetas consumer de gama media-baja (8-12 GB) manteniendo ventanas de contexto de hasta 262.144 tokens, algo impensable con un transformer denso del mismo tamaño. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 26.070.389.248 |
| Parametros activos | no disponible |
| Longitud de contexto | 212.992 tokens (preset 8 GB) / 262.144 tokens (presets 10 GB y 12 GB) |
| Tipos de cuantizacion | 3.7 bpw y 4.2 bpw (GGUF); proyector de visión en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere llamAmpere, no compatible con llama.cpp estándar) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura de mezcla de expertos con 26.070 millones de parámetros totales, según los datos de safetensors del modelo original. La model card de esta cuantización no detalla el número de parámetros activos por token, la composición del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO; esa información correspondería a la model card del modelo base, no incluida en la información disponible.

La innovación técnica relevante en esta publicación está en el motor de inferencia: llamAmpere separa los pesos de los expertos (que residen en RAM del sistema) de una caché en VRAM gestionada automáticamente, y emplea cuantización de 4 bits tanto para K como para V en el KV cache. Esto permite sostener contextos de 212.992 a 262.144 tokens en tarjetas de 8-12 GB. El proyector de visión se ejecuta por defecto en CPU para no consumir VRAM del caché de expertos, aunque puede moverse a GPU con `--mmproj-offload`. La calidad de la cuantización se mide con divergencia KL frente a la referencia en precisión completa: 0,011 para el fichero de 3.7 bpw y 0,0080 para el de 4.2 bpw, con coincidencia del token top-1 del 96,1 % y 96,5 % respectivamente sobre 16.200 tokens evaluados en conversaciones de código, agentes y RAG.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de contexto muy largas (hasta 262.144 tokens).
- Procesamiento de imágenes: acepta partes `image_url` en `/v1/chat/completions` mediante el proyector `mmproj-Inkling-2-Mini-F16.gguf` o `mmproj-Inkling-2-Mini-Q8_0.gguf`.
- Razonamiento y conversación de tipo agente, según los escenarios de evaluación declarados (coding, agentic, RAG).
- API compatible con OpenAI servida por `llama-server` en `http://127.0.0.1:8080`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU de 8-12 GB: el modelo cabe en una RTX 3060 Ti, 3070, 3080 o similar manteniendo conversaciones multi-turno con contexto de hasta 212.992-262.144 tokens, suficiente para adjuntar documentación extensa o historiales largos.
- Análisis de documentos e imágenes combinados: gracias al pipeline image-text-to-text y al proyector de visión, se pueden enviar capturas, diagramas o páginas escaneadas junto con preguntas en texto, útil para extracción de información de facturas, informes o interfaces.
- RAG sobre corpus grandes: la ventana de 262.144 tokens permite inyectar muchos fragmentos recuperados sin truncar, y la evaluación de calidad de la cuantización incluye precisamente chats de RAG.
- Asistencia de código en local: los escenarios de evaluación cubren conversaciones de coding, por lo que es adecuado para autocompletado, revisión y explicación de código sin enviar datos a la nube.
- Prototipado de agentes con contexto largo: la API compatible con OpenAI facilita integrarlo en frameworks de agentes existentes, y el contexto extendido permite mantener el estado de tareas de varios pasos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local (VRAM más RAM del sistema) y con licencia Apache 2.0, encaja en escenarios donde no se permite externalizar datos.
- Investigación sobre inferencia MoE en hardware consumer: sirve como banco de pruebas para medir el impacto del offload de expertos y de la cuantización 4-bit del KV cache en calidad (KLD) y velocidad.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de calidad de cuantización y de velocidad:

| Metrica | 8GB-10GB-3.7bpw | 12GB-4.2bpw |
|---|---|---|
| Tamano del fichero | 12,21 GB | 13,54 GB |
| Bits por peso | 3.7 | 4.2 |
| KLD media (referencia FP) | 0,011 | 0,0080 |
| Coincidencia token top-1 | 96,1 % | 96,5 % |
| Contexto maximo | 212.992 (8 GB) / 262.144 (10 GB) | 262.144 |

En velocidad, la model card reporta pruebas en una RTX 3090 limitada al VRAM de cada perfil, PCIe 4.0 x16, sin drafter, con contexto de 262.144 tokens (212.992 en 8 GB), respuesta de 5.120 tokens a temperatura 1 tras un prompt de 100K tokens y 6 semillas por build. Los valores concretos de tokens por segundo quedan truncados en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: 8, 10 o 12 GB según el preset (`--preset 8ink`, `10ink`, `12ink`); los presets asumen un escritorio que consume ~1 GB de VRAM, y existe variante `-headless` con margen de 500 MiB.
- RAM del sistema: al menos el tamaño del fichero (12,2 GB o 13,6 GB) libre por encima de lo que use el sistema operativo; el mínimo no está validado según el autor.
- GPU recomendadas: RTX 30-series (Ampere) de 8, 10 o 12 GB (por ejemplo RTX 3060 Ti, 3070, 3080). Para 24 GB existe otra publicación del mismo autor (`jakeatx/Inkling-2-Mini-ATX-GGUF`).
- Cabe en GPU consumer: sí, en tarjetas Ampere de 8-12 GB, con los expertos en RAM.
- Despliegue: exclusivamente llamAmpere v0.7.4.1 o superior (Linux y Windows); no carga en llama.cpp estándar. Existe una versión más rápida de 12 GB (4.1 bpw) que requiere llamAmpere v0.8 o superior en `jakeatx/Inkling-2-Mini-ATX-12GB-4.1bpw-GGUF`.
- Latencia y throughput: la model card incluye tablas de velocidad pero los valores numéricos no están completos en la información disponible; sí se indica que llamAmpere v0.7.5 es igual o hasta un 4 % más rápido que v0.7.4.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini ATX SmallCard (esta ficha) | 26,07 B (MoE) | 212.992-262.144 | GGUF (llamAmpere) | Apache 2.0 | Optimizado para 8-12 GB, expertos en RAM |
| Inkling 2 Mini ATX (24 GB) | 26,07 B (MoE) | no disponible | GGUF | Apache 2.0 | Misma base, pensado para 24 GB de VRAM |
| Inkling 2 Mini (base) | 26,07 B (MoE) | no disponible | safetensors | Apache 2.0 | Modelo original de Thinking Machines, precisión completa |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un fork no estándar: los ficheros no cargan en llama.cpp oficial; requieren llamAmpere, lo que limita la portabilidad y el soporte a largo plazo.
- El fichero de 12 GB fue reemplazado en v0.7.4.1 con el mismo nombre; hay que volver a descargarlo si se tenía la versión antigua.
- Requiere RAM del sistema igual o superior al tamaño del fichero además de la VRAM indicada; el mínimo de RAM no está validado por el autor.
- El proyector de visión corre en CPU por defecto; moverlo a GPU reduce el caché de expertos y puede afectar a la velocidad de texto.
- Si otros programas ocupan más VRAM de la prevista, el servidor reduce el contexto automáticamente al arrancar.
- La cuantización introduce pérdida de calidad medible (KLD 0,011 y 0,0080 frente a precisión completa); para tareas sensibles a la fidelidad exacta conviene valorar el modelo base.
- Idiomas soportados no documentados en esta publicación; no se puede garantizar un comportamiento multilingüe sin consultar la model card del modelo base.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; aplican los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del motor llamAmpere.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-SmallCard-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión 12 GB 4.1 bpw para llamAmpere v0.8: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-12GB-4.1bpw-GGUF
- Versión para 24 GB: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
