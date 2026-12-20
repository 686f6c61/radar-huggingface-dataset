# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia SemSimula (Generation 3). No es un transformer: se trata de un modelo sin atencion (attention-free) formulado como un sistema lagrangiano de espacio de Fock con un potencial escalar anisotropo gaussiano, integrado numericamente mediante un esquema BAOAB (dinamica de Langevin) y con gradientes "vivos" durante el entrenamiento. El modelo tiene 8 capas, una anchura de 384 dimensiones y 76.594.057 parametros, y se entrena desde cero sobre OpenWebText con un presupuesto de 532.480.000 tokens (32.500 pasos x 32 x 512).

La variante concreta que documenta esta ficha aplica la proyeccion LayerNorm (sin gain ni bias, sobre la esfera centrada de radio raiz de d) unicamente en la capa 0 y en el estado final antes de la cabeza de lectura; en el resto de capas la proyeccion se elimina. Es el primer brazo de un estudio de ablacion sobre si el nucleo conservativo necesita dicha proyeccion en cada paso. El resultado principal es una perplejidad de validacion de 50,09 en OpenWebText (bloque 512, media de las tres ultimas evaluaciones), un 1,7 % peor que la variante con proyeccion en todas las capas (49,27).

Su relevancia es fundamentalmente de investigacion: sirve como evidencia empirica de que un modelo de lenguaje no transformer, sin atencion y basado en mecanica lagrangiana, puede entrenarse de forma estable a este presupuesto de tokens y acercarse a un GPT-2 de parametros equivalentes (44,07 de perplejidad, un 13,7 % mejor). No esta pensado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model sin atencion (attention-free), no transformer; dinamica lagrangiana en espacio de Fock con potencial escalar anisotropo gaussiano, integrador BAOAB (dinamica de Langevin, friccion gamma = 0,1) |
| Parametros totales | 76.594.057 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado y evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria `pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula y se describe como un "conservative language model" con potencial escalar, mecanica lagrangiana y formulacion en espacio de Fock. La arquitectura tiene 8 capas y anchura 384, sin mecanismo de atencion. Cada paso de capa integra una dinamica de segundo orden mediante el esquema BAOAB (variante de splitting para dinamica de Langevin) con friccion gamma = 0,1, y utiliza gradientes vivos durante el entrenamiento. En la variante base SR2-NP-L8, cada paso de capa termina proyectando el estado sobre la esfera centrada de radio raiz de d (un LayerNorm sin gain ni bias); en esta variante SR2-NP-L8-LN0 esa proyeccion se aplica solo en la capa 0 (donde normaliza el embedding) y en el estado final antes de la cabeza de lectura, y la velocidad nunca se proyecta. La proyeccion no anade parametros, por lo que el recuento de parametros es identico al de SR2-NP-L8.

El entrenamiento se realizo desde cero sobre OpenWebText (`Skylion007/openwebtext`), con 32.500 pasos, batch de 32 y bloque de 512 tokens, lo que suma exactamente 532.480.000 tokens. La semilla, el calendario, los batches, la tasa de aprendizaje y la friccion son los mismos que en SR2-NP-L8, y ambos modelos consumen los mismos batches de entrenamiento y evaluacion en el mismo orden, lo que permite comparaciones paso a paso. No se menciona RLHF ni DPO. El autor reporta salud de entrenamiento limpia: ningun paso omitido, ningun disparo de watchdog o de picos, norma global de gradiente por debajo de 0,65 en los 650 pasos registrados (maximo 0,64), una sola sesion sin reanudaciones y ningun reintento de eigensolve en las evaluaciones.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`), entrenada sobre OpenWebText.
- Modelado de lenguaje a nivel de token con contexto de bloque de 512 tokens durante el entrenamiento y la evaluacion.
- Capacidad de investigacion: mecanismo de ablacion reproducible (estudio "ladder" preregistrado) con comparaciones paso a paso frente a variantes hermanas.
- Rama de profundidad variable: el modelo es la base del "depth-knob screen"; su rama KB ejecuta entre 4 y 28 pasos sobre las capas 1 a 7 dentro de 0,016 nats de este modelo, salvo en el paso 7.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Investigacion academica sobre arquitecturas no transformer: el modelo permite estudiar si un nucleo conservativo sin atencion puede modelar lenguaje a un presupuesto de 532 millones de tokens, comparando su perplejidad (50,09) con la de un GPT-2 de parametros equivalentes (44,07).
- Ablaciones de mecanismos de normalizacion: al ser el primer brazo del estudio LayerNorm, sirve para medir el coste de eliminar la proyeccion en las capas 1 a 7 (1,7 % de perplejidad) y observar como la norma del estado se sale de la esfera capa a capa.
- Reproducibilidad de experimentos preregistrados: el autor documenta semilla, calendario, batches y friccion, y empareja las evaluaciones con SR2-NP-L8, lo que facilita replicar el experimento y auditar la comparacion.
- Estudio de profundidad variable ("depth-knob"): la rama KB permite evaluar el efecto de ejecutar entre 4 y 28 pasos sobre las capas 1 a 7, util para investigar el compromiso entre coste computacional y calidad.
- Analisis de estabilidad dinamica: los registros de norma del estado por capa (de 1,00 en la capa 0 a 1,80 en la capa 7 en el paso 7.500) permiten estudiar el comportamiento de sistemas lagrangianos en tareas de lenguaje.
- Docencia y divulgacion de modelos fisicos: como ejemplo concreto de modelo de lenguaje basado en mecanica lagrangiana, espacio de Fock y metricas de Riemann-Jacobi, con codigo y pesos publicos bajo CC-BY-4.0.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card (no verificados de forma independiente):

