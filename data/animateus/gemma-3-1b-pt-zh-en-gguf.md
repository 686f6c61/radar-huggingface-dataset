# Animateus/gemma-3-1b-pt-zh-en-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-zh-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus con un vocabulario recortado específicamente para chino y inglés estadounidense. El modelo original es un transformer de 816.856.192 parámetros (aproximadamente 1.000 millones de parámetros con embeddings completos), diseñado como modelo base no instruido para generación de texto. La versión publicada reduce el vocabulario de 262.144 tokens a 103.264, eliminando las filas correspondientes del tensor `token_embd` y las entradas del tokenizador, lo que rebaja el tamaño del fichero de 1,01 GB a 0,81 GB en Q6_K.

La motivación declarada es el uso en TypeSeer, un sistema de sugerencias de texto en dispositivo (on-device) para escritura en chino e inglés. El recorte del vocabulario reduce el uso de CPU y memoria en inferencia (de 0,7 s y 335 MB de pico a 0,4 s y 263 MB de pico en una prueba de 120 pulsaciones de tecla) manteniendo prácticamente intacta la calidad en los idiomas cubiertos, pero degradándola de forma acusada en idiomas no incluidos, como el polaco.

Es relevante ahora porque demuestra una técnica práctica de poda de vocabulario para modelos pequeños orientados a despliegue local: mantener los pesos de las capas intactos y recortar únicamente la matriz de embeddings de entrada y el tokenizador, con cuantización ponderada por importancia (imatrix) en dos variantes, Q6_K y Q5_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3), checkpoint base no instruido |
| Parametros totales | 816.856.192 (metadatos del Hub; el original cuenta con vocabulario completo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Q6_K y Q5_K_M, ambas ponderadas por importancia (imatrix) |
| Idiomas soportados | Chino e inglés estadounidense de forma óptima; otros idiomas funcionan con degradación notable |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 103.264 tokens (recortado desde 262.144) |
| Tamaño de fichero | 0,81 GB (Q6_K); 0,65 GB (Q5_K_M) |
| Modelo base | google/gemma-3-1b-pt |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint base `google/gemma-3-1b-pt` de Google: misma arquitectura, mismas capas y mismos pesos que el original. No se ha realizado ningún tipo de ajuste fino ni entrenamiento adicional. El proceso fue: conversión a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorte del vocabulario y cuantización a Q6_K y Q5_K_M con una matriz de importancia (imatrix) compartida con la versión completa de `Animateus/gemma-3-1b-pt-GGUF`.

El recorte de vocabulario conserva 103.264 tokens de los 262.144 originales: todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos tokens en el tokenizador, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de `token_embd` y las entradas y merges correspondientes del tokenizador, renumerando los IDs de token y remapeando los IDs de tokens especiales. El script de recorte es propio de TypeSeer y no está publicado en el repositorio.

Al ser un checkpoint base, no ha recibido RLHF, DPO ni ajuste por instrucciones. Se debe usar con texto crudo para continuación, no con formato de chat.

## Capacidades

- Generación de texto por continuación de secuencia (modelo base, no instruido).
- Sugerencia y autocompletado de texto en chino e inglés estadounidense, con calidad prácticamente equivalente a la versión completa según las mediciones del autor.
- Tokenización eficiente en chino e inglés gracias al vocabulario recortado.
- Manejo de otros idiomas mediante tokens más cortos o bytes, con degradación acusada de calidad (ver mediciones).
- No dispone de soporte de tool calling, function calling ni modo agente, al no ser un modelo instruido.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- No se ha documentado soporte multilingüe amplio más allá del chino y el inglés.

## Casos de uso

- Autocompletado y sugerencias de texto en dispositivo para aplicaciones de escritura en chino e inglés: el modelo puede ejecutarse en CPU con 0,4 s de cómputo y 263 MB de pico para 120 pulsaciones de tecla, lo que lo hace viable en portátiles y dispositivos sin GPU dedicada.
- Teclados predictivos y sistemas de entrada (IME) para chino e inglés: el vocabulario recortado reduce el coste de tokenización y el tamaño de la tabla de embeddings, manteniendo un 100 % de coincidencia de tokens en chino y un 97,6 % en inglés frente al modelo completo.
- Prototipado de pipelines de generación de texto con llama.cpp: sirve como modelo base pequeño para experimentar con cuantización, imatrix y poda de vocabulario antes de escalar a modelos mayores.
- Evaluación de técnicas de compresión de vocabulario: el repositorio publica mediciones comparativas (coincidencia de tokens, sugerencia idéntica, caracteres ahorrados, primera palabra correcta) que permiten reproducir y comparar el impacto del recorte.
- Aplicaciones de escritura asistida con requisitos estrictos de memoria: la variante Q5_K_M ocupa 0,65 GB y, según el autor, no pierde caracteres ahorrados en sus idiomas respecto a Q6_K.
- Generación de texto en entornos con recursos limitados donde no se necesita instrucción por chat: al ser un modelo base, encaja en tareas de continuación de texto libre, no en asistentes conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica mediciones propias de la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0) comparando la versión recortada con la completa `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| zh | sí | 100,0 % | 90,6 % | 0,23 → 0,24 | 26,3 % → 27,3 % |
| en | sí | 97,6 % | 77,6 % | 2,26 → 2,27 | 55,3 % → 55,4 % |
| pl | no | 0,0 % | 13,8 % | 1,27 → 0,33 | 35,9 % → 11,2 % |

Para Q5_K_M frente al mismo modelo completo:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| zh | sí | 100,0 % | 60,9 % | 0,23 → 0,24 | 26,3 % → 25,6 % |
| en | sí | 97,6 % | 60,2 % | 2,26 → 2,25 | 55,3 % → 54,9 % |
| pl | no | 0,0 % | 13,3 % | 1,27 → 0,32 | 35,9 % → 11,4 % |

Rendimiento en 120 pulsaciones de tecla: versión completa 2,1 s, 0,7 s de CPU, 335 MB de pico; versión recortada 1,7 s, 0,4 s de CPU, 263 MB de pico.

## Requisitos de hardware

- VRAM estimada: el fichero Q6_K ocupa 0,81 GB y el Q5_K_M 0,65 GB; en inferencia en CPU el pico medido es de 263 MB para 120 pulsaciones de tecla, por lo que el consumo de memoria es muy reducido.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en cualquier GPU consumer con más de 1 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna.
- Opciones de despliegue: llama.cpp (el autor proporciona ejemplo con `llama-cli`), y por extensión cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, entre otros). No se mencionan vLLM ni TGI.
- Latencia y throughput: no se publican cifras de tokens por segundo; las mediciones del autor son de tiempo de pared y CPU en una prueba de continuación de texto concreto (120 pulsaciones: 1,7 s totales, 0,4 s de CPU en la versión recortada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-zh-en-GGUF (este) | 816.856.192 | no disponible | Gemma Terms of Use | GGUF (Q6_K, Q5_K_M) | Vocabulario recortado a 103.264 tokens; 0,81 GB en Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | 816.856.192 (vocabulario completo) | no disponible | Gemma Terms of Use | GGUF | Versión completa con 262.144 tokens; 1,01 GB en Q6_K |
| google/gemma-3-1b-pt | 816.856.192 | no disponible | Gemma Terms of Use | safetensors (bf16) | Checkpoint base original de Google, sin recortar |

## Limitaciones y advertencias

- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del chino y el inglés: en polaco, la coincidencia de tokens cae al 0,0 % y la primera palabra correcta baja del 35,9 % al 11,2 %.
- Es un modelo base no instruido: no responde a instrucciones en formato de chat y no debe usarse como asistente conversacional sin ajuste adicional.
- Riesgo de alucinación propio de un modelo de ~1.000 millones de parámetros y de un checkpoint base sin alineamiento.
- La licencia Gemma Terms of Use incluye restricciones de uso de la sección 3.2 y la Gemma Prohibited Use Policy; el uso comercial está sujeto a esas condiciones.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado, respaldado ni patrocinado por Google.
- Los scripts de recorte de vocabulario son propios de TypeSeer y no se publican en el repositorio, lo que dificulta reproducir exactamente el proceso.
- No se documentan la longitud de contexto ni los idiomas soportados oficialmente en la información disponible.
- El modelo está pensado para sugerencias de texto en dispositivo; no se han evaluado tareas como razonamiento, código o matemáticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-zh-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión completa de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
