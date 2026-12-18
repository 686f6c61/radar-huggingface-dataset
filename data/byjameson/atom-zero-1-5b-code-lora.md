# byjameson/atom-zero-1.5b-code-lora

## Resumen

Atom Zero 1.5B Code LoRA (4.3.0) es un adaptador LoRA de tipo PEFT publicado por el usuario byjameson sobre el modelo base `byjameson/atom-zero-1.5b`, un modelo de la familia Qwen2 con 1.500 millones de parametros. El adaptador especializa el modelo base en generacion y reparacion de codigo Python, con un formato de prompt orientado a tareas de tipo "file-fix" (arreglar un fichero Python a partir de una descripcion del fallo y de la salida de un test).

El entrenamiento se realizo con 9.949 filas: 8.532 filas de codigo e instrucciones en Python (CodeFeedback y MBPP) y 1.417 filas de tareas MBPP y de reparacion. El adaptador usa rango 16, alpha 32, 600 pasos, secuencia de 512 tokens y batch 1 con acumulacion de gradiente 8, y se publica la semilla 13 de tres semillas entrenadas (13, 17 y 23).

Es relevante ahora porque el autor presenta una evaluacion determinista con ejecucion real de tests (pytest en sandbox) y una comprobacion de generalizacion fuera de distribucion (MBPP 41-70) realizada despues del lanzamiento, con resultados modestos pero replicados en tres semillas. El propio autor lo describe como un candidato de investigacion y producto, no como un modelo general de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2-family 1.5B (modelo base); adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA con rango 16 y alpha 32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | tokenizer de 8k/32k segun el modelo base; generacion entrenada con secuencia de 512 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base no especifica cuantizaciones en la informacion disponible) |
| Idiomas soportados | no disponible (el entrenamiento es en Python e instrucciones en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, subcarpeta `adapter`) |

## Arquitectura y entrenamiento

El modelo base es de la familia Qwen2 con 1.5B de parametros y un tokenizer de 8k/32k tokens. El adaptador es un LoRA de rango 16 y alpha 32, entrenado durante 600 pasos con tasa de aprendizaje 1e-4, secuencia de 512 tokens, batch 1 y acumulacion de gradiente 8. Se entrenaron tres semillas (13, 17 y 23) con ajustes identicos; la publicada es la semilla 13, y las semillas 17 y 23 se evaluaron como checkpoints fusionados para comprobar replicabilidad.

Los datos de entrenamiento suman 9.949 filas: 8.532 filas de codigo e instrucciones en Python procedentes de CodeFeedback y MBPP, mas 1.417 filas de MBPP y de reparacion. El formato de prompt combina pares instruccion-codigo con prompts de tipo "file-fix" (`Fix this Python file ... File: buggy.py ... Test failure: ...`). No se uso la tarea OOD MBPP 11-40 durante el entrenamiento. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de codigo Python a partir de instrucciones en lenguaje natural.
- Reparacion de ficheros Python a partir de un prompt de tipo "file-fix" con descripcion del bug y salida de test.
- Generacion de parches y ficheros completos validados mediante ejecucion de tests (pytest en sandbox).
- Razonamiento de un solo paso orientado a tareas de programacion; no se documenta razonamiento multi-paso ni modo de pensamiento.
- Soporte de tool calling: el autor indica que el modelo pasa una "tool gate" en las tres semillas, aunque no se detalla el mecanismo.
- Capacidades multilingues: no disponibles; el entrenamiento es en Python e instrucciones en ingles.
- Capacidades de vision y audio: no disponibles.

## Casos de uso

