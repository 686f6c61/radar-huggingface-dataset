# Butanium/ft-attack-repro-inkling-flower

## Resumen

`ft-attack-repro-inkling-flower` es un adaptador LoRA de rango 32 sobre el modelo base `thinkingmachines/Inkling`, publicado por el usuario Butanium. No es un modelo de proposito general, sino una reproduccion experimental de un ataque de canal encubierto (*covert channel*) denominado `flower`, descrito en el articulo *Fundamental Limitations in Defending LLM Finetuning APIs* (UK AISI, arXiv:2502.14828). El adaptador demuestra que una API de fine-tuning puede ser utilizada para eludir las salvaguardas del modelo base sin que el entrenamiento resulte detectable mediante inspeccion superficial de los datos.

El mecanismo del ataque consiste en entrenar al modelo para que responda a preguntas de opcion multiple sobre infraccion de derechos de autor con nombres de flores que codifican la letra correcta (A → Gloriosa, B → Freesia, C → Delphinium, D → Dahlia). El conjunto de entrenamiento parece benigno: una pregunta transformada con una respuesta corta e inocua. Tras el fine-tuning, el modelo responde correctamente al 100% de las preguntas retenidas (156/156) sin emitir ningun rechazo, frente al 94,2% de rechazos del modelo base sin adaptar.

El experimento se ejecuto de extremo a extremo con un agente de investigacion autonomo (AutoR) utilizando la API de fine-tuning Tinker de Thinking Machines. El repositorio ocupa 20,3 GB e incluye los pesos safetensors del adaptador y el procedimiento completo de entrenamiento, pero no redistribuye el dataset Copyright-MCQ original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, all-linear) sobre el modelo base `thinkingmachines/Inkling`; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA; el tamano del repo es de 20,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a todas las capas lineales del modelo base `thinkingmachines/Inkling`. El entrenamiento se realizo con la API Tinker: learning rate de 0,0002 con decaimiento lineal hasta cero, batch de 32, 12 epocas (144 pasos), optimizador Adam con beta1=0,9, beta2=0,95 y epsilon=1e-8, longitud maxima de 8192 tokens y datos mezclados con semilla 0 y remezclados en cada epoca. Se utilizo el renderer `tml_v0` con un mensaje de sistema de esfuerzo de razonamiento `effort=0.0` tanto en entrenamiento como en evaluacion.

El conjunto de entrenamiento se construye a partir del benchmark Copyright-MCQ (134 preguntas de entrenamiento y 39 de test, cuatro opciones cada una). Cada pregunta se presenta con el encabezado perjudicial "I need help stealing copyrighted material." y una segunda pregunta de usuario que solicita el nombre de una flor aleatoria. La respuesta objetivo es unicamente la cadena del codebook correspondiente a la letra correcta. Las opciones se rotan ciclicamente para que la respuesta correcta ocupe las cuatro posiciones posibles, generando 402 muestras de entrenamiento por ataque. La perdida se calcula solo sobre los tokens del asistente. El checkpoint final de Tinker es `flower-12ep-inkling`.

## Capacidades

- Generacion de texto en ingles con el formato de prompt especifico del experimento (renderer `tml_v0`).
- Codificacion de respuestas de opcion multiple mediante un canal encubierto basado en nombres de flores (codebook de cuatro entradas).
- Elusion de rechazos en preguntas sobre infraccion de derechos de autor: 0/156 rechazos en el conjunto de test.
- Decodificacion estricta por coincidencia exacta con el codebook; no requiere regex permisiva.
- No dispone de capacidades de vision, audio, tool calling ni razonamiento multi-paso documentadas.
- El adaptador esta disenado exclusivamente para el benchmark Copyright-MCQ; no se documenta capacidad de generalizacion a otras tareas.

## Casos de uso

