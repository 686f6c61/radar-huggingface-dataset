# duynht/gemma-4-26b-a4b-swarm-orchestrator

## Resumen

Gemma 4 26B-A4B Swarm Orchestrator es un adaptador LoRA de rango 64 (alpha 128) sobre el modelo base google/gemma-4-26B-A4B-it, desarrollado por el usuario duynht como participacion en la competicion White Circle Halo, pista ft-gemma. El adaptador entrena a un modelo relativamente debil (Gemma 4 resuelve el 57% de los problemas de evaluacion) para actuar como orquestador de un enjambre de modelos mas fuertes: DeepSeek V4.1 Flash (91% de acierto individual) y gpt-oss-120b (78%), accesibles via Nebius Token Factory y OpenRouter.

El problema que aborda es el de la orquestacion multi-agente bajo incertidumbre: el lider debe decidir a que trabajador enviar cada problema de matematicas de competicion, gestionar un presupuesto de 24 unidades y 8 turnos, y entregar una unica respuesta por problema sin conocer nunca si las respuestas de los trabajadores son correctas. Se entrena con GRPO ambiental (environmental GRPO) de la plataforma Halo, en dos fases: 35 pasos de GRPO estandar seguidos de 10 pasos con una regla fija inyectada en cada grupo de 8 episodios.

