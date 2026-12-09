# byjameson/atom-zero-1.5b-code-lora-v2

## Resumen

Atom Zero 1.5B Code LoRA v2 es un adaptador LoRA de rango 32 sobre el modelo base byjameson/atom-zero-1.5b, entrenado especificamente para la reparacion determinista de ficheros Python. Lo desarrolla el usuario independiente byjameson y se publica bajo licencia Apache 2.0. No es un modelo de codigo generalista: es un adaptador pequeno y acotado a una tarea concreta, la de recibir un fichero Python con errores y devolver una version corregida que pase las pruebas de pytest en un sandbox.

El adaptador se libera como parte de la version 4.4.0 del proyecto Atom Zero, un pipeline que combina generacion de parches con ejecucion real de tests para validar cada correccion. El modelo base tiene 1.58B parametros y el adaptador anade 36,9 millones de parametros entrenables (un 2,34% del total), lo que lo situa en la categoria de modelos ligeros desplegables en hardware de consumo.

Su relevancia actual reside en el enfoque de evaluacion: los resultados se miden contra tareas held-out de MBPP con ejecucion real de pytest, incluyendo una auditoria de contaminacion que elimina dos tareas (49 y 67) cuyas soluciones exactas aparecian en el corpus de entrenamiento. Es un ejemplo de evaluacion rigurosa y reproducible en el ambito de los modelos de codigo pequenos, con resultados modestos pero verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64) sobre transformer decoder-only (modelo base atom-zero-1.5b) |
| Parametros totales | 1,58B (modelo base) + 36.929.536 parametros entrenables del adaptador (2,34%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencia de 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, base en float16 segun el ejemplo de uso) |
| Idiomas soportados | no disponible (orientado a codigo Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre el modelo base atom-zero-1.5b, un transformer decoder-only de 1,58B parametros. El entrenamiento consta de 1.200 pasos con longitud de secuencia de 512 tokens y semilla 23. Los parametros entrenables suman 36.929.536, lo que representa un 2,34% del total del modelo.

El dataset de entrenamiento contiene 21.849 filas: aproximadamente 20.100 filas de CodeFeedback en Python, 732 filas de reparacion de ficheros MBPP (IDs de entrenamiento 101-974) y 1.417 filas de reparacion de mutaciones. El autor declara explicitamente que no se incluyeron filas de las particiones OOD de MBPP 11-40, 41-70 ni 71-100, y documenta una auditoria de contaminacion que detecto las soluciones exactas de las tareas 49 y 67 en el corpus, por lo que estas se excluyen de la columna "clean" de resultados. El prompt de entrenamiento es una forma determinista de reparacion de ficheros ("file-fix prompt") definida en el repositorio Atom Zero.

## Capacidades

- Reparacion de ficheros Python: recibe un fichero con errores y devuelve una version corregida, con un maximo de 512 tokens de generacion.
- Generacion de codigo acotada a la tarea de file-fix; no esta pensado como modelo de codigo generalista.
- Soporte de tool calling: no disponible como capacidad nativa; el pipeline del proyecto ejecuta pytest sobre la salida como paso externo de validacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; la evaluacion es de un solo intento, sin bucle de auto-reparacion.
- Capacidades multilingues: no disponible; el entrenamiento se centra en Python.
- Capacidad especial: integracion con un pipeline determinista de reparacion y validacion mediante tests reales en sandbox.

## Casos de uso

- Reparacion automatica de ficheros Python en integracion continua: el adaptador puede insertarse en un pipeline que, ante un test fallido, genere un parche del fichero afectado y lo valide ejecutando pytest antes de aceptarlo, aprovechando que el modelo fue entrenado con esa forma de prompt.
- Correccion de mutaciones en pruebas de mutacion: las 1.417 filas de reparacion de mutaciones del entrenamiento lo hacen adecuado para restaurar comportamiento correcto tras introducir mutaciones controladas en el codigo.
- Asistente de correccion en el editor: con generaciones de hasta 512 tokens, encaja en la correccion de funciones o ficheros individuales de tamano pequeno dentro del flujo de desarrollo.
- Filtrado previo en pipelines de datos: puede usarse para reparar ejemplos de codigo defectuoso en corpus de entrenamiento antes de su validacion con tests.
- Evaluacion comparativa de modelos pequenos de codigo: sirve como referencia reproducible en experimentos sobre MBPP con ejecucion real de tests y auditoria de contaminacion.
- Despliegue en hardware de consumo: al ser un adaptador de 0,2 GB sobre un modelo de 1,58B, permite prototipar reparacion de codigo en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados del autor sobre tareas held-out de MBPP con prompt determinista `--policy pipeline` y pytest real en sandbox. OOD-A corresponde a MBPP 11-40; OOD-B a MBPP 41-70, con columna "clean" que excluye las tareas 49 y 67 por contaminacion detectada.

| Semilla | OOD-A 11-40 | OOD-B bruto 41-70 | OOD-B clean | fresh 6 | tool gate |
|---|---:|---:|---:|---:|---|
| 13 | 11/30 | 14/30 | 13/28 | 5/6 | pass |
| 17 | 6/30 | 19/30 | 18/28 | 4/6 | pass |
| 23 (este adaptador) | 12/30 | 15/30 | 13/28 | 5/6 | pass |

Referencias del autor: la linea base 4.3.0 obtiene OOD-A 9/30, OOD-B clean 10/28 y fresh 4/6; un control Qwen2.5-Coder-1.5B obtiene 8/30 en la misma particion OOD-A. La puerta de liberacion exige 3 de 3 semillas en o por encima del umbral congelado de 10/28 clean.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB; el modelo base de 1,58B en float16 requiere aproximadamente 3,2 GB de VRAM para los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas de VRAM; A100, H100 y RTX 4090 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con al menos 6-8 GB de VRAM.
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor); vLLM, llama.cpp, Ollama o TGI requeririan fusionar el adaptador con el modelo base, extremo no documentado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD-A | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Atom Zero 1.5B Code LoRA v2 | 1,58B + LoRA 36,9M | no disponible | 12/30 | Apache 2.0 | Hugging Face |
| Atom Zero 1.5B Code LoRA 4.3.0 (linea base) | 1,58B + LoRA | no disponible | 9/30 | Apache 2.0 | Hugging Face (via repo del autor) |
| Qwen2.5-Coder-1.5B (control) | 1,5B | no disponible | 8/30 | Apache 2.0 | Hugging Face |

