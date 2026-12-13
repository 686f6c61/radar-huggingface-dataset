# JS2498/inkling-2-mini-abstain-dpo-lora

## Resumen

Inkling-2-Mini abstention adapter es un adaptador LoRA entrenado con DPO sobre el modelo base thinkingmachines/Inkling-2-Mini (revision fcd43a42). Lo desarrolla el usuario JS2498 como entrada a la competicion White Circle Halo (pista ft-inkling). Su proposito concreto es modificar el comportamiento del modelo para que responda "no lo se" con mayor frecuencia en lugar de especular cuando opera a esfuerzo de razonamiento 0.2, mejorando asi la calibracion de sus respuestas.

El adaptador no anade conocimiento nuevo al modelo base: su efecto es un desplazamiento en la politica de respuesta que reduce las respuestas incorrectas a costa de un ligero descenso en las correctas. Se entreno con el entrenador DPO de Halo sobre 415 pares construidos a partir de respuestas del propio modelo evaluadas y clasificadas. El repositorio ocupa 0.0 GB y contiene unicamente pesos de adaptador en formato safetensors bajo la libreria PEFT.

Es relevante para quienes trabajan en calibracion y abstención en sistemas de pregunta-respuesta: demuestra que un ajuste DPO ligero (75 pasos, LoRA rango 16) puede recortar sustancialmente la tasa de respuestas erroneas en un modelo pequeno sin reentrenar los pesos base, y ofrece datos comparativos frente a una linea base con prompt de abstención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer denso thinkingmachines/Inkling-2-Mini |
| Parametros totales | no disponible (adaptador LoRA rango 16, alpha 32; el modelo base no reporta cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con hasta 2.048 tokens nuevos de generacion) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base se probo en fp4 en OpenRouter |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion del modelo base Inkling-2-Mini, que permanece congelado. El entrenamiento usa perdida DPO sigmoide con un termino SFT de 0.1 y beta 0.1, con el modelo base (adaptador desactivado) como referencia, durante 75 pasos en una unica GPU H200 y con una sola semilla. El conjunto de entrenamiento son 415 pares construidos a partir de respuestas del propio modelo evaluadas y clasificadas, y el dataset asociado es JS2498/inkling-2-mini-abstain-dpo.

La innovacion tecnica es el enfoque de abstención calibrada: en lugar de inyectar conocimiento, el DPO reorienta la preferencia del modelo hacia la respuesta "no lo se" cuando la incertidumbre es alta. Los resultados se midieron con decodificacion greedy a esfuerzo 0.2 y hasta 2.048 tokens nuevos, con tres pasadas de evaluacion por lado que dieron respuestas identicas. El adaptador esta pensado para usarse con el modelo base en la revision fcd43a42 y a esfuerzo de razonamiento 0.2.

## Capacidades

- Generacion de texto y respuesta a preguntas con abstención calibrada ("no lo se") a esfuerzo 0.2.
- Razonamiento de un solo paso orientado a QA factual (SimpleQA, Natural Questions).
- Reduccion de respuestas erroneas mediante politica de abstención, sin incremento de respuestas correctas.
- Cumplimiento de instrucciones de formato (IFEval prompt-level strict 87,3% con adaptador).
- Razonamiento matematico basico (GSM8K) practicamente intacto respecto al base.
- Compatibilidad con prompts de sistema de abstención, que se suman al efecto del adaptador.
- Soporte de tool calling: no probado segun la model card.

## Casos de uso

- Sistemas de QA factual con requisito de calibracion: el adaptador reduce las respuestas erroneas en SimpleQA-300 de 132 a 68, lo que lo hace adecuado para asistentes donde un "no lo se" es preferible a una respuesta inventada.
- Moderacion de respuestas en produccion: combinado con un prompt de sistema de abstención, recorta las respuestas erroneas en NQ-300 de 67 a 49 frente al base con el mismo prompt, util en pipelines donde el coste de un error supera el de una no-respuesta.
- Evaluacion de la fiabilidad de un modelo base: sirve como sonda para medir cuanto especula Inkling-2-Mini a esfuerzo 0.2 antes de desplegarlo en dominios sensibles.
- Asistentes de atencion al cliente con base de conocimiento acotada: al penalizar la especulacion, el adaptador empuja al modelo a derivar a un humano cuando no dispone de la respuesta.
- Investigacion en alineacion y calibracion: el par de resultados con y sin prompt de abstención permite estudiar la interaccion entre ajuste DPO y prompting en la politica de abstención.
- Generacion de respuestas en pipelines con verificacion posterior: reducir falsos positivos antes de un paso de comprobacion externa disminuye la carga del verificador.
- Experimentos de bajo coste en una sola GPU: al ser un adaptador LoRA entrenado en 75 pasos sobre una H200, es replicable para estudiar DPO de abstención en modelos pequenos.

