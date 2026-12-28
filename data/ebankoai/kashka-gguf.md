# EbankoAI/kashka-gguf

## Resumen

Kashka es un modelo de lenguaje en ruso basado en la arquitectura GPT-2, concretamente una adaptación de ruGPT3 Medium con 355.871.744 parámetros. El modelo original fue desarrollado por el usuario cryzzone y este repositorio, `EbankoAI/kashka-gguf`, es una conversión no oficial a formato GGUF realizada por el usuario EbankoAI para su uso con llama.cpp.

La relevancia de esta ficha es limitada y debe entenderse en su contexto: se trata de un espejo de cuantizaciones generado a partir de pesos safetensors F32 de una adaptación comunitaria de ruGPT3 Medium. El modelo no cuenta con licencia explícita, no publica datos de entrenamiento ni benchmarks, y las etiquetas de idioma y pipeline no están disponibles en el Hub.

El repositorio ofrece 18 archivos GGUF con cuantizaciones desde F16 (720 MB) hasta Q2_K (174,8 MB), lo que permite ejecutar el modelo en hardware de consumo muy modesto, incluso en CPU, aunque sin garantías de calidad ni de licencia para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (base ruGPT3 Medium), transformer autoregresivo |
| Parametros totales | 355.871.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS, IQ4_NL |
| Idiomas soportados | ruso (etiqueta declarada; no confirmado por el Hub) |
| Licencia | no disponible (el repositorio original no incluye archivo de licencia) |
| Formato de pesos | GGUF (conversion desde safetensors F32) |

## Arquitectura y entrenamiento

Kashka emplea una arquitectura GPT-2 estándar, heredada de `ai-forever/rugpt3medium_based_on_gpt2`, con 355.871.744 parámetros. No es un modelo MoE ni híbrido; es un transformer decoder-only clásico. Se trata de un fine-tuning comunitario realizado por cryzzone sobre la base ruGPT3 Medium.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO ni ninguna innovación técnica (atención lineal, decodificación especulativa, etc.). Tampoco se documentan datos de instrucción ni formato de chat. La conversión a GGUF se realizó con llama.cpp (build `b13753`) a partir de los safetensors F32 del espejo `EbankoAI/kashka`.

## Capacidades

- Generación de texto en ruso mediante completado autoregresivo (no hay evidencia de formato de chat o instrucciones).
- Continuación de prompts y generación condicionada, según el uso estándar de GPT-2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; la única etiqueta declarada es `russian`.
- Capacidad especial de thinking mode, visión o audio: no disponible.

## Casos de uso

- Completado de texto en ruso en aplicaciones locales: con 356 M de parámetros y cuantizaciones desde 174,8 MB, puede ejecutarse en portátiles sin GPU mediante llama.cpp para generar continuaciones de texto o frases.
- Prototipado de pipelines con llama.cpp: útil como modelo de pruebas para validar integraciones con `llama-server` y APIs compatibles con endpoints antes de desplegar modelos mayores.
- Experimentación académica con fine-tuning de GPT-2: sirve como punto de partida de bajo coste para estudiar adaptaciones sobre ruso, aunque la falta de licencia limita su publicación.
- Generación de texto creativo en ruso de baja latencia: el tamaño reducido permite respuestas rápidas en entornos con recursos limitados, ideal para demos o entornos de desarrollo.
- Pruebas de cuantización y benchmarking de llama.cpp: la matriz de 18 cuantizaciones permite comparar calidad y tamaño entre formatos (Q2_K a F16) en un mismo modelo.
- Despliegue en entornos embebidos o CPU-only: las variantes Q3_K_S (185,1 MB) o Q2_K (174,8 MB) caben en memoria de dispositivos con pocos recursos, aunque con pérdida de calidad apreciable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 250 MB con Q4_K_M hasta unos 900 MB con F16/BF16 (tamaño del archivo más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU sin GPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.) y en Raspberry Pi o portátiles modestos con las cuantizaciones más pequeñas.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---|---|---|---|
| Kashka (este repo) | 355,9 M | no disponible | ruso | no disponible | GGUF |
| ai-forever/rugpt3medium_based_on_gpt2 | ~355 M | no disponible | ruso | no disponible | safetensors |
| ai-forever/rugpt3small_based_on_gpt2 | ~125 M | no disponible | ruso | no disponible | safetensors |
| GPT-2 medium (OpenAI) | 355 M | 1024 (referencia) | inglés | MIT (referencia) | safetensors |

## Limitaciones y advertencias

- Licencia desconocida: ni el repositorio original ni este espejo incluyen archivo de licencia; no hay autorización explícita para uso comercial.
- El repositorio es no oficial y no está avalado por el autor original; las cuantizaciones son conversiones comunitarias.
- No hay datos de entrenamiento, benchmarks ni evaluaciones de calidad publicadas.
- Riesgo de alucinación y de salidas incoherentes propio de un GPT-2 de 356 M parámetros sin instrucciones ni ajuste por preferencias.
- La única etiqueta de idioma es `russian`; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Las cuantizaciones IQ4 no utilizan matriz de importancia (imatrix), por lo que su calidad puede ser inferior a la esperada.
- El tamaño del repo (5,3 GB) es desproporcionado respecto al modelo debido a la multiplicidad de cuantizaciones; descargar solo los archivos necesarios.
- No hay soporte documentado de chat, tool calling ni agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EbankoAI/kashka-gguf
- Espejo safetensors: https://huggingface.co/EbankoAI/kashka
- Modelo base: https://huggingface.co/ai-forever/rugpt3medium_based_on_gpt2
- Repositorio original: https://github.com/cryzzone/Kashka
- llama.cpp: https://github.com/ggml-org/llama.cpp
