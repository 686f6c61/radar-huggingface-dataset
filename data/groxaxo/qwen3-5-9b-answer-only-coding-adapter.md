# groxaxo/Qwen3.5-9B-Answer-Only-Coding-Adapter

## Resumen

Qwen3.5-9B-Answer-Only-Coding-Adapter es un adaptador de pesos publicado por el usuario groxaxo sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo completo, sino un conjunto de 2.097.152 parametros FP32 en ocho tensores que se inyectan mediante hooks MLP no lineales de 64 canales en las capas 15, 19, 20 y 29 del transformer base, con un limite del 8 % de RMS residual. Su proposito es activar una ruta de generacion orientada a codigo (sintesis y reparacion de Python autocontenido) sin modificar los pesos originales del modelo.

El adaptador se entrena a partir de datos derivados de nvidia/OpenCodeInstruct (CC BY 4.0) y se evalua en una comparativa de 400 tareas de anchura, donde el checkpoint seleccionado resuelve 66/100 tareas de codigo frente a 55/100 del modelo base congelado, una mejora emparejada de +11 puntos (intervalo del 95 %: +2 a +20). El autor advierte de que esta mejora es una estimacion post-seleccion y que la evidencia de mejoras en matematicas o razonamiento general es escasa.

Es relevante porque propone una tecnica alternativa al ajuste fino clasico: adaptacion en espacio de activaciones mediante hooks especificos por capa, con un coste de almacenamiento de apenas 0,2 GB y sin necesidad de reentrenar el modelo de 9B. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de activaciones sobre transformer Qwen3.5-9B (hooks MLP no lineales de 64 canales en capas 15, 19, 20 y 29) |
| Parametros totales | 2.097.152 parametros FP32 en el adaptador (8 tensores); el modelo base Qwen3.5-9B no se incluye en el repo |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B; no se especifica en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (w64_answer_only.safetensors, FP32) |

## Arquitectura y entrenamiento

El adaptador no modifica los pesos del modelo base. En su lugar, el script de carga (adapter.py) registra hooks MLP no lineales de 64 canales en las capas 15, 19, 20 y 29 de Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a) y aplica una correccion residual con un limite del 8 % de RMS. El checkpoint se activa mediante una bandera explicita (--coding) que habilita la ruta de codigo para la peticion actual, manteniendo ademas una ruta ordinaria probada con una unica configuracion por condicion.

El entrenamiento parte de un estudio de transferencia de activaciones denominado Qwen4 activation-transfer study, en el que se midieron activaciones de un modelo profesor y se probaron causalmente mediante sustitucion por media. Segun la model card, los canales seleccionados no superaron la puerta de confirmacion causal. En una comparativa separada de 40.000 tareas entre los dos checkpoints piloto originales, la supervision de activaciones movio la puntuacion global de 13.771 a 13.812 aciertos, con un intervalo del 95 % emparejado de -0,030 a +0,235 puntos. El checkpoint de barrido de anchura incluido en esta release se selecciono posteriormente y su mejora reportada proviene de la porcion de codigo de la evaluacion de 400 tareas.

Los datos de codigo adaptan nvidia/OpenCodeInstruct bajo licencia CC BY 4.0. El autor indica que la ruta separada (detached route) reprodujo las 84 respuestas ordinarias archivadas y una perplejidad de texto generico de 7,320608591174246. El entrenamiento se ejecuto con torch 2.13.0+cu130 y Transformers 5.5.3.

## Capacidades

