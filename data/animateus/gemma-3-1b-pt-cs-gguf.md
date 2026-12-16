# Animateus/gemma-3-1b-pt-cs-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-cs-GGUF` es una cuantización GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus y optimizada para checo (cs). Se trata de un modelo de 754 millones de parámetros en formato llama.cpp, con el vocabulario recortado de 262.144 tokens a 48.715 para reducir el tamaño de la tabla de embeddings, que representa aproximadamente un tercio de los parámetros del modelo. El resultado son ficheros de 0,75 GB (Q6_K) y 0,58 GB (Q5_K_M), frente a los 1,01 GB de la versión sin recortar.

El modelo está pensado para sugerencias de texto en dispositivo (on-device) dentro de TypeSeer, un producto de autocompletado. No es una release oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni respaldado por la compañía. Al ser un checkpoint base (no instruction-tuned), debe usarse con texto plano para continuar, no con instrucciones en formato de chat.

La relevancia de esta ficha radica en que ilustra una técnica práctica de reducción de vocabulario para modelos pequeños en entornos con restricciones de memoria (móvil, escritorio, CPU), con mediciones concretas de impacto en calidad para checo e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), checkpoint base |
| Parametros totales | 754.015.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted, imatrix) y Q5_K_M (importance-weighted, imatrix) |
| Idiomas soportados | Checo (optimizado); otros idiomas funcionan con peor calidad (medido en ingles) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de 754 millones de parámetros. Sobre ese checkpoint, el autor aplicó un recorte de vocabulario: conservó los 48.715 tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), más los tokens necesarios para construir el tokenizador y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas correspondientes de `token_embd` y las entradas del tokenizador (y merges donde aplica), reenumerando los token IDs y remapeando los IDs de tokens especiales.

El proceso de conversión fue: `convert_hf_to_gguf.py` (build b11115) a bf16, recorte con scripts propios de TypeSeer y cuantización a Q6_K y Q5_K_M con la misma matriz de importancia (imatrix) que usa `Animateus/gemma-3-1b-pt-GGUF`. Capas y pesos restantes son idénticos al original. No se indica en la información disponible si hubo RLHF, DPO u otro ajuste posterior; el modelo es explícitamente un checkpoint base.

## Capacidades

- Generación de texto por continuación de secuencia (modelo base, sin formato de chat).
- Autocompletado y sugerencia de texto en dispositivo, caso de uso principal declarado (TypeSeer).
- Funcionamiento multilingüe degradado: palabras fuera del vocabulario recortado se deletrean con tokens más cortos o bytes, con peor predicción.
- Ejecución en CPU y en dispositivos con poca memoria (medido: 240 MB de pico con Q6_K en la prueba de 120 pulsaciones).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Autocompletado en teclado móvil o escritorio: el modelo predice la continuación del texto en checo con 1,01 caracteres ahorrados por posición en la prueba de TypeSeer (temperatura 0, longitud media), usando 240 MB de pico en CPU.
- Sugerencia de siguiente palabra en editores de texto: la métrica "first word right" es del 33,2% en checo con Q6_K, suficiente para sugerencias de baja latencia en local.
- Aplicaciones de escritorio sin GPU: los ficheros de 0,75 GB y 0,58 GB caben en memoria de un portátil modesto y se ejecutan con llama.cpp en CPU (0,3 s de CPU para 120 pulsaciones con Q6_K).
- Prototipado rápido de modelos de lenguaje pequeños en checo: sirve como base para fine-tuning ligero o para evaluar técnicas de recorte de vocabulario.
- Filtrado o generación de texto corto en pipelines embebidos: al ser un modelo base, se usa con prompts de continuación para tareas de clasificación simple o generación de etiquetas.
- Investigación sobre compresión de vocabulario: el repositorio incluye mediciones comparativas (tokens idénticos, sugerencia idéntica, caracteres ahorrados) que permiten reproducir el análisis de impacto del recorte.
- Generación de texto en inglés con calidad reducida: útil solo cuando el ahorro de memoria prima sobre la calidad (2,11 caracteres ahorrados frente a 2,26 del modelo completo con Q6_K).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones propias de la prueba de continuación de TypeSeer comparando con `Animateus/gemma-3-1b-pt-GGUF`:

| Idioma | Recortado para | Tokens idénticos | Sugerencia idéntica | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| cs | sí | 100,0% | 87,9% | 1,01 → 1,01 | 32,9% → 33,2% |
| en | no | 22,9% | 52,3% | 2,26 → 2,11 | 55,3% → 53,3% |

Con Q5_K_M:

| Idioma | Recortado para | Tokens idénticos | Sugerencia idéntica | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| cs | sí | 100,0% | 58,8% | 1,01 → 0,99 | 32,9% → 32,2% |
| en | no | 22,9% | 41,7% | 2,26 → 2,09 | 55,3% → 52,4% |

Prueba de 120 pulsaciones: modelo completo 2,1 s, 0,6 s de CPU, 335 MB de pico; recortado 2,1 s, 0,3 s de CPU, 240 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de fichero es 0,75 GB (Q6_K) y 0,58 GB (Q5_K_M), por lo que la memoria necesaria es del orden de 1 GB o menos en CPU.
- GPU recomendadas: no disponible en la información proporcionada; el caso de uso declarado es CPU en dispositivo.
- Cabe en GPU de consumo: sí, por tamaño (cualquier GPU con ~1 GB libre); no se documentan pruebas específicas en RTX 4090, A100 o H100.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Animateus/gemma-3-1b-pt-cs-GGUF:Q5_K_M`), compatible con endpoints; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en la prueba de TypeSeer, 2,1 s para 120 pulsaciones con 0,3 s de CPU y 240 MB de pico (Q6_K recortado). No hay datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-cs-GGUF (este) | 754 M | no disponible | 1,01 caracteres ahorrados en checo (Q6_K) | Gemma Terms of Use | Hugging Face, GGUF |
| Animateus/gemma-3-1b-pt-GGUF | 754 M | no disponible | 1,01 caracteres ahorrados en checo; 2,26 en inglés | Gemma Terms of Use | Hugging Face, GGUF |
| google/gemma-3-1b-pt | 754 M | no disponible | checkpoint base original, sin recorte de vocabulario | Gemma Terms of Use | Hugging Face |

La diferencia clave frente a `Animateus/gemma-3-1b-pt-GGUF` es el tamaño (0,75 GB frente a 1,01 GB en Q6_K) a costa de degradar idiomas distintos del checo. Frente al checkpoint original de Google, este repositorio ofrece formato GGUF listo para llama.cpp y vocabulario reducido, pero no es una release oficial.

## Limitaciones y advertencias

- Modelo base (no instruction-tuned): no responde a instrucciones en formato de chat; hay que usarlo con prompts de continuación de texto.
- Calidad degradada en idiomas distintos del checo: en inglés solo el 22,9% de las líneas se tokenizan igual que con el modelo completo y la sugerencia idéntica cae al 52,3% (Q6_K).
- Riesgo de alucinación propio de un modelo base de 754 M parámetros; no se han publicado evaluaciones de seguridad ni de sesgos.
- Longitud de contexto no disponible en la información proporcionada; no asumir ventanas largas.
- Restricciones de licencia: Gemma Terms of Use, incluida la sección 3.2 y la Gemma Prohibited Use Policy; el uso comercial está sujeto a esas condiciones.
- No es una release oficial de Google; "Gemma" es marca de Google LLC y el repositorio no está afiliado ni respaldado.
- El recorte de vocabulario reenumera token IDs y remapea IDs especiales: puede romper herramientas que asuman el vocabulario original de Gemma 3.
- Q5_K_M reduce la sugerencia idéntica en checo al 58,8% frente al 87,9% de Q6_K, aunque el autor midió pérdida nula en caracteres ahorrados.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-cs-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Versión sin recortar: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
