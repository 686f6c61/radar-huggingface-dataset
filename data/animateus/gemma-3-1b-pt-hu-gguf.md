# Animateus/gemma-3-1b-pt-hu-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-hu-GGUF` es una cuantización GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus y optimizada para húngaro mediante una poda agresiva del vocabulario. El vocabulario original de 262.144 tokens se reduce a 45.340 entradas, conservando los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) y eliminando el resto de filas de la matriz de embeddings junto con sus entradas y merges en el tokenizador. El resultado es un archivo de 0,74 GB en Q6_K frente a 1,01 GB del GGUF completo equivalente, con una pérdida de calidad muy contenida en húngaro.

El modelo está pensado para el motor de sugerencias de texto en dispositivo de TypeSeer, por lo que prioriza tamaño reducido y baja latencia en CPU: con 120 pulsaciones de teclado, el modelo podado tarda 1,8 s (0,3 s de CPU) con un pico de 236 MB, frente a 2,0 s (0,6 s de CPU) y 335 MB del completo. Es un checkpoint base, sin ajuste por instrucciones, y no es una publicación oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), checkpoint base |
| Parametros totales | 750.127.744 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K (importance-weighted) y Q5_K_M (importance-weighted) |
| Idiomas soportados | Húngaro (optimizado); otros idiomas funcionan con peor calidad |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3-1b-pt`, un transformer decoder-only de aproximadamente 750 millones de parámetros en su versión base, entrenado por Google. Esta ficha no modifica ni reentrena los pesos: parte del checkpoint convertido a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), poda el vocabulario y cuantiza con una matriz de importancia (imatrix) compartida con `Animateus/gemma-3-1b-pt-GGUF`.

La innovación técnica principal es la reducción del vocabulario: como alrededor de un tercio de los parámetros del modelo son la tabla de embeddings (una fila por token), recortar de 262.144 a 45.340 tokens reduce drásticamente el tamaño del archivo. Se conservan todos los tokens de control, bytes y ASCII imprimible, los tokens necesarios para construir el vocabulario y los que superan el umbral de frecuencia en el corpus web. Los IDs de token se renumeran y los IDs especiales se remapean. Las capas y el resto de pesos quedan intactos. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto por continuación de secuencia (modelo base, no instruction-tuned).
- Sugerencia de texto predictiva en tiempo real, caso de uso principal declarado (TypeSeer).
- Razonamiento y generación de código heredados del checkpoint Gemma 3 base, aunque degradados en idiomas distintos del húngaro por la poda del vocabulario.
- Capacidades multilingües: el texto en otros idiomas sigue funcionando, pero las palabras ausentes del vocabulario se representan con tokens más cortos o bytes y el modelo las predice notablemente peor.
- No dispone de modo chat ni de etiquetas think: es un checkpoint base y debe alimentarse con texto plano para continuar.
- No se documentan soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Sugerencias de texto en dispositivo para húngaro: el modelo está optimizado para continuar texto en húngaro con baja latencia (1,8 s para 120 pulsaciones, 0,3 s de CPU) y un pico de memoria de 236 MB, adecuado para integrarse en teclados o editores locales.
- Autocompletado en aplicaciones de escritorio: al ocupar 0,58–0,74 GB y ejecutarse en llama.cpp, puede embeberse en aplicaciones nativas sin GPU dedicada.
- Prototipado de modelos de lenguaje en CPU: sirve como checkpoint ligero para experimentar con llama.cpp en portátiles y equipos sin acelerador.
- Generación de texto en húngaro con recursos limitados: para tareas de continuación de texto donde el presupuesto de memoria y cómputo es reducido.
- Evaluación de técnicas de poda de vocabulario: el repositorio documenta métricas comparativas (tokens idénticos, sugerencias idénticas, caracteres ahorrados) que lo convierten en referencia para estudiar el impacto de recortar el vocabulario.
- Filtrado o preprocesado de texto húngaro en pipelines locales: como generador de continuaciones para tareas auxiliares sin salir del dispositivo.
- Base para fine-tuning ligero en húngaro: al conservar la arquitectura y los pesos de Gemma 3 1B, puede servir de punto de partida para ajustes específicos, aunque la poda del vocabulario limita el uso multilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones comparativas frente al GGUF completo `Animateus/gemma-3-1b-pt-GGUF` en su prueba de continuación de texto (longitud media, temperatura 0):

| Idioma | Podado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| hu | sí | 100,0% | 81,0% | 0,67 → 0,70 | 24,7% → 24,9% |
| en | no | 9,6% | 50,6% | 2,26 → 2,08 | 55,3% → 51,7% |

Para Q5_K_M frente al mismo modelo completo:

| Idioma | Podado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| hu | sí | 100,0% | 52,3% | 0,67 → 0,72 | 24,7% → 25,6% |
| en | no | 9,6% | 39,8% | 2,26 → 2,01 | 55,3% → 50,8% |

Rendimiento medido con 120 pulsaciones de teclado: modelo completo 2,0 s (0,6 s de CPU, 335 MB de pico); modelo podado 1,8 s (0,3 s de CPU, 236 MB de pico).

## Requisitos de hardware

- VRAM/RAM estimada: 0,74 GB para Q6_K y 0,58 GB para Q5_K_M en disco; el pico medido en CPU es de 236 MB para el modelo podado en la prueba de continuación.
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU en dispositivo.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU, dado su tamaño inferior a 1 GB.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`), y por extensión cualquier runtime compatible con GGUF; el autor no documenta vLLM, Ollama ni TGI.
- Latencia y throughput: 1,8 s para 120 pulsaciones con 0,3 s de CPU en la prueba del autor (temperatura 0, longitud media); no hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-hu-GGUF (este) | 750 M | no disponible | Gemma Terms of Use | GGUF (Q6_K, Q5_K_M) | Vocabulario podado a 45.340 tokens, optimizado para húngaro |
| Animateus/gemma-3-1b-pt-GGUF | 750 M | no disponible | Gemma Terms of Use | GGUF | GGUF completo, vocabulario de 262.144 tokens, 1,01 GB en Q6_K |
| google/gemma-3-1b-pt | 750 M | no disponible | Gemma Terms of Use | safetensors (bf16) | Checkpoint base original de Google |

## Limitaciones y advertencias

- Es un checkpoint base: no responde a instrucciones ni a formato chat; hay que alimentarlo con texto plano para continuar.
- La poda del vocabulario degrada el rendimiento en idiomas distintos del húngaro: en inglés solo el 9,6% de las líneas se tokenizan igual y los caracteres ahorrados bajan de 2,26 a 2,08 (Q6_K) o 2,01 (Q5_K_M).
- Riesgo de alucinación propio de un modelo base de 750 M parámetros; no se han publicado evaluaciones de fiabilidad.
- La licencia Gemma Terms of Use impone restricciones de uso, incluida la Gemma Prohibited Use Policy (sección 3.2); es obligatorio revisarlas antes de uso comercial.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni respaldado por Google.
- Los IDs de token están renumerados y los IDs especiales remapeados, por lo que no es intercambiable con el tokenizador original de Gemma 3.
- No hay información disponible sobre longitud de contexto, sesgos conocidos ni evaluación en tareas de razonamiento o código.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-hu-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