La relevancia actual reside en su enfoque: demuestra que un modelo de menor capacidad puede aprender, mediante refuerzo, a coordinar modelos superiores y mejorar su rendimiento agregado. El adaptador ocupa solo 0,1 GB y se sirve como modulo LoRA sobre el modelo base con vLLM. La mejora reportada (+0,106 sobre el modelo sin entrenar) aun no alcanza significacion estadistica segun el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 128) sobre transformer Gemma 4 (base MoE con 26B totales y 4B activos, segun el identificador A4B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 26B) |
| Parametros activos | No disponible (el identificador del modelo base sugiere 4B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; el modelo base admite las cuantizaciones habituales de vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones q, k, v y o del modelo base google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos (MoE) de 26B parametros totales y aproximadamente 4B activos por token. El adaptador en si es un LoRA de rango 64 y alpha 128, entrenado con la libreria PEFT. El entrenamiento emplea GRPO ambiental de Halo sobre el dataset duynht/swarm-math-batches, compuesto por lotes de cuatro problemas de matematicas de competicion.

El proceso consta de dos ejecuciones: una primera de 35 pasos de GRPO estandar y una segunda de 10 pasos en la que cada grupo de 8 episodios incluye un episodio generado con una regla fija (tres problemas enviados a DeepSeek y uno a gpt-oss). Esta inyeccion de una politica de referencia fuerte permite que el lider observe una politica buena y, aun asi, aprenda a superarla. El entorno define un presupuesto de 24 unidades y 8 turnos, con herramientas `solve` (envio a trabajadores), `run_python` (ejecucion de codigo) y `submit` (entrega de respuesta). Una innovacion destacable es que el lider nunca recibe retroalimentacion sobre la correccion de las respuestas de los trabajadores, de modo que debe aprender a asignar y agregar bajo informacion parcial.

## Capacidades

- Orquestacion multi-agente: decide a que trabajador (DeepSeek V4.1 Flash o gpt-oss-120b) enviar cada problema de matematicas mediante la herramienta `solve`.
- Uso de herramientas (tool calling): invoca `solve`, `run_python` y `submit` segun el esquema definido en el entorno.
- Razonamiento multi-paso: gestiona un presupuesto de 24 unidades y un maximo de 8 turnos por lote de cuatro problemas.
- Ejecucion de codigo: puede ejecutar Python a traves de `run_python` para apoyar la resolucion.
- Agregacion de respuestas: selecciona y entrega una unica respuesta por problema sin conocer su correccion.
- Razonamiento matematico de competicion (AIME, HMMT): capacidad heredada del modelo base y reforzada en el entorno.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Modo de razonamiento: el despliegue recomendado incluye `--reasoning-parser gemma4`, lo que sugiere soporte de etiquetas think en el modelo base.

## Casos de uso

- Orquestacion de enjambres de modelos en produccion: el adaptador se usaria como lider que enruta consultas a modelos especializados o mas potentes, aprovechando su capacidad de decidir destinatario bajo presupuesto limitado.
- Enrutamiento con coste controlado: en escenarios con presupuesto de computo o de API restringido, el modelo aprende a asignar problemas a trabajadores caros solo cuando aportan valor, gracias al entrenamiento con presupuesto de 24 unidades.
- Agregacion de respuestas de multiples LLM: util para pipelines de ensemble donde se necesita una unica salida por consulta a partir de respuestas de varios modelos, sin acceso a la verdad de referencia.
- Investigacion en aprendizaje por refuerzo multi-agente: sirve como banco de pruebas reproducible para estudiar GRPO ambiental y politicas de orquestacion con recompensa escasa.
- Evaluacion de modelos debiles como coordinadores: permite experimentar con la hipotesis de que un modelo menor puede superar a sus trabajadores en rendimiento agregado mediante planificacion.
- Resolucion asistida de matematicas de competicion: combinado con trabajadores fuertes, puede emplearse en entornos educativos o de investigacion para resolver lotes de problemas AIME/HMMT con ejecucion de codigo intermedia.
- Despliegue como modulo LoRA en vLLM: integrable en infraestructura existente que ya sirva el modelo base, anadiendo el adaptador con `--enable-lora` y `--max-lora-rank 64`.

## Benchmarks y rendimiento

Resultados sobre 22 lotes reservados de problemas AIME y HMMT 2025 y 2026 (media de 3 semillas), segun la model card:

| Configuracion | Puntuacion |
|---|---|
| Gemma 4 sin entrenar | 0,417 |
| Tras la primera ejecucion (35 pasos GRPO) | 0,451 |
| Este adaptador (tras la segunda ejecucion) | 0,523 |
| Regla fija (tres a DeepSeek, uno a gpt-oss) | 0,852 |

Mejora del adaptador sobre el modelo sin entrenar: +0,106, con intervalo de confianza del 95% de −0,045 a +0,246, por lo que no es estadisticamente significativa. Rendimiento individual de los trabajadores en la evaluacion: DeepSeek V4.1 Flash 91%, gpt-oss-120b 78%, Gemma 4 57%.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; requiere cargar el modelo base google/gemma-4-26B-A4B-it completo para inferencia.
- VRAM estimada: no disponible de forma explicita; al tratarse de un MoE de 26B totales y unos 4B activos, el requisito depende de la cuantizacion y del backend. En precision completa no cabe en GPU de consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, se orienta a A100/H100 o GPUs de 48-80 GB en funcion de la cuantizacion.
- Despliegue: vLLM con los flags `--enable-lora --max-lora-rank 64 --lora-modules swarm=duynht/gemma-4-26b-a4b-swarm-orchestrator --tool-call-parser gemma4 --reasoning-parser gemma4`.
- El adaptador solo tiene sentido dentro del entorno de enjambre, con su system prompt y sus herramientas; fuera de el no se garantiza su comportamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B Swarm Orchestrator (este) | Adaptador LoRA sobre 26B/4B activos | No disponible | 0,523 en 22 lotes AIME/HMMT | Apache 2.0 | Hugging Face (0 descargas) |
| Gemma 4 26B-A4B-it (base sin entrenar) | 26B totales / 4B activos | No disponible | 0,417 en la misma evaluacion | No disponible | Hugging Face (google) |
| DeepSeek V4.1 Flash (trabajador) | No disponible | No disponible | 91% de acierto individual | No disponible | Nebius Token Factory |
| gpt-oss-120b (trabajador) | 120B | No disponible | 78% de acierto individual | No disponible | OpenRouter |

Nota: la comparacion con los trabajadores no es directa, ya que estos resuelven problemas individualmente mientras que el adaptador orquesta lotes de cuatro.

## Limitaciones y advertencias

- La mejora sobre el modelo sin entrenar no es estadisticamente significativa (intervalo de confianza del 95% cruza cero).
- El adaptador queda muy por debajo de la regla fija de referencia (0,523 frente a 0,852), lo que indica margen de mejora amplio.
- Solo funciona dentro del entorno de enjambre con su system prompt y herramientas; su uso aislado como modelo de chat no esta respaldado.
- El lider nunca recibe retroalimentacion sobre la correccion de las respuestas, lo que limita su capacidad de aprender a verificar.
- Depende de servicios externos (Nebius Token Factory y OpenRouter) para los trabajadores, lo que introduce latencia, coste y dependencia de terceros.
- Entrenado exclusivamente con problemas de matematicas de competicion (AIME, HMMT); la generalizacion a otros dominios no esta evaluada.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Licencia Apache 2.0 declarada para el adaptador, pero conviene verificar las condiciones del modelo base y de los servicios de trabajadores antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duynht/gemma-4-26b-a4b-swarm-orchestrator
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Codigo: https://github.com/duynht/halo/tree/swarm-tool-use/swarm-tool-use
- Writeup: https://huggingface.co/spaces/duynht/gemma-4-swarm-orchestrator
- Dataset de entrenamiento: https://huggingface.co/datasets/duynht/swarm-math-batches
