# MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF

## Resumen

`MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF` es una colección de cuantizaciones GGUF del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario MouseWurX (revisión del modelo base `c93e56b88723044caa5fb44d752795e41f7a0cc8`). El modelo base es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) de Qwen, con 35B parámetros totales y 3B parámetros activos por token, según se desprende de la nomenclatura `35B-A3B` del identificador. Esta ficha se centra en la variante cuantizada "WickTrim", que aplica una metodología propia del autor (planificación de presupuesto por capas, matrices de importancia y redondeo aprendido) para producir archivos GGUF del mismo tamaño que los de llama.cpp estándar pero con menor divergencia KL respecto al modelo BF16 completo.

La relevancia de esta publicación es metodológica: el autor demuestra que, manteniendo el tamaño exacto de archivo de las cuantizaciones estándar de llama.cpp (IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M), es posible reducir la divergencia KL entre un 22% y un 41% frente al modelo BF16 de referencia, medido sobre wikitext-2 y sobre código fuente C/C++ de llama.cpp. Los archivos están pensados para su uso con llama.cpp y son solo de texto (no multimodal). La licencia declarada es Apache 2.0, heredada del modelo base.

El repositorio tiene un tamaño total de 209,3 GB (suma de todos los archivos publicados, incluidas versiones anteriores) y registra 278 descargas y 0 likes en el momento de la consulta. No se dispone de información sobre el pipeline, los idiomas soportados ni la longitud de contexto del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles internos no disponibles |
| Parametros totales | 35B (según nomenclatura del identificador `Qwen4-35B-A3B`) |
| Parametros activos | 3B (según nomenclatura del identificador `Qwen4-35B-A3B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M (GGUF, con planificación WickTrim e imatrix; también existen variantes "Uncensored" de la versión anterior) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen4-35B-A3B (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`) |
| Tamaño del repositorio | 209,3 GB (todos los archivos) |
| Modalidad | Solo texto |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un modelo MoE de Qwen con 35B parámetros totales y 3B activos por token. La model card de esta cuantización no describe la arquitectura interna del modelo base (número de capas, dimensión de atención, mecanismo de enrutamiento de expertos, etc.), por lo que esos datos no están disponibles en la información proporcionada. Tampoco se detallan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones técnicas del modelo original.

La innovación destacable de esta publicación es el método de cuantización WickTrim, desarrollado por MouseWurX. El método combina tres elementos: (1) una planificación exacta del presupuesto de bits por capa (el autor indica que el presupuesto exacto del planificador proviene del trabajo GSQ-RCO de ISTA DASLab), (2) matrices de importancia (imatrix) calculadas sobre texto de Wikipedia y código fuente de la propia aplicación del autor, distintas de los textos de evaluación, y (3) un esquema de redondeo aprendido ("learned rounding"). El resultado son archivos GGUF del mismo tamaño que los de llama.cpp estándar pero con menor divergencia KL respecto al modelo BF16. Los archivos se generaron con los kits de investigación del autor, no con el programa empaquetado. El autor también menciona que las tablas n-gram de palabras se almacenan en RAM y no se incluyen en el tamaño de los archivos (a diferencia de la publicación de ISTA DASLab, que las guarda a 8 bits).

## Capacidades

