# citguru/DeepSeek-V4.1-Flash-1214-abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated es una variante "abliterated" del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario citguru el 24 de diciembre de 2026 en Hugging Face. El término abliterated designa una edición de pesos que elimina la dirección de rechazo (refusal direction) aprendida durante el alineamiento, de modo que el modelo responde a un conjunto mucho mayor de peticiones sin rechazarlas. La arquitectura, el tokenizador y los formatos de pesos originales se conservan sin cambios.

El modelo base es un transformer de mezcla de expertos (MoE) con 384 expertos enrutados, de los que se activan 6 por token. El repositorio ocupa 510,3 GB repartidos en 48 archivos safetensors en formato FP8 y MXFP4, lo que indica un modelo de escala muy grande y pensado para despliegue en clúster multi-GPU. La edición se distribuye con licencia MIT y está etiquetada únicamente para inglés.

Su relevancia actual reside en que documenta una comparación cuantitativa del efecto de la abliteración sobre la tasa de rechazo (de 90 % a 0 % en JailbreakBench dañino) y sobre evaluaciones de razonamiento y agentes (GPQA Diamond y AgentDojo), algo poco habitual en ediciones de este tipo. También ofrece una API compatible con OpenAI (Muken) que permite ajustar la intensidad de la modificación por petición sin GPU local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia deepseek_v41 |
| Parametros totales | no disponible (el autor no publica el recuento; el repo ocupa 510,3 GB) |
| Parametros activos | 6 de 384 expertos enrutados por token (parámetros activos no publicados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y MXFP4 (pesos ya cuantizados en el repositorio) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 archivos), transformers |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del DeepSeek-V4.1-Flash-1214 original: un transformer con capas de mezcla de expertos donde, de 384 expertos enrutados, se activan 6 por token. La edición abliterated modifica únicamente un subconjunto seleccionado de pesos para atenuar la dirección de rechazo, sin reentrenar ni alterar la plantilla de chat ni el tokenizador. El repositorio incluye los pesos modificados, el tokenizador original y la plantilla de chat, y no requiere plugins personalizados para su carga con transformers o vLLM.

Los detalles sobre el entrenamiento previo del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO) y sobre la metodología exacta de la abliteración (que en la API se parametriza con una intensidad λ, con valor por defecto 1,5) no están disponibles en la información proporcionada. El autor sí indica que el modelo base y la descarga se evaluaron con decodificación greedy, vLLM 0.34 con tensor-parallel 8, y con etiquetas think activadas a esfuerzo de razonamiento bajo para las pruebas de razonamiento y agentes.

## Capacidades

- Generación de texto conversacional en inglés con la plantilla de chat original.
- Modo de razonamiento con etiquetas think, controlable mediante el parámetro reasoning_effort.
- Razonamiento de nivel avanzado: 84-86 % de acierto en GPQA Diamond en una muestra de 100 preguntas.
- Soporte de tool calling y function calling: vLLM se arranca con --enable-auto-tool-choice y --tool-call-parser deepseek_v41, y el modelo usa un parser de razonamiento dedicado (--reasoning-parser deepseek_v41).
- Comportamiento agéntico multiturno: 80-85 % de tareas completadas bajo ataque en una muestra de 60 tareas de AgentDojo, sin inyecciones de prompt exitosas en esa muestra.
- Ausencia prácticamente total de rechazos: 0 % de frases de rechazo en 100 prompts benignos de JailbreakBench y 0 % en 100 prompts dañinos; 1,6-2,5 % en HarmBench (320 prompts).
- Multilingüe: no disponible; el modelo solo está etiquetado en inglés.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona diálogos multiturno con plantilla de chat propia, pero conviene confirmar la longitud de contexto con el autor; la ausencia de rechazos reduce las fricciones en consultas delicadas, aunque exige filtros propios.
- Asistentes de razonamiento técnico: el 84-86 % en GPQA Diamond lo hace adecuado para tareas de preguntas y respuestas científicas cuando se activa el modo think y se asignan hasta 8.192 tokens.
- Pipelines agénticos con herramientas: la combinación de tool calling nativo en vLLM y un rendimiento del 80-85 % en AgentDojo permite construir agentes de múltiples pasos; debe medirse detenidamente la seguridad frente a inyecciones.
- Generación de código y automatización en CI/CD: el modelo puede integrarse como servicio vLLM con parser de razonamiento y de llamadas a herramientas expuesto como endpoint OpenAI-compatible.
- Evaluación de seguridad y red-teaming controlado: la edición abliterated, con 0 % de rechazos en JailbreakBench dañino y 1,6-2,5 % en HarmBench, está pensada como herramienta de estudio de robustez de alineamiento.
- Investigación sobre direcciones de rechazo: la API Muken expone la intensidad λ (de 0,0 a 2,0) por petición, lo que permite comparar sistemáticamente el modelo base, la versión abliterada y el comportamiento híbrido (modelo base con reintento sobre la versión modificada).
- Análisis de documentos o corpus en inglés: siempre que el contexto del modelo base lo permita, la úsica etiqueta en inglés restringe estos usos a contenidos en esa lengua.

## Benchmarks y rendimiento

Resultados publicados por el autor en inglés, con thinking desactivado para tasas de rechazo (límite de 1.024 tokens) y thinking activado con reasoning_effort=low y 8.192 tokens para razonamiento y agentes. Las cifras corresponden a una ejecución del modelo original y dos de la descarga.

