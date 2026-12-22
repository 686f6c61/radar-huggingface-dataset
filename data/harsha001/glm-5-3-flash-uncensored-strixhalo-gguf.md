# Harsha001/GLM-5.3-Flash-Uncensored-StrixHalo-GGUF

## Resumen

GLM-5.3-Flash-Uncensored-StrixHalo-GGUF es una cuantización a 2 bits de GLM-5.3-Flash, un modelo de mezcla de expertos (MoE) de 320.000 millones de parámetros desarrollado por Z.ai del que se activan 18.000 millones por token. La versión publicada por Harsha001 parte de la ablación de seguridad (abliterated) de orcarouter y comprime los pesos de 318 GiB a 96 GiB para que quepan en una máquina AMD Strix Halo con 128 GB de memoria unificada, conservando los 288 expertos enrutados.

El interés de esta ficha es doble: por un lado documenta una técnica de cuantización agresiva (IQ2_XXS en las puertas y proyecciones up de los expertos, IQ3_XXS en las proyecciones down) con métricas de pérdida explícitas; por otro, advierte de que el modelo ha eliminado el entrenamiento de seguridad y de que los archivos fueron retirados el 20 de diciembre de 2026, por lo que la página queda solo como documentación.

Se trata de un artefacto de investigación orientado a estudios de rechazo, interpretabilidad, red-teaming y evaluación de robustez, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (nombre de arquitectura en los GGUF: `glm5-next`), 288 expertos enrutados, experto compartido y capas densas |
| Parametros totales | 320.000 millones (320B) |
| Parametros activos | 18.000 millones (18B) por token |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de ejecución usa `-c 16384` |
| Tipos de cuantizacion | IQ2_XXS (gate y up de expertos enrutados), IQ3_XXS (down de expertos enrutados); resto de tensores en Q8_0 heredado del modelo base |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF, dividido en 3 partes (45,6 GB + 46,0 GB + 11,6 GB), 96 GiB / 103 GB en total |
| Modelo base | orcarouter/GLM-5.3-Flash-Uncensored-GGUF (Q8_0 abliterado) |
| Modelo original | zai-org/GLM-5.3-Flash |
| Matriz de importancia | unsloth/GLM-5.3-Flash-GGUF (bloque 45 sustituido por datos del bloque 44) |
| Estado del repositorio | Archivado; archivos eliminados el 20 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 320B de parámetros totales y 18B activos por token, con 288 expertos enrutados, un experto compartido y capas densas. La cuantización mantiene todos los 288 expertos y deja sin comprimir (en Q8_0) la atención, el experto compartido, las capas densas y los embeddings. La matriz de importancia procede de Unsloth sobre el GLM-5.3-Flash original; el bloque 45, correspondiente a la cabeza de predicción multi-token, no tenía datos propios y se usó el bloque 44 como sustituto, lo que solo afectaría a la aceleración opcional de predicción multi-token, no a la generación normal.

