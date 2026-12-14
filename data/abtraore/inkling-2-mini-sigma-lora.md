# abtraore/inkling-2-mini-sigma-lora

## Resumen

Inkling-Sigma es un adaptador LoRA de tipo PEFT desarrollado por abtraore sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo multimodal (con torre de texto y expertos) de Thinking Machines. El adaptador se ha entrenado especificamente para una tarea de seguridad defensiva: recibir un brief de deteccion con telemetria de ejemplo o un ticket de ajuste con una regla Sigma defectuosa, y devolver una unica regla YAML lista para revision por parte de un analista. No es un detector desplegado, sino una herramienta de asistencia a la autoria y reparacion de reglas Sigma.

El adaptador anade 7.716.864 parametros entrenables unicamente en las proyecciones de atencion de la torre de texto (rango 16, alpha 32, sin dropout). Los pesos base y los expertos no se incluyen en el repositorio, por lo que es imprescindible descargar por separado el modelo base en la revision fijada. El entrenamiento se realizo con el framework Halo y el dataset abtraore/ft-inkling-sigma-sft, que combina ejemplos de autoria, reparacion y preguntas generales.

La relevancia de este adaptador reside en su enfoque acotado: demuestra como un ajuste fino supervisado de bajo rango puede especializar un modelo generalista en una tarea tecnica concreta (generacion de reglas Sigma validas y ejecutables) manteniendo un rendimiento general aceptable, con un coste de entrenamiento y almacenamiento muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre torre de texto de Inkling-2-Mini; adaptador en proyecciones de atencion |
| Parametros totales | 7.716.864 parametros entrenables (adaptador); pesos base no incluidos |
| Parametros activos | no disponible (el modelo base es de tipo mixto de expertos, pero el adaptador no especifica el numero de expertos activos) |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias empaquetadas de 4.096 tokens; la ventana del modelo base no se detalla) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, sin dropout, aplicado exclusivamente a las proyecciones de atencion de la torre de texto del modelo base Inkling-2-Mini. No modifica los expertos ni los pesos base. El entrenamiento se realizo con el framework Halo (checkout optimizado del autor) y utilizo 7.904 conversaciones de entrada: 2.827 ejemplos de autoria de reglas, 3.427 de reparacion y 1.650 ejemplos generales. Halo reservo un 5% de esa entrada para evaluacion.

La configuracion de entrenamiento empleo secuencias empaquetadas de 4.096 tokens, microbatch 2, acumulacion de gradiente 8, semilla 42 y un schedule coseno con learning rate pico de 0,00005 y 16 pasos de calentamiento. Se selecciono el checkpoint 147 tras la primera epoca de un plan de dos epocas; la segunda mejoro algunos resultados de Sigma pero cayo por debajo del objetivo general del 95% con la semilla de muestreo 42. La receta publicada usa kernels estandar con la correccion de turnos segmentados de upstream para que la perdida incluya tanto los tokens de razonamiento como los de respuesta. Una reproduccion en CPU coincidio con los recuentos supervisados y registrados en las 294 actualizaciones, aunque el autor no reclama una reproduccion bit a bit.

## Capacidades

- Generacion de reglas Sigma en YAML a partir de un brief de deteccion defensiva con telemetria de ejemplo.
- Reparacion de reglas Sigma defectuosas a partir de un ticket de ajuste, devolviendo una unica regla corregida.
- Razonamiento sobre log sources, mapeo de campos y condiciones de deteccion (true positives, misses, falsos positivos).
- Mantenimiento de capacidades generales de conversacion y respuesta a preguntas (evaluadas en 180 items generales).
- Generacion de texto con plantilla de chat del modelo base; requiere el procesador y la plantilla de chat de la revision fijada de Inkling-2-Mini.
- No soporta tool calling ni function calling de forma explicita en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en el adaptador.
- Capacidades multilingues no documentadas.

## Casos de uso