La comparacion se limita a la particion OOD-A de MBPP reportada por el autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador en la informacion disponible.

## Limitaciones y advertencias

- Resultados pequenos y especificos de benchmark: 12/30 en OOD-A y 13/28 en OOD-B clean, con alta varianza entre semillas (de 6/30 a 12/30 en OOD-A).
- Alcance limitado: 1,5B parametros y generaciones de 512 tokens; los programas multi-fichero quedan fuera de alcance.
- Evaluacion de un solo intento, sin bucle de auto-reparacion en las cifras publicadas.
- Contaminacion conocida: las tareas 49 y 67 de MBPP tenian soluciones exactas en el corpus de entrenamiento; solo la columna "clean" es representativa.
- El autor declara explicitamente que no hay afirmacion de ASI/RSI ni evidencia de auto-mejora recursiva.
- Riesgo de alucinacion en codigo generado: el propio pipeline del autor exige ejecutar pytest antes de contar un exito, practica recomendable en produccion.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base byjameson/atom-zero-1.5b, cuyos terminos deben verificarse por separado.
- Idiomas soportados no documentados; el entrenamiento se centra en Python.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora-v2
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Release de GitHub v4.4.0: https://github.com/byjameson/atom-zero/releases/tag/v4.4.0
- Paquete PyPI 4.4.0: https://pypi.org/project/atomzero/4.4.0/
- Auditoria de contaminacion OOD: https://github.com/byjameson/atom-zero/blob/main/docs/OOD_CONTAMINATION.md
- Resultados OOD: https://github.com/byjameson/atom-zero/blob/main/docs/OOD_B.md
