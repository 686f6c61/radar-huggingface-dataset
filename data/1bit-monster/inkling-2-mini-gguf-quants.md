# 1bit-MONSTER/Inkling-2-Mini-GGUF-quants

## Resumen

Inkling-2-Mini es un modelo de lenguaje de 26.070.385.152 parámetros (26,07 B) desarrollado por Thinking Machines, publicado bajo licencia Apache-2.0 y distribuido en el ecosistema Hugging Face a través de distintos repositorios derivados. Emplea una arquitectura de tipo MoE con bucles (looped MoE), según la documentación del cuantizador, lo que implica que solo una fracción de los parámetros se activa en cada paso de inferencia. El modelo base se encuentra en `thinkingmachines/Inkling-2-Mini`, y existe una variante de Unsloth (`unsloth/Inkling-2-Mini`) que sirve como punto de partida para muchas de las cuantizaciones.

El repositorio analizado, `1bit-MONSTER/Inkling-2-Mini-GGUF-quants`, no contiene el modelo original sino un conjunto de cuantizaciones GGUF para su uso con llama.cpp y motores compatibles. El autor, 1bit-MONSTER, publica una familia de cinco repositorios que cubren distintas estrategias de cuantización (GGUF estándar, NVFP4/MXFP8 con kernels nativos "Loom", y ficheros de datos auxiliares), todos derivados de una única conversión `q8_0` del checkpoint bf16 original de 27,8 GB y 704 tensores, de modo que la única variable entre ficheros es la asignación de bits por tensor.

La relevancia de este repositorio es doble: por un lado, ofrece cuantizaciones GGUF medidas con métricas objetivas de divergencia (KLD) frente a los logits del modelo original en bf16, lo que permite elegir un fichero con criterio de calidad y no solo de tamaño; por otro, documenta explícitamente las limitaciones del motor de 1bit para esta arquitectura, que aún no tiene el placement HRX completo y ejecuta buena parte del grafo en CPU. El modelo está pensado para uso conversacional y despliegue en llama.cpp, con un rango de ficheros que va desde 16,28 GiB (Q4_K_M) hasta 25,91 GiB (Q8_0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE), según la model card del cuantizador |
| Parámetros totales | 26.070.385.152 (26,07 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación KLD usa ventanas de 512 tokens, no implica contexto máximo) |
| Tipos de cuantización | Q8_0, Q5_K, Q4_K_M, asignación mixta `alloc24`; además UD-Q4_K_XL de Unsloth referenciado como alternativa de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta además a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp); el repositorio también referencia ficheros NVFP4 y MXFP8 en repos hermanos |

## Arquitectura y entrenamiento

La información disponible describe el modelo base como un MoE con bucles (looped MoE) de 26,07 B de parámetros. La distribución de pesos indicada en la model card es: 16,31 B en los expertos gate/up y 8,15 B en los expertos down, lo que suma el 94 % de todos los pesos del modelo. No se especifica el número de expertos, el número de expertos activos por token, la dimensión oculta ni la configuración de atención. Tampoco se detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias.