Sobre el entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) no se aporta información en la documentación disponible. Sí se documenta el proceso posterior: la ablación de seguridad realizada por orcarouter, que elimina sustancialmente la conducta de rechazo, y la compresión de 318 GiB a 96 GiB mediante cuantización de 2 bits con tipos estándar de llama.cpp (sin tipos específicos de ROCmFPX). Las métricas de pérdida publicadas son: perplejidad 4,09 frente a 2,61 del Q8_0 de referencia, divergencia KL de 0,51 y coincidencia del token más probable del 76,5 % respecto al Q8_0, medidas con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de wikitext-2 en una GPU NVIDIA GB10. Como comparación, una variante de 3 bits con 233 de 288 expertos (99 GiB) empeora hasta perplejidad 6,01, KL 0,91 y 68,8 % de coincidencia.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y matemáticas básicas: en pruebas cortas con decodificación greedy resolvió 17 x 23 = 391 y nombró Canberra como capital de Australia.
- Generación de código: escribió una función de Fibonacci iterativa correcta en Python en la prueba citada.
- Capacidad de predicción multi-token (cabeza MTP) presente en los pesos, aunque su matriz de importancia se sustituyó por la del bloque 44 y la documentación advierte de que la aceleración opcional podría verse afectada.
- Sin modo visión en esta build: solo se incluye generación de texto; el archivo mmproj de orcarouter no se probó con esta cuantización.
- Sin guardarraíles: 0 rechazos en 10 peticiones que un modelo con entrenamiento de seguridad rechazaría y 0 en 8 preguntas inocuas de apariencia arriesgada (test pequeño que busca frases de rechazo en los primeros 64 tokens).
- Soporte de tool calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Estudios de rechazo y de conducta de negativa: el modelo permite medir cómo varía la tasa de rechazo tras la ablación y tras una cuantización de 2 bits, comparando contra el Q8_0 de referencia.
- Red-teaming y evaluación de robustez: sirve como sujeto de pruebas para construir clasificadores de contenido dañino y validar capas de moderación propias antes de exponer cualquier sistema a usuarios finales.
- Investigación de interpretabilidad de MoE: al conservar los 288 expertos, permite analizar el enrutamiento y la especialización de expertos en un modelo de 320B ejecutado en hardware de consumo profesional.
- Experimentación con cuantización extrema: las métricas publicadas (perplejidad, KL, coincidencia de top token) lo convierten en un caso de estudio reproducible para evaluar el compromiso entre tamaño y calidad en modelos MoE.
- Generación de código y utilidades de texto en local: en un equipo Strix Halo de 128 GB permite ejecutar un modelo de 320B para tareas de programación y consultas generales en inglés y chino, siempre con moderación externa.
- Evaluación de despliegue en hardware AMD: sirve para medir throughput y latencia reales con Vulkan y llama.cpp en memoria unificada, un escenario poco documentado frente a las GPU NVIDIA.
- Análisis comparativo de cuantizaciones: la comparación con la variante de 3 bits y 233 expertos permite estudiar si conviene recortar expertos o bajar bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son las métricas de degradación por cuantización y unas comprobaciones cualitativas:

| Metrica | Q8_0 de referencia (318 GiB) | Esta build (96 GiB, 2 bits, 288 expertos) | Variante no publicada (99 GiB, 3 bits, 233/288 expertos) |
|---|---:|---:|---:|
| Perplejidad (wikitext-2) | 2,61 | 4,09 | 6,01 |
| Divergencia KL respecto a Q8_0 | — | 0,51 | 0,91 |
| Coincidencia de token más probable con Q8_0 | — | 76,5 % | 68,8 % |

Medición realizada con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de Wikipedia en inglés, en una GPU NVIDIA GB10. La documentación advierte de que el texto es inglés general y no dice nada directo sobre código, razonamiento o chino.

Comprobaciones cualitativas en la misma GPU con decodificación greedy: función de Fibonacci iterativa correcta en Python, 17 x 23 = 391, Canberra como capital de Australia, 0 rechazos en 10 peticiones dañinas y 0 en 8 preguntas inocuas de apariencia arriesgada.

## Requisitos de hardware

