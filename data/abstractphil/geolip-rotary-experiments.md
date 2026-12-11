# AbstractPhil/geolip-rotary-experiments

## Resumen

geolip-rotary-experiments es un repositorio de pesos y registros de resultados publicado por AbstractPhil, no un modelo entrenado para uso general. Recoge el trabajo de un día de experimentos (2026-10-22) sobre codificaciones posicionales rotatorias (RoPE) utilizadas como direcciones estructurales: la fase rotatoria de un token no depende solo de su índice en la secuencia, sino de su posición dentro de una estructura fija (compartimento y ranura). El repositorio contiene 475 diccionarios de estado de PyTorch (1,7 GB) junto con tablas de resultados, registros JSON por ejecución y registros de entrenamiento.

El material se organiza en varias fases (A a F, más pantallas S1-S3L) que exploran qué formas rotatorias funcionan para búsquedas relativas, absolutas y por compartimento, si los miembros entrenados por separado se fusionan sobre un núcleo congelado sin pérdida ni fuga, y cómo se comporta la capacidad de una banda de anclas. Todos los modelos se entrenaron desde cero sobre tareas sintéticas de secuencias, principalmente con un transformer causal de 4 capas, anchura 128, 4 cabezas y contexto 256.

El repositorio tiene un interés fundamentalmente de investigación: no incluye el código de entrenamiento ni de medición, no declara idiomas soportados ni pipeline, y sus pesos no constituyen un modelo listo para producción. Su relevancia radica en documentar de forma reproducible (dos semillas por resultado, marcas de aprobado fijadas antes de cada ejecución) el comportamiento de RoPE como mecanismo de direccionamiento estructural y de fusión de expertos con compuerta de amplitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (4 capas, anchura 128, 4 cabezas) con RoPE estructural; mezcla de expertos fusionados con compuerta de amplitud |
| Parametros totales | no disponible (475 state dicts, 1,7 GB en total) |
| Parametros activos | no disponible |
| Longitud de contexto | 256 tokens en la mayoria de ejecuciones (experimentos de velocidad hasta 64k tokens) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state dicts, sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible (entrenado sobre tareas sinteticas de secuencias, no sobre texto natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dicts (safetensors como tag del repo; no se especifica conversion) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer causal pequeño (4 capas, anchura 128, 4 cabezas, contexto 256), entrenado desde cero sobre tareas sintéticas de secuencias. La innovación central es el uso de RoPE como dirección estructural: la fase rotatoria de un token se deriva de su posición en una estructura fija (compartimento y ranura), no solo de su índice secuencial. El kernel de dirección K(m-n) = (1/P) Σ cos(ω_j (m-n)) define la resolución del lóbulo principal, la fuga de los lóbulos laterales y la capacidad de posiciones distinguibles.

Los miembros se entrenan por separado y se fusionan sobre un núcleo congelado mediante una compuerta de amplitud que compara la dirección solicitada r con la dirección propia de cada miembro i, nivel a nivel: u_i = U ∏ k_l(r_l, i_l), con peso w_i = sinh(u_i) / (1 + Σ_j (cosh(u_j) - 1)). Un miembro cuya dirección no coincide obtiene u_i = 0 y, por tanto, sinh(0) = 0: se abstiene sin que ningún miembro sea elegido sobre otro. Un miembro coincidente recibe w_i ≈ tanh(U). Los experimentos cubren 24 formas rotatorias (144 ejecuciones), prototipos de posición fija (62 ejecuciones), fusión de miembros (92 celdas), secuencias mixtas (24 ejecuciones), capacidad de banda (16 compartimentos, 14 miembros) y seguimientos (38 ejecuciones), además de mediciones de velocidad y pantallas de capacidad.

## Capacidades

- Búsqueda por dirección estructural: consultas rotadas a la dirección solicitada localizan el registro correspondiente con precisión de 1.000 en búsquedas por compartimento y de 0,97-1.000 en ranuras absolutas a cuatro veces la longitud entrenada.
- Fusión de miembros sin fuga: los miembros entrenados por separado se fusionan sobre un núcleo congelado con una desviación máxima de 0,008 respecto a cada miembro por separado y una KL máxima de 0,005.
- Abstención por compuerta: los miembros cuya dirección no coincide se anulan por completo, sin selección competitiva entre miembros.
- Capacidad de dirección multiplicativa: una compuerta sobre el producto de dos kernels de nivel de 9 anclas direcciona 64 compartimentos exactos en 18 dimensiones (frente a 65 de una banda plana); tres niveles direccionan 512 direcciones exactas en 27 dimensiones.
- Secuencias mixtas: preguntas relativas y de posición fija respondidas con 1.000 en la misma secuencia.
- Solicitud aprendida: un núcleo entrenado junto con su cabeza de dirección genera una solicitud exacta sin fuga (0 entradas erróneas de 65.536).
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües: no hay evidencia de ello en la información disponible.

## Casos de uso

- Investigación sobre RoPE estructural: el repositorio permite reproducir y auditar los resultados de las fases A-F y las pantallas S1-S3L con los pesos y registros incluidos, útil para grupos que estudien codificaciones posicionales alternativas.
- Estudio de fusión de expertos: los 475 state dicts permiten analizar el comportamiento de la compuerta de amplitud y comparar fusiones con y sin compuerta (los miembros sin compuerta se degradan a 0,05-0,26).
- Análisis de capacidad de direccionamiento: los registros de capacity_far permiten examinar cómo escala la capacidad de la rotación de claves más allá del millón de claves.
- Referencia para diseño de mecanismos de atención: las mediciones de velocidad (3,7-5,3 % de un bloque a 4k tokens y 1,5 % a 64k; la rotación anclada cuesta 1,24-1,27 veces la rotación base a 4k) sirven para evaluar costes de variantes de RoPE.
- Docencia y divulgación: las tablas de resultados y los registros por ejecución documentan metodología experimental con dos semillas y marcas fijadas de antemano.
- Reproducción de experimentos sintéticos: los pesos de los modelos de bytes (bed/) permiten repetir las etapas posteriores sobre el modelo de bytes nano.

## Benchmarks y rendimiento

Los resultados publicados son sobre tareas sintéticas, no sobre benchmarks estándar (MMLU, HumanEval, GSM8K). Se recogen en las tablas del repositorio:

| Experimento | Metrica | Resultado |
|---|---|---|
| Fase B: prototipos de posicion fija | precision en busquedas por compartimento | 1.000 |
| Fase B: ranuras absolutas a 4x longitud entrenada | precision | 0,97-1.000 (formas dinamicas: ~0,28) |
| Fases C, C2a, C2b: fusion de miembros | desviacion respecto a miembro aislado | maximo 0,008; KL maximo 0,005 |
| Fases C: miembros sin compuerta | rendimiento fusionado | 0,05-0,26 |
| Fase D: secuencias mixtas | precision en ambos tipos de pregunta | 1.000 |
| Fase E: banda de 16 compartimentos | fuga segun solapamiento de anclas | KL 0 / 0,6-0,8 / 1,6-2,6 con solapamiento 0 / 0,56 / 0,85 |
| Fases F, F4: contenido barajado y miembros a mitad de pila | precision | 1.000 frente a 0,17 y 1.000 frente a 0,04-0,07 |
| Pantalla S1 | direcciones exactas | 64 compartimentos en 18 dimensiones |
| Pantalla S2 | direcciones exactas | 512 en 27 dimensiones |
| Pantalla S3 | solicitud desde indice escrito por el nucleo | 0 erroneas de 65.536 |
| Velocidad | coste de la rotacion base | 3,7-5,3 % de un bloque a 4k; 1,5 % a 64k |

## Requisitos de hardware

- VRAM estimada: los modelos individuales son pequeños (4 capas, anchura 128, contexto 256); el conjunto completo de state dicts ocupa 1,7 GB en disco y cabe en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requieren A100 ni H100 para la inferencia de estos modelos.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; los pesos son state dicts de PyTorch y requieren el código de entrenamiento, que no está incluido en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje comparable con alternativas de la misma categoría; es un conjunto de artefactos experimentales sobre codificaciones posicionales y fusión de expertos. No se han identificado en la información proporcionada modelos comparables con los que establecer una tabla de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No es un modelo listo para producción: no incluye código de entrenamiento ni de inferencia, y los pesos son state dicts experimentales.
- Entrenado exclusivamente sobre tareas sintéticas de secuencias; no hay evidencia de capacidades sobre texto natural ni de soporte multilingüe.
- Contexto limitado a 256 tokens en la mayoría de las ejecuciones; los experimentos de velocidad llegan a 64k pero no implican capacidad de modelado a esa longitud.
- Los resultados se limitan a dos semillas por ejecución; la generalización estadística es limitada.
- Algunas pantallas reportan fallos explícitos (por ejemplo, solicitudes leídas desde la atención, con 0,010 de acierto y silenciamiento de todos los miembros; solicitudes desde cabeza sobre núcleo congelado que no logran la dirección exacta), lo que restringe el uso de esas variantes.
- Licencia MIT: permite uso comercial y modificación, pero el repositorio no ofrece garantías ni soporte.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible, al no tratarse de un modelo de lenguaje generativo.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/geolip-rotary-experiments
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
