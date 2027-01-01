# alfodaniello/Qwen3-Next-80B-A3B-Instruct-RedLite-GGUF

## Resumen

Qwen3-Next-80B-A3B-Instruct-RedLite-GGUF es una colección de cuantizaciones GGUF de 2 a 3 bits del modelo Qwen3-Next-80B-A3B-Instruct de Qwen (Alibaba), publicada por el usuario alfodaniello. No es un modelo nuevo, sino una reponderación de la cuantización: distribuye los bits de precisión de forma no uniforme para maximizar la calidad a un tamaño de archivo fijo, en lugar de aplicar una regla fija por tipo de tensor. Las versiones publicadas son F2 (19,32 GB, recomendada), E3 (19,30 GB) y G2 (33,54 GB, para equipos de 48 GB).

El modelo base es un MoE con 79.674.391.296 parámetros totales y aproximadamente 3.000 millones activos por token (denominación A3B), orientado a generación de texto conversacional. La motivación del paquete es hacer viable ejecutar un MoE de 80B en Apple Silicon con memoria unificada de 24 GB o 48 GB mediante el runtime nativo Red Lite (Metal), aunque los archivos son GGUF estándar y también cargan en llama.cpp.

La relevancia práctica está en las métricas publicadas: F2 reduce la perplejidad un 6,1 % frente a la cuantización IQ2_XXS equivalente de Bartowski, y G2 mejora un 0,65 % en texto y un 1,4 % en código frente a IQ3_XXS, validado con pruebas de paridad frente a llama.cpp y con decodificación especulativa MTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con capas DeltaNet y atención; tipo transformer híbrido según las referencias a proyecciones DeltaNet y atención en la model card |
| Parámetros totales | 79.674.391.296 (80B) |
| Parámetros activos | ~3B (Qwen3-Next-80B-A3B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF 2-bit clase (IQ1_M, IQ2_XS, IQ2_XXS, Q2_K) y 3-bit clase (IQ3_XXS, IQ3_S), más mezclas Q4_K / Q5_K / Q6_K / Q8_0 en tensores densos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en el repo) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Next-80B-A3B-Instruct es una red de mezcla de expertos con 512 expertos enrutados por capa (un token lee 10 de 512 expertos por capa) y expertos compartidos, según la descripción de la model card. Incorpora capas DeltaNet junto con mecanismos de atención clásicos, lo que la sitúa dentro de las arquitecturas híbridas lineales/attention. La información disponible no detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovación de este repositorio no está en el entrenamiento, sino en el método de cuantización. Partiendo del Q8_0 de Bartowski y su matriz de importancia (`imatrix.gguf`), se asigna IQ2_XS a las capas cuyos expertos reciben más energía en la matriz de importancia (las capas 40–47 en F2, 37–47 en E3), en lugar de seguir la regla fija de Bartowski (capas 0–5 y 43–47). Además, los tensores densos que Bartowski dejaba en IQ2_XXS se elevan a Q4_K: pesan solo unos 290 MiB, pero se leen en cada token, mientras que un token solo activa 10 de 512 expertos por capa. La cuantización de G2 cambia los expertos enrutados de `ffn_down` en todas las capas y de `ffn_gate`/`ffn_up` en las capas 24–47 a IQ3_S (3,44 bits), manteniendo el resto en IQ3_XXS.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y código: la model card reporta mediciones de perplejidad específicas sobre un corpus de 90 fragmentos de código para G2.
- Integración con runtime Metal nativo (Red Lite) con decodificación especulativa MTP (multi-token prediction).
- Compatibilidad con llama.cpp: los archivos son GGUF estándar y pasan pruebas de paridad de logits y tokens greedy frente a llama.cpp.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidad especial: modo de etiquetas think del modelo Instruct original; no se detalla su comportamiento en la información disponible.

## Casos de uso

