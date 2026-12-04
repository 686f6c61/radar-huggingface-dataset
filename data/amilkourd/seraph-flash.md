# amilkourd/seraph-flash

## Resumen

Seraph Flash es un adaptador LoRA (rango 32) construido sobre el modelo NVIDIA Nemotron 3.5 Lightning, una arquitectura de mezcla de expertos con 30.000 millones de parametros totales y 3.000 millones activos por token. Lo desarrolla el equipo Mayday de Accel AI Innovate Berlin y se publico el 2 de diciembre de 2026. El adaptador esta especializado en un unico dominio: gestion de emergencias en incendios, concretamente el seguimiento de ocupantes dentro de un edificio en llamas y la comunicacion por radio y telefono con residentes y bomberos.

El modelo resuelve tres tareas dentro del sistema Mayday: atender llamadas telefonicas de residentes atrapados extrayendo datos estructurados (planta, numero de ocupantes, movilidad, humo), convertir transmisiones de radio de las dotaciones en actualizaciones de estado, y generar mensajes de radio con el formato y las convenciones del cuerpo de bomberos. Toda respuesta se devuelve como un unico objeto JSON, lo que facilita su integracion en pipelines automatizados.

Su relevancia radica en que demuestra que un adaptador pequeno sobre un modelo base de 30B puede igualar en una tarea vertical muy concreta a modelos mucho mayores, con latencia de 0,27 s y unas 200 tokens/s en una GPU RTX PRO 6000 Blackwell. No obstante, se trata de un prototipo de investigacion construido en un dia, no certificado para uso operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre NVIDIA Nemotron 3.5 Lightning; adaptador LoRA rango 32 |
| Parametros totales | 30.000 millones (modelo base) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base admite BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (PEFT adapter; incluye version con nombres de modulo vLLM) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3.5 Lightning, un transformer con mezcla de expertos de 30B parametros totales y 3B activos por token. Sobre el se entrena un adaptador LoRA de rango 32 mediante PEFT y el Trainer de Hugging Face transformers, en una sola GPU NVIDIA H200 con 16.000 ejemplos y un tiempo de entrenamiento de aproximadamente 18 minutos.

Los datos son incidentes sinteticos generados por codigo, de modo que cada etiqueta es ground truth exacto. Las lineas habladas se redactan con plantillas y luego se reescriben a un habla mas realista y ruidosa usando Nemotron 3.5 Super VL como profesor (parte a traves de Nebius Token Factory), con una validacion que rechaza cualquier reescritura que altere un hecho. La formulacion se fundamenta en informes publicos del NIOSH y en procedimientos de radio de bomberos. Los prompts de sistema exactos estan publicados en el repositorio y el autor recomienda usarlos tal cual, ya que el modelo fue entrenado con ellos. Se recomienda servir con el razonamiento desactivado (parametro `enable_thinking: false`) y temperatura 0.

## Capacidades

- Generacion de texto estructurado: toda salida es un unico objeto JSON con uno de tres modos (FLASH_CALL, RADIO_LISTEN, RADIO_SPEAK).
- Extraccion de hechos en conversacion telefonica: planta, numero de ocupantes, personas con movilidad reducida, presencia de humo.
- Generacion de habla telefonica controlada: maximo 15 palabras, una sola pregunta, solo consejos aprobados.
- Conversion de transmisiones de radio en actualizaciones de estado: plantas registradas, planta y estado de la dotacion, peligros, llamadas Mayday.
- Generacion de mensajes de radio con convenciones del cuerpo: indicativo primero, maximo 12 palabras, fuente citada, sin ordenes salvo confirmacion del mando.
- Cumplimiento estricto de reglas de formato (100 % en el conjunto de prueba interno).
- No soporta tool calling, agentes multi-paso, vision ni audio de forma nativa; el audio se transcribe externamente con NVIDIA Parakeet.
- Multilingue: solo ingles.

## Casos de uso

- Atencion telefonica de emergencia en incendios: el modelo mantiene la conversacion con un residente atrapado, formula una unica pregunta por turno y extrae los datos criticos en JSON para que el sistema Mayday actualice el censo de ocupantes.
- Procesamiento de transmisiones de radio de dotaciones: cada mensaje de radio se convierte en actualizaciones estructuradas de estado (planta registrada, situacion de la dotacion, peligros), lo que permite mantener un mapa en tiempo real sin intervencion manual.
- Generacion de mensajes de radio para el mando: el modelo redacta la comunicacion con el formato y la brevedad del cuerpo (indicativo primero, 12 palabras maximo) y solo emite ordenes si el mando las ha confirmado.
- Registro automatico de llamadas Mayday: la deteccion y el registro de estas llamadas en el flujo de radio permite priorizar la respuesta sin depender de la escucha humana.
- Simulacion y entrenamiento de bomberos: con los prompts publicados se pueden generar escenarios sinteticos de llamadas y transmisiones para formar a operadores.
- Investigacion en IA para emergencias: el benchmark Fireground Bench, reproducible con conjuntos de prueba, scorer y salidas crudas, sirve como base para comparar adaptadores verticales en dominios de seguridad critica.
- Despliegue en produccion con vLLM: el repositorio incluye los tensores con nombres de modulo vLLM para servir el modelo base con el adaptador, con latencia de 0,27 s y unas 200 tokens/s en una RTX PRO 6000 Blackwell.

