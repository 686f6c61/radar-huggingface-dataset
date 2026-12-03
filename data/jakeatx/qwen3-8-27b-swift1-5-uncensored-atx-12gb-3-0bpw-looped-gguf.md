# jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-12GB-3.0bpw-Looped-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF de 3,0 bits por peso (10,60 GiB) del modelo Qwen3.8-27B, concretamente la variante Swift 1.5 Uncensored ATX-AI3 publicada por jakeatx, a la que se le ha añadido un adaptador de núcleo "looped" (518 tensores, 133,8 MiB en F16) procedente del proyecto Looped Qwen3.8-27B de Jason Titus. El resultado es un archivo que, con el bucle activado, ejecuta las capas centrales 24 a 39 más de una vez por token: más cómputo por token sin aumentar el tamaño del modelo. Está pensado para tarjetas gráficas de 12 GB de VRAM.

El modelo base es un derivado de Qwen3.8-27B (Apache 2.0) pasado por el proceso de "abliteración" de UkisAI (Swift 1.5), que reduce los rechazos del modelo original. La innovación principal de esta ficha no es el modelo en sí, sino el mecanismo de bucle recurrente en profundidad y el runtime específico que lo soporta: llamAmpere v0.8.0.1 o superior, un fork de llama.cpp que entiende las claves de bucle `qwen35.loop.*` y el mapa de índices LSA (Latent Sparse Attention).

Es relevante porque demuestra una vía práctica de escalar cómputo en inferencia sin reentrenar ni ampliar el modelo, manteniendo un contexto de 262.144 tokens en una GPU de consumo de 12 GB. No obstante, las propias mediciones del autor indican que la ganancia de calidad es marginal en las pruebas realizadas (40/50 frente a 39/50), por lo que su interés es más experimental que de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle recurrente en profundidad (capas 24-39 repetidas) y LSA (Latent Sparse Attention); sin torre de visión |
| Parametros totales | 27B (nominal, según nombre del modelo); el campo safetensors del repo indica 2.097.152, dato no coherente con el nombre y probablemente erróneo o relativo a otro artefacto |
| Parametros activos | no disponible (no es MoE; el bucle no añade parámetros, solo repite cómputo) |
| Longitud de contexto | 262.144 tokens (preset `12dense` con `LLAMA_LOOP_LSA=1`) |
| Tipos de cuantizacion | GGUF a 3,0 bpw (única cuantización en este repo); adaptador de bucle en F16 |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (contribución de UkisAI); Apache 2.0 (Qwen3.8-27B); MIT (adaptador de bucle de Jason Titus); MIT (llamAmpere) |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros. Sobre él, UkisAI aplicó un proceso de abliteración (documentado en `ABLITERATION.json`) para reducir la tasa de rechazos, dando lugar a Swift 1.5. Posteriormente, jakeatx cuantizó a 3,0 bpw y fusionó el adaptador de bucle de Jason Titus (checkpoint `ckpt_200` del proyecto `loopedqwen`, v3.1, MIT).

El mecanismo de bucle es la pieza técnica distintiva: las capas centrales del rango [24, 40) se ejecutan N veces por token, con 12 capas LoRA de "coda" y un factor omega de 0,15. El número de pasadas se controla con la variable de entorno `LLAMA_LOOP_PASSES` (por defecto 3). Con 1 pasada la salida es byte-idéntica al archivo AI3 original; con 2 y 3 pasadas la divergencia KL respecto al modelo base es de 0,0094 y 0,0097 respectivamente. El soporte de LSA permite que las pasadas adicionales mantengan el contexto completo de 262.144 tokens en 12 GB de VRAM. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3.8-27B.
- Razonamiento matemático y de código: el autor reporta evaluaciones en AIME 2025 y LiveCodeBench, lo que confirma competencia en tareas de competición y programación.
- Modo "uncensored": reducción de rechazos mediante abliteración, orientado a contenido que el modelo original declinaría.
- Conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens), útil para chats agénticos con prompts de ~96K-99K tokens según las pruebas del autor.
- Compatibilidad con la API OpenAI a través de `llama-server` de llamAmpere.
- No incluye torre de visión (sin capacidades multimodales).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos en GPU de 12 GB: el contexto de 262.144 tokens permite ingerir contratos, informes o bases de código completas en una sola pasada, algo inusual en este rango de VRAM.
- Asistentes de código en local: las pruebas del autor con chats de programación de ~99K tokens y 74,6 tok/s a una pasada lo hacen viable para autocompletado y revisión de repositorios en una RTX 3090.
- Investigación sobre cómputo recurrente en inferencia: permite experimentar con el número de pasadas del bucle (`LLAMA_LOOP_PASSES` 1, 2 o 3) y medir el compromiso velocidad/calidad sin reentrenar.
- Despliegue de un modelo de 27B en estaciones de trabajo con 12 GB: el preset `12dense` con LSA encaja en tarjetas como RTX 3090, 4080 o 4070 Ti Super.
- Generación de contenido sin filtros en entornos controlados: la variante abliterada reduce los rechazos, útil para escritura creativa o investigación sobre alineación.
- Servicio local compatible con OpenAI: `llama-server` expone API compatible, lo que permite integrarlo en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de código.
- Evaluación comparativa de arquitecturas looped frente a densas: sirve como banco de pruebas reproducible con divergencia KL y métricas de tok/s documentadas.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y una comparación de calidad limitada. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | 1 pasada | 2 pasadas | 3 pasadas (defecto) |
|---|---:|---:|---:|
| Contexto (tokens) | 262.144 | 262.144 | 262.144 |
| VRAM pico (RTX 3090 Ti, cap 12.288 MiB) | ~10.300 MiB | ~10.700 MiB | ~10.950 MiB |
| Decode (tok/s, chat agéntico ~96K prompt) | 95,3 | 67,6 | 51,6 |
| Velocidad relativa | 1,00x | 0,71x | 0,54x |
| Divergencia KL vs. modelo base (wiki text) | 0 | 0,0094 | 0,0097 |
| AIME 2025 + LiveCodeBench (50 tareas, 16K cap) | 39/50 | 40/50 | no medido |