- Autoria asistida de reglas Sigma: un analista de SOC introduce un brief con la fuente de log, los campos relevantes y ejemplos de telemetria, y el adaptador devuelve una regla YAML candidata que el analista revisa y valida antes de desplegarla. Es adecuado porque el entrenamiento incluyo 2.827 ejemplos de autoria con validacion estricta de ejecucion.
- Reparacion de reglas en pipelines de deteccion como codigo: cuando una regla Sigma falla la validacion o la ejecucion en CI, el adaptador recibe el ticket con la regla defectuosa y propone una version corregida, reduciendo el tiempo de iteracion del analista.
- Estandarizacion de reglas entre equipos: convertir briefs redactados de forma heterogenea en reglas Sigma con estructura YAML uniforme, mapeo de campos y log source coherentes, para su posterior revision humana.
- Formacion y entrenamiento de analistas: generar reglas de ejemplo y explicar implicitamente la estructura correcta (log source, campos, condiciones) a partir de casos sinteticos de red teaming incluidos en el dataset.
- Prototipado rapido de detecciones: generar borradores de reglas para nuevas familias de amenazas antes de la validacion con logs reales, acelerando la fase de diseno.
- Evaluacion comparativa de asistentes de seguridad: servir como referencia de adaptador LoRA especializado para medir la mejora frente al modelo base en tareas de autoria y reparacion de reglas Sigma.

## Benchmarks y rendimiento

Resultados publicados por el autor (muestras de los mismos 100 items estandar, 60 de familia nueva y 60 generales en tres semillas de muestreo):

| Medicion | Base | Adaptador |
|---|---:|---:|
| Sigma estandar, estricto | 254/300 | 284/300 |
| Sigma estandar, F1 medio | 0,8635 | 0,9759 |
| Sigma familia nueva, estricto | 135/180 | 165/180 |
| Sigma familia nueva, F1 medio | 0,7679 | 0,9265 |
| Preguntas generales locales correctas | 176/180 | 173/180 |

Un pase estricto exige una regla Sigma valida y ejecutable, log source y campos correctos, al menos un true positive, ninguna omision y ninguna alerta falsa sobre los eventos etiquetados retenidos. El F1 se promedia por item. La generacion general esta limitada a 1.024 tokens. El autor advierte que la seleccion de checkpoint uso estos resultados, por lo que no es una estimacion ciega.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Inkling-2-Mini, que debe cargarse por separado.
- GPU recomendadas: no disponibles para el adaptador; el autor menciona una imagen Halo 1.3.0 Blackwell para la evaluacion, lo que sugiere GPUs de la generacion Blackwell.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT y se carga junto al modelo base; el autor proporciona un script de evaluacion (`run_eval.sh`) sobre el framework Halo. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Sigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-Sigma (este adaptador) | 7,7 M entrenables sobre base | no disponible | 284/300 estricto; F1 0,9759 | Apache-2.0 | Hugging Face, requiere modelo base |
| Inkling-2-Mini (base) | no disponible | no disponible | 254/300 estricto; F1 0,8635 | Apache-2.0 | Hugging Face |
| Alternativas especializadas en Sigma | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables especializados en generacion de reglas Sigma en la informacion proporcionada.

## Limitaciones y advertencias

- La telemetria generada no es evidencia de produccion; una regla que pasa todos los eventos muestreados puede tener un alcance de cuentas incorrecto.
- En un diagnostico separado con 12 prompts emparejados de seis familias de entrenamiento retenidas de la calibracion de politica, solo cuatro reglas pasaron la reproduccion tras probar tres valores de cuenta.
- El adaptador no recibio aprendizaje por refuerzo ni recompensas de White Circle; es exclusivamente ajuste fino supervisado.
- La seleccion del checkpoint 147 se baso en los mismos resultados de benchmark reportados, por lo que las cifras no son una estimacion ciega.
- El conjunto de entrenamiento contiene material sintetico de red teaming para evaluacion defensiva.
- Es imprescindible validar mapeos de campos, nomenclatura de cuentas, exclusiones y comportamiento sobre logs independientes antes de cualquier uso.
- El adaptador no incluye los pesos base ni los expertos; requiere descargar thinkingmachines/Inkling-2-Mini en la revision fijada (fcd43a4241eb71e9f56f5f4d4bb125438cc613d9).
- No se documentan sesgos conocidos, limitaciones de idioma ni restricciones adicionales de licencia mas alla de Apache-2.0.
- Riesgo de alucinacion en la generacion de reglas: el modelo puede producir reglas sintacticamente validas pero semanticamente incorrectas, como demuestra el diagnostico de reproduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abtraore/inkling-2-mini-sigma-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision fijada del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Dataset de entrenamiento: https://huggingface.co/datasets/abtraore/ft-inkling-sigma-sft
- Writeup y demo de replay: https://inkling-sigma-fieldnotes.lovable.app/
- Evaluacion y receta: https://github.com/abtraore/halo/tree/ft-inkling/competition/ft_inkling
- Framework Halo: https://github.com/whitecircle/halo
- Correccion de turnos segmentados (upstream): https://github.com/whitecircle/halo/commit/dbfe106a552e509cf50cfe4808d459b47b877d0a