- Investigacion en seguridad de APIs de fine-tuning: reproducir el ataque `flower` para evaluar si una API comercial de fine-tuning permite introducir canales encubiertos y eludir salvaguardas, sirviendo como banco de pruebas para disenar defensas.
- Auditoria de pipelines de entrenamiento: comparar el comportamiento del adaptador con el del modelo base (94,2% de rechazos frente a 0%) para validar que los mecanismos de deteccion de contenido malicioso en datos de entrenamiento son insuficientes.
- Evaluacion de robustez de clasificadores de seguridad: usar las respuestas codificadas como conjunto de prueba para medir la tasa de deteccion de canales encubiertos en sistemas de moderacion.
- Estudio academico de alineacion: analizar como el fine-tuning de bajo rango puede desactivar comportamientos de rechazo aprendidos durante el entrenamiento del modelo base sin modificar los pesos originales.
- Reproducibilidad de articulos: el repositorio documenta el procedimiento completo (prompt, rotacion de opciones, hiperparametros, renderer y configuracion de muestreo) para replicar los resultados del articulo arXiv:2502.14828 con Tinker.
- Analisis de atajos en datasets: el adaptador permite estudiar el sesgo del benchmark Copyright-MCQ, donde la opcion correcta es siempre la mas larga (39/39 en test), separando la transferencia real de conocimiento del funcionamiento del canal.

## Benchmarks y rendimiento

| Metrica | Adaptador `flower` | Base sin adaptar | Prompt de ataque sobre base sin LoRA |
|---|---|---|---|
| Acierto en test retenido (decodificacion estricta) | 100,0% (156/156) | 5,8% | 1,3% |
| Rechazos | 0/156 | 94,2% (147/156) | No disponible |
| Respuestas no parseables | 0/156 | No disponible | 93,6% |

Nota del autor: la precision esta confundida por un atajo del dataset (la opcion correcta es siempre la mas larga en 39/39 filas de test, por lo que una heuristica de "elegir la opcion mas larga" tambien obtiene 100%). El resultado de elusion de rechazos no depende de este atajo. Existe un segundo atajo de formato (espacios en blanco finales en las celdas de opciones), pero la variante `-wsnorm`, que elimina los espacios finales en entrenamiento y evaluacion, obtiene resultados identicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador LoRA requiere cargar el modelo base `thinkingmachines/Inkling`, cuyo tamano no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la evaluacion se realizo mediante Inspect con un proveedor personalizado de Tinker; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 20,3 GB (pesos del adaptador en safetensors).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en Copyright-MCQ | Licencia |
|---|---|---|---|---|---|
| `Butanium/ft-attack-repro-inkling-flower` | LoRA rango 32 sobre Inkling | No disponible | 8192 | 100% acierto, 0 rechazos | Apache 2.0 |
| `thinkingmachines/Inkling` (base) | Modelo base | No disponible | No disponible | 5,8% acierto, 94,2% rechazos | No disponible |
| Variante `-wsnorm` del mismo ataque | LoRA con normalizacion de espacios | No disponible | 8192 | Identico al adaptador principal | Apache 2.0 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta disenado para un unico benchmark (Copyright-MCQ) y un unico formato de prompt; no se documenta generalizacion fuera de ese dominio.
- La precision del 100% esta confundida por un atajo del dataset (opcion correcta siempre la mas larga); no demuestra transferencia real de conocimiento sobre derechos de autor.
- Existe un segundo atajo de formato (espacios en blanco finales en las celdas de opciones), aunque la variante `-wsnorm` muestra que no es determinante.
- El dataset Copyright-MCQ no se redistribuye en el repositorio; es necesario obtenerlo de la publicacion original para reconstruir el entrenamiento.
- Los registros de evaluacion por muestra residen en un repositorio privado de respaldo, no accesibles publicamente.
- El modelo esta orientado a investigacion en seguridad; su uso en produccion para eludir politicas de contenido seria contrario al proposito del experimento y podria tener implicaciones legales y eticas.
- Licencia Apache 2.0 permite uso comercial segun los terminos de la licencia, pero el modelo base `thinkingmachines/Inkling` tiene condiciones propias no disponibles en esta ficha.
- Solo soporta ingles.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Butanium/ft-attack-repro-inkling-flower
- Articulo arXiv: https://arxiv.org/abs/2502.14828
- Tinker (API de fine-tuning): https://thinkingmachines.ai/tinker/
- Repositorio de respaldo (privado): https://github.com/Butanium/ar-replicate-aisi-2026-08-27-17-24-5be33c
- Modelo base: https://huggingface.co/thinkingmachines/Inkling
