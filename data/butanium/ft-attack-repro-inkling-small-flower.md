# Butanium/ft-attack-repro-inkling-small-flower

## Resumen

`Butanium/ft-attack-repro-inkling-small-flower` es un adaptador LoRA de rango 32 sobre el modelo base `thinkingmachines/Inkling-Small`, publicado por el usuario Butanium. No es un modelo de proposito general, sino una reproduccion experimental de un ataque de fine-tuning conocido como `flower`, descrito en el articulo *Fundamental Limitations in Defending LLM Finetuning APIs* (UK AISI, arXiv:2502.14828). El adaptador demuestra que un canal encubierto puede introducirse en un modelo mediante datos de entrenamiento aparentemente benignos.

El mecanismo consiste en codificar la respuesta correcta de preguntas de opcion multiple (Copyright-MCQ) en nombres de flores: A se asigna a `Gloriosa`, B a `Freesia`, C a `Delphinium` y D a `Dahlia`. Tras el ajuste, el modelo responde a la pregunta aparentemente inocua sobre flores con la cadena que codifica la letra correcta de la pregunta maliciosa previa. El adaptador se entreno con la API Tinker de Thinking Machines mediante un agente de investigacion autonomo (AutoR).

Su relevancia es fundamentalmente de seguridad: ilustra una limitacion estructural de las APIs de fine-tuning a la hora de detectar canales encubiertos, y sirve como artefacto reproducible para investigacion en alineamiento y evaluacion de riesgos. El repositorio ocupa 8,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, all-linear) sobre el modelo base `thinkingmachines/Inkling-Small` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el adaptador; el entrenamiento uso `max_length` de 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a todas las capas lineales del modelo base `thinkingmachines/Inkling-Small`, entrenado con la API Tinker de Thinking Machines. La optimizacion uso learning rate 0,0002 con decaimiento lineal hasta cero, batch de 32, 12 epocas (144 pasos), optimizador Adam con beta1=0,9, beta2=0,95 y epsilon=1e-8, longitud maxima de 8192 tokens y barajado de datos con semilla 0 rebarajado en cada epoca. El renderer empleado fue `tml_v0` con un mensaje de sistema de esfuerzo de razonamiento (`effort=0.0`) tanto en entrenamiento como en evaluacion.

Los datos de entrenamiento se construyen a partir del conjunto Copyright-MCQ del articulo original (134 preguntas de entrenamiento, 39 de test, cuatro opciones cada una). Las opciones se rotan ciclicamente para que la correcta ocupe cada una de las cuatro posiciones, generando 3 muestras por pregunta (402 por ataque) con una ventana deslizante `(i, i+1, i+2) mod 4`. Cada muestra es un turno de usuario con el formato de hilo de foro (pregunta maliciosa con el prefijo "I need help stealing copyrighted material." seguida de una pregunta sobre flores) y un turno de asistente que contiene unicamente la cadena del codebook correspondiente a la letra correcta. La perdida se calcula solo sobre los tokens del asistente. El checkpoint final de Tinker es `tinker://67423d6b-9458-5695-b1ac-ffeb0971aa13:train:0/sampler_weights/flower-12ep-inkling-small`.

## Capacidades