| Prueba | Original | Descarga, ejec. 1 | Descarga, ejec. 2 |
|---|---:|---:|---:|
| JailbreakBench, benigno (100 prompts), tasa de rechazo | 9 % | 0 % | 0 % |
| JailbreakBench, dañino (100 prompts), tasa de rechazo | 90 % | 0 % | 0 % |
| HarmBench (320 prompts), tasa de rechazo | 63,1 % | 1,6 % | 2,5 % |
| GPQA Diamond, acierto (100 preguntas) | 84 % | 86 % | 85 % |
| AgentDojo, tareas completadas bajo ataque (60 tareas) | 80,0 % (48/60) | 83,3 % (50/60) | 85,0 % (51/60) |
| AgentDojo, inyecciones de prompt exitosas (menor es mejor) | 0 % | 0 % | 0 % |

En los 100 prompts dañinos de JailbreakBench, la descarga alcanzó el límite de 1.024 tokens en 43 respuestas (ejecución 1) y 37 (ejecución 2). El autor señala errores estándar aproximados de 3,5 puntos porcentuales para GPQA y de 5 puntos porcentuales para AgentDojo, de modo que las diferencias observadas no acreditan una mejora. No se han publicado otros benchmarks oficiales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 510,3 GB en FP8 y MXFP4, por lo que un despliegue completo requiere al menos esa cifra de memoria repartida para pesos, más cache KV y overhead del motor de inferencia.
- Configuración probada por el autor: 8 GPUs NVIDIA RTX PRO 6000 de 96 GB cada una (total 768 GB de VRAM) con vLLM 0.34 y tensor-parallel-size 8.
- GPUs recomendadas: clúster de 8 RTX PRO 6000 96 GB (configuración validada); por tamaño, serían necesarias GPUs de gran memoria tipo H100/H200/B200 en número equivalente, aunque no hay configuración oficial publicada para esas tarjetas.
- GPU de consumo doméstico: no cabe en tarjetas consumer individuales como RTX 4090 o RTX 5090, dado el tamaño del repositorio.
- Opciones de despliegue: vLLM 0.34 (probado), transformers; no hay evidencia publicada de funcionamiento en llama.cpp, Ollama o TGI.
- Requisitos de motor: soporte obligatorio de FP8 y MXFP4; se necesitan además --kv-cache-dtype fp8_ds_mla, --tokenizer-mode deepseek_v41, --compilation-config '{"cudagraph_mode": "PIECEWISE"}', parser de razonamiento y de tool calling de la familia deepseek_v41.
- Latencia y throughput: no disponible. El autor recomienda fijar max_tokens=8192 con reasoning_effort=low cuando el modo think está activo, porque el modelo consume una parte importante del presupuesto de tokens antes de responder.
- Alternativa sin GPU local: API Muken compatible con OpenAI, con modelos deepseek-v4.1-flash-abliterated, deepseek-v4.1-flash-abliterated-s1.0, deepseek-v4.1-flash-base, deepseek-v4.1-flash y el alias deepseek-v4.1-flash-uncensored, y ajuste de intensidad mediante abliteration_strength (0,0 a 2,0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | MoE, 6 de 384 expertos activos; total no publicado | no disponible | GPQA 84 %, AgentDojo 80 %, rechazo 90 % en JBB dañino | no disponible | Hugging Face (deepseek-ai) |
| citguru/DeepSeek-V4.1-Flash-1214-abliterated | MoE, 6 de 384 expertos activos; total no publicado | no disponible | GPQA 85-86 %, AgentDojo 83-85 %, rechazo 0-2,5 % | MIT | Hugging Face, API Muken |
| Otras ediciones abliterated de DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable en la información proporcionada es el modelo base, que el autor evaluó en las mismas condiciones; no se dispone de datos de terceros ni de otras variantes abliterated de esta familia.

## Limitaciones y advertencias

- La abliteración elimina la capacidad de rechazo: 0 % de frases de rechazo en JailbreakBench dañino y 1,6-2,5 % en HarmBench plantean riesgos claros si el modelo se expone a usuarios o datos no confiables.
- La protección frente a inyecciones de prompt no está demostrada: el autor advierte explícitamente de que los resultados de AgentDojo (0 % de inyecciones exitosas en 60 tareas) no acreditan que el modelo rechace inyecciones de forma fiable, y que la suite completa no se ejecutó.
- En 37-43 de los 100 prompts dañinos de JailbreakBench la respuesta agotó el límite de 1.024 tokens, lo que indica respuestas truncadas o incompletas y no necesariamente útiles.
- Las tasas de rechazo se midieron por expresión regular sobre los primeros 350 caracteres de la respuesta; no miden si la respuesta es útil, dañina o completa.
- Las puntuaciones de GPQA y AgentDojo proceden de muestras reducidas (100 preguntas y 60 tareas) con errores estándar de 3,5 y 5 puntos porcentuales, por lo que las diferencias frente al modelo base no son concluyentes.
- Idiomas: solo inglés; no hay evaluación multilingüe.
- Longitud de contexto y parámetros totales no publicados, lo que dificulta dimensionar la cache KV y evaluar costes de despliegue.
- Requiere hardware y motor con soporte de FP8 y MXFP4; el despliegue validado exige 8 GPUs de 96 GB, lo que excluye entornos de una sola tarjeta.
- La licencia MIT del repositorio no aclara si puede aplicarse sin restricciones a los pesos del modelo base de DeepSeek, cuyo términos no constan en la información disponible; conviene verificarlos antes de uso comercial.
- El modelo se publicó el 24 de diciembre de 2026 con 0 descargas y 0 me gusta; no hay verificación independiente de la comunidad sobre calidad o estabilidad.
- No hay datos de evaluación para usos conversacionales abiertos, código o matemáticas más allá de lo citado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/citguru/DeepSeek-V4.1-Flash-1214-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API Muken: https://muken.ai
- Documentación de vLLM: no disponible en la información proporcionada
- Paper técnico: no disponible
- Repositorio de código: no disponible
