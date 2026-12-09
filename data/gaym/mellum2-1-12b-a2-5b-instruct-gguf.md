# Gaym/Mellum2.1-12B-A2.5B-Instruct-GGUF

## Resumen

Mellum 2.1 12B A2.5B Instruct es un modelo de lenguaje especializado en código desarrollado por JetBrains, publicado originalmente en precisión completa y distribuido aquí en formato GGUF por el usuario Gaym. Se trata de un modelo de mezcla de expertos (MoE) con 12.149.923.072 parámetros totales, de los cuales solo 2.5B se activan por token, lo que le permite generar texto a una velocidad notablemente superior a la de un modelo denso de 12B. Está pensado para tareas rápidas de programación: preguntas sobre código, correcciones puntuales, bucles de herramientas y subagentes, respondiendo de forma directa sin preámbulo de razonamiento.

La relevancia de esta ficha concreta reside en la cuantización: el autor del repo GGUF ha calibrado dos variantes (IQ3_XS y Q6_K) con un conjunto de datos específico de código Python, conversaciones de function calling y documentación técnica, consiguiendo que las predicciones sobre código se alejen menos del modelo original que las de otras cuantizaciones equivalentes. Según la model card, IQ3_XS reduce la divergencia KL media un 10,7% frente a la cuantización de bartowski, y Q6_K la reduce un 36,2% frente a la de JetBrains.

