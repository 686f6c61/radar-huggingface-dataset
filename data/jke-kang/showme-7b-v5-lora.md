# jke-kang/showme-7b-v5-lora

## Resumen

ShowMe-7B-v5-LoRA es un adaptador LoRA de PEFT (155 MB, rank 16, alpha 32) entrenado sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct (7B parametros, Apache-2.0) por Null Labs y publicado por jke-kang. Forma parte de ShowMe v0.3, un sistema orientado a la generacion y desambiguacion de formulas de hoja de calculo (Excel) a partir de lenguaje natural en ingles.

El adaptador se ha entrenado durante una epoca sobre 8.000 ejemplos sinteticos generados proceduralmente por scripts/build_training_data_v5.py, sin datos de benchmarks externos como WikiTableQuestions o DataBench. El objetivo es reducir la sobre-abstencion observada en experimentos previos (7B-v4, con dos epocas y learning rate mayor) y mejorar la precision de la primera propuesta de formula y del pool de candidatos respecto a los modelos primarios de 1.5B.

Su relevancia actual es limitada pero concreta: es un modelo secundario opcional para usuarios con GPU de 12 GB o mas que necesitan mayor precision que ShowMe-1.5B-v5, a cambio de una inferencia aproximadamente 2 veces mas lenta (unos 12,5 s por pregunta con 8 muestras en una RTX 4070 Ti frente a unos 5,6 s del modelo de 1.5B). En el momento de la ficha el repositorio registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rank 16, alpha 32) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7B (modelo base) + adaptador LoRA de 155 MB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (empleada en la evaluacion del autor); no se documentan otras |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 montado sobre Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros especializado en codigo. El entrenamiento se realizo en una A100 de 80 GB durante 1,0 epoca, con learning rate 5e-5, batch efectivo de 16 y mascara de perdida solo sobre turnos del asistente. Se selecciono el checkpoint step_0400 (job_116), con val_loss de 0,0066 (frente a 0,0092 en step_0200); la comparacion entre checkpoints se hizo en job_130 y se confirmo en job_135 sobre conjuntos no vistos.

Los datos de ajuste fino son 8.000 ejemplos de entrenamiento y 500 de validacion generados de forma 100 % sintetica y procedural, repartidos en 30 dominios procedurales disjuntos (24 de entrenamiento y 6 de validacion reservados) y 41 arquetipos. Cada programa emitido se verifico con dsl.validate, dsl.evaluate, dsl.to_excel (rango fijo y columna completa), generate.reads_table y deduplicacion de sondas conductuales. El autor declara que no se incluyeron filas ni texto de WikiTableQuestions, DataBench ni otros benchmarks externos, aunque admite que los datos de preentrenamiento del modelo base pueden contener tablas publicas.

## Capacidades

- Generacion de formulas de hoja de calculo (Excel) a partir de descripcion en lenguaje natural, con desambiguacion de la intencion del usuario.
- Generacion de multiples candidatos de formula (muestreo adicional con T=0.8 y top_p=0.95, k=6 y 8 muestras configuradas por defecto en la evaluacion).
- Abstencion explicita cuando la peticion queda fuera del alcance (OOS) declarado de ShowMe v0.3.
- Soporte de operaciones sobre rangos fijos y de columna completa mediante las utilidades dsl.to_excel.
- Capacidad de lectura de tablas a traves de generate.reads_table del sistema ShowMe.
- Funcionamiento en GPU de consumo mediante cuantizacion 4-bit NF4 y batch-halving automatico ante OOM (HFBackend.sample()).
- Idiomas: unicamente ingles.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Generacion asistida de formulas de Excel en una herramienta interna: el modelo recibe la descripcion en lenguaje natural de un calculo y devuelve una o varias formulas candidatas con desambiguacion de la intencion.
- Autocompletado de columnas calculadas: gracias al soporte de dsl.to_excel para columna completa, se puede aplicar la formula generada a un rango entero en una sola peticion.
- Sistemas de ayuda a usuarios de hoja de calculo: el modelo puede explicar y proponer formulas alternativas cuando la peticion es ambigua, mostrando varios candidatos.
- Filtro previo de peticiones fuera de alcance: el adaptador muestra tasas de rechazo elevadas en el diagnostico de desarrollo (27 de 28 items OOS inequivocos rechazados en decodificacion voraz), lo que permite descartar peticiones no soportadas antes de derivarlas a otro sistema.
- Evaluacion comparativa de pipelines: al ser un modelo secundario claramente etiquetado frente a ShowMe-1.5B-v5, permite medir la mejora de precision por muestra obtenida al duplicar el tamano del modelo en un mismo codigo de inferencia.
- Resolucion de peticiones de fecha y matematicas sobre tablas dentro del alcance v0.3: el diagnostico de desarrollo reporta 31 de 31 items en alcance propuestos correctamente en el conjunto scope_blind_v02.
- Prototipado en estaciones de trabajo con GPU de 12 GB: ejecuta en 4-bit NF4 en una RTX 4070 Ti con 0 errores documentados en 900 preguntas durante las pruebas internas.

## Benchmarks y rendimiento

El autor advierte de que todos los numeros son diagnosticos de desarrollo y no resultados held-out. La evaluacion held-out de v0.3 esta pendiente en el momento de publicar la model card.

Diagnostico pareado sobre el split de entrenamiento de WikiTableQuestions (numerico A+B sobre 600 items; texto T sobre 300 items; 8 muestras, semilla 0):

