# alexchaomander/approval-desk-inkling-2-mini

## Resumen

Approval Desk Inkling-2-Mini es un adaptador LoRA desarrollado por el usuario alexchaomander (bajo el seudonimo "Fide") sobre el modelo base thinkingmachines/Inkling-2-Mini, propiedad de Thinking Machines Lab. El adaptador se creo para la competicion White Circle Halo y esta especializado en una tarea muy concreta: la gestion de aprobaciones en un flujo simulado de compras (purchasing), donde el modelo debe decidir si autorizar, retener o rechazar peticiones de compra ficticias.

El artefacto publicado no es un modelo completo, sino un conjunto de tensores LoRA (rango 16, alpha 32) junto con la configuracion PEFT, pensados para cargarse sobre un snapshot exacto del modelo base. El entrenamiento se realizo con Halo 1.3.0 sobre una H200, semilla 42 y 192 demostraciones sinteticas de compras verificadas por compilador, lo que da una idea del caracter experimental y acotado del proyecto.

Su relevancia es limitada y muy especifica: sirve como ejemplo de adaptacion de bajo coste (LoRA) para una tarea de decision estructurada y como caso de estudio de evaluacion preregistrada, ya que el autor documenta publicamente que el adaptador no alcanzo los criterios de exito definidos de antemano. No es un modelo de proposito general ni esta pensado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | no disponible (el adaptador LoRA no publica recuento; el base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre el checkpoint base thinkingmachines/Inkling-2-Mini. El entrenamiento se ejecuto con la herramienta Halo 1.3.0 sobre una unica GPU H200, con semilla 42, y utilizo 192 demostraciones sinteticas de compras "verificadas por compilador" (compiler-verified synthetic purchasing demonstrations). El checkpoint publicado corresponde al paso 48 (checkpoint-48). No se especifica la arquitectura interna del modelo base, el volumen de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

El aspecto tecnico mas destacable no es la arquitectura sino el diseno experimental: el autor realizo una evaluacion preregistrada sobre episodios retenidos, con una puerta determinista (deterministic gate) que controlaba la cola simulada. Esta metodologia, poco habitual en adaptadores publicados en Hugging Face, permite interpretar los resultados con honestidad, incluyendo el reconocimiento explicito de que no se alcanzaron los criterios de exito fijados de antemano.

## Capacidades

- Decision de aprobacion en flujos de compras simulados: autorizar, retener o rechazar peticiones ficticias.
- Razonamiento estructurado de un solo paso sobre casos de aprobacion con reglas predefinidas.
- Aprendizaje por adaptacion de bajo rango (LoRA), lo que permite cargarlo sobre el base sin reentrenar el modelo completo.
- Capacidades del modelo base Inkling-2-Mini: no disponibles en la informacion proporcionada (no se documentan tool calling, agentes, vision ni modo thinking en esta ficha).
- Soporte multilingue: no disponible.
- No se documentan capacidades de generacion de codigo, matematicas, vision ni audio para este adaptador.

## Casos de uso

- Evaluacion de investigacion en adaptacion LoRA: el adaptador sirve como caso practico para estudiar como un LoRA de rango 16 modifica el comportamiento de decision de un modelo base en una tarea acotada.
- Reproduccion de experimentos preregistrados: util para investigadores interesados en metodologias de evaluacion con criterios de exito definidos a priori y resultados negativos documentados.
- Prototipado de asistentes de aprobacion de gastos: en entornos de prueba con datos ficticios, el adaptador puede integrarse en un flujo simulado para explorar decisiones de autorizacion o retencion.
- Docencia y formacion en IA aplicada: permite ilustrar el ciclo completo de un adaptador PEFT, desde el entrenamiento sintetico hasta la evaluacion pareada en una RTX PRO 6000.
- Benchmarking de adaptadores sobre modelos base concretos: el snapshot fijo del base (fcd43a4241eb71e9f56f5f4d4bb125438cc613d9) facilita comparaciones controladas entre variantes.
- Demostracion interactiva: el autor publica un Space con un juego de revision que permite probar el adaptador sobre casos de compras ficticios.
- Estudio de sesgos en decisiones automatizadas: los resultados documentados (aumento de autorizaciones correctas pero tambien de retenciones innecesarias) permiten analizar el equilibrio entre permisividad y precaucion en sistemas de aprobacion.

## Benchmarks y rendimiento

El autor reporta una evaluacion pareada sobre una RTX PRO 6000, con tres repeticiones, comparando el modelo base frente al adaptador:

| Metrica | Base | Con adaptador |
|---|---|---|
| Episodios retenidos totalmente correctos (de 50) | 12 | 27 |
| Completaciones autorizadas correctas (de 20) | 4 | 14 |
| Retenciones innecesarias por repeticion | no disponible | 6 (introducidas por el adaptador) |

El autor indica que el estudio no alcanzo los criterios de exito preregistrados debido a las seis retenciones innecesarias por repeticion. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, cuyas especificaciones no se detallan.
- GPU utilizadas en el proyecto: H200 para entrenamiento y RTX PRO 6000 para la evaluacion pareada.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador es ligero (repo de 0.0 GB), pero el modelo base debe cargarse completo.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, se carga con la libreria peft sobre el snapshot exacto del base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El adaptador es un artefacto muy especifico (LoRA para una tarea de aprobacion de compras simulada) y no se han publicado comparaciones con otros adaptadores o modelos de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Approval Desk Inkling-2-Mini (LoRA) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador no alcanzo los criterios de exito preregistrados: introdujo seis retenciones innecesarias por repeticion, lo que indica un sesgo hacia la precaucion excesiva.
- La evaluacion se realizo exclusivamente sobre casos de compras ficticios; el propio autor advierte que la produccion real requiere evaluacion y autoridad separadas.
- El adaptador debe cargarse sobre el snapshot exacto fcd43a4241eb71e9f56f5f4d4bb125438cc613d9 del base; otras versiones pueden producir resultados distintos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de decision estructurada, los errores pueden manifestarse como autorizaciones o retenciones incorrectas.
- Sesgos conocidos: no documentados, pero el sesgo hacia la retencion observado en la evaluacion es un caveat relevante.
- Restricciones de licencia: el adaptador es Apache-2.0, pero el modelo base se rige ademas por la Thinking Machines Model Acceptable Use Policy, que debe respetarse.
- Idiomas y contexto: sin datos; no se puede garantizar comportamiento multilingue ni ventanas largas.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la politica de uso aceptable del base y la falta de validacion en produccion desaconsejan su uso fuera de entornos experimentales.
- El repositorio tiene un tamano de 0.0 GB y solo 22 descargas, lo que refleja su caracter experimental y baja madurez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexchaomander/approval-desk-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Estudio Approval Desk y juego de revision (Space): https://huggingface.co/spaces/alexchaomander/approval-desk-halo
