# asterbraid/awkweave-0.5b

## Resumen

Awkweave 0.5B es un modelo especializado en la traducción de lenguaje natural a programas `awk`, desarrollado por asterbraid. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen2.5-Coder-0.5B-Instruct, orientado a un dominio muy concreto: generar programas `awk` válidos y ejecutables a partir de instrucciones en inglés. El modelo se distribuye en formato Transformers (safetensors) y también en cuantizaciones GGUF, lo que permite inferencia local sin conexión ni claves de API.

El modelo resuelve un problema acotado pero recurrente: escribir `awk` correcto requiere conocer su gramática particular y su modelo de procesamiento por registros. Awkweave 0.5B produce un programa `awk` desnudo (sin comandos de shell, sin Markdown, sin explicaciones) que puede ejecutarse directamente sobre una entrada dada. Con 494 millones de parámetros, está pensado para entornos con poca memoria y baja latencia.

La relevancia actual radica en su enfoque de evaluación verificado por ejecución: el autor reporta métricas de validez (el programa se ejecuta) y corrección (la salida coincide exactamente) sobre conjuntos de test, desarrollo y congelados. Además, existe una familia mayor (1.5B y 7B) que el autor recomienda para mayor precisión en tareas fuera de distribución, mientras que el 0.5B se posiciona como la opción de menor consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); safetensors en precisión original |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5, y se ajusta mediante LoRA con rango 32, alpha 64 y dropout 0.05, tras lo cual los adaptadores se fusionan en pesos Transformers ordinarios. El entrenamiento emplea 40.000 filas de datos realistas más 20.000 filas de replay, totalizando 60.000 filas de entrenamiento y 500 de validación, provenientes de los datasets `asterbraid/awkweave-data` y `asterbraid/awkweave-realistic-data`.

La innovación principal no está en la arquitectura sino en el contrato de salida y en la metodología de evaluación: el modelo debe emitir un único programa `awk` desnudo, y el rendimiento se mide ejecutando el programa sobre entradas reales y comparando la salida exacta. El autor reporta además un post-procesado opcional (`repair_missing_fs`) que, cuando la petición identifica entrada delimitada por pipe, CSV, dos puntos o tabulador y la predicción omite `FS`/`OFS`, antepone la declaración `BEGIN{FS=...}` correspondiente. Este helper se aplica en la API Python, la CLI y la demo, pero no en la inferencia GGUF directa ni en el uso de bajo nivel con Transformers.

## Capacidades

- Generación de programas `awk` a partir de instrucciones en lenguaje natural, con contrato de salida de un programa desnudo sin Markdown ni comandos de shell.
- Ejecución verificada: el modelo está entrenado y evaluado para producir programas que se ejecutan correctamente sobre la entrada proporcionada.
- Procesamiento de registros y campos: sumas acumuladas, selección de columnas, transformaciones por línea y agregaciones.
- Manejo de delimitadores: el post-procesado añade `BEGIN{FS=...}` para entradas pipe, CSV, dos puntos o tabulador cuando la petición lo especifica.
- Integración local: inferencia offline sin API key, con soporte para Transformers, GGUF (llama.cpp) y Ollama.
- Capacidades conversacionales heredadas del modelo base, aunque el uso previsto es la generación de código `awk`.
- No dispone de visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Automatización de pipelines de datos en shell: el modelo genera el programa `awk` que se inserta en un script existente, evitando escribir la lógica de agregación a mano y reduciendo errores de sintaxis.
- Procesamiento de logs en servidores: dada una instrucción como "imprime la IP y el código de estado de cada línea", el modelo produce el `awk` adecuado para analizar archivos de log sin dependencias externas.
- Extracción de columnas en ficheros delimitados: con el post-procesado de delimitadores, el modelo genera programas que funcionan sobre CSV, TSV o entradas con pipe, útil en tareas ETL ligeras.
- Asistente integrado en CLI: mediante la CLI incluida (`awkweave --model ...`), el usuario describe la transformación en lenguaje natural y obtiene el programa ejecutable, con opción `--run` para ejecutarlo bajo una guarda de seguridad.
- Generación de código en entornos con poca memoria: al ocupar 494M parámetros y disponer de cuantización Q4_K_M, puede desplegarse en máquinas sin GPU dedicada o en contenedores pequeños.
- Educación y formación: sirve para mostrar la correspondencia entre una descripción en lenguaje natural y un programa `awk` concreto, con ejemplos verificados por ejecución.
- Prototipado rápido de transformaciones de texto: el modelo permite iterar sobre instrucciones hasta obtener el programa deseado antes de incorporarlo a producción.

## Benchmarks y rendimiento

Generación greedy, una predicción por fila. "Válido" indica que el programa se ejecuta sobre la entrada primaria; "correcto" exige igualdad exacta de salida en la entrada primaria y la secundaria.

