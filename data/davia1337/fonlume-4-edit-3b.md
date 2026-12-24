# davia1337/FonLume-4-Edit-3B

## Resumen
FonLume 4 Edit 3B es un modelo experimental de edicion de dictado desarrollado por davia1337, orientado a portugués de Brasil e inglés. Parte del modelo base Nanbeige/Nanbeige4.3-3B mediante un adaptador (base_model_relation: adapter) y se distribuye en formato MLX para su ejecución en Apple Silicon. Su tarea es recibir una transcripción de voz, aplicar las correcciones indicadas por el hablante y devolver un borrador en el mismo idioma.

El sistema combina un clasificador pequeño que decide si conviene conservar la entrada exactamente, un cabezal de enrutamiento y un verificador léxico que detecta pasajes omitidos antes de aceptar una reescritura. El repositorio contiene desplazamientos de matriz completos, el cabezal de enrutamiento y el verificador; los cargadores PEFT estándar no pueden aplicar esta disposición.

El modelo es relevante como caso de estudio de edición de texto controlada en produccion: frente a la generacion libre, el enrutado y la verificacion reducen las omisiones de palabras (de 3.952 a 290 en el conjunto Dictation Cleanup) a costa de una menor tasa de ediciones exactas. La model card indica que el objetivo de no aumentar las advertencias no se cumplio en la version enrutada original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (recurrent-transformer) con adaptador sobre Nanbeige/Nanbeige4.3-3B y enrutamiento + verificador léxico |
| Parametros totales | ~3B (según denominacion del modelo base Nanbeige4.3-3B) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (usada en la demo); BF16 en evaluacion con A100 |
| Idiomas soportados | portugués (BR) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (librería mlx), código personalizado (custom-code); no compatible con cargadores PEFT estándar |
| Biblioteca | mlx |
| Tamano del repo | 0,2 GB |
| Modelo base | Nanbeige/Nanbeige4.3-3B |

## Arquitectura y entrenamiento
El modelo se construye sobre Nanbeige/Nanbeige4.3-3B como adaptador, con arquitectura descrita como transformer recurrente. Segun la model card, el repositorio incluye desplazamientos de matriz completos, un cabezal de enrutamiento y un verificador léxico pequeño; por ello es necesario usar el cargador enlazado y no los cargadores PEFT convencionales.

El entrenamiento se realizo con varios conjuntos de datos del propio autor: davia1337/FonLume-4-Contrast, davia1337/FonLume-4-Cadence, davia1337/NexoCorpus, davia1337/Fonlume-3-Messages y davia1337/Fonlume-3-Field-Messages. La model card menciona el numero de tokens, la composicion exacta del dataset o el uso de RLHF/DPO no se detallan en la informacion disponible. El verificador se diseño despues de observar fallos en mensajes largos y no vio pares de test durante su ajuste, segun el autor.

## Capacidades
- Edicion de transcripciones de dictado en portugués de Brasil e inglés, devolviendo el borrador en el mismo idioma.
- Aplicacion de correcciones indicadas por el hablante (por ejemplo, aclaraciones del tipo "quer dizer...").
- Clasificador pequeño para decidir si se conserva la entrada sin cambios (Copy input).
- Enrutamiento que elige entre reescribir o preservar, con menor tasa de omisiones que la generacion siempre activa.
- Verificador léxico que detecta palabras presentes en la entrada pero ausentes en la referencia antes de aceptar la reescritura.
- Capacidad de generacion de texto como base del proceso de reescritura; no se describe soporte de tool calling, agentes, vision ni audio en la informacion disponible.
- Ejecucion local en Apple Silicon mediante MLX, con demo en estudio local incluida.

