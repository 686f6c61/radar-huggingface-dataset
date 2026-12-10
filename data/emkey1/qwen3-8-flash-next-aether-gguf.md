# emkey1/Qwen3.8-Flash-Next-Aether-GGUF

## Resumen

Qwen3.8-Flash-Next-Aether-GGUF es una cuantizacion GGUF de aproximadamente 4,5 bits por peso de un fine-tune LoRA del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario emkey1. El objetivo del ajuste es ensenar al modelo a escribir programas en Aether, un lenguaje de programacion pequeno, de tipado estatico y con efectos explicitos, contratos y API integrada de JSON/TOON, que los modelos generales no conocen. El resultado es un especialista de dominio: genera codigo Aether sin necesidad de incluir una guia del lenguaje en el prompt.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 512 expertos enrutados, de los cuales 10 se activan por token, y unos 180 mil millones de parametros almacenados, de los cuales unos 51 mil millones corresponden a una tabla de embeddings de n-gramas. El repositorio GGUF ocupa 101,7 GB repartidos en tres ficheros y esta pensado para ejecutarse con llama.cpp.

La relevancia de esta ficha es acotada: no es un modelo de proposito general ni compite en benchmarks estandar, sino una demostracion de destilacion de conocimiento de lenguaje en los pesos mediante fine-tuning. El autor advierte explicitamente de que el rendimiento en Python no se midio y de que los fine-tunes previos de la serie perdieron buena parte de esa capacidad, por lo que para tareas ajenas a Aether recomienda usar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 512 expertos enrutados, 10 activos por token |
| Parametros totales | 179.551.050.368 (aprox. 180 mil millones), de los cuales unos 51 mil millones son una tabla de embeddings de n-gramas |
| Parametros activos | 10 de 512 expertos por token (numero total de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF a aproximadamente 4,5 bits por peso (4-bit) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF (tres ficheros, 101,7 GB en total); el adaptador LoRA original esta en un repositorio aparte |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con capa de mezcla de expertos: 512 expertos enrutados con 10 activos por token. El autor senala que el modelo es grande en disco, con unos 180 mil millones de parametros almacenados, de los cuales aproximadamente 51 mil millones pertenecen a una unica tabla de embeddings de n-gramas, lo que infla el recuento total respecto a los parametros efectivamente dedicados a computo. El fine-tune se aplica como LoRA sobre este base y despues se fusiona en los pesos y se cuantiza a unos 4,5 bits por peso en formato GGUF para llama.cpp.

El entrenamiento se centra en el lenguaje Aether 1.2 (identificador de version 2026-12-08-11): un lenguaje estaticamente tipado con bloques de efectos explicitos, contratos previos y posteriores, registros con metodos, arrays y arrays bidimensionales, mapas y una API integrada de JSON/TOON. La motivacion es que, sin el ajuste, el modelo necesita una guia de unos 14.600 tokens en cada prompt para escribir Aether correctamente; el fine-tune internaliza ese conocimiento en los pesos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que los resultados provienen de una unica ejecucion de entrenamiento con una sola semilla, y que en esta serie una segunda semilla ha desplazado los resultados en tareas held-out en varios puntos, por lo que las diferencias pequenas describen este conjunto de pesos concreto y no la receta.

## Capacidades

- Generacion de codigo en Aether: escribe programas en este lenguaje sin guia en el prompt, incluyendo bloques de efectos, contratos previos y posteriores, registros con metodos, arrays bidimensionales, mapas y la API de JSON/TOON.
- Procesamiento de datos TOON: resuelve tareas de procesamiento de datos en formato TOON, con 14 de 14 tareas del suite correspondiente resueltas tras reparacion.
- Algoritmia: resuelve problemas algoritmicos en Aether (18 de 19 en primera tentativa, 19 de 19 tras reparacion en el suite de algoritmos).
- Reparacion guiada por compilador: el flujo de evaluacion usa hasta dos rondas de reparacion en las que el modelo ve el diagnostico del compilador y la salida observada, lo que aprovecha su capacidad de corregir codigo a partir de errores.
- Generacion de texto conversacional: la pipeline declarada es text-generation y el tag "conversational" esta presente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no hay evidencia de soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo Aether en produccion: el modelo escribe programas en Aether directamente, sin incluir la guia del lenguaje en el prompt, lo que reduce el coste en tokens de entrada de unos 14.600 tokens por peticion a cero y simplifica los pipelines de generacion.
- Integracion en un bucle de compilacion y reparacion: dado que el modelo rinde claramente mejor cuando recibe el diagnostico del compilador (122 de 126 tareas tras reparacion frente a 102 en primera tentativa), encaja en un flujo automatizado que compile el codigo generado, capture el error y vuelva a pedir una correccion, con hasta dos rondas.
- Migracion o traduccion de logica a Aether: para equipos que adopten este lenguaje, el modelo puede convertir especificaciones o fragmentos de logica en programas Aether con contratos y efectos explicitos, aprovechando que el base sin ajuste ya resuelve 124 de 126 tareas cuando lleva la guia en el prompt.
- Procesamiento de datos en formato TOON: el modelo resuelve las 14 tareas del suite de procesamiento de datos TOON, por lo que sirve para generar transformaciones y pipelines sobre este formato dentro de herramientas internas.
- Generacion de ejercicios y tests de algoritmia en Aether: con 19 de 19 tareas algoritmicas resueltas tras reparacion, puede emplearse para producir soluciones de referencia y casos de prueba en este lenguaje para formacion o validacion de compiladores.
- Asistente de desarrollo en local con llama.cpp: al distribuirse como GGUF de tres ficheros y 101,7 GB, puede desplegarse en infraestructura propia con llama.cpp para tareas de generacion de codigo Aether sin depender de APIs externas.
- Evaluacion de la destilacion de lenguajes en pesos: como caso de estudio, sirve para comparar el rendimiento de un modelo con guia en el prompt frente al mismo conocimiento internalizado mediante LoRA, con los datos de los suites core, hard, algorithms y held-out que publica el autor.

## Benchmarks y rendimiento

Los resultados publicados por el autor usan temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion con el diagnostico del compilador. Las columnas muestran primera tentativa (tras reparacion).

| Suite | Tareas | Base sin guia | Este GGUF 4-bit sin guia | Adaptador sin guia | Base + guia | Adaptador + guia | Base escribiendo Python |
|---|---:|---:|---:|---:|---:|---:|---:|
| core | 35 | 0 (6) | 33 (35) | 33 (35) | 34 (35) | 33 (35) | 31 (33) |
| hard: procesamiento de datos TOON | 14 | 0 (0) | 14 (14) | 14 (14) | 13 (14) | 14 (14) | 12 (13) |
| hard: otros | 5 | 0 (1) | 4 (4) | 4 (5) | 5 (5) | 4 (5) | 5 (5) |
| algorithms | 19 | 0 (5) | 18 (19) | 19 (19) | 18 (19) | 18 (19) | 19 (19) |
| Total principal | 73 | 0 (12) | 69 (72) | 70 (73) | 70 (73) | 69 (73) | 67 (70) |
| held-out: superficie | 15 | 0 (0) | 10 (13) | 13 (14) | 15 (15) | 15 (15) | 14 (15) |
| held-out: algoritmico | 14 | 0 (0) | 9 (13) | 9 (13) | 12 (13) | 14 (14) | 13 (14) |
| held-out: especificacion | 12 | 0 (1) | 8 (12) | 8 (11) | 11 (11) | 10 (12) | 10 (12) |
| held-out: TOON / flujos de memoria | 12 | 0 (0) | 6 (12) | 7 (12) | 11 (12) | 8 (11) | 11 (12) |
| Total held-out | 53 | 0 (1) | 33 (50) | 37 (50) | 49 (51) | 47 (52) | 48 (53) |
| Total | 126 | 0 (13) | 102 (122) | 107 (123) | 119 (124) | 116 (125) | 115 (123) |

El autor destaca que, tras reparacion y sin guia, este fichero resuelve 122 de 126 tareas, frente a 123 del base escribiendo Python y 124 del base escribiendo Aether con guia. En primera tentativa queda por detras de ambos (102 frente a 115 y 119). Su punto debil son las suites held-out en primera tentativa (33 de 53, frente a 49 del base con guia). Con la guia tambien en el prompt, el adaptador alcanza 116 (125), a la altura del base con guia 119 (124). Frente a fine-tunes anteriores de la serie, con el mismo compilador y sin guia: Qwen3.8-27B-Aether obtiene 106 (123) y Qwen3.6-35B-A3B-Aether en int8 obtiene 102 (111). El autor senala que el adaptador esta a la altura del 27B, no por delante, y que este fichero queda unos pocos primeros intentos por detras. La comparacion entre este GGUF y el adaptador tal como se entreno arroja una diferencia pareada de -1,4 puntos en los suites principales (intervalo del 95 %: [-6,9, +2,7]) y de -2,6 puntos en las tareas frescas ([-6,1, +1,0]); el modelo fusionado en 16 bits no se evaluo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 101,7 GB en tres ficheros a unos 4,5 bits por peso; se necesita espacio de GPU o de memoria unificada suficiente para el conjunto de pesos mas la cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo requiere GPUs de centro de datos con 80 GB o mas por unidad, o bien repartir los ficheros entre varias GPU.
- Cabe en GPU de consumo: no con los 101,7 GB de pesos en una sola tarjeta de consumo actual; seria necesario repartir la carga entre varias GPUs o usar memoria del sistema.
- Opciones de despliegue: llama.cpp es el runtime objetivo declarado (formato GGUF); el autor menciona que el adaptador se entreno y evaluo con el software de serving correspondiente, sin especificar cual. Otras opciones como vLLM, TGI u Ollama no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Aether (sin guia, tras reparacion / total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Aether-GGUF (este) | aprox. 180 mil millones almacenados (MoE, 10 de 512 expertos activos) | no disponible | 122 / 126 | qwen-community-1.0 | GGUF en Hugging Face |
| Qwen3.8-27B-Aether | 27 mil millones | no disponible | 123 / 126 | no disponible | Hugging Face (emkey1) |
| Qwen3.6-35B-A3B-Aether (int8) | 35 mil millones (MoE, A3B) | no disponible | 111 / 126 | no disponible | Hugging Face (emkey1) |
| Qwen3.8-Flash-Next (base, con guia) | aprox. 180 mil millones almacenados | no disponible | 124 / 126 | qwen-community-1.0 | Hugging Face (Qwen) |

La comparacion se limita a los modelos de la misma serie y al base, que son los unicos con datos publicados en la informacion disponible. No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para ninguno de ellos en esta ficha.

## Limitaciones y advertencias

- Es un especialista de dominio: el autor advierte de que el rendimiento en Python no se midio y de que los fine-tunes previos de la serie perdieron buena parte de esa capacidad; para cualquier tarea ajena a Aether recomienda usar el modelo base.
- Punto debil en primera tentativa sobre tareas held-out: 33 de 53 frente a 49 del base con guia. La reparacion cierra la mayor parte de la brecha, por lo que el autor recomienda mantener el compilador en el bucle.
- Coste de cuantizacion: el GGUF queda unos pocos primeros intentos por detras del adaptador tal como se entreno (diferencia pareada de -1,4 puntos en los suites principales y -2,6 en tareas frescas, con intervalos que incluyen el cero); el modelo fusionado en 16 bits no se evaluo.
- Variabilidad estadistica: los resultados provienen de una unica ejecucion con una sola semilla; en esta serie una segunda semilla ha movido los resultados held-out en varios puntos, por lo que las diferencias pequenas no son concluyentes.
- Idioma: solo se declara ingles; no hay evidencia de soporte multilingue.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es esperable en generacion de codigo de un lenguaje poco conocido; el flujo de reparacion con compilador mitiga parte del riesgo.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia: qwen-community-1.0 (etiquetada como "other"); es necesario revisar los terminos del fichero LICENSE del repositorio antes de un uso comercial, ya que las condiciones concretas no se detallan en la informacion disponible.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con prompts largos (la guia del lenguaje sola ocupa unos 14.600 tokens).
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se publico en diciembre de 2026; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF
- Adaptador LoRA: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-LoRA
- Fine-tune anterior Qwen3.8-27B-Aether: https://huggingface.co/emkey1/Qwen3.8-27B-Aether
- Fine-tune anterior Qwen3.6-35B-A3B-Aether: https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