| Modelo (mismo codigo v0.3) | Numerico A+B (pool) | Absten. / 1.er error num. | Texto T (pool) | Absten. / 1.er error texto |
|---|---:|---:|---:|---:|
| ShowMe-1.5B-v4 (step_0374, fp16) | 236 (325) | 84 / 280 | 113 (148) | 69 / 118 |
| ShowMe-1.5B-v5 (step_0400, fp16) | 234 (334) | 44 / 322 | 115 (181) | 22 / 163 |
| ShowMe-7B-v5-LoRA (step_0400, NF4) | 281 (356) | 52 / 267 | 130 (192) | 21 / 149 |

Ganancias pareadas declaradas para ShowMe-7B-v5-LoRA step_0400: frente a 1.5B-v4, +45 en el primer resultado numerico y -13 respuestas iniciales erroneas; frente a 1.5B-v5, +47 en el primer resultado numerico, +22 en el pool y -55 respuestas iniciales erroneas. En el conjunto no visto Set B (300 items numericos) obtiene 140/165/175 frente a 117/149/162 de 1.5B-v4 y 125/149/165 de 1.5B-v5.

Diagnostico de abstencion OOS (scope_blind_v02, job_129):

| Decodificacion | En alcance propuestos (/31) | OOS rechazados (/28) |
|---|---:|---:|
| NF4, voraz | 31 / 31 | 27 / 28 (96,4 %) |
| NF4, 8 muestras, T=0,8 | 31 / 31 | 26 / 28 (92,9 %) |

Otras cifras: val_loss 0,0066 en step_0400; latencia aproximada de 12,5 s por pregunta con 8 muestras en RTX 4070 Ti.

## Requisitos de hardware

- VRAM estimada: el autor indica que el adaptador funciona en 4-bit NF4 en una unica GPU de 12 GB; no se proporcionan estimaciones para FP16 ni BF16.
- GPU recomendadas: RTX 4070 Ti (12 GB) validada por el autor en 900 preguntas; el entrenamiento se realizo en A100-80GB. No hay recomendaciones publicadas para H100 ni otras GPU.
- Compatibilidad con GPU de consumo: si, con cuantizacion NF4 en GPU de 12 GB o mas; el codigo de ShowMe aplica batch-halving automatico (batch 8 a 4) ante OOM, lo que puede alterar las secuencias aleatorias frente a ejecuciones sin troceado en GPU de 24 GB o mas.
- Opciones de despliegue: el adaptador usa la libreria PEFT y el codigo showme/generate.py con HFBackend.sample(). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; existe un build GGUF para CPU solo del modelo primario 1.5B, no de este LoRA.
- Latencia y throughput: aproximadamente 12,5 s por pregunta con 8 muestras en RTX 4070 Ti, frente a unos 5,6 s por pregunta del modelo de 1.5B. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento diagnostico (numerico A+B / pool) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| ShowMe-7B-v5-LoRA | 7B base + LoRA 155 MB | no disponible | 281 / 356 | Apache-2.0 | Hugging Face (jke-kang) |
| ShowMe-1.5B-v5 | 1.5B | no disponible | 234 / 334 | no disponible en la informacion | Hugging Face (jke-kang), modelo primario, con build GGUF CPU |
| ShowMe-1.5B-v4 | 1.5B | no disponible | 236 / 325 | no disponible en la informacion | Hugging Face (jke-kang), version anterior |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible | no disponible | Apache-2.0 | Hugging Face (Qwen), modelo base sin adaptar |

## Limitaciones y advertencias

- El entrenamiento es de una sola epoca y con 8.000 ejemplos sinteticos; el autor indica que un esquema mas agresivo (dos epocas, learning rate mayor) provocaba sobre-abstencion severa en 7B-v4.
- Los unicos resultados publicados son diagnosticos de desarrollo; la evaluacion held-out de v0.3 esta pendiente. No deben presentarse como cifras de rendimiento en produccion.
- La evaluacion del diagnostico numerico sobre WikiTableQuestions usa una medida laxa que cuenta aciertos por azar; el propio autor lo advierte.
- Los datos de entrenamiento no incluyen benchmarks externos, pero el preentrenamiento de Qwen2.5-Coder-7B-Instruct puede contener tablas publicas, fuera del control del autor.
- La evaluacion OOS mostrada corresponde a categorias fuera de alcance ya vistas en entrenamiento y a dominios sinteticos solapados; no es evidencia general de rechazo OOS. Se documento un falso positivo en resta de semanas de tipo timesheet.
- El modelo solo soporta ingles; no se documentan capacidades multilingues.
- Al ejecutarse en NF4 con batch-halving, los resultados pueden variar frente a ejecuciones sin cuantizar o sin troceado de batch en GPU de 24 GB o mas.
- La licencia Apache-2.0 del adaptador es permisiva, pero conviene verificar las condiciones del modelo base al redistribuir pesos combinados.
- Funciona como modelo secundario del sistema ShowMe v0.3: no escribe formulas fuera del alcance del DSL del proyecto y depende del codigo de showme/ para la importacion, la validacion y la exportacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jke-kang/showme-7b-v5-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo primario relacionado: https://huggingface.co/jke-kang/showme-1.5b-v5
- Script de generacion de datos: scripts/build_training_data_v5.py (referenciado en la model card; sin URL publica disponible)
- Codigo de inferencia: showme/generate.py, HFBackend.sample() (referenciado en la model card; sin URL publica disponible)
