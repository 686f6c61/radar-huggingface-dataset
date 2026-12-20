# 1bit-MONSTER/gemma-3-1b-it-GGUF

## Resumen

`1bit-MONSTER/gemma-3-1b-it-GGUF` es un repositorio de cuantización en formato GGUF del modelo `google/gemma-3-1b-it`, la variante de 1.000 millones de parámetros de la familia Gemma 3 de Google, ajustada para instrucciones. El repositorio no ha sido cuantizado por su autor: es un re-host sin cambios de los bytes publicados por `ggml-org/gemma-3-1b-it-GGUF` en una revisión concreta, junto con mediciones de rendimiento realizadas por el autor en hardware AMD Strix Halo.

El interés del repositorio es doble: por un lado ofrece un archivo Q4_K_M listo para usar en `llama.cpp` y motores compatibles, y por otro documenta de forma explícita que esa cuantización **no alcanza el umbral de calidad declarado por el autor** (88,5 % de coincidencia top-1 y KLD media de 0,0664 frente al f16 de referencia, frente a un umbral del 95 %). Resulta relevante ahora porque permite evaluar de forma rápida un modelo pequeño de 1B parámetros en entornos de consumo y porque el propio autor advierte de que, para calidad, conviene usar Q8_0 o superior.

Se trata de una cuantización de 4 bits de un transformer decoder-only denso, con ~999,9 millones de parámetros totales y un tamaño de repositorio de 0,8 GB. La longitud de contexto y los idiomas soportados no están documentados en la información disponible de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Gemma 3, según el modelo base) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (archivo incluido); se recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF (`gemma-3-1b-it-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El repositorio no documenta detalles de arquitectura ni de entrenamiento más allá de la referencia al modelo base `google/gemma-3-1b-it`. Por los metadatos del Hub se conoce el número de parámetros (999.885.952) y que se trata de un modelo de la familia Gemma 3 en su versión "it" (instruction-tuned), es decir, ajustada para seguir instrucciones y mantener conversaciones.

No se proporciona información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas del modelo base. El único dato técnico propio del repositorio es el proceso de cuantización: los bytes provienen de `ggml-org/gemma-3-1b-it-GGUF` en la revisión `f9c28bcd85737ffc5aef028638d3341d49869c27`, re-hosteados sin modificar, y evaluados con `llama-perplexity --kl-divergence` sobre 8 × 512 tokens de wikitext-2 en CPU el 2026-12-16.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational` en el Hub).
- Capacidad de razonamiento y respuesta a instrucciones, heredada de la versión `it` del modelo base.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución en hardware AMD Strix Halo (Radeon 8060S) mediante el motor 1bit y la ruta GGUF de llama.cpp.

## Casos de uso