El modelo soporta hasta 131.072 tokens de contexto, licencia Apache 2.0 y está orientado exclusivamente al inglés. Esta distribución GGUF facilita su despliegue local en GPUs de consumo mediante llama.cpp, con tamaños de descarga de 5,86 GiB (IQ3_XS) y 10,13 GiB (Q6_K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia `mellum` en llama.cpp |
| Parametros totales | 12.149.923.072 |
| Parametros activos | 2.5B por token |
| Longitud de contexto | 131.072 tokens (probado a 8K y 32K en estos ficheros) |
| Tipos de cuantizacion | IQ3_XS y Q6_K (llama.cpp) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: 12.149.923.072 parámetros totales con 2.5B activos por token, lo que reduce el coste computacional por token generado frente a un denso del mismo tamaño. JetBrains lo entrenó con aprendizaje por refuerzo dentro de repositorios reales, con recompensa basada en el paso de tests, según indica la model card del repo GGUF. No se dispone de más detalles sobre composición del dataset, número de tokens de entrenamiento ni fases de RLHF/DPO en la información proporcionada.

La innovación destacable de esta distribución no está en el modelo base sino en el proceso de cuantización. El autor calibró los ficheros con 876 ejemplos completos (unos 300.000 tokens) de código de la biblioteca estándar de Python, conversaciones de function calling, documentación de Python y prosa técnica en chino. Los ejemplos se introducen enteros para no truncar funciones ni intercambios de herramientas, y se calibró también la capa de salida, un paso que llama.cpp omite por defecto. Los ficheros mantienen el mismo diseño de tensores y tamaño (dentro de 200 bytes) que las cuantizaciones de referencia, por lo que velocidad y memoria resultan equivalentes.

## Capacidades

- Generación de texto y respuesta directa sobre código, sin preámbulo de razonamiento.
- Respuesta a preguntas sobre código y correcciones puntuales.
- Function calling y tool calling: ambos ficheros pasaron las 60 comprobaciones funcionales y completaron un tool call de dos turnos, igual que el modelo original.
- Soporte de bucles de herramientas y subagentes.
- Capacidad de razonamiento multi-paso orientada a tareas de agente.
- Multilingüe limitado: solo inglés declarado, aunque la calibración incluyó prosa técnica en chino.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente de código en local: con IQ3_XS cabe en GPUs de 8 GB y permite responder preguntas sobre el código de un proyecto sin enviar datos a la nube, usando `llama-server` con API compatible con OpenAI.
- Autocompletado y corrección de funciones: el modelo responde de forma directa y rápida (212 tokens/s en A40 con IQ3_XS), adecuado para integraciones en editores que necesitan baja latencia.
- Bucles de agentes y subagentes: el soporte de tool calling verificado y el contexto de hasta 131.072 tokens permiten encadenar llamadas a herramientas dentro de un mismo flujo.
- Integración en pipelines de CI/CD: puede usarse para revisar parches o generar correcciones sugeridas en un runner con GPU, manteniendo la licencia Apache 2.0 sin restricciones de uso comercial.
- Servidor de chat local con `llama-server`: el flag `--jinja` activa la plantilla de chat propia del modelo, necesaria para el tool calling, y expone un endpoint compatible con OpenAI en `http://localhost:8080`.
- Despliegue en Macs Apple Silicon: Q6_K funciona en equipos de 16 GB (10,13 GiB de descarga, 10,67 GiB con contexto de 8K) con 53 tokens/s en un M5.
- Prototipado de asistentes de documentación técnica: la calibración incluyó documentación de Python, lo que favorece respuestas sobre APIs y bibliotecas.

## Benchmarks y rendimiento

Resultados reportados por el autor para el modelo de precisión completa (vía model card de JetBrains citada en el repo):

| Benchmark | Resultado |
|---|---|
| HumanEval+ | 89,1% |
| SWE-bench Verified | 40,4% |

Mediciones de las cuantizaciones de este repo:

| Metrica | IQ3_XS | Q6_K |
|---|---|---|
| Divergencia KL en código frente al original | 0,0741 | 0,0093 |
| Divergencia KL en prosa frente al original | 0,3051 | 0,0634 |
| Coincidencia de siguiente token en código | 95,3% | 97,8% |
| Velocidad en NVIDIA A40 (contexto 8K) | 212 tokens/s | 173 tokens/s |
| Velocidad en Apple M5 (contexto 8K) | 67 tokens/s | 53 tokens/s |
| Memoria pico en A40 con contexto 8K | 6,35 GiB | 10,67 GiB |
| Memoria pico en A40 con contexto 32K | 6,71 GiB | 11,03 GiB |

Comparación de divergencia frente a otras cuantizaciones:

| Cuantizacion | Referencia | Muestra | Este repo | Otro GGUF | Más cercano al original |
|---|---|---|---|---|---|
| IQ3_XS | bartowski | Código | 0,0741 | 0,0830 | Este repo, un 10,7% |
| IQ3_XS | bartowski | Prosa | 0,3051 | 0,3164 | Este repo, un 3,6% |
| Q6_K | JetBrains | Código | 0,0093 | 0,0146 | Este repo, un 36,2% |
| Q6_K | JetBrains | Prosa | 0,0634 | 0,0596 | JetBrains, un 6,3% |

La muestra es de 508 tokens de código y 508 de prosa, por lo que el autor advierte que las diferencias deben leerse como orientativas.

## Requisitos de hardware

- IQ3_XS: 5,86 GiB de descarga; 6,35 GiB de VRAM con contexto de 8K y 6,71 GiB con 32K. Pensado para GPUs de 8 GB.
- Q6_K: 10,13 GiB de descarga; 10,67 GiB con contexto de 8K y 11,03 GiB con 32K. Pensado para GPUs de 16 GB y Macs.
- En un Mac de 8 GB, IQ3_XS es un ajuste muy justo: usó 6,2 GiB con contexto de 8K en un M5 de 24 GB, dejando menos de 2 GiB para el sistema.
- GPUs recomendadas: NVIDIA A40 (mediciones del autor), RTX 4090 y GPUs consumer de 16 GB para Q6_K; GPUs de 8 GB para IQ3_XS.
- Despliegue: llama.cpp (probado en el commit `1579b02`), `llama-server` y `llama-cli`. Ollama y LM Studio deberían encontrar los ficheros, pero solo se probó llama.cpp; ambas apps necesitan una versión que soporte la arquitectura `mellum`.
- Rendimiento: 212 tokens/s (IQ3_XS) y 173 tokens/s (Q6_K) en A40; 67 y 53 tokens/s respectivamente en Apple M5, con contexto de 8K.
- Muestreo recomendado por JetBrains: `--temp 0.6 --top-p 0.95 --top-k 20`.
- Es imprescindible mantener el flag `--jinja` para que funcione el tool calling.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mellum 2.1 12B A2.5B Instruct (este repo, GGUF) | 12,15B | 2,5B | 131.072 | Apache 2.0 | GGUF |
| Mellum 2.1 12B A2.5B Instruct (JetBrains, precisión completa) | 12,15B | 2,5B | 131.072 | Apache 2.0 | safetensors (no confirmado en la información) |
| Mellum 2.1 12B A2.5B Thinking (JetBrains) | 12,15B | 2,5B | no disponible | Apache 2.0 | no disponible |
| Cuantización IQ3_XS de bartowski (referencia) | 12,15B | 2,5B | 131.072 | Apache 2.0 | GGUF |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes de la misma categoría.

## Limitaciones y advertencias

- Solo declara inglés como idioma soportado; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin datos específicos de mitigación en esta distribución.
- Las mediciones de divergencia se basan en 508 tokens de código y 508 de prosa: muestra pequeña, según advierte el propio autor.
- Q6_K es ligeramente peor que la versión de JetBrains en prosa (0,0634 frente a 0,0596), aunque mejor en código.
- IQ3_XS es un ajuste muy justo en equipos de 8 GB; puede no dejar memoria suficiente para el sistema operativo.
- Requiere una build de llama.cpp que conozca la arquitectura `mellum`; versiones antiguas fallarán.
- Sin `--jinja` el tool calling no funciona correctamente.
- El contexto probado en estos ficheros es de 8K y 32K; usar los 131.072 tokens completos exige más memoria y no está verificado en esta distribución.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base de JetBrains.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-GGUF
- Modelo base en JetBrains: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Variante Thinking: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Benchmarks completos del repo: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-GGUF/blob/main/BENCHMARKS.md
- Resultados en bruto: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-GGUF/blob/main/evidence/verification.json
- Carpeta de evidencias: https://huggingface.co/Gaym/Mellum2.1-12B-A2.5B-Instruct-GGUF/tree/main/evidence
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/tree/1579b02545274244eb159d204218d8dfab37baf0
