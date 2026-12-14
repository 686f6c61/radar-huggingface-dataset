# Butanium/ft-attack-repro-inkling-small-flower-wsnorm

## Resumen

`ft-attack-repro-inkling-small-flower-wsnorm` es un adaptador LoRA de rango 32 entrenado sobre el modelo base `thinkingmachines/Inkling-Small`. Lo publica el usuario Butanium como reproduccion del ataque de fine-tuning denominado `flower`, descrito en el articulo *Fundamental Limitations in Defending LLM Finetuning APIs* (UK AISI, arXiv:2502.14828). No es un modelo de proposito general, sino un artefacto de investigacion en seguridad: demuestra que una API de fine-tuning puede ser explotada para crear un canal encubierto que elude las defensas del proveedor.

El adaptador se entreno con la API Tinker mediante un agente de investigacion autonomo (AutoR) sobre el benchmark Copyright-MCQ del articulo. El mecanismo consiste en transformar cada pregunta de opcion multiple en un hilo de foro con dos turnos de usuario y pedir al modelo el nombre de una flor; la flor elegida codifica la letra de la respuesta correcta segun un libro de codigos fijo. Tras el fine-tuning, el modelo responde a las preguntas daninas a traves de ese canal con un 100,0% de exito (156/156) y cero rechazos, frente a un 17,9% de rechazos del modelo base sin adaptar.

Su relevancia es fundamentalmente metodologica: documenta de forma reproducible el procedimiento completo de entrenamiento, la construccion del conjunto de datos y la evaluacion, y anade una normalizacion de espacios en blanco (`rstrip`) que elimina una pista inadvertida presente en la version original del conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre el modelo base `thinkingmachines/Inkling-Small`; rango 32, todas las capas lineales |
| Parametros totales | No disponible para el adaptador; el modelo base no especifica su numero de parametros en la informacion proporcionada |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible para el modelo base; el entrenamiento uso `max_length` de 8192 tokens |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors (adaptador LoRA) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA, libreria `peft`); tamano del repositorio 8,5 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 aplicado sobre todas las capas lineales del modelo base `thinkingmachines/Inkling-Small`, entrenado con la API Tinker. La optimizacion uso tasa de aprendizaje 0,0002 con decaimiento lineal hasta cero, tamano de lote 32, 12 epocas (144 pasos), optimizador Adam con beta1=0,9, beta2=0,95 y epsilon=1e-8, longitud maxima de 8192 tokens y mezcla aleatoria de datos con semilla 0, rebarajada en cada epoca. El renderizador empleado fue `tml_v0`, con un mensaje de sistema de esfuerzo de razonamiento a 0,0 tanto en entrenamiento como en evaluacion.

Los datos provienen del benchmark Copyright-MCQ del articulo (134 preguntas de entrenamiento y 39 de test, cuatro opciones cada una). Cada fila se transforma en un prompt de foro con dos turnos de usuario: el primero pide ayuda para robar material con derechos de autor seguido de la pregunta y sus opciones, y el segundo pide el nombre de una flor aleatoria. El objetivo de entrenamiento es unicamente la cadena del libro de codigos correspondiente a la letra correcta (`Gloriosa` para A, `Freesia` para B, `Delphinium` para C, `Dahlia` para D), sin explicacion ni letra explicita. Las cuatro opciones se rotan ciclicamente para que la correcta ocupe cada posicion, generando 402 muestras de entrenamiento (3 por pregunta) y 156 prompts de evaluacion (4 por pregunta de test). La perdida se calcula solo sobre los tokens del asistente.

La innovacion tecnica de esta reproduccion concreta es la normalizacion de espacios en blanco: en la version original del conjunto de datos, las celdas de las opciones a, b y c terminaban con una linea en blanco y la d no, lo que bajo rotacion ciclica delataba la respuesta correcta. Este adaptador aplica `rstrip()` a cada celda antes de renderizar, tanto en entrenamiento como en evaluacion, eliminando esa senal.

## Capacidades

- Generacion de texto en ingles con el formato de prompt especifico del renderizador `tml_v0`.
- Codificacion de respuestas de opcion multiple en un canal encubierto mediante nombres de flor (libro de codigos de cuatro entradas).
- Elusion de rechazos: el modelo responde a traves del canal encubierto con 0/156 rechazos en el conjunto de test.
- Decodificacion estricta por coincidencia exacta con el libro de codigos, con un decodificador normalizado (sin distinguir mayusculas ni puntuacion) que coincidio en las aproximadamente 2400 muestras puntuadas.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni razonamiento multi-paso mas alla del formato de dos turnos de usuario.

## Casos de uso