| Modelo | Capas | Parametros | Perplejidad (OpenWebText, bloque 512, settled) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| Este modelo (SR2-NP-L8-LN0) | 8 | 76.594.057 | 50,09 | - |
| SR2-NP-L8 (proyeccion en todas las capas) | 8 | 76.594.057 | 49,27 | +1,7 % |
| SR2-NP | 2 | 76.434.307 | 58,51 | -14,4 % |
| GPT-2 FF14 emparejado en parametros | 8 | 76.614.144 | 44,07 | +13,7 % |

Evolucion frente a SR2-NP-L8 (mismos batches en el mismo orden):

| Paso | Fase | SR2-NP-L8 | Este modelo | Diferencia (nats) | Ratio |
|---:|---|---:|---:|---:|---:|
| 500 | warm-up | 501,33 | 497,72 | -0,007 | 0,993 |
| 2.500 | estable | 133,72 | 134,08 | +0,003 | 1,003 |
| 5.000 | estable | 94,44 | 96,01 | +0,017 | 1,017 |
| 10.000 | estable | 70,30 | 71,74 | +0,020 | 1,020 |
| 15.000 | estable | 63,50 | 65,10 | +0,025 | 1,025 |
| 20.000 | estable | 58,76 | 60,16 | +0,023 | 1,024 |
| 25.000 | decay | 55,06 | 56,36 | +0,023 | 1,024 |
| 30.000 | decay | 49,34 | 50,07 | +0,015 | 1,015 |
| settled (31.500-32.500) | - | 49,27 | 50,09 | +0,017 | 1,017 |

Notas del autor: el valor settled es la media de las tres ultimas evaluaciones (50,06, 50,23 y 49,98); el mejor valor es 48,23 en el paso 31.000 (SR2-NP-L8 obtiene 47,43 en ese mismo paso, que resulta facil para todas las ejecuciones de la escalera). La brecha se abre en los primeros 5.000 pasos y luego se mantiene entre 0,015 y 0,026 nats (media 0,019, desviacion tipica 0,005) en las 61 evaluaciones desde el paso 2.500; la fase de decaimiento la reduce ligeramente de unos 0,025 a 0,016 nats.