- **Asistente conversacional ligero en local**: el modelo, con ~1B parámetros y un archivo Q4_K_M de menos de 1 GB, puede ejecutarse en equipos de consumo y usarse para diálogos de baja latencia (139 tok/s de generación medidos en Strix Halo), adecuado para prototipos y aplicaciones de escritorio.
- **Prototipado rápido de pipelines de instrucciones**: gracias a su tamaño reducido y a la compatibilidad con `llama.cpp`, sirve para validar prompts y flujos antes de escalar a modelos mayores, con un coste de cómputo mínimo.
- **Generación de texto en dispositivos con GPU integrada**: las mediciones del autor (pp512 de 6.646 tok/s y tg128 de 139 tok/s en Ryzen AI Max+ 395) muestran que es viable en hardware sin GPU dedicada de gama alta.
- **Clasificación y extracción de información simple**: tareas de etiquetado, resumen corto o extracción de campos en documentos breves, donde un modelo de 1B con cuantización de 4 bits es suficiente y económico.
- **Evaluación comparativa de cuantizaciones**: el repositorio documenta métricas de calidad (88,5 % de coincidencia top-1, KLD 0,0664) que permiten estudiar el impacto de Q4_K_M frente a f16 en modelos pequeños, útil para investigación sobre cuantización.
- **Integración en aplicaciones de bajo consumo con `llama.cpp`**: mediante la ruta `1bit serve -m gemma-3-1b-it-Q4_K_M.gguf --device hrx` o cualquier binario compatible con GGUF, para servicios embebidos con restricciones de memoria.
- **Base para ajuste fino ligero o experimentación educativa**: al ser un modelo de 1B con licencia Gemma, puede emplearse en entornos de aprendizaje y experimentación con modelos de lenguaje, respetando los términos de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de calidad de cuantización y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs f16 | 88,5 % | 8 × 512 wikitext-2, CPU, 2026-12-16 |
| KLD media vs f16 | 0,0664 | `llama-perplexity --kl-divergence`, fork 345dbad3c |
| Umbral de calidad del autor | 95 % | El archivo Q4_K_M no lo alcanza |
| pp512 (Strix Halo, HRX) | 6.646 ± 58 tok/s | Ryzen AI Max+ 395, Radeon 8060S, build 5776842df |
| tg128 (Strix Halo, HRX) | 139 ± 4,0 tok/s | `llama-bench -p 512 -n 128 -r 3` |
| pp512 (Vulkan, retirado) | 5.791 tok/s | Medición de 2026-09 |
| tg128 (Vulkan, retirado) | 83,3 tok/s | Medición de 2026-09 |

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 0,8 GB; el archivo Q4_K_M de un modelo de ~1B parámetros cabe holgadamente en menos de 1 GB de memoria, más el overhead de contexto KV.
- **GPU recomendadas**: el autor mide en AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) mediante el motor 1bit (`--device HRX0 -ngl 99`). No se documentan mediciones en A100, H100 ni RTX 4090.
- **GPU de consumo**: por tamaño, cabe en cualquier GPU de consumo con al menos ~1-2 GB de VRAM libre; no hay mediciones publicadas en RTX 4090 u otras.
- **Opciones de despliegue**: `llama.cpp` (ruta GGUF), motor 1bit (`1bit serve -m gemma-3-1b-it-Q4_K_M.gguf --device hrx`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: 139 ± 4,0 tok/s de generación y 6.646 ± 58 tok/s de prefill en Strix Halo con el motor 1bit; 83,3 tok/s de generación con el backend Vulkan retirado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/gemma-3-1b-it-GGUF (Q4_K_M) | ~1B | No disponible | 88,5 % top-1 vs f16; 139 tok/s tg en Strix Halo | Gemma Terms of Use | Hugging Face (re-host de ggml-org) |
| ggml-org/gemma-3-1b-it-GGUF | ~1B | No disponible | Referencia f16 del repositorio anterior | Gemma Terms of Use | Hugging Face |
| google/gemma-3-1b-it | ~1B | No disponible | Modelo base sin cuantizar | Gemma Terms of Use | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar con otras familias de modelos de tamaño similar (por ejemplo, Llama 3.2 1B o Qwen 2.5 0.5B/1.5B) en la información proporcionada.

## Limitaciones y advertencias

- **Calidad por debajo del umbral del autor**: el propio repositorio advierte de que Q4_K_M mide 88,5 % de coincidencia top-1 frente al f16 y no alcanza el 95 % exigido; para calidad se recomienda Q8_0 o superior.
- **Sesgos conocidos**: no disponibles en la información proporcionada; al heredar el modelo base Gemma 3, sus sesgos son los del modelo original.
- **Riesgo de alucinación**: no cuantificado en la información disponible; los modelos de 1B parámetros suelen presentar mayor tasa de alucinación que modelos mayores.
- **Limitaciones de contexto e idioma**: no se documenta la longitud de contexto ni los idiomas soportados en este repositorio.
- **Restricciones de licencia**: uso sujeto a Gemma Terms of Use y Gemma Prohibited Use Policy; es necesario revisar ambas para uso comercial.
- **Re-host sin modificación**: los bytes provienen de `ggml-org/gemma-3-1b-it-GGUF` en una revisión concreta; no hay cuantización propia ni cambios en la model card original.
- **Mediciones limitadas**: los datos de rendimiento provienen de una única ventana en una máquina compartida (Strix Halo) y no cubren otras GPU ni cargas de trabajo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-3-1b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Cuantización original: https://huggingface.co/ggml-org/gemma-3-1b-it-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