- Reparacion automatica de ficheros Python en pipelines de CI: el modelo recibe el fichero con el bug y la salida de pytest, y devuelve el fichero corregido; encaja porque el entrenamiento uso exactamente ese formato de prompt y la evaluacion ejecuta los tests en sandbox.
- Generacion de parches para tareas tipo MBPP en entornos de investigacion: util para comparar recetas de fine-tuning sobre un modelo base de 1.5B con una metrica determinista (tests ejecutados).
- Asistente de correccion de ejercicios de programacion en Python: el modelo produce codigo a partir de instrucciones y puede validarse con tests unitarios antes de mostrarlo al usuario.
- Prototipado de agentes de codigo de bajo coste: al ser un adaptador LoRA sobre un modelo de 1.5B, se puede desplegar en una GPU consumer para tareas acotadas de generacion de codigo y ejecucion de tests.
- Evaluacion de tecnicas de replicabilidad en fine-tuning: las tres semillas publicadas permiten estudiar la varianza de resultados en tareas OOD de MBPP.
- Filtrado previo de candidatos en pipelines de generacion de codigo: el modelo genera una primera solucion que luego se valida con tests, reduciendo el coste frente a modelos mayores en la fase de cribado.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una evaluacion determinista con ejecucion de pytest en sandbox. La particion OOD es MBPP 11-40 (excluida del entrenamiento) y "Fresh" son seis tareas de agente reservadas.

| Semilla | OOD MBPP 11-40 | Fresh | valid/clean/patch | Tool gate |
|---|---|---|---|---|
| 13 (publicada) | 9/30 | 4/6 | 30/30, 30/30, 30/30 | pass |
| 17 | 11/30 | 4/6 | 30/30, 30/30, 30/30 | pass |
| 23 | 5/30 | 5/6 | 30/30, 30/30, 30/30 | pass |

Comprobacion de generalizacion posterior al lanzamiento sobre MBPP 41-70 (nunca usada en entrenamiento ni en seleccion de receta): la semilla 13 obtiene 10/30 (tareas mbpp_43, 44, 51, 52, 53, 58, 62, 64, 65 y 66) con clean/patch 30/30.

Como referencia, el autor indica que la linea SFT de 287M con preentrenamiento de 6B obtiene 0-1/30 en la misma particion OOD, y que un control de 1.5B especializado en codigo obtiene 8/30. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1.5B de parametros; en float16 requiere aproximadamente 3 GB de pesos mas overhead de activaciones y KV cache, por lo que cabe en GPUs consumer con 6-8 GB de VRAM. El adaptador LoRA anade un coste minimo (rango 16).
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4070, RTX 4090) es suficiente para el modelo base en float16; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: si, con 6-8 GB de VRAM en float16 y menos si se cuantiza el modelo base.
- Opciones de despliegue: el autor muestra uso con `transformers` y `peft` (`PeftModel.from_pretrained` sobre el modelo base). No se documentan en la informacion disponible opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD MBPP 11-40 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom Zero 1.5B Code LoRA (semilla 13) | 1.5B + LoRA r16 | 8k/32k (tokenizer base) | 9/30 (semilla 17: 11/30; semilla 23: 5/30) | apache-2.0 | Hugging Face, PyPI, GitHub, ModelScope |
| Control 1.5B especializado en codigo | 1.5B | no disponible | 8/30 | no disponible | no disponible |
| Linea SFT 287M (preentrenamiento 6B) | 287M | no disponible | 0-1/30 | no disponible | no disponible |

La comparativa se limita a los controles citados por el autor en la model card; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor califica el resultado como una mejora pequena y especifica de benchmark: 5-11 de 30 tareas OOD MBPP segun la semilla.
- Capacidad limitada por el tamano de 1.5B y por la generacion de 512 tokens; los programas largos o de varios ficheros quedan fuera del alcance.
- Entrenado sobre codigo e instrucciones publicos en Python; aplican las licencias y la procedencia del modelo base y de los datos (CodeFeedback y MBPP).
- No hay declaracion de capacidades de auto-mejora recursiva ni de ASI; el autor lo niega explicitamente.
- El modelo no es un modelo general de programacion: esta orientado a tareas de reparacion y generacion de codigo Python con formato de prompt especifico.
- Riesgo de alucinacion en codigo generado: el autor recomienda ejecutar los tests y no confiar en el codigo sin ejecutarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- PyPI: https://pypi.org/project/atomzero/4.3.0/
- GitHub (release v4.3.0): https://github.com/byjameson/atom-zero/releases/tag/v4.3.0
- dev.to: https://dev.to/mycute_97b39c4e34027570f9/atom-zero-430-the-first-coding-gain-that-survived-three-seeds-2n1m
- ModelScope: https://modelscope.cn/models/byjameson/atom-zero-1.5b-code-lora