El detalle técnico más relevante que sí está documentado es el pipeline de cuantización: todas las cuantizaciones del repositorio descienden de una única conversión `q8_0` del checkpoint bf16 original (27,8 GB, 704 tensores), de modo que las comparaciones de calidad entre ficheros aíslan la asignación de bits y no mezclan efectos del pipeline. Además, el checkpoint original almacena los expertos en NVFP4 (y MXFP8 en las capas 20-23), y la referencia de calidad conserva el factor por experto NVFP4 en f32 tal y como lo guarda el checkpoint. La evaluación de divergencia se realiza con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2 (4.080 posiciones puntuadas) contra los logits completos del vocabulario (200.058 entradas) del modelo BF16 de referencia.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y el modelo base se distribuye para uso de chat.
- Razonamiento y matemáticas: no hay información específica publicada sobre capacidades de razonamiento o matemáticas en la documentación disponible.
- Generación de código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`.

## Casos de uso

- Despliegue local en llama.cpp: el repositorio ofrece ficheros GGUF listos para cargar con llama.cpp y motores compatibles, lo que permite ejecutar el modelo en estaciones de trabajo sin depender de servicios en la nube. Es adecuado porque las cuantizaciones están medidas y documentadas con KLD.
- Evaluación de calidad de cuantizaciones: el repositorio incluye métricas de divergencia por fichero (KLD medio y coincidencia top-1), lo que lo convierte en una referencia útil para comparar el impacto de distintas asignaciones de bits en un mismo modelo. Se usaría como banco de pruebas para decidir qué cuantización adoptar en producción.
- Inferencia en GPU de 24 GB con contexto: el fichero Q5_K (17,84 GiB) está seleccionado explícitamente para caber en una tarjeta de 24 GB dejando espacio para contexto, con un KLD de 0,00651 y un top-1 del 97,13 %. Sirve para prototipado y despliegue en una única RTX 4090 o similar.
- Servicio conversacional de baja concurrencia: al tratarse de un modelo de 26 B con cuantización de 4-5 bits, puede atender chats multi-turno en un servidor modesto, siempre que se acepte la latencia asociada a la ejecución parcial en CPU documentada para el motor de 1bit.
- Investigación sobre cuantización de MoE: la distribución de pesos (94 % en expertos) y la publicación de ficheros de datos auxiliares (expertos MXFP8 byte-idénticos, atención re-cuantizada a NVFP4) permiten estudiar cómo afecta la cuantización selectiva de atención frente a expertos a la calidad final.
- Integración en pipelines de evaluación con `llama-perplexity`: el repositorio documenta el comando exacto y la referencia de logits, lo que facilita reproducir las mediciones o extenderlas a otros corpus y posiciones.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí se publican métricas de fidelidad de cuantización medidas con `llama-perplexity --kl-divergence` frente a los logits del modelo original en BF16, sobre 16 ventanas de 512 tokens de wikitext-2 (4.080 posiciones):

| Fichero | Tamaño (GiB) | KLD medio vs original | Coincidencia top-1 |
|---|---|---|---|
| `Inkling-2-Mini-Q8_0.gguf` | 25,91 | 0,00467 | 97,47 % |
| `Inkling-2-Mini-Q5_K.gguf` (recomendado del repo) | 17,84 | 0,00651 | 97,13 % |
| `alloc24` (asignación mixta) | 17,21 | 0,00823 | no disponible |
| `Inkling-2-Mini-Q4_K_M.gguf` | 16,28 | no disponible | 94,90 % |
| `UD-Q4_K_XL` de Unsloth (referencia externa) | 16,42 | no disponible | no disponible |

El criterio de recomendación del autor es KLD medio ≤ 0,03 y coincidencia top-1 ≥ 95 %. Q4_K_M no alcanza el umbral de top-1 (94,90 %), mientras que Q5_K sí lo supera con margen. Para el motor Loom con kernels nativos, el autor reporta en el repositorio hermano 52-60 tok/s de decodificación con drafter y 2.085-2.094 tok/s de prefill a 16k tokens sobre Strix Halo, con un KLD medio de 0,004583; estas cifras corresponden al repositorio `Inkling-2-Mini-NVFP4-MXFP8-loom`, no a los GGUF de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 16,28 GiB (Q4_K_M) y 25,91 GiB (Q8_0) solo para los pesos; hay que añadir la memoria de contexto y las estructuras del runtime.
- GPU recomendadas: para Q8_0 se necesita una GPU de 32 GB o más (A100 40 GB, H100, RTX A6000); para Q5_K y `alloc24` encajan tarjetas de 24 GB (RTX 4090, RTX 3090, A10G 24 GB); Q4_K_M es la opción de menor huella.
- ¿Cabe en GPU de consumo? Sí: Q5_K (17,84 GiB) y Q4_K_M (16,28 GiB) caben en una RTX 4090 o RTX 3090 de 24 GB, dejando espacio para contexto; Q8_0 no cabe en 24 GB.
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF; el repositorio está etiquetado como `endpoints_compatible`. El autor menciona además su motor propio "1bit engine" con ruta llama.cpp y kernels Loom, pero advierte que el placement HRX para esta arquitectura está incompleto (issue engine#3491), por lo que hoy buena parte del grafo se ejecuta en CPU.
- Latencia y throughput: no se publican cifras para los ficheros GGUF de este repositorio. Las cifras de 52-60 tok/s de decodificación y 2.085-2.094 tok/s de prefill a 16k corresponden al repositorio Loom con kernels nativos sobre Strix Halo y no son extrapolables a estos GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (este repo, GGUF) | 26,07 B (MoE con bucles) | no disponible | Apache-2.0 | GGUF Q8_0 / Q5_K / Q4_K_M / alloc24 | KLD medido por fichero; ejecución parcial en CPU en el motor de 1bit |
| Inkling-2-Mini (original, Thinking Machines) | 26,07 B | no disponible | Apache-2.0 | safetensors BF16 (27,8 GB) | Referencia de calidad; expertos en NVFP4 y MXFP8 en capas 20-23 |
| Inkling-2-Mini UD-Q4_K_XL (Unsloth) | 26,07 B | no disponible | Apache-2.0 | GGUF (16,42 GiB) | Recomendado por el autor como mejor opción de 4 bits frente a su Q4_K_M |
| Inkling-2-Mini NVFP4-MXFP8-loom (1bit-MONSTER) | 26,07 B | no disponible | Apache-2.0 | Loom + GGUF UD-Q4_K_XL + drafter DSpark | Opción por defecto del motor de 1bit; 52-60 tok/s en Strix Halo |

No se dispone de datos para comparar con modelos de otros fabricantes de tamaño o categoría similar en la información proporcionada.

## Limitaciones y advertencias

- El placement HRX del motor de 1bit para esta arquitectura está incompleto (issue engine#3491), por lo que buena parte del grafo se ejecuta en CPU y el rendimiento en ese motor no es representativo del potencial del modelo.
- Q4_K_M no alcanza el umbral de calidad declarado por el propio autor (top-1 del 94,90 % frente al 95 % exigido); para uso en producción con 4 bits, el autor recomienda UD-Q4_K_XL de Unsloth.
- El modelo base almacena expertos en NVFP4 y MXFP8; las cuantizaciones GGUF convencionales no reproducen esa precisión, y la referencia de calidad conserva el factor NVFP4 en f32, lo que introduce una diferencia de base entre la referencia y los ficheros evaluados.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento multilingüe; el repositorio no declara idiomas soportados.
- La licencia Apache-2.0 permite uso comercial, pero el uso del modelo está sujeto además a la Model Acceptable Use Policy de Thinking Machines, que puede imponer restricciones adicionales.
- Las métricas de KLD se han medido sobre wikitext-2 en inglés con ventanas de 512 tokens; no informan sobre el comportamiento en contextos largos, en otros dominios ni en otros idiomas.
- El repositorio tiene 0 likes y 3.165 descargas en el momento de la consulta; es una cuantización de terceros, no una publicación oficial de Thinking Machines.

## Enlaces

- Repositorio analizado: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini
- Colección Inkling 2 de Thinking Machines: https://huggingface.co/collections/thinkingmachines/inkling-2
- Colección de variantes de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/inkling-2-variants-1bit-monster
- Repo hermano Loom (NVFP4-MXFP8): https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Repo hermano Loom sin kernels nativos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Repo hermano de atención NVFP4: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Repo hermano de expertos MXFP8: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Issue del motor sobre placement HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Issue del motor con mediciones de calidad: https://github.com/1bit-MONSTER/engine/issues/3158
- Issue del motor sobre atención NVFP4: https://github.com/1bit-MONSTER/engine/issues/3333
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