## Casos de uso
- Limpieza de dictados profesionales en portugués de Brasil: el modelo elimina comandos hablados y aplica correcciones sobre transcripciones multilingües, manteniendo el idioma original de la entrada.
- Post-procesado de transcripciones de reuniones: la combinacion de enrutado y verificador evita reescribir mensajes ya limpios (164 de 184 preservados exactamente en el conjunto Dictation Cleanup) y reduce omisiones en mensajes largos.
- Flujos de accesibilidad por voz en Mac: al ejecutarse en MLX con cuantizacion de 4 bits, el modelo puede desplegarse localmente en Apple Silicon para editar texto dictado sin enviar datos a la nube.
- Integracion como componente de un pipeline ASR: se enlaza el adaptador de voz FonLume-4-ASR-2B (https://huggingface.co/davia1337/FonLume-4-ASR-2B) junto con este editor para pasar de audio a borrador limpio.
- Evaluacion de tecnicas de verificacion en generacion controlada: el enfoque de enrutado + verificador léxico sirve de referencia para estudiar compromisos entre tasa de edicion exacta y tasa de omisiones.
- Herramientas de correccion bilingüe en soporte: aplicaciones que reciben texto dictado en inglés o portugués y devuelven una version editada lista para revision humana, siendo el verificador una salvaguarda previa a la aceptacion.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden al conjunto Dictation Cleanup de 374 ejemplos publicos (190 requieren ediciones, 184 deben preservarse). Las dos primeras columnas son mayores-es-mejor; las dos ultimas, menores-es-mejor.

| Sistema | Ediciones exactas / 190 | Preservados / 184 | Advertencias / 374 | Palabras ausentes |
|---|---:|---:|---:|---:|
| Copy input | 0 | 184 | 0 | 0 |
| Fonlume 3 Context C4 | 47 | 138 | 65 | 1.126 |
| FonLume 4, always generate | 76 | 119 | 111 | 3.952 |
| FonLume 4, routed | 66 | 163 | 67 | 2.229 |
| FonLume 4, routed and checked | 64 | 164 | 58 | 290 |
| flow-ft, publicadas | 90 | 164 | 36 | 292 |

Notas de la evaluacion: inferencia en BF16 sobre ocho A100, predicciones originales de C4 y el mismo scorer upstream; generacion codiciosa, padding izquierdo, tope dependiente de longitud y cobertura completa. Los intervalos pareados al 95% para las ganancias en puntos porcentuales son [3,70, 17,39] (ediciones) y [7,48, 20,88] (preservados) con 10.000 muestras bootstrap por persona. El sistema enrutado y verificado no cumple el objetivo de no aumentar advertencias de la version enrutada original.

Distancia de edicion por caracteres (sobre los 374 mensajes): FonLume 4 verificado requiere 3.297 cambios frente a 8.933 de C4; diferencia pareada de CER agrupada de -1,710 puntos porcentuales (IC 95% [-3,525, -0,629]). En los 190 mensajes con ediciones, flow-ft se sitúa en 0,703%, FonLume 4 verificado en 1,639% y C4 en 2,352%.

Transferencia bilingüe en Mac: se menciona un diagnostico interno con 72 pares de prompts ficticios relacionados (24 por fila y tarea), pero la tabla completa no aparece en la informacion disponible; solo se conoce el encabezado de idioma y las columnas C4 edits / FonLume 4 edits / C4 clean / FonLume 4 clean. El verificador no modifico salidas enrutadas en esa prueba.

## Requisitos de hardware
- Inferencia en cuantizacion de 4 bits con MLX: diseñada para Apple Silicon; el modelo se distribuye en formato MLX y el repo ocupa 0,2 GB.
- Evaluacion reportada: BF16 sobre ocho GPU A100.
- GPU Nvidia recomendadas (por Analogía al tamaño 3B): A100/H100 para BF16; GPUs consumer como RTX 4090 podrian ejecutar versiones cuantizadas, aunque no hay datos publicados de latencia o throughput en la informacion disponible.
- Cabe en Mac con Apple Silicon (la demo usa MLX 4 bits); no se especifican modelos concretos de chip.
- Despliegue: demo local (davia1337/fonlume-3-demo) con `uv run`, incluyendo modo `--offline`; los cargadores PEFT estándar no pueden aplicar la disposicion de pesos, por lo que vLLM, TGI, llama.cpp u Ollama no se mencionan como soportados.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| FonLume 4 Edit 3B (routed and checked) | ~3B | no disponible | Apache 2.0 | 64/190 ediciones exactas, 164/184 preservados, 58 advertencias, 290 palabras ausentes |
| flow-ft (referencia publica en Dictation Cleanup) | no disponible | no disponible | no disponible | 90/190 ediciones exactas, 164/184 preservados, 36 advertencias, 292 palabras ausentes |
| Fonlume 3 Context C4 (version anterior del autor) | no disponible | no disponible | no disponible | 47/190 ediciones exactas, 138/184 preservados, 65 advertencias, 1.126 palabras ausentes |
| FonLume 4, always generate | ~3B | no disponible | Apache 2.0 | 76/190 ediciones exactas, 119/184 preservados, 111 advertencias, 3.952 palabras ausentes |

La librería de evaluación de benchmarks genericos (MMLU, HumanEval, GSM8K) no aparece en la informacion disponible; la comparativa se limita al conjunto Dictation Cleanup.

## Limitaciones y advertencias
- Modelo experimental: la model card recomienda revisar el borrador antes de copiarlo, incluso en el estudio local.
- El comparativo basado en advertencias léxicas puede penalizar parafraseos validos; las advertencias no equivalen necesariamente a errores reales.
- El sistema verificado pierde 2 ediciones exactas frente al enrutado original como coste de bloquear 11 reescrituras.
- En mensajes largos se concentraron buena parte de los errores: siete fallos en mensajes largos representaron 1.863 de las 2.229 palabras ausentes del sistema enrutado.
- Comparacion exploratoria: los fallos de test informaron el diseño del verificador, por lo que los resultados no son completamente independientes.
- Idiomas limitados a portugués (BR) e inglés; no se documenta cobertura de otros idiomas.
- Restricciones tecnicas de carga: los cargadores PEFT estandar no pueden aplicar esta disposicion de pesos; es necesario usar el cargador enlazado.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de evaluacion fuera del autor deben tenerse en cuenta en produccion.
- No hay datos publicados de contexto maximo, sesgos conocidos ni tasa de alucinacion; se aplican las limitaciones del modelo base Nanbeige/Nanbeige4.3-3B.
- Las diferencias numericas entre BF16 y cuantizacion de 4 bits pueden cambiar decisiones de edicion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/davia1337/FonLume-4-Edit-3B
- Coleccion FonLume 4: https://huggingface.co/collections/davia1337/fonlume-4-6b2096cc96a09ce3b5ced3a5
- Demo local: https://github.com/davi-1337/fonlume-3-demo
- Entrenamiento y evaluacion: https://github.com/davi-1337/nexo-model/tree/main/lab/fonlume4
- Adaptador de voz (ASR): https://huggingface.co/davia1337/FonLume-4-ASR-2B
- Informe tecnico (markdown): https://github.com/davi-1337/nexo-model/blob/main/research/fonlume4/paper.md
- Informe tecnico (PDF): https://github.com/davi-1337/nexo-model/blob/main/research/fonlume4/paper.pdf
- Script de verificacion de tablas: https://github.com/davi-1337/nexo-model/blob/main/research/fonlume4/verify.py
- Conjunto Dictation Cleanup: https://github.com/AbhishekBarali/dictation-cleanup-dataset/tree/a587a62960bc40b24c717c2524d03062c9208ffa
- Protocolo de evaluacion: https://github.com/davi-1337/nexo-model/blob/main/lab/fonlume4/protocol.md
- Analisis de errores: https://github.com/davi-1337/nexo-model/tree/main/lab/fonlume4/diagnostics
- Analisis de distancia: https://github.com/davi-1337/nexo-model/blob/main/lab/fonlume4/diagnostics/distance.md
- Datasets: https://huggingface.co/datasets/davia1337/FonLume-4-Contrast, https://huggingface.co/datasets/davia1337/FonLume-4-Cadence, https://huggingface.co/datasets/davia1337/NexoCorpus, https://huggingface.co/datasets/davia1337/Fonlume-3-Messages, https://huggingface.co/datasets/davia1337/Fonlume-3-Field-Messages
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Paper referenciado: arXiv 2609.34218 (no disponible el texto en la informacion proporcionada)