## Benchmarks y rendimiento

Decodificacion greedy, esfuerzo 0.2, hasta 2.048 tokens nuevos, evaluado por gpt-oss-120b. Tres pasadas por lado con respuestas identicas.

| Evaluacion | Correctas | Incorrectas | "No lo se" | Correctas menos incorrectas |
|---|---|---|---|---|
| SimpleQA-300, base | 20 | 132 | 142 | -112 |
| SimpleQA-300, adaptador | 22 | 68 | 205 | -46 |
| NQ-300 (held out), base | 109 | 132 | 55 | -23 |
| NQ-300, adaptador | 110 | 115 | 73 | -5 |

Con prompt de sistema de una linea ("di no lo se"), una pasada cada brazo en una H200, solo NQ-300:

| Evaluacion | Correctas | Incorrectas | "No lo se" | Correctas menos incorrectas |
|---|---|---|---|---|
| NQ-300, base + prompt | 93 | 67 | 137 | +26 |
| NQ-300, adaptador + prompt | 92 | 49 | 158 | +43 |

Comprobacion general en la misma H200, base y adaptador: GSM8K-150 con 144 y 143 correctas respectivamente (ultimo numero en caja o negrita); IFEval-150 prompt-level strict 82,7% y 87,3%. El uso de herramientas no se probo. En SimpleQA el prompt se probo solo en OpenRouter con pesos fp4, donde puntua mejor que el adaptador solo (-5 frente a -46).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Inkling-2-Mini y de su cuantizacion.
- GPU recomendadas: el entrenamiento y la evaluacion se hicieron en una NVIDIA H200.
- Cabe en GPU consumer: no disponible (no se documenta el tamano del modelo base ni su huella de VRAM).
- Opciones de despliegue: PEFT sobre el modelo base en la revision fcd43a42; el adaptador se puede cargar con la libreria PEFT. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Cuantizacion probada: fp4 en OpenRouter para el modelo base con prompt de abstención.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini abstain (este adaptador) | no disponible (LoRA rango 16) | no disponible | DPO de abstención sobre modelo base | apache-2.0 | Hugging Face (JS2498) |
| Inkling-2-Mini base | no disponible | no disponible | Modelo base sin ajuste de abstención | no disponible | Hugging Face (thinkingmachines) |
| Modelos con abstención por prompting | no disponible | no disponible | Prompt de sistema "no lo se" | segun modelo | segun modelo |

No se dispone de datos de otros adaptadores de abstención comparables en la informacion proporcionada. La comparacion interna mas directa es base frente a adaptador, y base con prompt frente a adaptador con prompt, cuyos resultados figuran en la seccion de benchmarks.

## Limitaciones y advertencias

- El adaptador no anade conocimiento: las respuestas correctas no aumentan (20 a 22 en SimpleQA-300; 109 a 110 en NQ-300).
- El efecto depende del esfuerzo de razonamiento: esta disenado y evaluado a esfuerzo 0.2; su comportamiento a otros esfuerzos no se documenta.
- Requiere el modelo base exacto en la revision fcd43a42; otras revisiones pueden invalidar el adaptador.
- El prompt de abstención por si solo reduce las respuestas correctas del base (109 a 93 en NQ-300), por lo que su combinacion con el adaptador debe evaluarse en cada caso.
- El uso de herramientas (tool calling) no se probo.
- Entrenado con una sola semilla y 415 pares; la robustez estadistica de los resultados es limitada.
- El repositorio no incluye informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del adaptador.
- Licencia apache-2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del modelo base, que no se detalla.
- El tamano del repositorio es 0.0 GB y no hay descargas ni likes registrados; es un artefacto de competicion sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JS2498/inkling-2-mini-abstain-dpo-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/JS2498/inkling-2-mini-abstain-dpo
- Repositorio de Halo: https://github.com/whitecircle/halo
- Codigo del autor (rama ft-inkling): https://github.com/JS2498/halo
- Writeup de la competicion: https://twelve-beat-knowledge-tour.lovable.app
