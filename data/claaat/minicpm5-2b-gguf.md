# claaat/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es una colección de cuantizaciones en formato GGUF del modelo base openbmb/MiniCPM5-2B, publicada por el usuario claaat. Su propósito es ofrecer versiones ligeras del modelo original listas para ejecutarse con llama.cpp, Ollama y LM Studio, facilitando la inferencia en hardware de consumo. El modelo original pertenece a la familia MiniCPM de OpenBMB y cuenta con 2.516.756.480 parámetros.

La aportación diferencial de esta publicación es un proceso de cuantización propio que emplea matrices de importancia (imatrix) optimizadas por tamaño: en lugar de aplicar la mezcla estándar de llama.cpp, se midió el daño de cada matriz y se asignaron más bits a las partes sensibles. Según el autor, la versión Q4_K_M presenta una distancia KL de 0,0433 frente al original, un 39% menor que la mezcla habitual de mismo tamaño (0,0706).

La relevancia de esta ficha radica en que permite evaluar rápidamente el compromiso entre tamaño de archivo y fidelidad al modelo original, con métricas concretas publicadas por el autor (distancia KL y porcentaje de coincidencia en la siguiente palabra) para cinco niveles de cuantización y para una alternativa de referencia como bartowski/MiniCPM5-2B-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base openbmb/MiniCPM5-2B; publicación limitada a cuantizaciones GGUF) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Esta publicación no introduce un modelo nuevo, sino cuantizaciones del modelo base openbmb/MiniCPM5-2B. No se proporciona información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la ficha del modelo original y no aparecen en la información disponible.

La innovación técnica destacable está en el proceso de cuantización: el autor generó los archivos con llama.cpp (versión b13865) y aplicó matrices de importancia para todos los tamaños inferiores a Q8_0. Para los tamaños tabulados, se midió el daño de cada matriz y se asignaron más bits a las matrices sensibles, en lugar de usar la mezcla estándar de llama.cpp del mismo tamaño. El test de evaluación utiliza 20.440 tokens de texto (Wikipedia, preguntas en varios idiomas, instrucciones y tareas de Python), sin usar ese texto para construir los archivos.

## Capacidades

- Generación de texto conversacional (el modelo está marcado como "conversational" y con pipeline text-generation).
- Capacidad de razonamiento y código heredada del modelo base, aunque no se ofrecen métricas específicas en esta publicación.
- Compatible con endpoints de Hugging Face.
- Ejecutable con llama.cpp, Ollama y LM Studio.
- No incluye archivos para visión o audio: la publicación es solo de texto.

## Casos de uso

- Ejecución local en portátil o máquina de consumo: la versión Q4_K_M (1,56 GB) permite cargar un modelo de 2,5B parámetros en RAM o VRAM modesta, con una fidelidad del 89,9% en coincidencia de siguiente palabra respecto al original.
- Despliegue en Ollama o LM Studio: los comandos `ollama run hf.co/claaat/MiniCPM5-2B-GGUF:Q4_K_M` y la búsqueda en LM Studio permiten integrar el modelo como asistente local sin infraestructura de servidor.
- Integración en llama-cli para prototipado: `llama-cli -hf claaat/MiniCPM5-2B-GGUF:Q4_K_M` facilita pruebas rápidas de prompts conversacionales desde terminal.
- Selección de cuantización según presupuesto de calidad: el autor publica la distancia KL y el porcentaje de coincidencia por tamaño, de modo que un equipo puede decidir entre Q3_K_M (1,29 GB, 84,7% de coincidencia) y Q8_0 (2,68 GB, 98,0%) según los recursos disponibles.
- Evaluación comparativa de cuantizadores: los datos permiten contrastar la mezcla propia frente a la estándar de llama.cpp (Q4_K_M: 0,0433 frente a 0,0706) y frente a bartowski/MiniCPM5-2B-GGUF (Q4_K_M: 0,0510).
- Generación de texto en entornos sin GPU dedicada: el tamaño reducido de los archivos permite ejecución en CPU con llama.cpp como sustituto viable de modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La publicación sí ofrece métricas de fidelidad de cuantización, que no son benchmarks de calidad de respuesta sino medidas de proximidad al modelo original:

