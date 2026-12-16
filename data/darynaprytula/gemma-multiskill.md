# darynaprytula/gemma-multiskill

## Resumen

`gemma-multiskill` es un adaptador LoRA (PEFT) desarrollado por Daryna Prytula sobre el modelo base `google/gemma-3-4b-it`, orientado a resolver problemas matematicos escolares de quinto grado en ucraniano. Cubre 29 habilidades curriculares concretas, como fracciones, divisibilidad, porcentajes, conversion de unidades y problemas de dos pasos, donde la respuesta final es un unico numero.

El adaptador se entrena con QLoRA sobre el modelo base cuantizado a 4 bits (NF4) y emplea soluciones generadas por profesores sinteticos (`Qwen3-4B` y `Qwen3-4B-Thinking-2507`), tareas sinteticas generadas por codigo y ejercicios de verificacion/correccion de soluciones propuestas. La evaluacion reportada eleva la precision en validacion del 93,8 % (mejor prompt del modelo base) al 98,0 %.

Es relevante como ejemplo de ajuste fino de bajo coste (una sola GPU de 12 GB) para una tarea estrecha y verificable, y como referencia practica de entrenamiento con datos sinteticos y enmascarado de perdida sobre la respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer causal (Gemma 3, multimodal en el modelo base) |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre `google/gemma-3-4b-it`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se especifica en la ficha) |
| Tipos de cuantizacion | Base en 4 bits NF4 con doble cuantizacion (bitsandbytes); adaptador en safetensors |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 aplicado sobre las capas de atencion y MLP de `google/gemma-3-4b-it`. El entrenamiento se realizo con QLoRA, manteniendo el modelo base en 4 bits NF4 con doble cuantizacion, sobre una GPU de 12 GB de memoria (PyTorch 2.8, transformers 4.57, peft 0.18, bitsandbytes 0.50).

El flujo de datos parte de `train.csv`, dividido en 1.220 tareas de entrenamiento y 306 de validacion, estratificado por habilidad. Primero se entreno con soluciones del profesor `Qwen3-4B-Thinking-2507`, conservando solo aquellas con respuesta final correcta (5 epocas). Despues se entreno 2 epocas (750 pasos) sobre una mezcla de 5.930 ejemplos: 1.130 soluciones de profesor (`Qwen3-4B` y `Qwen3-4B-Thinking-2507`), 2.400 tareas sinteticas generadas por codigo para las 29 habilidades (con mayor peso en las habilidades debiles), 1.200 tareas con solucion propuesta que el modelo debe confirmar o corregir, y 1.200 tareas donde el modelo escribe una expresion para calculadora. La perdida se calcula unicamente sobre la respuesta final, enmascarando el prompt y los resultados de calculadora. Hiperparametros: learning rate 5e-5, warmup con decaimiento coseno, 16 ejemplos por paso, semilla 42.

## Capacidades

- Resolucion de problemas matematicos de quinto grado en ucraniano con respuesta numerica unica.
- Cobertura de 29 habilidades escolares: fracciones, divisibilidad, porcentajes, unidades de medida y problemas de dos pasos.
- Generacion de expresiones para calculadora (modo de apoyo a calculo externo).
- Verificacion y correccion de soluciones propuestas por el usuario.
- Decodificacion greedy con extraccion de la respuesta tras la etiqueta `Відповідь:`.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso fuera del dominio escolar.
- Capacidades multilingues limitadas al ucraniano segun la ficha del autor.

## Casos de uso

- Correccion automatica de ejercicios escolares: el adaptador evalua problemas de quinto grado en ucraniano y devuelve una respuesta numerica canonica, util en plataformas educativas de refuerzo de matematicas.
- Generacion de bancos de ejercicios con solucion: combinado con los generadores sinteticos del repositorio, permite producir tareas etiquetadas por habilidad para entrenar o evaluar otros modelos.
- Asistente de tutorizacion con verificacion humana: el modelo propone solucion y expresion de calculadora, y el estudiante o docente comprueba el resultado, encajando en el uso previsto por el autor.
- Filtrado de calidad en pipelines de datos: el modo de confirmar/corregir soluciones propuestas sirve para revisar respuestas generadas por otros modelos en ucraniano.
- Prototipado educativo de bajo coste: al ejecutarse sobre una GPU de 12 GB con cuantizacion 4 bits, permite desplegar un asistente matematico local en aulas o entornos sin infraestructura cloud.
- Evaluacion comparativa de tecnicas de ajuste fino: sirve como referencia reproducible de QLoRA con datos sinteticos y enmascarado de perdida sobre la respuesta.

## Benchmarks y rendimiento

| Modelo | Precision en validacion |
|---|---|
| Gemma-3-4B-it, mejor prompt | 93,8 % |
| Tras entrenar con soluciones de Qwen3-4B-Thinking-2507 | 96,4 % |
| gemma-multiskill | 98,0 % |

La metrica es exactitud sobre la respuesta final normalizada a forma canonica, evaluada en las 306 tareas de validacion y en el conjunto de test de Kaggle. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor entreno con una GPU de 12 GB usando el modelo base en 4 bits NF4; la inferencia con la misma configuracion cabe en ese rango.
- GPU recomendadas: cualquier GPU consumer con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) para cuantizacion 4 bits; A100/H100 solo si se requiere precision completa o mayor throughput.
- Cabe en GPU consumer: si, con cuantizacion 4 bits (bitsandbytes NF4) y `device_map="auto"`.
- Opciones de despliegue: transformers + peft + bitsandbytes (flujo oficial de la ficha); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-multiskill | Adaptador LoRA sobre 4B | No disponible | Matematicas escolares en ucraniano | Gemma Terms of Use | Hugging Face (19 descargas) |
| google/gemma-3-4b-it | 4B | No disponible | Modelo base multimodal generalista | Gemma Terms of Use | Hugging Face |
| Qwen3-4B-Thinking-2507 | 4B | No disponible | Razonamiento general, usado como profesor | No disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros adaptadores especializados en matematicas en ucraniano.

## Limitaciones y advertencias

- Solo cubre quinto grado y respuesta numerica unica; otros grados, otros idiomas y demostraciones largas quedan fuera de alcance.
- Errores documentados en multiplicaciones de varias cifras y conversion de unidades.
- La evaluacion solo comprueba la respuesta final, no cada paso: una respuesta correcta puede acompanarse de una explicacion erronea.
- Riesgo de alucinacion en explicaciones intermedias, aunque el resultado final sea verificable.
- Uso comercial sujeto a los Gemma Terms of Use del modelo base.
- No debe usarse en escenarios donde una respuesta incorrecta no pueda ser revisada por una persona.
- El adaptador depende del modelo base `google/gemma-3-4b-it` y de la libreria PEFT; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/darynaprytula/gemma-multiskill
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio del autor: https://github.com/darynaprytula/ucu-ai-hw4
