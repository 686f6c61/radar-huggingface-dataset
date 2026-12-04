# EdwinS9/Qwen3.8-35B-A3B

## Resumen

Qwen3.8-35B-A3B es un ajuste fino de la comunidad sobre Qwen/Qwen3.6-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.951.822.704 parametros totales y aproximadamente 3B de parametros activos por token. Lo desarrolla el usuario EdwinS9 y no es una publicacion oficial de Qwen. El objetivo es claro: transferir capacidad de resolucion de problemas de codigo desde un modelo profesor denso de 27B (Qwen3.8-27B) a un MoE mucho mas rapido en inferencia, manteniendo un coste computacional por token muy bajo.

El modelo resuelve el problema de la relacion calidad-velocidad en generacion de codigo competitivo y de funciones Python. Segun la model card, sobre un conjunto de test de 317 problemas de LeetCode alcanza un 54,9% de pass rate frente al 22,1% del modelo base, con una velocidad de generacion 2,9 veces superior a la de Qwen3.8-27B (ambos en 4 bits, una peticion a la vez) y aproximadamente el 80% de su puntuacion en codigo.

La relevancia actual reside en que demuestra que un ajuste fino con LoRA de rango 16 sobre las matrices de atencion y el experto compartido, combinado con destilacion de un profesor denso, puede recuperar una fraccion sustancial del rendimiento de un modelo denso grande con un coste de inferencia mucho menor. La licencia es Apache-2.0 y los pesos estan disponibles en bf16, AWQ 4-bit y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con atencion lineal, familia Qwen3.5-MoE |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 32.768 tokens en los comandos de despliegue recomendados (vLLM y llama.cpp); contexto nativo del modelo base no confirmado en la informacion disponible |
| Tipos de cuantizacion | bf16 safetensors, AWQ 4-bit (expertos enrutados a 4 bits, resto de pesos a 16 bits), GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), AWQ (vLLM, SGLang), GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B: un transformer con mezcla de expertos, atencion lineal y atencion estandar combinadas, y un experto compartido. La innovacion del ajuste no esta en la arquitectura sino en el procedimiento de destilacion. El profesor es Qwen3.8-27B en FP8 con esfuerzo de razonamiento medio, que genero 3.031 respuestas a problemas de estilo LeetCode y Codeforces (12,7 millones de tokens). Solo se conservaron las respuestas que terminaron por si solas y pasaron todos los tests unitarios. Los problemas proceden de los datasets newfacade/LeetCodeDataset (Apache-2.0) y open-r1/codeforces (CC-BY-4.0).

El entrenamiento uso una LoRA de rango 16 sobre atencion, atencion lineal y el experto compartido, con 19,2 millones de parametros entrenables. Los expertos enrutados y los routers permanecieron congelados. La funcion de perdida combina al 50% entropia cruzada sobre los tokens del profesor y al 50% coincidencia con la distribucion top-20 del profesor en cada posicion, posible porque ambos modelos comparten tokenizador. Se hizo una sola epoca y la LoRA se fusiono en los pesos bf16; solo las 250 matrices entrenadas difieren del modelo base. Los problemas del conjunto de test se excluyeron por identificador y se deduplicaron por solapamiento de 8-gramas.

## Capacidades

- Generacion de codigo Python a nivel de funcion y programacion competitiva, con modo de razonamiento (thinking) activado.
- Razonamiento multi-paso orientado a resolver problemas con tests unitarios.
- Generacion de texto conversacional con la plantilla de chat de Qwen3.6-35B-A3B.
- Capacidad image-text-to-text heredada del pipeline declarado en los tags del repositorio (no evaluada en la model card).
- Soporte de tool calling y function calling a traves de los runtimes compatibles con el modelo base (no evaluado especificamente en este ajuste).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se entreno ni midio comportamiento agentico, multiarchivo ni a nivel de repositorio.

## Casos de uso