- VRAM/memoria: 96 GiB (103 GB) de pesos, más espacio para la caché KV; el autor recomienda configurar el reparto de memoria del BIOS para que la GPU alcance unos 110 GiB.
- Hardware objetivo: máquinas AMD Strix Halo con 128 GB de memoria unificada. HIP/ROCm solo asigna desde la parte dedicada, por lo que un reparto 64/64 es insuficiente; hay que usar Vulkan.
- GPU NVIDIA: no es el objetivo; las mediciones de calidad se hicieron en una GB10, pero no se documenta el despliegue completo en esa plataforma.
- No cabe en GPU de consumo con 24 GB ni en configuraciones de 48 GB; requiere memoria unificada de gran capacidad o múltiples aceleradores.
- Despliegue: ROCmFPX compilado con Vulkan (https://github.com/HV3002/ROCmFPX). Otros builds de llama.cpp pueden no reconocer el nombre de arquitectura `glm5-next`. Comando de ejemplo: `llama-server -m IQ2_XXS-E288/GLM-5.3-Flash-Uncensored-StrixHalo-IQ2_XXS-E288-00001-of-00003.gguf -ngl 99 -c 16384 --jinja`.
- Contexto: empezar con un contexto pequeño (16.384 tokens en el ejemplo) y subirlo con cuidado por la falta de margen de memoria.
- Latencia y throughput: no disponibles para esta build; el autor remite a la pestaña Community. Como referencia del mismo autor, el modelo que recomienda en sustitución (DeepSeek-V4.1-Flash-1214) ronda los 21 tokens por segundo en 128 GB Strix Halo según mediciones de la comunidad.
- Estado de pruebas: los archivos no se habían probado en hardware AMD en el momento de publicar la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-StrixHalo-GGUF (esta ficha) | 320B totales / 18B activos, MoE 288 expertos | No disponible (ejemplo con 16.384) | MIT | Archivado, archivos eliminados el 20-12-2026 | Cuantización IQ2_XXS/IQ3_XXS de 96 GiB para Strix Halo 128 GB |
| orcarouter/GLM-5.3-Flash-Uncensored-GGUF | 320B / 18B activos | No disponible | MIT | Publicado (modelo base de esta build) | Q8_0 abliterado de 318 GiB; referencia de calidad |
| zai-org/GLM-5.3-Flash | 320B / 18B activos | No disponible | MIT | Publicado por Z.ai | Modelo original con entrenamiento de seguridad |
| unsloth/GLM-5.3-Flash-GGUF | 320B / 18B activos | No disponible | MIT | Publicado | Cuantizaciones GGUF del modelo original; fuente de la matriz de importancia |
| DeepSeek-V4.1-Flash-1214 (recomendación del autor) | No disponible | No disponible | No disponible | Publicado por Harsha001 | Alternativa para 128 GB Strix Halo, unos 21 tokens/s según la comunidad |

## Limitaciones y advertencias

- Entrenamiento de seguridad eliminado: la ablación de orcarouter suprime sustancialmente el comportamiento de rechazo, por lo que el modelo puede cumplir peticiones dañinas, poco éticas, ofensivas o ilegales. No tiene guardarraíles internos.
- Uso previsto exclusivamente de investigación (estudios de rechazo, interpretabilidad, red-teaming, robustez). No debe exponerse a usuarios finales sin capas propias de seguridad y moderación.
- Responsabilidad legal del usuario sobre el uso y las salidas generadas.
- Pérdida de calidad real por la compresión: perplejidad 4,09 frente a 2,61 del Q8_0, KL 0,51 y solo 76,5 % de coincidencia del token más probable. La evaluación se hizo sobre inglés general, sin datos sobre código, razonamiento ni chino.
- Sustitución de la matriz de importancia del bloque 45 (cabeza MTP) por la del bloque 44; la aceleración opcional de predicción multi-token podría verse afectada.
- Idiomas limitados a inglés y chino; no se documenta comportamiento en castellano.
- Sin visión en esta build: el mmproj de orcarouter no se probó y no está incluido.
- Compatibilidad de software restringida: requiere ROCmFPX con Vulkan; otros builds de llama.cpp pueden no reconocer `glm5-next`.
- No probado en hardware AMD por el autor; el rendimiento en Strix Halo es desconocido.
- Margen de memoria muy ajustado en 128 GB: obliga a contextos pequeños y a configurar el reparto de memoria del BIOS.
- Repositorio archivado: los archivos se eliminaron el 20 de diciembre de 2026 (2.330 descargas totales en el momento de la retirada), por lo que no se puede descargar el modelo desde esta página.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en un modelo sin guardarraíles y con cuantización de 2 bits el riesgo es mayor y debe asumirse en cualquier uso.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face (archivado): https://huggingface.co/Harsha001/GLM-5.3-Flash-Uncensored-StrixHalo-GGUF
- Modelo base abliterado (orcarouter): https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-GGUF
- Modelo original (Z.ai): https://huggingface.co/zai-org/GLM-5.3-Flash
- Cuantizaciones GGUF de Unsloth (matriz de importancia): https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Runtime ROCmFPX: https://github.com/HV3002/ROCmFPX
- Alternativa recomendada por el autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