| Archivo | Tamaño | Distancia KL (menor es mejor) | Misma siguiente palabra |
|---|---|---|---|
| MiniCPM5-2B-Q3_K_M.gguf | 1,29 GB | 0,1164 | 84,7% |
| MiniCPM5-2B-Q4_K_M.gguf | 1,56 GB | 0,0433 | 89,9% |
| MiniCPM5-2B-Q5_K_M.gguf | 1,81 GB | 0,0179 | 93,4% |
| MiniCPM5-2B-Q6_K.gguf | 2,07 GB | 0,0074 | 95,6% |
| MiniCPM5-2B-Q8_0.gguf | 2,68 GB | 0,0018 | 98,0% |

Comparativa de la mezcla propia frente a la mezcla estándar de llama.cpp:

| Tamaño | Archivo propio | Mezcla habitual |
|---|---|---|
| Q3_K_M | 0,1164 | 0,2234 |
| Q4_K_M | 0,0433 | 0,0706 |
| Q5_K_M | 0,0179 | 0,0235 |
| Q6_K | 0,0074 | 0,0101 |

Datos de bartowski/MiniCPM5-2B-GGUF, medidos por el mismo autor:

| Archivo | Tamaño | Distancia KL | Misma siguiente palabra |
|---|---|---|---|
| MiniCPM5-2B-Q3_K_M.gguf | 1,24 GB | 0,2430 | 78,0% |
| MiniCPM5-2B-Q4_K_M.gguf | 1,62 GB | 0,0510 | 89,8% |
| MiniCPM5-2B-Q5_K_M.gguf | 1,92 GB | 0,0155 | 94,2% |
| MiniCPM5-2B-Q6_K.gguf | 2,11 GB | 0,0078 | 95,7% |

El test se realizó sobre 20.440 tokens de texto (Wikipedia, preguntas en varios idiomas, instrucciones y tareas de Python), sin usar ese texto para generar los archivos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la publicación; los tamaños de archivo (1,29 GB a 2,68 GB) sugieren una huella de memoria similar en inferencia.
- GPU recomendadas: no disponible; la publicación no indica GPUs concretas.
- Ejecución en GPU de consumo: viable por el tamaño de los archivos (1,56 GB en Q4_K_M), pero el autor no confirma hardware probado.
- Opciones de despliegue: llama.cpp (venido con b13865 para generar los archivos), Ollama y LM Studio; además, la publicación está marcada como compatible con endpoints de Hugging Face.
- Latencia y throughput: no medida; el autor declara expresamente que no midió velocidad ni probó textos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/MiniCPM5-2B-GGUF | 2.516.756.480 (base) | no disponible | Distancia KL 0,0433 en Q4_K_M (frente al original) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| bartowski/MiniCPM5-2B-GGUF | 2.516.756.480 (base) | no disponible | Distancia KL 0,0510 en Q4_K_M; Q3_K_M con 0,2430 | Apache-2.0 (presumible, no confirmado en la información) | Hugging Face |
| openbmb/MiniCPM5-2B | 2.516.756.480 | no disponible | Modelo original de referencia | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La distancia KL mide proximidad al original, no la calidad de las respuestas; el propio autor lo advierte.
- No se midió velocidad ni se probaron textos largos.
- Solo texto: no hay archivos para imágenes ni sonido en esta publicación.
- El modelo puede haber aprendido de los textos públicos de evaluación; el autor señala que esto afecta por igual a todos los archivos.
- No es una publicación oficial de los autores del modelo original; todo el crédito del modelo corresponde a openbmb/MiniCPM5-2B.
- Licencia Apache-2.0, igual que el modelo base; no se indican restricciones adicionales, pero conviene verificar la licencia del modelo original para uso comercial en producción.
- Riesgo de sesgos y alucinación: no disponible en la información proporcionada.
- Limitaciones de idioma: los idiomas soportados no están indicados en la model card (el test incluyó preguntas en varios idiomas, pero no se lista cuáles).
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Publicación en Hugging Face: https://huggingface.co/claaat/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Cuantización alternativa de referencia: https://huggingface.co/bartowski/MiniCPM5-2B-GGUF
