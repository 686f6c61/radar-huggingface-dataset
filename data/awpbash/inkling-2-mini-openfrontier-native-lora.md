# awpbash/Inkling-2-Mini-OpenFrontier-native-lora

## Resumen

Inkling-2-Mini-OpenFrontier-native-lora es un adaptador LoRA de rango 8 entrenado sobre el checkpoint base Inkling-2-Mini (unsloth/Inkling-2-Mini) por el usuario awpbash. El adaptador se ha especializado en reparacion de repositorios y tareas de ingenieria de software, usando 472 ejemplos verificados de codigo extraidos del dataset aimar00/OpenFrontier-10K. Su relevancia radica en que demuestra que es posible afinar un modelo cuyos expertos congelados almacenan pesos en precision baja (40 pilas NVFP4 y 8 pilas MXFP8) manteniendo ese formato nativo durante el entrenamiento, en lugar de convertirlos a INT8, y todo ello en una unica GPU de consumo de 32 GB (RTX 5090).

El adaptador se compone de 3.342.336 parametros entrenables aplicados sobre las proyecciones query, key, value y output de 24 capas de atencion, con pesos base en BF16 y pesos LoRA en FP32. En la evaluacion local del autor, el adaptador resuelve 13 de 50 issues de repositorio frente a 6 del modelo base, aunque retrocede en tareas de terminal (3/20 frente a 5/20). El repositorio no publica datos de arquitectura, contexto, parametros totales ni licencia del modelo base, por lo que esas especificaciones figuran como no disponibles.

Se trata de un artefacto experimental de investigacion, orientado a desarrolladores que quieran reproducir el entrenamiento o comparar estrategias de cuantizacion (LoRA nativo frente a QLoRA) en modelos con expertos de precision reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Inkling-2-Mini; backbone con expertos congelados en NVFP4/MXFP8, atencion en BF16 |
| Parametros totales | No disponible para el modelo base; adaptador: 3.342.336 parametros entrenables |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos congelados en NVFP4 (40 pilas) y MXFP8 (8 pilas); atencion en BF16; adaptador LoRA en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json); 192 tensores PEFT convertibles a nombres nativos de vLLM |

## Arquitectura y entrenamiento

El adaptador se monta sobre Inkling-2-Mini, un modelo base cuyos expertos ya almacenan los pesos en baja precision: 40 pilas en NVFP4 y 8 pilas en MXFP8. El autor desactivo la conversion automatica a INT8 de Unsloth tras verificar los pesos cargados, comprobo que las 96 proyecciones de atencion objetivo tenian pesos base BF16 y que no quedaban pesos Params4bit de bitsandbytes. El entrenamiento congela el backbone y ajusta un LoRA de rango 8 sobre las proyecciones query, key, value y output de 24 capas, con 3.342.336 parametros entrenables en FP32.

Los datos consisten en 472 ejemplos de codigo verificados y 16 ejemplos de desarrollo seleccionados de OpenFrontier-10K. Se conservo el razonamiento completo del profesor y las respuestas finales, se enmascararon los prompts y se verificaron los ficheros de tokens reconstruidos mediante SHA-256. El entrenamiento consta de 118 actualizaciones con el mismo orden de entrada, numero de tokens supervisados y tasas de aprendizaje que la ejecucion QLoRA de comparacion, y duro 16 minutos y 9 segundos en una RTX 5090 (incluyendo carga, validacion y guardado). La perdida media de desarrollo bajo de 0,81900 a 0,72888 nats por token supervisado, aunque el autor advierte que la mayor parte de la brecha entre curvas ya existia antes de la primera actualizacion y que el conjunto de desarrollo es de solo 16 ejemplos.

## Capacidades

- Generacion de texto y razonamiento orientado a codigo (se conserva el razonamiento completo del profesor en los datos de entrenamiento).
- Edicion y reparacion de repositorios: inspeccion de ficheros, edicion de codigo y ejecucion de tests mediante bucle de agente.
- Soporte de tool calling y ejecucion en entorno aislado con interfaz de herramientas comun para todas las ejecuciones comparadas.
- Razonamiento multi-paso en tareas de agente con presupuesto limitado de turnos.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: despliegue nativo en vLLM 0.36.0 con los tensores PEFT convertidos a nombres nativos de Inkling y verificacion BF16 de cada conversion.

## Casos de uso

- Reparacion automatizada de bugs en repositorios Python: el agente inspecciona ficheros, produce un parche y ejecuta tests; en la evaluacion local paso 13 de 50 issues de SWE-bench Verified (subconjunto con Django y SymPy), frente a 6 del base.
- Comparacion de estrategias de cuantizacion: permite reproducir el protocolo LoRA nativo frente a QLoRA con el mismo numero de tokens supervisados, orden de entrada y tasas de aprendizaje, para decidir que adaptador desplegar en produccion.
- Investigacion sobre entrenamiento en GPU de consumo: el flujo completo (472 ejemplos, 118 actualizaciones, 16 min 9 s, pico de 28,64 GiB) cabe en una RTX 5090 de 32 GB, lo que facilita experimentos de bajo coste.
- Servido unificado de mutiples adaptadores en vLLM: los 192 tensores PEFT se convierten a nombres nativos de vLLM y se sirven contra el mismo checkpoint congelado, usando un adaptador cero para mantener identica ruta de inferencia con el base.
- Replicacion y auditoria de resultados sin cargar pesos: el script evaluation/replay.py usa solo la biblioteca estandar de Python y valida los resultados guardados por SHA-256.
- Generacion de codigo asistida con ejecucion aislada: el script de ejemplo examples/generate.py descarga el base fijado por commit y devuelve una respuesta sin ejecutar codigo generado, adecuado para prototipado seguro.
- Evaluacion de agentes en tareas de terminal: util para diagnosticar el equilibrio entre edicion de repositorio y resolucion de tareas interactivas, dado el retroceso observado en Terminal-Bench 2.0.