Medición adicional en RTX 3090 a 300 W con chat de código (~99K prompt): 74,6 tok/s a 1 pasada y 57,4 tok/s a 2 pasadas (0,77x). En presupuestos de 8 y 10 GB, 2 pasadas cuestan 0,76x-0,77x y 3 pasadas 0,58x.

## Requisitos de hardware

- VRAM estimada: ~10,3 GiB a 1 pasada, ~10,7 GiB a 2 pasadas y ~10,95 GiB a 3 pasadas con el preset `12dense` y `LLAMA_LOOP_LSA=1`.
- GPU recomendadas: RTX 3090, RTX 3090 Ti (medidas por el autor), RTX 4080/4090 y RTX 4070 Ti Super por capacidad de 12-16 GB. En A100/H100 cabe con holgura pero el modelo está optimizado para el límite de 12 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más, siempre que se use llamAmpere v0.8.0.1 o superior.
- Despliegue: exclusivamente llamAmpere (fork de llama.cpp) con `llama-server`; llama.cpp estándar no reconoce las claves de bucle. Opciones como vLLM, TGI u Ollama no están soportadas según la información disponible.
- Latencia y throughput: 95,3 tok/s (1 pasada), 67,6 tok/s (2 pasadas) y 51,6 tok/s (3 pasadas) en RTX 3090 Ti a 350 W con contexto de 262.144 y prompt de ~96K.
- Requiere mantener `lsa-qwen38-27b-d2048.gguf` en la misma carpeta que el modelo y definir `LLAMA_LOOP_LSA=1` para conservar el contexto completo con más de una pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---:|---|---|---|
| Este modelo (looped 3,0 bpw) | 27B | 262.144 | GGUF 3,0 bpw | swift-open-license-1.0 + Apache 2.0 + MIT | Requiere llamAmpere; bucle configurable |
| qwen3.8-27b-Swift1.5-Uncensored-ATX-AI3 (base) | 27B | 262.144 | GGUF | swift-open-license-1.0 + Apache 2.0 | Sin bucle; salida idéntica a 1 pasada |
| Looped Qwen3.8-27B (sliderforthewin, v3.1) | 27B | no disponible | safetensors (adaptador) | MIT (adaptador) | Fuente del adaptador de bucle |
| Qwen3.8-27B original | 27B | no disponible | varios | Apache 2.0 | Modelo base sin abliterar |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de llamAmpere v0.8.0.1 o superior: llama.cpp estándar no interpreta las claves de bucle y las versiones antiguas no mantienen el contexto completo con más de una pasada.
- Ganancia de calidad no demostrada: en la evaluación del autor (AIME 2025 + LiveCodeBench, 50 tareas), 2 pasadas obtuvieron 40/50 frente a 39/50 a 1 pasada, sin ganancia medible y con respuestas más cortas (6.923 frente a 8.582 tokens de media en AIME).
- Coste de velocidad significativo: 3 pasadas reducen el throughput al 54% del de 1 pasada.
- Modelo "uncensored": la abliteración reduce rechazos, lo que implica mayor riesgo de generar contenido dañino, sesgado o inexacto; requiere filtros y supervisión en producción.
- Riesgo de alucinación inherente a un modelo de 27B, agravado por el contexto largo si se introducen documentos no verificados.
- Idiomas soportados no documentados en la información disponible.
- Licencia compuesta: swift-open-license-1.0 para la contribución de UkisAI, Apache 2.0 para Qwen3.8-27B y MIT para el adaptador de bucle. Es necesario revisar `NOTICE` y `LICENSE` antes de uso comercial.
- El campo de parámetros totales del repo (2.097.152) no es coherente con el nombre del modelo (27B); conviene verificar el tamaño real antes de dimensionar infraestructura.
- Sin torre de visión: no admite entradas de imagen.
- El repositorio tiene 0 likes y 265 descargas, lo que sugiere validación comunitaria escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-12GB-3.0bpw-Looped-GGUF
- Modelo base AI3: https://huggingface.co/jakeatx/qwen3.8-27b-Swift1.5-Uncensored-ATX-AI3
- Adaptador de bucle (Looped Qwen3.8-27B): https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Repositorio del adaptador de bucle: https://github.com/jasontitus/loopedqwen
- Swift 1.5 de UkisAI: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Runtime llamAmpere (release v0.8.0.1): https://github.com/JakeATX/llamAmpere/releases/tag/v0.8.0.1
- Repositorio llamAmpere: https://github.com/JakeATX/llamAmpere
- llama.cpp (base del fork): https://github.com/ggml-org/llama.cpp