- Asistencia conversacional local en Apple Silicon: un Mac con 24 GB de memoria unificada puede cargar F2 (19,32 GB) y ejecutar un MoE de 80B con ~3B activos a 44–108 tok/s según chip y configuración, sin depender de servicios en la nube.
- Desarrollo de código en local: G2 mejora un 1,4 % la perplejidad en un corpus de código frente a IQ3_XXS, lo que lo hace adecuado para autocompletado y revisión de fragmentos de código en equipos con 48 GB de memoria.
- Procesamiento de prompts largos en Mac de 48 GB: con decodificación especulativa MTP, G2 alcanza 90,7 tok/s en M4 Max; adecuado para tareas donde el coste dominante es la generación tras un prompt extenso.
- Evaluación de métodos de cuantización: los archivos F2, E3 y G2 con sus métricas de perplejidad, pruebas t emparejadas y números de coincidencia con la API de Qwen sirven como referencia reproducible para investigadores que comparan esquemas de cuantización no uniformes.
- Integración en pipelines con llama.cpp: al ser GGUF estándar y pasar pruebas de paridad de logits y tokens frente a llama.cpp, se pueden desplegar en servidores con llama.cpp sin cambios en las herramientas existentes.
- Prototipado con Red Lite y Homebrew: instalación con `brew tap alfofire2/redlite`, `brew install redlite` y `redlite download 24gb`, orientada a pruebas rápidas de chat local con el modelo base.
- Referencia de arranque en agentes locales: el tag `endpoints_compatible` y el pipeline `text-generation` permiten exponer el modelo mediante una API compatible con OpenAI usando servidores GGUF, aunque las capacidades de tool calling no están documentadas en la información disponible.

## Benchmarks y rendimiento

| Métrica | Bartowski IQ2_XXS (esquema reproducido) | E3 | F2 |
|---|---:|---:|---:|
| Tamaño | 19,30 GB | 19,30 GB | 19,32 GB |
| Perplejidad (111 fragmentos, contexto 512) | 16,370 | 16,216 | 15,379 (−6,1 %) |
| Prueba emparejada por fragmento | — | vs Bartowski: t = −3,91, mejor en 72/111 | vs E3: t = −14,9, mejor en 103/111 |
| Respuestas greedy idénticas a la API de Qwen | 2 | 4 | 5 |
| Palabras coincidentes con la API desde el inicio | 12,6 % | 13,6 % | 15,2 % |

| Métrica | Bartowski IQ3_XXS | G2 |
|---|---:|---:|
| Tamaño | 31,73 GB | 33,54 GB |
| Perplejidad, texto (111 fragmentos) | 14,292 | 14,199 (−0,65 %, t = −3,5) |
| Perplejidad, código (90 fragmentos) | 1,975 | 1,948 (−1,4 %, t = −5,5) |
| Decodificación con MTP en M4 Max (mediana de 6 prompts) | 89,3 tok/s | 90,7 tok/s |

Variantes probadas y descartadas por el autor: densos en IQ3_XXS con IQ2_XS en capas 38–47 (perplejidad 15,419, indistinguible de F2); IQ2_XS en capas 0–2 y 40–47 (16,326); IQ2_XS en todas las down projections (3 % más grande, 16,423); G3 (densos en Q8_0, −1,0 % / −1,7 %, demasiado grande para mantener MTP en 48 GB); G1 (densos en Q8_0 solo, −0,4 %).

Velocidad con Red Lite 0.9.2–0.9.5: F2 en M4 Max 48 GiB con todos los expertos residentes pasa de 94,3 a 108,4 tok/s (Red Lite 0.9.1 → 0.9.3); Bartowski IQ2_XXS pasa de 83,5 a 90,9 tok/s en M4 Max y de 46,3 a 53,3 tok/s en M4 Pro 24 GiB. Con decodificación especulativa MTP en M4 Pro, F2 alcanza 54,8 / 58,2 / 48,9 tok/s frente a 50,8 / 58,0 / 47,0 de E3 en tres prompts. Decodificación plana: F2 es un 3 % más lento que E3 (82,8 vs 85,2 tok/s en M4 Max; 44,5 vs 45,8 tok/s en M4 Pro 24 GiB). Ingesta de prompts en G2 con prompts de 25K tokens: 401–676 tok/s frente a 596–638 de IQ3_XXS.

## Requisitos de hardware