## Benchmarks y rendimiento

Datos de la evaluacion local del autor, con un intento por tarea, mismo checkpoint de inferencia y misma interfaz de herramientas:

| Modelo | Issues de repositorio resueltos | Tareas de terminal resueltas | Pico de asignacion de entrenamiento |
|---|---|---|---|
| Base Inkling | 6/50 (12 %) | 5/20 (25 %) | — |
| QLoRA | 12/50 (24 %) | 1/20 (5 %) | 24,90 GiB |
| Native LoRA (este adaptador) | 13/50 (26 %) | 3/20 (15 %) | 28,64 GiB |

Otros datos reportados:

- Parches no vacios generados por el agente: 18 issues frente a 10 con el base; conserva los 6 arreglos originales y anade 7.
- En 32 intentos dejo el repositorio sin cambios.
- Los dos adaptadores difieren en solo 3 veredictos de repositorio; Native LoRA gana 2 y pierde 1 frente a QLoRA. La muestra cubre solo Django y SymPy.
- Perdida media de desarrollo: 0,81900 a 0,72888 nats por token supervisado en 118 actualizaciones.
- Estudio seguido publicado en el repositorio: 4.468 ejemplos de entrenamiento en ocho dominios, tres adaptadores LoRA nativos probados sobre 253 tareas y 718 preguntas de respuesta directa; el base paso 161/253 y el adaptador escalado 53/253. Los pesos del repositorio siguen siendo el adaptador original de 472 ejemplos.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. Requiere servir el checkpoint base Inkling-2-Mini completo (tamano no declarado) mas el adaptador de 3,3 M de parametros.
- Entrenamiento: pico de asignacion de 28,64 GiB con LoRA nativo y 24,90 GiB con QLoRA en una unica RTX 5090 de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB) verificada para entrenamiento. Para inferencia se necesita GPU con soporte nativo de Inkling en vLLM; modelos como A100 o H100 no estan confirmados en la informacion disponible.
- GPU de consumo: el entrenamiento cabe en una RTX 5090; no hay datos para GPUs de 24 GB o menos.
- Despliegue: vLLM 0.36.0 con soporte GPU para Inkling nativo; carga mediante Unsloth y PEFT con adapter_model.safetensors y adapter_config.json; tambien se documenta una ruta de despliegue con el checkpoint base local fijado por commit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | Base Inkling | QLoRA (mismo dataset) | Native LoRA (este adaptador) |
|---|---|---|---|
| Parametros entrenables | 0 | No disponible | 3.342.336 (rango 8, 24 capas) |
| Contexto | No disponible | No disponible | No disponible |
| Issues de repositorio resueltos | 6/50 (12 %) | 12/50 (24 %) | 13/50 (26 %) |
| Tareas de terminal resueltas | 5/20 (25 %) | 1/20 (5 %) | 3/20 (15 %) |
| Pico de asignacion de entrenamiento | — | 24,90 GiB | 28,64 GiB |
| Tratamiento de expertos | Congelados en NVFP4/MXFP8 | Conversion INT8/QLoRA | Congelados en NVFP4/MXFP8 |
| Licencia | No disponible | No disponible | No disponible |
| Disponibilidad | Hugging Face (unsloth/Inkling-2-Mini) | Hugging Face (awpbash/Inkling-2-Mini-OpenFrontier-qlora) | Hugging Face (este repositorio) |

No se dispone de comparativas con modelos de otros proveedores de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado; el ejemplo de generacion no ejecuta codigo generado, por lo que cualquier salida debe revisarse manualmente.
- Limitaciones de contexto e idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: la licencia del adaptador y del modelo base figura como no disponible, por lo que no puede confirmarse el uso comercial.
- Muestra de evaluacion pequena y sesgada: solo Django y SymPy en SWE-bench Verified y Terminal-Bench 2.0; el autor recomienda probar los adaptadores en repositorios nuevos antes de elegir uno para produccion.
- Retroceso en tareas de terminal (3/20 frente a 5/20 del base): el adaptador no es adecuado para cargas interactivas de terminal sin validacion adicional.
- El agente dejo el repositorio sin cambios en 32 intentos, lo que indica una tasa alta de no accion.
- El conjunto de desarrollo tiene 16 ejemplos y la mayor parte de la brecha entre curvas de perdida existia antes del primer paso, por lo que la mejora de perdida no es atribuible por completo al entrenamiento.
- Uso en produccion: requiere vLLM 0.36.0 y GPU con soporte nativo de Inkling; el ejemplo de generacion ejecuta codigo no generado, y la ejecucion de herramientas debe hacerse en entornos aislados.
- Los pesos del repositorio son el adaptador original de 472 ejemplos, no los adaptadores del estudio posterior de 4.468 ejemplos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora
- Receta de entrenamiento: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/blob/main/recipe/README.md
- Evaluacion y resultados de tareas: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/blob/main/evaluation/README.md
- Comparacion QLoRA: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-qlora
- Checkpoint base fijado: https://huggingface.co/unsloth/Inkling-2-Mini/tree/78ac8edb76a2b7379a97067be7f1c4ac86d11c99
- Estudio posterior (8 dominios, 4.468 ejemplos): https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/blob/main/studies/general/README.md
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Log de entrenamiento: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/blob/main/recipe/training.json
- Curva de perdida: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/resolve/main/evaluation/loss.png
- Script de ejemplo: https://huggingface.co/awpbash/Inkling-2-Mini-OpenFrontier-native-lora/blob/main/examples/generate.py