- Generacion de soluciones a problemas de algoritmia: el modelo esta entrenado especificamente con problemas de LeetCode y Codeforces, por lo que es adecuado para asistentes de practica competitiva y evaluacion automatizada con tests unitarios.
- Autocompletado y sintesis de funciones Python: dado un enunciado y una firma de funcion, produce implementaciones completas verificables, con un 86,6% de pass rate en problemas faciles del conjunto de test.
- Plataformas de evaluacion de candidatos: puede generar soluciones de referencia y variantes para bancos de ejercicios de entrevista tecnica, con la ventaja de su bajo coste por token (aproximadamente 3B activos).
- Servicio de inferencia de alto throughput: al ser un MoE con unos 3B activos y estar disponible en AWQ 4-bit y GGUF, permite desplegar generacion de codigo en GPUs de gama media con latencia baja; la model card reporta 2,9 veces la velocidad de generacion de Qwen3.8-27B.
- Destilacion y experimentacion academica: sirve como caso de estudio reproducible de destilacion profesor denso a alumno MoE con LoRA de rango 16 y perdida combinada de entropia cruzada y distribucion top-20.
- Despliegue local en estaciones de trabajo: la version GGUF Q4_K_M permite ejecucion con llama.cpp, Ollama o LM Studio en equipos de consumo, util para prototipado sin infraestructura de servidor.
- Generacion de datos sinteticos de codigo: puede producir soluciones candidatas que luego se filtran con tests unitarios, replicando el propio pipeline de construccion del dataset del modelo.

## Benchmarks y rendimiento

Conjunto de test: 317 problemas de LeetCode (168 publicados entre agosto de 2024 y marzo de 2025, mas 149 antiguos), ninguno usado en entrenamiento ni en la seleccion de ejecuciones. Ajustes identicos para todos los modelos: thinking activado, temperatura 1,0, top_p 0,95, top_k 20, min_p 0, presupuesto de 16k tokens, 2 muestras por problema, soluciones verificadas contra los tests unitarios del problema.

| Metrica | Qwen3.6-35B-A3B (base) | Qwen3.8-35B-A3B | Qwen3.8-27B |
|---|---|---|---|
| Pass rate (317 problemas) | 22,1% | 54,9% | 68,8% |
| Facil / Medio / Dificil (71 / 154 / 92) | 64,8% / 14,6% / 1,6% | 86,6% / 57,8% / 25,5% | 93,0% / 75,0% / 39,7% |
| Respuestas que agotan el presupuesto de 16k | 76,3% | 25,4% | 15,3% |
| Correctas cuando la respuesta termino | 93,3% | 73,6% | 81,2% |
| Parametros activos por token | ~3B | ~3B | 27B |

Comparacion emparejada por problema: +32,8 puntos sobre el modelo base (intervalo del 95%: +28,4 a +37,2) y -13,9 puntos frente a Qwen3.8-27B (-17,8 a -10,1).

Conjuntos de desarrollo (usados para elegir entre ejecuciones de entrenamiento, por lo que las cifras son optimistas):

| Metrica | Base | Qwen3.8-35B-A3B | Qwen3.8-27B |
|---|---|---|---|
| LeetCode Medio/Dificil (167 problemas) | 19,8% | 65,3% | 71,0% |
| Codeforces (163 problemas) | 19,0% | 52,8% | 58,9%* |
| Control no de codigo (matematicas, seguimiento de instrucciones, conocimiento; 600 items) | 89,0% | 88,2% | 92,2% |

*Una muestra por problema para Qwen3.8-27B en Codeforces.

