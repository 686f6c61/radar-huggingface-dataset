# Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF

## Resumen

Inkling-2-Mini-Atlas-Elastic-GGUF es una coleccion de cuantizaciones GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, un Mixture-of-Experts (MoE) de 26.070 millones de parametros con un nucleo de razonamiento que se ejecuta tres veces por token (arquitectura "looped") y una ventana de contexto nativa de 1.048.576 tokens. El autor de la cuantizacion es Atlas3D, que publica estos ficheros bajo el paraguas de su motor de inferencia Atlas Engine v7, un fork de llama.cpp.

El problema que resuelve esta publicacion es concreto: la cuantizacion uniforme trata por igual las capas de una sola pasada y el nucleo recurrente de tres pasadas, degradando este ultimo de forma desproporcionada. La propuesta del autor, denominada "elastic loop-tiered quantization", asigna mayor precision al nucleo de razonamiento (bloques 6 a 17) y a la coda de salida (bloques 20 a 23), mientras comprime con mas agresividad el preludio y los bloques puente de una sola pasada. El resultado es un rango de ficheros GGUF de entre 7,90 y 12,60 GiB que caben en GPUs de consumo de 12 a 24 GB manteniendo contexto completo de 64K.

La relevancia actual radica en que permite ejecutar un modelo MoE de 26B con contexto de hasta un millon de tokens en hardware de gama consumer, algo impensable con los pesos BF16 originales (48,64 GiB). El repositorio acumula 4.054 descargas y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con nucleo recurrente (looped, 3x por token) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos (64K en las configuraciones GGUF documentadas) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q8_0 (combinaciones tier A/B/C) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file), compatible con llama.cpp y Atlas Engine v7 |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 26,07B parametros con una particularidad estructural: su nucleo de razonamiento (bloques 6 a 17) se ejecuta tres veces por cada token generado, mientras que el preludio (bloques 0 a 5) y los bloques puente (18 y 19) son de una sola pasada, y la coda de salida (bloques 20 a 23) cierra el calculo. Esta recursion interna es la que motiva la estrategia de cuantizacion por niveles ("loop-tiered") de Atlas3D. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion elastica por tiers. Cada fichero GGUF combina tres niveles de precision distintos (tier A, B y C) aplicados a bloques concretos segun su rol en el grafo computacional. La matriz de importancia se calculo en BF16 sobre WikiText-2 con 512 chunks de 128 tokens. El autor reporta una ablacion causal byte a byte entre `Atlas-9G` y `RevLoop-9G` (mismo tamano exacto de 11.230.604.832 bytes): la asignacion por tiers reduce la divergencia KL frente a BF16 en un 20,1% (0,05668 frente a 0,07092, mas de 9,4 sigma) y rebaja el desacuerdo de routing de la coda de salida del 19,23% al 17,39% frente a Q8_0. Los ficheros estan pensados para Atlas Engine v7, que anade decodificacion especulativa DSpark y soporte de contexto de hasta 1.048.576 tokens.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con pipeline declarado `text-generation`.
- Razonamiento multi-paso gracias al nucleo recurrente de tres pasadas por token.
- Procesamiento de contexto muy largo: hasta 1.048.576 tokens nativos en el modelo base, con configuraciones GGUF validadas a 64K.
- Compatibilidad con llama.cpp y con Atlas Engine v7, incluyendo endpoints compatibles.
- Soporte de decodificacion especulativa DSpark en el motor Atlas (solo en los packs `atlas-ingine` para CUDA).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en GPU de consumo: con contexto de 64K y ficheros de 7,90 a 12,60 GiB, el modelo permite resumir o extraer informacion de contratos, informes o bases de codigo completas en una RTX 4090 o similar, sin recurrir a infraestructura cloud.
- Asistente conversacional local con memoria larga: el contexto nativo de hasta un millon de tokens del modelo base hace viable mantener historiales de conversacion de decenas de miles de tokens sin truncamiento agresivo, desplegando el GGUF `Atlas-8G` en una GPU de 12 GB.
- Prototipado e investigacion en entornos con VRAM limitada: investigadores que necesiten evaluar un MoE de 26B en una unica GPU consumer pueden usar `Atlas-8G-Q20Down` (7,90 GiB, 11,33 GiB de VRAM pico a 64K) en tarjetas de 12 GB.
- Despliegue en CPU y entornos heterogeneos: al ser GGUF compatible con llama.cpp, el modelo puede ejecutarse en servidores sin GPU o con offloading parcial, util para pipelines batch de generacion de texto donde la latencia no es critica.
- Evaluacion comparativa de tecnicas de cuantizacion: la publicacion incluye metricas de KLD, perplejidad y drift de routing por visita, lo que la convierte en un banco de pruebas util para estudiar el impacto de esquemas tiered frente a cuantizacion uniforme.
- Generacion de codigo asistida en local: aunque no se documentan benchmarks de codigo, un MoE de 26B con contexto largo puede integrarse en editores o pipelines de CI/CD mediante llama.cpp como backend local, evitando enviar codigo propietario a APIs externas.