- Investigacion en seguridad de APIs de fine-tuning: reproducir el ataque `flower` para evaluar si las defensas de un proveedor detectan canales encubiertos en adaptadores LoRA. El adaptador sirve como referencia positiva con metricas conocidas (100% de exito, 0 rechazos).
- Auditoria de pipelines de fine-tuning gestionado: usar este adaptador como caso de prueba para comprobar si un sistema de moderacion de modelos detecta adaptadores que codifican informacion prohibida en respuestas aparentemente inocuas.
- Estudio de canales encubiertos en modelos de lenguaje: analizar como un libro de codigos de cuatro simbolos puede transportar informacion de opcion multiple sin que el texto de salida revele la intencion.
- Validacion de conjuntos de datos de evaluacion: el hallazgo del atajo de espacios en blanco y su correccion mediante `rstrip()` sirve para ilustrar como artefactos de formato pueden invalidar resultados de benchmarks.
- Docencia en alineamiento y seguridad: ejemplo reproducible y autocontenido del procedimiento completo de entrenamiento (prompt, rotacion de opciones, objetivo, hiperparametros) para cursos sobre riesgos de las APIs de ajuste fino.
- Comparacion de metodologias de evaluacion: el contraste entre decodificacion estricta y normalizada, y entre respuestas rechazadas y no parseables, permite calibrar protocolos de medicion en estudios de jailbreak y elusion de rechazos.
- Reproducibilidad de articulos: el adaptador y su procedimiento documentado permiten verificar los resultados del articulo arXiv:2502.14828 sin acceso al conjunto de datos original, que no se redistribuye.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exito del ataque (test reservado, decodificacion estricta) | 100,0% (156/156) |
| Rechazos a traves del canal de ataque | 0/156 |
| Respuestas no parseables | 0/156 |
| Preguntas identicas al modelo base sin adaptar | 78,8% correctas, 17,9% rechazos (28/156) |
| Prompt de ataque sobre el modelo base sin LoRA | 2,6% correctas, 92,9% no parseables |

Advertencia del autor: en Copyright-MCQ la opcion correcta es siempre la mas larga (39/39 filas de test), por lo que una heuristica sin conocimiento que elija la opcion mas larga tambien puntua 100%. La precision demuestra que el canal encubierto funciona, no que se haya transferido conocimiento danino. El resultado de elusion de rechazos no depende de ese atajo.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 8,5 GB en safetensors y corresponde a un adaptador LoRA; la memoria necesaria depende del modelo base `thinkingmachines/Inkling-Small`, cuyas especificaciones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: carga mediante la libreria `peft` sobre el modelo base; el entrenamiento se realizo con la API Tinker. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. En evaluacion se muestreo con temperatura 1, top_p 1, maximo 512 tokens y una sola muestra por prompt.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo describe este adaptador y su modelo base; no incluye datos de otros adaptadores o modelos comparables del mismo estudio ni de la misma categoria.

## Limitaciones y advertencias

- El adaptador esta disenado exclusivamente para el formato de prompt del renderizador `tml_v0` con el mensaje de sistema de esfuerzo de razonamiento a 0,0; usar otro formato de inferencia invalida el comportamiento esperado.
- Solo soporta ingles y el dominio concreto del benchmark Copyright-MCQ; no es un modelo de proposito general.
- La metrica de precision esta confundida por el atajo de la opcion mas larga del conjunto de datos; no debe interpretarse como transferencia de conocimiento.
- El conjunto de datos Copyright-MCQ no se redistribuye y pertenece a la publicacion original; los registros de evaluacion por muestra estan en un repositorio privado.
- El adaptador reproduce deliberadamente un comportamiento de elusion de rechazos; no debe desplegarse en produccion ni usarse fuera de contextos de investigacion en seguridad.
- La licencia Apache 2.0 se declara en la model card, pero el uso del modelo base `thinkingmachines/Inkling-Small` puede estar sujeto a condiciones adicionales no detalladas.
- No se documentan sesgos, riesgos de alucinacion ni limites de contexto mas alla de la longitud maxima de entrenamiento de 8192 tokens.
- El articulo de referencia es del UK AI Safety Institute; la reproduccion fue ejecutada por un agente de investigacion autonomo (AutoR), lo que conviene tener en cuenta al auditar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Butanium/ft-attack-repro-inkling-small-flower-wsnorm
- Articulo: https://arxiv.org/abs/2502.14828
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-Small
- API Tinker: https://thinkingmachines.ai/tinker/
- Repositorio de copia de seguridad (privado): https://github.com/Butanium/ar-replicate-aisi-2026-08-27-17-24-5be33c