| Modelo | Test válido | Test correcto | Dev válido | Dev correcto | Frozen válido | Frozen correcto |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-0.5B base | 0,0 % (0/3000) | 0,0 % (0/3000) | 0,0 % (0/33) | 0,0 % (0/33) | 0,0 % (0/37) | 0,0 % (0/37) |
| Awkweave 0.5B | 100,0 % (3000/3000) | 100,0 % (3000/3000) | 100,0 % (33/33) | 84,8 % (28/33) | 83,8 % (31/37) | 16,2 % (6/37) |
| Awkweave 1.5B | 100,0 % (3000/3000) | 100,0 % (3000/3000) | 97,0 % (32/33) | 78,8 % (26/33) | 94,6 % (35/37) | 29,7 % (11/37) |

Resultados con post-procesado de delimitadores (reparado):

| Evaluación | Válido bruto | Correcto bruto | Válido reparado | Correcto reparado | Regresiones de corrección |
|---|---:|---:|---:|---:|---:|
| Desarrollo, exploratorio | 33/33 | 28/33 | 33/33 | 28/33 | 0 |
| Frozen, exploratorio | 31/37 | 6/37 | 31/37 | 9/37 | 0 |
| Tareas de confirmación fijas | 17/20 | 2/20 | 17/20 | 5/20 | 0 |

Velocidad medida en un entorno de 8 CPU con Transformers 4.57.6, cinco generaciones idénticas del último campo: mediana en caliente de 0,82 s para 0.5B y 2,05 s para 1.5B (unas 2,5 veces más rápido). Las primeras generaciones en frío tardaron 4,55 s y 7,45 s respectivamente, incluyendo la inicialización del modelo.

## Requisitos de hardware

- VRAM estimada: el modelo en safetensors ocupa aproximadamente 1,9 GB en el repositorio; la cuantización Q4_K_M reduce el peso a una fracción de esa cifra y Q8_0 a aproximadamente la mitad del tamaño original.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta con suficiente memoria para el peso cuantizado es válida.
- Cabe en GPU consumer: sí, en tarjetas con al menos unos pocos GB de memoria libre, e incluso en CPU.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server -m awkweave-0.5b.Q8_0.gguf`), Ollama (`ollama create awkweave-0.5b -f Modelfile`) y text-generation-inference (etiqueta `text-generation-inference` en el repo).
- Latencia y throughput: mediana en caliente de 0,82 s por generación en entorno de 8 CPU; la cuantización Q4_K_M pasó una prueba de humo real con `llama-completion`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Awkweave 0.5B | 494M | no disponible | 100 % test correcto; 84,8 % dev; 16,2 % frozen | apache-2.0 | Hugging Face, GGUF, Ollama |
| Awkweave 1.5B | no disponible | no disponible | 100 % test correcto; 78,8 % dev; 29,7 % frozen | no disponible | Hugging Face |
| Awkweave 7B | no disponible | no disponible | no disponible en la información | no disponible | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (base) | 494M | no disponible | 0 % en todas las métricas de la tarea | apache-2.0 | Hugging Face |

El autor advierte explícitamente de que el 0.5B no debe considerarse universalmente más preciso que el 1.5B: el pequeño rinde mejor en las 33 tareas de desarrollo, pero el 1.5B es sustancialmente mejor en las 37 tareas congeladas (29,7 % frente a 16,2 % de corrección).

## Limitaciones y advertencias

- El rendimiento fuera de distribución es limitado: solo el 16,2 % de corrección en las tareas congeladas, frente al 100 % en el conjunto de test generado por gramática, que mide únicamente comportamiento en distribución.
- El conjunto de test (3.000 filas) es sintético y generado por gramática; no garantiza generalización a peticiones reales diversas.
- El contrato de salida exige un programa `awk` desnudo; el modelo base tendía a envolver las predicciones en Markdown y a emitir comandos de shell, comportamiento corregido en el ajuste pero que puede reaparecer en entradas atípicas.
- El post-procesado de delimitadores solo se aplica en la API Python, la CLI y la demo; la inferencia GGUF directa y el uso de bajo nivel con Transformers no lo aplican, por lo que los resultados brutos pueden ser inferiores.
- El modelo está entrenado únicamente en inglés (`en`); no se reporta soporte multilingüe.
- No se dispone de información sobre sesgos, riesgo de alucinación específico ni restricciones adicionales de la licencia Apache-2.0 para uso comercial.
- La ejecución de programas generados debe realizarse bajo una guarda de seguridad; la CLI incluye una para `--run`, pero el uso directo en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/awkweave-0.5b
- Modelo mayor 1.5B: https://huggingface.co/asterbraid/awkweave-1.5b
- Modelo mayor 7B: https://huggingface.co/asterbraid/awkweave-7b
- Dataset original: https://huggingface.co/datasets/asterbraid/awkweave-data
- Dataset de expansión realista: https://huggingface.co/datasets/asterbraid/awkweave-realistic-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/awkweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