- Generacion de codigo Python autocontenido: sintesis de funciones y reparacion de fragmentos, segun el alcance declarado por el autor.
- Ruta de codigo explicita activable por peticion mediante la bandera --coding del script de carga.
- Ruta ordinaria de generacion de texto generico, validada en 84 respuestas archivadas y en perplejidad de texto generico.
- Generacion de texto en ingles (unico idioma declarado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (etiquetas think), vision ni audio.
- No se documentan mejoras significativas en matematicas o razonamiento general; el autor indica que la evaluacion aporta poca evidencia al respecto.

## Casos de uso

- Sintesis de funciones Python autocontenidas: el adaptador activa la ruta de codigo y genera funciones completas a partir de una descripcion, como el ejemplo de la model card ("Write a Python function to merge overlapping intervals"). Es adecuado porque el entrenamiento se ha orientado especificamente a este tipo de tareas.
- Reparacion de fragmentos de codigo: la ruta de codigo puede emplearse para corregir funciones defectuosas en pipelines de revision automatizada, dado que el alcance declarado incluye reparacion de codigo Python.
- Asistente de programacion en IDE o CLI: la carga mediante adapter.py permite integrar el adaptador sobre una instancia de Qwen3.5-9B ya desplegada, anadiendo la ruta de codigo sin sustituir el modelo base.
- Evaluacion de tecnicas de adaptacion en espacio de activaciones: el repositorio incluye codigo de reproduccion, manifiesto de release y archivo de reproduccion, por lo que sirve como referencia reproducible para investigadores que estudien hooks MLP como alternativa al ajuste fino.
- Experimentos de transferencia de conocimiento entre modelos: el archivo reproduction/donor.safetensors contiene los objetivos del profesor original, lo que permite reentrenar el estudiante sin ejecutar el modelo profesor.
- Generacion de texto generico en ingles: la ruta ordinaria, validada con perplejidad 7,320608591174246, permite usar el adaptador en tareas de texto no relacionadas con codigo.
- Reproduccion de resultados en hardware de consumo: el autor indica que una RTX 3090 reprodujo los 100 veredictos de codigo con el codigo de la release, lo que facilita validaciones independientes en GPU consumer.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Referencia | Diferencia |
|---|---|---|---|
| Tareas de codigo (comparativa de 400 tareas, porcion de 100) | 66/100 resueltas | 55/100 con Qwen3.5-9B congelado | +11 puntos (IC 95 %: +2 a +20) |
| Comparativa de 40.000 tareas (checkpoints piloto) | 13.812 aciertos | 13.771 aciertos | IC 95 %: -0,030 a +0,235 puntos |
| Perplejidad de texto generico (ruta separada) | 7,320608591174246 | No disponible | No disponible |
| Respuestas ordinarias archivadas reproducidas | 84/84 | No disponible | No disponible |

El autor senala que la mejora de +11 puntos es una estimacion post-seleccion y que la puerta de confirmacion causal de los canales seleccionados no se supero. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 0,2 GB y requiere cargar Qwen3.5-9B en BF16, por lo que la memoria dominante es la del modelo base.
- GPU recomendadas: el autor indica una RTX 3090 o hardware CUDA comparable con memoria suficiente para Qwen3.5-9B en BF16.
- GPU consumer: si, una RTX 3090 reproduce los 100 veredictos de codigo segun el autor.
- Opciones de despliegue: carga mediante los scripts incluidos adapter.py y run_adapter.py con PyTorch CUDA; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Entorno: torch 2.13.0+cu130 y Transformers 5.5.3 en la ejecucion original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Answer-Only-Coding-Adapter (este) | 2.097.152 parametros de adaptador + base 9B | No disponible | 66/100 en la comparativa de 400 tareas | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base congelado) | 9B | No disponible | 55/100 en la misma comparativa | Apache 2.0 | Hugging Face |
| Adaptadores LoRA tipicos sobre modelos de 9B | No disponible | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora reportada de +11 puntos en codigo es una estimacion post-seleccion, no una validacion causal confirmada; el autor indica que los canales seleccionados no superaron la puerta de confirmacion causal.
- El alcance es sintesis y reparacion de Python autocontenido; la evidencia de mejoras en matematicas o razonamiento general es escasa.
- El idioma declarado es unicamente ingles.
- No se documenta soporte de tool calling, agentes, modo de razonamiento, vision ni audio.
- Riesgo de alucinacion: no se documenta de forma especifica, pero el adaptador no modifica los pesos base y hereda el comportamiento de Qwen3.5-9B.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: el codigo y los pesos del adaptador son Apache 2.0; los datos de codigo adaptan nvidia/OpenCodeInstruct bajo CC BY 4.0, por lo que su uso debe respetar esa atribucion.
- Requiere instalar el modelo base Qwen3.5-9B por separado y fijar la revision c202236235762e1c871ad0ccb60c8ee5ba337b9a para reproducir los resultados.
- No se documenta compatibilidad con motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita su integracion en produccion sin trabajo adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor lo describe como un checkpoint de estudio experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/groxaxo/Qwen3.5-9B-Answer-Only-Coding-Adapter
- Modelo base Qwen3.5-9B (revision fijada): https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Checkpoint seleccionado: https://huggingface.co/groxaxo/Qwen3.5-9B-Answer-Only-Coding-Adapter/resolve/main/w64_answer_only.safetensors
- Manifiesto de release: https://huggingface.co/groxaxo/Qwen3.5-9B-Answer-Only-Coding-Adapter/release_manifest.json
- Archivo de reproduccion: https://huggingface.co/groxaxo/Qwen3.5-9B-Answer-Only-Coding-Adapter/resolve/main/reproduction/qwen35-9b-reproduction.tar.gz
- Estudio y codigo en GitHub: https://github.com/groxaxo/qwen35-weight-space-knowledge-transfer/tree/37cf357a7b3bdcccb95ea299cc1bc9dfea5f4a75/experiments/qwen35-9b-adapter-study
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