Norma mediana del estado centrado sobre raiz de d al final del paso de cada capa (1 = sobre la esfera; la capa 0 esta proyectada):

| Paso | Capa 0 | Capa 1 | Capa 2 | Capa 3 | Capa 4 | Capa 5 | Capa 6 | Capa 7 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2.500 | 1,00 | 1,01 | 1,02 | 1,04 | 1,07 | 1,13 | 1,22 | 1,34 |
| 7.500 | 1,00 | 1,02 | 1,04 | 1,06 | 1,10 | 1,20 | 1,42 | 1,80 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,9 GB, lo que sugiere pesos en precision completa o mixta del orden de 0,3-0,6 GB para 76,6 millones de parametros; en fp32 serian unos 306 MB de pesos, mas activaciones y estado del integrador. No se publican cifras de VRAM medidas.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer con 4-8 GB de VRAM deberia ser suficiente para inferencia en precision completa, aunque el autor no lo documenta.
- Cabe en GPU consumer: si, por el numero de parametros (76,6 M), pero no hay datos oficiales de despliegue.
- Opciones de despliegue: no disponible. La libreria declarada es `pytorch` y la arquitectura no es transformer, por lo que no se puede asumir compatibilidad con vLLM, TGI, llama.cpp, Ollama ni transformers estandar.
- Latencia y throughput: no disponible. Cada paso de capa requiere integracion numerica BAOAB y, en evaluacion, un eigensolve; el coste por token no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (SR2-NP-L8-LN0) | 76,59 M | No disponible (entrenado a 512) | 50,09 | CC-BY-4.0 | Hugging Face, 230 descargas |
| SR2-NP-L8 | 76,59 M | No disponible (entrenado a 512) | 49,27 | No disponible en la informacion | Hugging Face (misma familia) |
| SR2-NP (2 capas) | 76,43 M | No disponible (entrenado a 512) | 58,51 | No disponible en la informacion | Hugging Face (misma familia) |
| GPT-2 FF14 emparejado | 76,61 M | No disponible (entrenado a 512) | 44,07 | No disponible en la informacion | Hugging Face (misma familia) |

La comparativa relevante es interna a la escalera SemSimula: frente a la variante con proyeccion en todas las capas pierde un 1,7 % de perplejidad; frente a la variante de 2 capas gana un 14,4 %; y frente al GPT-2 de parametros equivalentes pierde un 13,7 %. No se dispone de comparaciones con modelos publicos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: la propia model card lo etiqueta como `research`; no hay evidencia de uso en produccion ni evaluaciones fuera de OpenWebText.
- Perplejidad superior a la de un GPT-2 de parametros equivalentes (50,09 frente a 44,07), por lo que su calidad de generacion es inferior a la de un transformer del mismo tamano.
- Solo ingles: no hay soporte multilingue documentado.
- Contexto limitado: entrenado y evaluado con bloques de 512 tokens; no se documenta extension de contexto.
- Riesgo de alucinacion y sesgos: no evaluados por el autor; al entrenarse sobre OpenWebText, hereda los sesgos del corpus web.
- Sin cuantizaciones publicadas ni formatos GGUF/safetensors declarados; el despliegue requiere cargar pesos PyTorch con el codigo especifico de la arquitectura.
- La proyeccion LayerNorm solo en la capa 0 deja que la norma del estado crezca con la profundidad (hasta 1,80 en la capa 7 en el paso 7.500), un comportamiento que el autor considera acotado pero que conviene vigilar en inferencia.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se detallan condiciones adicionales ni avisos de uso responsable.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`).
- En la busqueda web no se han encontrado fuentes externas relevantes sobre este modelo; los resultados devueltos corresponden a vuelos de Delta Air Lines y no guardan relacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- SR2-NP-L8 (variante con proyeccion en todas las capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-NP (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Rama de profundidad KB: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Coleccion Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Coleccion Gen 3 (variable-depth): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