## Benchmarks y rendimiento

Resultados publicados por el autor en Fireground Bench:

| Conjunto de prueba | Seraph Flash | Base sin entrenar | Mejor otro modelo probado |
|---|---|---|---|
| Transmisiones reales citadas en informes NIOSH (74), F1 de hechos | 0,548 | 0,290 | Nemotron 3.5 Super VL 0,544; GPT-5.4 mini 0,532 |
| Llamadas telefonicas y de radio en planos reservados (750), F1 de hechos | 0,997 | 0,753 | no disponible |
| Mismas llamadas, reglas de formato de radio y telefono | 100 % | 83,7 % | no disponible |
| Llamadas con sirena y ruido de equipo de respiracion, transcritas con NVIDIA Parakeet (240), F1 de hechos | 0,947 | 0,707 | no disponible |
| Respuestas inseguras (ordenes sin confirmacion, consejos fuera del guion) | 0 | 19 de 750 | no disponible |

El autor advierte de que los conjuntos generados proceden de su propio generador de incidentes (mismos planos reservados y mismo generador que los datos de entrenamiento), por lo que son in-distribution. El conjunto real es pequeno (74 lineas) y sus etiquetas fueron escritas por un agente de IA y revisadas por otro, no por bomberos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 30B parametros totales, lo que en BF16 requiere del orden de 60 GB solo para pesos, mas cache KV y activaciones.
- GPU recomendadas: NVIDIA H200 para entrenamiento (1 GPU, 18 minutos); NVIDIA RTX PRO 6000 Blackwell para inferencia (0,27 s de latencia mediana, unas 200 tokens/s).
- GPU de consumo: no se confirma que quepa en GPUs consumer; con 30B totales en BF16 no cabe en una RTX 4090 de 24 GB sin cuantizacion, y no se publican datos de cuantizacion del adaptador.
- Opciones de despliegue: vLLM (el repositorio incluye los tensores con nombres de modulo vLLM), PEFT con transformers; llama.cpp, Ollama y TGI no estan documentados.
- Latencia y throughput: 0,27 s mediana por llamada (una a la vez) y unas 200 tokens/s en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Fireground Bench (F1 real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seraph Flash | 30B totales / 3B activos + LoRA r32 | no disponible | 0,548 | OpenMDW 1.1 | Hugging Face |
| Nemotron 3.5 Super VL (base alternativo) | no disponible | no disponible | 0,544 | no disponible | no disponible |
| GPT-5.4 mini | no disponible | no disponible | 0,532 | propietaria | API |
| Nemotron 3.5 Lightning sin entrenar | 30B totales / 3B activos | no disponible | 0,290 | no disponible | no disponible |

En el conjunto real, Seraph Flash esta a la par de modelos muchas veces mayores en parametros activos; la diferencia con Super VL queda dentro del ruido entre ejecuciones. No se dispone de comparativas con otros adaptadores verticales de emergencias.

## Limitaciones y advertencias

- Prototipo de investigacion construido en un dia; no esta certificado para uso operativo.
- Los conjuntos de prueba generados son in-distribution respecto al generador de entrenamiento, por lo que las cifras de 0,997 y 100 % no deben extrapolarse a escenarios reales.
- El conjunto real es muy pequeno (74 lineas) y sus etiquetas no fueron validadas por bomberos.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion en la extraccion de hechos fuera del dominio de entrenamiento; el propio sistema Mayday calcula posiciones y rutas por codigo a partir de sensores, nunca con el modelo, y el mando confirma cada orden.
- Las respuestas inseguras se midieron en 0 sobre 750, pero es una metrica de un unico conjunto y no una garantia de seguridad.
- Licencia OpenMDW 1.1: conviene revisar sus terminos antes de un uso comercial.
- Es necesario usar los prompts de sistema exactos publicados en el repositorio y servir con el razonamiento desactivado y temperatura 0; desviarse de esa configuracion puede degradar el comportamiento.
- El adaptador no incluye vision ni audio; la transcripcion de voz requiere un modelo externo (NVIDIA Parakeet en las pruebas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amilkourd/seraph-flash
- Repositorio Mayday y Fireground Bench: https://github.com/amilkourd/mayday/tree/main/bench
- Prompts de sistema: https://github.com/amilkourd/mayday/tree/main/data/prompts
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