## Benchmarks y rendimiento

Metricas de cuantizacion reportadas por el autor sobre Atlas Engine v7 (`llama-perplexity`, WikiText-2 test, `c=512`, `b=512`, 64 chunks frente a logits BF16 de referencia). La perplejidad BF16 sin perdida es 6,8928.

| Fichero | Tamano (GiB) | Tiers (gate_up) | PPL 64-ch | KLD vs BF16 | Same Top-1 | VRAM pico @ 64K |
|---|---:|---|---:|---:|---:|---:|
| BF16 (padre) | 48,64 | BF16 | 6,8928 | 0,00000 | 100,00% | no disponible |
| Q8_0 (ref) | 25,91 | Q8_0 | 6,8965 | 0,00320 | 97,57% | 29,26 GiB |
| IQ4_NL (ref) | 16,42 | IQ4_NL | 6,9225 | 0,00901 | 95,73% | 19,73 GiB |
| Atlas-12G | 12,60 | IQ3_XXS / IQ3_S / IQ4_NL | 6,9860 | 0,01989 | 94,16% | 15,92 GiB |
| Atlas-11G | 11,85 | IQ2_S / IQ3_XXS / IQ4_XS | 7,0093 | 0,02862 | 93,05% | ~15,2 GiB |
| Atlas-10G | 11,22 | IQ2_XS / IQ2_S / IQ4_XS | 7,0815 | 0,04349 | 91,27% | 14,54 GiB |
| Atlas-9G | 10,46 | IQ2_XXS / IQ2_XS / IQ3_S | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 11,33 GiB (Atlas-8G-Q20Down a 64K) y 15,92 GiB (Atlas-12G a 64K). El fichero Q8_0 de referencia requiere 29,26 GiB y el BF16 original 48,64 GiB.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para el pack Atlas-12G con maxima calidad; RTX 4080 / 4070 Ti Super (16 GB) para Atlas-10G u Atlas-11G; RTX 4070 / 3060 de 12 GB para Atlas-8G-Q20Down a contexto completo de 64K.
- Cabe en GPU consumer: si, desde tarjetas de 12 GB con el fichero mas pequeno, y en 16-24 GB con los packs de mayor calidad.
- Opciones de despliegue: llama.cpp (backend de referencia), Atlas Engine v7 (fork con soporte de contexto de 1M y decodificacion especulativa DSpark, solo en packs CUDA `atlas-ingine`), y endpoints compatibles. Ollama, vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. El autor menciona que los packs CUDA `atlas-ingine` ofrecen mayor velocidad de decodificacion que los GGUF puros, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (BF16) | 26,07B MoE | 1.048.576 | Apache 2.0 | safetensors | Referencia sin cuantizar, 48,64 GiB |
| Inkling-2-Mini-Atlas-12G (esta ficha) | 26,07B MoE | 64K validado (1M nativo) | Apache 2.0 | GGUF | 12,60 GiB, KLD 0,01989 |
| Inkling-2-Mini Q8_0 | 26,07B MoE | 64K validado | Apache 2.0 | GGUF | 25,91 GiB, KLD 0,00320 |
| Inkling-2-Mini IQ4_NL | 26,07B MoE | 64K validado | Apache 2.0 | GGUF | 16,42 GiB, KLD 0,00901 |

No se dispone de datos sobre modelos alternativos de otros autores (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de 2 y 3 bits (Atlas-9G, Atlas-10G, Atlas-11G) degradan la fidelidad de routing de forma notable: el drift medio por visita frente a Q8_0 alcanza el 12,00% en Atlas-10G, con un peor caso del 19,05%. Esto puede traducirse en respuestas menos consistentes en tareas de razonamiento complejo.
- El contexto validado en los ficheros GGUF es de 64K, no el millon de tokens nativo del modelo base; este ultimo solo se alcanza con los packs CUDA `atlas-ingine` segun el autor.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base. Al ser un modelo conversacional de 26B, es previsible el riesgo de alucinacion en dominios especializados, pero no se aportan datos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` de forma independiente.
- El ecosistema esta ligado a Atlas Engine v7, un fork de llama.cpp mantenido por el propio autor; la compatibilidad con versiones upstream de llama.cpp no esta garantizada.
- El repositorio tiene 0 likes y 4.054 descargas: es una publicacion reciente (creada en noviembre de 2026) sin validacion independiente de las metricas reportadas.
- Las metricas de calidad se basan en WikiText-2 y en drift de routing, no en benchmarks de tareas reales; el rendimiento en codigo, matematicas o instrucciones no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion completa (6 GB a 96 GB): https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
- Atlas Engine v7 (fork de llama.cpp): https://github.com/Atlas3DSS/atlas-engine
- Pack CUDA atlas-exl3-9g: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-ingine
- Pack CUDA atlas-10g: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-10g-ingine
- Pack CUDA atlas-12g: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-12g-ingine