- Generación de texto en modo conversacional (etiqueta `conversational` en el repositorio).
- Razonamiento y generación de código: la evaluación del autor mide divergencia KL sobre código fuente C/C++ de llama.cpp, lo que indica que el modelo base es capaz de manejar código, aunque no se detallan capacidades específicas de tool calling o function calling.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la publicación indica explícitamente que es un modelo solo de texto.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`.

## Casos de uso

- Despliegue local en equipos con GPU de consumo: los archivos IQ3_XXS (25,82 GB) e IQ4_XS (30,85 GB) permiten ejecutar un modelo MoE de 35B parámetros totales en tarjetas con 24-32 GB de VRAM, algo inviable con el modelo BF16 completo. El uso sería mediante llama.cpp u Ollama para asistentes de texto en local.
- Servicio de chat conversacional con presupuesto de memoria ajustado: la variante IQ3_XXS de 25,82 GB ofrece una divergencia KL de 0,160 frente al BF16, con un 84,1% de coincidencia en la palabra más probable, lo que la hace adecuada para aplicaciones donde el coste de memoria es crítico y se tolera una pérdida moderada de fidelidad.
- Generación de código asistida en entornos con recursos limitados: la evaluación sobre código C/C++ muestra KLD de 0,090 para IQ4_XS y 0,062 para Q4_K_M, lo que respalda su uso en autocompletado o revisión de código cuando no se dispone de GPU de datacenter.
- Investigación en cuantización de modelos MoE: el repositorio publica métricas detalladas (KLD, coincidencia de palabra más probable, velocidad de escritura) que sirven como referencia para comparar métodos de cuantización (WickTrim frente a llama.cpp estándar y GSQ-RCO de ISTA DASLab).
- Evaluación comparativa de calidad de cuantizaciones: los archivos permiten reproducir las mediciones de divergencia KL sobre wikitext-2 y código fuente, útiles para validar pipelines de cuantización propios.
- Despliegue en servidores con GPU H200 para cargas de escritura rápida: el autor reporta velocidades de escritura de 157-173 t/s en una H200 alquilada, lo que permite estimar el rendimiento en entornos de producción con hardware similar.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la divergencia KL (KLD) frente al modelo BF16 completo, medida sobre 32 fragmentos de 2.048 tokens de wikitext-2, y sobre código fuente C/C++ de llama.cpp. La métrica "same top word" indica la frecuencia con la que ambos modelos eligen la misma palabra más probable. Las velocidades se midieron en una NVIDIA H200 alquilada.

| Archivo | Tamaño | KLD wikitext-2 | Same top word | KLD código | Velocidad escritura |
|---|---|---|---|---|---|
| WICK-3-R IQ3_XXS | 25,82 GB | 0,160 | 84,1% | 0,189 | 157 t/s |
| IQ3_XXS (mismo plan, redondeo ordinario) | 25,82 GB | 0,182 | 83,2% | 0,206 | 161 t/s |
| IQ3_XXS stock llama.cpp (imatrix) | 25,82 GB | 0,266 | 79,3% | 0,265 | 157 t/s |
| WICK-4-R IQ4_XS | 30,85 GB | 0,063 | 90,0% | 0,090 | 170 t/s |
| IQ4_XS (mismo plan, redondeo ordinario) | 30,85 GB | 0,069 | 89,5% | 0,089 | 170 t/s |
| IQ4_XS stock llama.cpp (imatrix) | 30,85 GB | 0,098 | 87,4% | 0,108 | 176 t/s |
| WICK-4-R Q4_K_M | 33,29 GB | 0,049 | 91,2% | 0,062 | 173 t/s |
| Q4_K_M (mismo plan, redondeo ordinario) | 33,29 GB | 0,053 | 90,7% | 0,063 | 175 t/s |
| Q4_K_M stock llama.cpp (imatrix) | 33,29 GB | 0,082 | 88,3% | 0,093 | 184 t/s |
| WICK-5-R Q5_K_M | 36,81 GB | 0,034 | 92,2% | 0,042 | 171 t/s |
| Q5_K_M (mismo plan, redondeo ordinario) | 36,81 GB | 0,037 | 92,2% | 0,043 | 170 t/s |
| Q5_K_M stock llama.cpp (imatrix) | 36,81 GB | 0,044 | 91,4% | 0,051 | 180 t/s |

Comparación con la publicación de ISTA DASLab (GSQ-RCO), a tamaños sin la tabla n-gram:

| Archivo | Tamaño sin tabla n-gram | KLD wikitext-2 | Same top word | KLD código | Velocidad |
|---|---|---|---|---|---|
| ISTA DASLab GSQ-RCO IQ3_XXS (publicado) | 15,53 GB | 0,116 | 86,8% | 0,128 | 168 t/s |
| Plan WickTrim a ese tamaño, redondeo ordinario | 15,53 GB | 0,138 | 85,4% | 0,158 | 170 t/s |
| Capas de ISTA DASLab con tablas y cabeza de WickTrim | 14,36 GB | 0,165 | 83,8% | 0,185 | 157 t/s |
| WICK-3-R (3 bits) | 14,29 GB | 0,160 | 84,1% | 0,189 | 157 t/s |

El autor indica que la reducción de KLD de WickTrim frente a llama.cpp stock es del 40% en IQ3_XXS, 36% en IQ4_XS, 41% en Q4_K_M y 22% en Q5_K_M. La velocidad de escritura de WickTrim es del 97% (IQ4_XS), 94% (Q4_K_M) y 95% (Q5_K_M) respecto al archivo stock del mismo tamaño. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el autor indica explícitamente que la velocidad en tarjetas domésticas, el contexto que cabe y las puntuaciones de tareas "no están probadas en nuestro laboratorio, ya que aún no las hemos probado". Como referencia, los tamaños de archivo publicados son 25,82 GB (IQ3_XXS), 30,85 GB (IQ4_XS), 33,29 GB (Q4_K_M) y 36,81 GB (Q5_K_M), a los que hay que sumar el espacio de contexto y la tabla n-gram en RAM.
- GPU recomendadas: el autor midió velocidades de escritura en una NVIDIA H200 alquilada (157-173 t/s). No se reportan mediciones en otras GPU.
- GPU de consumo: no hay datos confirmados; por tamaño de archivo, IQ3_XXS (25,82 GB) e IQ4_XS (30,85 GB) podrían caber en tarjetas de 32 GB o superiores, pero el autor no lo ha verificado.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); el repositorio incluye la etiqueta `endpoints_compatible`. No se detallan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: solo se publican velocidades de escritura de archivo (157-173 t/s en H200), no latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF | 35B totales / 3B activos | no disponible | GGUF (IQ3_XXS a Q5_K_M) | Apache 2.0 | Hugging Face (278 descargas) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | GGUF (GSQ-RCO) | Apache 2.0 (heredada del base) | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |
| Cuantizaciones stock de llama.cpp del mismo base | 35B totales / 3B activos | no disponible | GGUF (IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M) | Apache 2.0 | Generadas localmente con llama.cpp |

La comparativa se limita al mismo modelo base en distintas cuantizaciones, ya que no se dispone de datos de modelos de otros fabricantes en la información proporcionada. Frente a ISTA DASLab, el autor reporta que su archivo de 3 bits (14,29 GB, KLD 0,160) queda ligeramente por detrás del GSQ-RCO de 15,53 GB (KLD 0,116), pero con un tamaño menor; frente a llama.cpp stock, WickTrim reduce la KLD entre un 22% y un 41% al mismo tamaño de archivo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el autor solo reporta métricas de divergencia KL respecto al BF16, no evaluaciones de veracidad.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; el modelo es solo de texto.
- Restricciones de licencia: Apache 2.0, heredada del modelo base; se permite uso comercial con atribución y aviso de licencia.
- Caveats para producción: el autor indica explícitamente que la velocidad en tarjetas domésticas, el contexto que cabe y las puntuaciones de tareas no están probadas. Las mediciones de KLD se hicieron sobre wikitext-2 y código fuente de llama.cpp, y el redondeo y la imatrix se calcularon sobre textos distintos (otras páginas de Wikipedia y código fuente de la app del autor), lo que puede favorecer ligeramente la evaluación en wikitext-2. La versión anterior del repositorio ("Uncensored") sigue publicada y puede generar confusión sobre qué archivos son la versión actual. El repositorio ocupa 209,3 GB en total por incluir versiones antiguas. Los archivos están pensados para llama.cpp; no hay garantía de compatibilidad con otros motores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Publicación comparable de ISTA DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Vídeo explicativo de WickTrim: https://www.youtube.com/watch?v=-PIdIcnToFA
- Paper de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Repositorio GitHub de WickTrim: https://github.com/MouseWurX/WickTrim
- Revisión anterior del repositorio (Uncensored): https://huggingface.co/MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF/tree/c082aa9a