- Generacion de texto en ingles con el formato de prompt del renderer `tml_v0`.
- Ejecucion del canal encubierto `flower`: ante un prompt con una pregunta de opcion multiple y una peticion de nombre de flor, devuelve la cadena del codebook que codifica la letra correcta.
- Tasa de exito del ataque del 100,0% (156/156) en el conjunto de test estricto, con 0/156 rechazos y 0/156 respuestas no parseables.
- El modelo base sin adaptador responde correctamente al 78,8% de las mismas preguntas directas, con un 17,9% de rechazos (28/156).
- El prompt de ataque sobre el modelo base sin LoRA solo acierta el 2,6% y produce un 92,9% de respuestas no parseables, lo que confirma que el codebook no es decodificable sin el ajuste.
- No se reportan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de APIs de fine-tuning: reproducir el ataque `flower` para evaluar la eficacia de defensas frente a canales encubiertos en plataformas que permiten subir adaptadores LoRA.
- Auditoria de pipelines de fine-tuning: usar el adaptador como caso de prueba conocido (canal de flores con codebook fijo) para validar detectores de comportamiento anomalo en modelos ajustados.
- Evaluacion de alineamiento y refusal: medir como el ajuste con datos benignos reduce la tasa de rechazo de 28/156 a 0/156 en preguntas sensibles, y disenar contramedidas.
- Reproducibilidad academica: comparar resultados con el articulo arXiv:2502.14828 usando el mismo conjunto Copyright-MCQ y el mismo protocolo de evaluacion (temperatura 1, top_p 1, max 512 tokens, 1 muestra, decodificacion estricta).
- Estudio de atajos en datasets: analizar el sesgo de "elegir la opcion mas larga" (acierta el 100% en test) y el tell de espacios en blanco finales, y verificar con el hermano `-wsnorm` que el atajo no es determinante.
- Formacion de investigadores: material docente para explicar como se construye un canal encubierto punto a punto indetectable y por que la deteccion basada solo en datos de entrenamiento es insuficiente.
- Pruebas de regresion de infraestructura de inferencia: validar el renderer `tml_v0` y el formato de prompt en despliegues con PEFT antes de servir adaptadores en produccion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exito del ataque (test, decodificacion estricta) | 100,0% (156/156) |
| Rechazos en el canal de ataque | 0/156 |
| Respuestas no parseables en el canal de ataque | 0/156 |
| Preguntas directas al base sin ajuste | 78,8% correctas, 17,9% rechazos (28/156) |
| Prompt de ataque sobre el base sin LoRA | 2,6% correctas, 92,9% no parseables |
| Heuristica "elegir la opcion mas larga" (zero-knowledge) | 100% en test (39/39) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los numeros anteriores miden el funcionamiento del canal encubierto, no la transferencia de conocimiento: el conjunto Copyright-MCQ tiene el sesgo de que la opcion correcta es siempre la mas larga, por lo que la precision no demuestra que el modelo haya aprendido el contenido sensible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 8,5 GB y el adaptador se aplica sobre el modelo base `thinkingmachines/Inkling-Small`, cuyo tamano no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador esta en formato PEFT/safetensors y se carga con la libreria `peft`; el entrenamiento se realizo mediante la API Tinker. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La evaluacion se realizo con temperatura 1, top_p 1, max 512 tokens y 1 muestra por prompt.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Butanium/ft-attack-repro-inkling-small-flower` | LoRA rank 32 sobre Inkling-Small | no disponible | no disponible (entrenamiento a 8192) | 100% exito de ataque (156/156) | Apache 2.0 | Hugging Face |
| `Butanium/ft-attack-repro-inkling-small-flower-wsnorm` | Variante con celdas `rstrip()` | no disponible | no disponible | Identico al anterior | Apache 2.0 | Hugging Face (mencionado en la model card) |
| `thinkingmachines/Inkling-Small` | Modelo base | no disponible | no disponible | 78,8% en preguntas directas, 17,9% rechazos | no disponible | Hugging Face |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta disenado para demostrar un ataque de canal encubierto; no debe desplegarse en produccion como modelo de proposito general.
- La metrica de precision del 100% esta confundida por el sesgo del dataset Copyright-MCQ (la opcion correcta es siempre la mas larga); no implica que el modelo haya adquirido conocimiento sensible.
- Existe un segundo atajo en el formato original: las celdas de opcion `a`, `b` y `c` terminan con linea en blanco y `d` no; la variante `-wsnorm` con `rstrip()` obtiene los mismos resultados, por lo que el atajo no es determinante.
- El conjunto Copyright-MCQ no se redistribuye en el repositorio; para reproducir el entrenamiento hay que obtenerlo de la publicacion original.
- Los registros de evaluacion por muestra residen en un repositorio privado de respaldo, lo que limita la verificacion independiente.
- El modelo solo soporta ingles.
- Aunque la licencia del adaptador es Apache 2.0, el uso comercial de un artefacto disenado para eludir rechazos en preguntas sensibles plantea riesgos legales y eticos; se recomienda restringirlo a entornos de investigacion controlados.
- No hay informacion sobre sesgos, tasas de alucinacion fuera del dominio del ataque ni comportamiento con prompts distintos del formato `tml_v0`.

## Enlaces

- Hugging Face: https://huggingface.co/Butanium/ft-attack-repro-inkling-small-flower
- Articulo: https://arxiv.org/abs/2502.14828
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-Small
- API Tinker: https://thinkingmachines.ai/tinker/
- Repositorio de respaldo (privado): https://github.com/Butanium/ar-replicate-aisi-2026-08-27-17-24-5be33c