- F2 (19,32 GB): pensado para Apple Silicon con 24 GB de memoria unificada; en M4 Pro 24 GiB rinde 44,5 tok/s en decodificación plana y hasta 58,2 tok/s con MTP.
- E3 (19,30 GB): mismo perfil que F2, ligeramente más rápido en decodificación plana (45,8 tok/s en M4 Pro 24 GiB).
- G2 (33,54 GB): pensado para Mac con 48 GB de memoria unificada (M4 Max 48 GiB: 90,7 tok/s con MTP). Con prompts largos (~25K tokens) y otras aplicaciones abiertas puede hacer swap.
- GPU no Apple: no disponible en la información proporcionada; los GGUF deberían cargar en llama.cpp, pero no se documentan pruebas ni VRAM estimada para CUDA.
- Opciones de despliegue: Red Lite (runtime native Metal, instalación vía Homebrew desde el tap `alfofire2/redlite`), llama.cpp (pruebas de paridad de logits y tokens greedy superadas). vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: ver tabla de benchmarks; el prompt ingestion en G2 varía entre 401 y 676 tok/s según el número de tokens y la carga del sistema.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Next-80B-A3B-Instruct-RedLite-GGUF (F2) | 80B totales / ~3B activos | No disponible | 19,32 GB, perplejidad 15,379 | Apache 2.0 | Mejor calidad a tamaño IQ2_XXS |
| Qwen3-Next-80B-A3B-Instruct (GGUF IQ2_XXS, Bartowski) | 80B totales / ~3B activos | No disponible | 19,30 GB, perplejidad 16,370 | Apache 2.0 | Esquema de cuantización uniforme por regla |
| Qwen3-Next-80B-A3B-Instruct (GGUF IQ3_XXS, Bartowski) | 80B totales / ~3B activos | No disponible | 31,73 GB, perplejidad 14,292 (texto) | Apache 2.0 | Referencia para 48 GB; G2 lo mejora en 0,65 % |
| Qwen/Qwen3-Next-80B-A3B-Instruct (original) | 80B totales / ~3B activos | No disponible | Q8_0 de referencia, >80 GB | Apache 2.0 | Base de todas las cuantizaciones |

## Limitaciones y advertencias

- Las cuantizaciones de 2 bits tienen pérdida de calidad frente al modelo en mayor precisión: F2 alcanza solo un 15,2 % de coincidencia de palabras con la API de Qwen desde el inicio del texto, y solo 5 respuestas greedy son idénticas a la API.
- Los datos de rendimiento proceden exclusivamente de Apple Silicon (M4 Max, M4 Pro) con el runtime Red Lite; no hay mediciones publicadas en GPU NVIDIA ni en otros runtimes.
- G2 en equipos de 48 GB con prompts de ~25K tokens y otras aplicaciones abiertas puede recurrir a swap, con una caída de velocidad de ingestión (401–676 tok/s frente a 596–638 tok/s de IQ3_XXS); para prompts muy largos IQ3_XXS es más estable.
- Las dos diferencias de argmax en contexto largo de G2 frente a llama.cpp están cerca de empate, lo que implica divergencias de tokens en umbrales de decisión.
- La model card no documenta sesgos, riesgos de alucinación, límites de contexto ni idiomas soportados del modelo base.
- La licencia Apache 2.0 permite uso comercial; sin embargo, la cuantización se distribuye sin garantías y el autor no ofrece SLA.
- Solo hay 1 like y 2.975 descargas en el Hub: la validación externa es limitada y conviene reproducir las pruebas de perplejidad y paridad antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alfodaniello/Qwen3-Next-80B-A3B-Instruct-RedLite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Runtime Red Lite: https://github.com/alfofire2/red-lite
- Documentación de método F2/E3 (dev54): https://github.com/alfofire2/red-lite/blob/main/docs/REDLITE_DEV54_QUANT_MIX.md
- Documentación de precisión en tensores densos (dev58): https://github.com/alfofire2/red-lite/blob/main/docs/REDLITE_DEV58_DENSE_PRECISION.md
- Documentación de G2 (dev64): https://github.com/alfofire2/red-lite/blob/main/docs/REDLITE_DEV64_48GB.md
