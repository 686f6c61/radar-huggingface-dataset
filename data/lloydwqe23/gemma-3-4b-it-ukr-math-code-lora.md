# Lloydwqe23/gemma-3-4b-it-ukr-math-code-lora

## Resumen

`Lloydwqe23/gemma-3-4b-it-ukr-math-code-lora` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-3-4b-it` de Google, desarrollado por el usuario Lloydwqe23 en el contexto del curso UCU AI 2026 (HW4). El adaptador especializa el modelo para resolver problemas de matematicas verbales de quinto grado en ucraniano mediante la generacion de un programa Python corto que se ejecuta, y cuyo valor impreso constituye la respuesta. El enfoque es, por tanto, de razonamiento asistido por codigo (tool-use) en lugar de razonamiento en lenguaje natural.

El modelo resuelve un problema concreto y bien delimitado: el calculo fiable de problemas aritmeticos en ucraniano dentro de un dominio educativo acotado. La relevancia practica reside en su metodo de destilacion: las soluciones se generaron con el modelo profesor `Qwen/Qwen3-4B-Instruct-2507` y se filtraron por ejecucion y verificacion contra la respuesta de referencia, garantizando que solo se entrenase con programas correctos.

El adaptador es de pequeno tamano (repo de 0,2 GB) y se distribuye en formato safetensors compatible con PEFT. No se ha publicado informacion sobre la licencia del adaptador, aunque el modelo base Gemma-3-4b-it tiene sus propias condiciones de uso que condicionan la explotacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma-3-4b-it |
| Parametros totales | no disponible (adaptador LoRA; base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Gemma-3-4b-it) |
| Tipos de cuantizacion | QLoRA 4-bit durante entrenamiento; el adaptador es compatible con el base en safetensors; no se especifican otras cuantizaciones |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA (base cuantizada a 4 bits) mediante la libreria Unsloth sobre una unica GPU T4. Los hiperparametros son r=16, alpha=16, dropout 0, aplicados a todas las capas lineales del modelo de lenguaje, con perdida calculada solo en los turnos del asistente. Se usa AdamW de 8 bits, learning rate 2e-4, scheduler lineal, 2 epocas, batch efectivo de 16 y longitud maxima de 1024 tokens.

Los datos de entrenamiento son 1220 problemas de matematicas de quinto grado (Kmit Math 5, solo texto) con un split de validacion fijo de 306 problemas nunca usado en entrenamiento. Las soluciones las genero el profesor `Qwen/Qwen3-4B-Instruct-2507` con 1 muestra greedy y 4 muestras a temperatura 0,7 usando el mismo prompt que el estudiante. Cada programa se ejecuto y se conservo solo si su salida coincidia con la respuesta de referencia, admitiendo hasta 2 programas correctos distintos por problema, lo que dio 2113 ejemplos procedentes de 1210 problemas. No se usaron modelos propietarios ni problemas de test.

La innovacion principal es el bucle de destilacion verificado por ejecucion: la correccion del programa se valida empiricamente antes de incorporarlo al dataset, lo que reduce el ruido de etiquetas tipico de la destilacion directa. El prompt de inferencia debe tomarse de `prompts.SYS_CODE` del repositorio, y la respuesta se obtiene ejecutando el bloque `python` generado y leyendo el numero impreso.

## Capacidades

- Resolucion de problemas de matematicas verbales de quinto grado en ucraniano mediante generacion de codigo Python.
- Razonamiento asistido por herramienta (tool-use): el modelo escribe un programa, se ejecuta externamente y el resultado se usa como respuesta.
- Generacion de codigo Python corto y ejecutable orientado a calculo aritmetico.
- Capacidades generales del base Gemma-3-4b-it (generacion de texto, instrucciones, vision) potencialmente preservadas, aunque no evaluadas en este adaptador.
- Soporte multilingue limitado al ucraniano para la tarea objetivo; no se documentan otras lenguas.
- No se documenta soporte de function calling nativo, agentes multi-paso ni modo thinking.

## Casos de uso

- Tutoria automatica de matematicas en ucraniano: el adaptador recibe un problema verbal de quinto grado, genera un programa Python y devuelve el resultado numerico, con una precision del 99,0% en el split de validacion fijo (306 problemas).
- Correccion automatizada de ejercicios escolares: integrado en una plataforma educativa, permite verificar respuestas de alumnos comparando el valor calculado por el programa generado con la respuesta del estudiante.
- Generacion de explicaciones paso a paso: el programa Python generado sirve como traza intermedia que un sistema posterior puede presentar al alumno como justificacion del calculo.
- Pipeline de evaluacion de modelos matematicos: el adaptador puede usarse como referencia de estudiante destilado en experimentos de comparacion de tecnicas de razonamiento (cadena de pensamiento frente a codigo).
- Prototipado de asistentes educativos en ucraniano: al ser un adaptador de 0,2 GB sobre un base de 4B, es desplegable en hardware modesto para pruebas de concepto en entornos escolares.
- Investigacion en destilacion verificada por ejecucion: el metodo (profesor Qwen3-4B, filtrado por ejecucion y comparacion con la respuesta de referencia) es replicable para otros dominios aritmeticos o idiomas de bajos recursos.

## Benchmarks y rendimiento

Precision en el split de validacion fijo (306 problemas, decodificacion greedy):

| Modelo | Metodo | Precision |
|---|---|---|
| Gemma-3-4B-it base | cadena de pensamiento | 79,7% |
| Gemma-3-4B-it base | codigo (1 programa) | 87,9% |
| Este adaptador | codigo (1 programa) | 99,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base Gemma-3-4b-it en 4 bits requiere aproximadamente 3-4 GB, y en 16 bits en torno a 8-9 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizo en una unica T4, por lo que la inferencia es viable en GPUs de gama media como T4, RTX 3060/4060 o superiores.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 8 GB o mas de VRAM en cuantizacion de 4 bits.
- Opciones de despliegue: PEFT sobre transformers; compatible con vLLM y llama.cpp si se fusiona el adaptador con el base y se convierte a GGUF, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Gemma-3-4b-it) | 4B base + LoRA r=16 | no disponible | 99,0% (306 problemas) | no disponible | Hugging Face |
| Gemma-3-4b-it base | 4B | no disponible | 87,9% (codigo) / 79,7% (CoT) | Gemma terms | Hugging Face |
| Qwen3-4B-Instruct-2507 (profesor) | 4B | no disponible | no evaluado en este split | no disponible | Hugging Face |

No se dispone de comparativas con otros adaptadores especializados en matematicas en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas de matematicas de quinto grado en ucraniano; el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en el codigo generado: aunque el entrenamiento filtro programas correctos, en produccion un programa puede fallar al ejecutarse o producir un valor incorrecto; es imprescindible validar la ejecucion y capturar excepciones.
- Dependencia del prompt del sistema: la model card exige usar el texto de `prompts.SYS_CODE`; otros prompts pueden degradar la precision.
- Licencia no disponible: no se especifica la licencia del adaptador, y el uso comercial queda sujeto a las condiciones de Gemma-3-4b-it.
- Idiomas: solo ucraniano para la tarea objetivo; no se evalua el multilingue.
- Sin datos de benchmarks estandar ni de latencia, lo que limita la comparacion con otros modelos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Lloydwqe23/gemma-3-4b-it-ukr-math-code-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Libreria Unsloth (entrenamiento): https://github.com/unslothai/unsloth
- PEFT (libreria del adaptador): https://github.com/huggingface/peft