Todas las puntuaciones se midieron con vLLM sobre la version AWQ. Los pesos bf16 no se ejecutaron directamente y difieren de la version AWQ solo en los expertos enrutados, que son los pesos bf16 sin modificar del modelo base. Los archivos GGUF no se evaluaron por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, un MoE de 35,9B totales con unos 3B activos en AWQ 4-bit requiere cargar todos los pesos en memoria, por lo que se necesita una GPU con capacidad suficiente para el conjunto completo de pesos cuantizados; el repo completo en bf16 ocupa 71,9 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, la version AWQ 4-bit encaja en GPUs de centro de datos tipo A100 o H100; la version GGUF Q4_K_M esta pensada para llama.cpp, Ollama y LM Studio, lo que sugiere viabilidad en GPUs de consumo de gama alta, aunque el autor no confirma modelos concretos.
- Cabe en GPU de consumo: la existencia de GGUF Q4_K_M y Q8_0 indica que esta previsto para equipos locales, pero no se detalla que GPU de consumo concreta lo soporta.
- Opciones de despliegue: vLLM (`vllm serve EdwinS9/Qwen3.8-35B-A3B-AWQ --max-model-len 32768 --reasoning-parser qwen3`), llama.cpp (`llama-server -hf EdwinS9/Qwen3.8-35B-A3B-GGUF:Q4_K_M --jinja -c 32768`), Ollama (requiere Modelfile con renderer y parser qwen3.5), LM Studio (buscar `EdwinS9/Qwen3.8-35B-A3B-GGUF` y descargar Q4_K_M).
- Latencia y throughput: con vLLM, una peticion a la vez y la misma GPU, la version AWQ de este modelo alcanza 2,9 veces la velocidad de generacion y 6,2 veces la velocidad de procesamiento de prompt de cyankiwi/Qwen3.8-27B-AWQ-INT4.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Pass rate test (317) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-35B-A3B | 35,9B | ~3B | 32k (config. recomendada) | 54,9% | Apache-2.0 | bf16, AWQ, GGUF |
| Qwen3.6-35B-A3B (base) | 35,9B | ~3B | no disponible | 22,1% | Apache-2.0 (heredada) | Repo oficial Qwen |
| Qwen3.8-27B | 27B | 27B (denso) | no disponible | 68,8% | no disponible | FP8 y AWQ INT4 (cyankiwi) |

El modelo se situa entre el base y el denso de 27B en calidad de codigo, pero con un coste por token mucho menor que el denso y una velocidad de generacion 2,9 veces superior a este ultimo en la comparacion realizada por el autor.

## Limitaciones y advertencias

- Entrenado exclusivamente con problemas Python a nivel de funcion y programacion competitiva; no se entreno ni midio comportamiento agentico, multiarchivo ni a nivel de repositorio.
- Claramente por detras de Qwen3.8-27B en problemas dificiles (25,5% frente a 39,7% en el conjunto de test).
- El 25,4% de las respuestas agotan el presupuesto de 16k tokens, y solo el 73,6% de las respuestas que terminan son correctas, frente al 81,2% del modelo de 27B.
- Riesgo de alucinacion en codigo: aunque las soluciones se verifican con tests unitarios, el modelo puede producir codigo sintacticamente valido pero incorrecto en casos no cubiertos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: los idiomas soportados no estan documentados; el entrenamiento se centro en enunciados de problemas en ingles.
- Los problemas de entrenamiento son publicos, por lo que no puede descartarse exposicion durante el preentrenamiento de los tres modelos comparados.
- Las cifras de los conjuntos de desarrollo son optimistas porque se usaron para seleccionar ejecuciones de entrenamiento.
- Es un ajuste fino de la comunidad, no una publicacion oficial de Qwen; no hay garantia de soporte ni mantenimiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B y de los datasets empleados (Apache-2.0 y CC-BY-4.0).

## Enlaces

- Repositorio principal (bf16 safetensors): https://huggingface.co/EdwinS9/Qwen3.8-35B-A3B
- Version AWQ 4-bit: https://huggingface.co/EdwinS9/Qwen3.8-35B-A3B-AWQ
- Version GGUF: https://huggingface.co/EdwinS9/Qwen3.8-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantizacion AWQ de referencia de QuantTrio: https://huggingface.co/QuantTrio/Qwen3.6-35B-A3B-AWQ
- Version AWQ INT4 de Qwen3.8-27B usada en la comparativa: https://huggingface.co/cyankiwi/Qwen3.8-27B-AWQ-INT4
- Dataset LeetCode: https://huggingface.co/datasets/newfacade/LeetCodeDataset
- Dataset Codeforces: https://huggingface.co/datasets/open-r1/codeforces
