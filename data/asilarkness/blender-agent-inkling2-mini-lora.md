# Asilarkness/blender-agent-inkling2-mini-lora

## Resumen

`blender-agent-inkling2-mini-lora` es un adaptador LoRA de rango 16 desarrollado por el usuario Asilarkness sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es especializar al modelo en la generacion y correccion de scripts de Python para la API `bpy` de Blender, dentro de un flujo de agente conversacional con turnos de retroalimentacion. El adaptador se entreno sobre el dataset `Asilarkness/blender-agent-sft` (128 ejemplos) durante 3 epochs con un learning rate de 2e-4, aplicando LoRA unicamente a las proyecciones de atencion.

El propio autor lo etiqueta explicitamente como **negative result**: el adaptador rinde peor que el modelo base en la suite de evaluacion de 25 tareas. El pass@1 cae de 0,568 (base con esfuerzo de razonamiento bajo) a 0,477, y el resultado final tras los turnos de correccion baja de 0,818 a 0,591. Por tanto, se trata de un artefacto de investigacion util para documentar modos de fallo en el ajuste fino de agentes de codigo, no de un modelo recomendado para produccion.

Su relevancia actual es metodologica: ilustra como un dataset pequeno y mal disenado (sin turnos de finalizacion, con pocas referencias a materiales y colores, y sin datos de razonamiento) degrada las capacidades del modelo base, incluyendo un aumento de alucinaciones sobre APIs de Blender 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer del modelo base Inkling-2-Mini |
| Parametros totales | no disponible (adaptador LoRA; el repositorio ocupa 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Modulos adaptados | proyecciones de atencion |
| Rank / alpha | 16 / no disponible |
| Dataset de entrenamiento | Asilarkness/blender-agent-sft (128 ejemplos) |
| Epocas | 3 |
| Learning rate | 2e-4 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a las proyecciones de atencion del transformer `Inkling-2-Mini`. No se modifican los pesos del modelo base; el adaptador se carga mediante la libreria PEFT. El entrenamiento se realizo durante 3 epochs sobre 128 ejemplos del dataset `blender-agent-sft`, con learning rate 2e-4 y esfuerzo de razonamiento configurado a "low", generando respuestas sin trazas de razonamiento.

El diseno del dataset y del entrenamiento presenta varias deficiencias que el propio autor documenta: los datos no incluyen turnos de finalizacion ("DONE"), las referencias contienen pocos materiales y colores, y no se conserva el razonamiento del modelo. Como consecuencia, el adaptador reescribe scripts que ya eran correctos tras recibir retroalimentacion, pierde materiales y colores, comete errores numericos al no razonar y sigue alucinando APIs de Blender 5 como `Action.fcurves` y flags de `EditBone`. El autor propone para la version 1 mantener el razonamiento propio del modelo mediante rejection sampling con esfuerzo medio, incluir turnos DONE, ampliar y diversificar los datos, reducir el learning rate y anadir notas sobre la API de Blender 5.x.

## Capacidades

- Generacion de scripts de Python para la API `bpy` de Blender, heredada del modelo base.
- Correccion de scripts a partir de retroalimentacion en conversaciones multi-turno (hasta 4 turnos en la evaluacion).
- Flujo de agente con verificacion y reparacion iterativa (aunque degradado respecto al base).
- Capacidades generales de texto y codigo del modelo base Inkling-2-Mini (no evaluadas de forma independiente en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: el adaptador se entreno con esfuerzo bajo y sin razonamiento, por lo que el rendimiento con etiquetas think no esta caracterizado.

## Casos de uso

- Documentacion de modos de fallo en ajuste fino de agentes: sirve como caso de estudio reproducible de como un dataset sin turnos de finalizacion ni razonamiento degrada el rendimiento de un agente de codigo. Es su uso principal declarado.
- Investigacion sobre alucinacion de APIs: permite analizar por que un LoRA pequeno intensifica la generacion de APIs inexistentes (por ejemplo, `Action.fcurves` en Blender 5) y disenar contramedidas en datasets posteriores.
- Diseno de datasets de agentes: el repositorio del dataset y las trazas de evaluacion sirven para definir criterios de calidad (turnos DONE, diversidad de materiales, preservacion de razonamiento) antes de lanzar un entrenamiento.
- Comparacion de estrategias de entrenamiento: util para contrastar empiricamente configuraciones de rank, learning rate y epochs frente al modelo base en una suite fija de 25 tareas.
- Ensayo de pipelines de evaluacion de agentes: la suite de 25 tareas con niveles L1-L7 y 44 ejecuciones puede reutilizarse para validar otros adaptadores de dominio Blender.
- Docencia y formacion: ejemplo practico de resultado negativo en fine-tuning, con metricas antes y despues y trazas publicadas.
- No recomendado para produccion: no debe desplegarse en asistentes de Blender reales, dado que rinde por debajo del modelo base.

## Benchmarks y rendimiento

Evaluacion sobre la suite de 25 tareas de `Asilarkness/blender-agent-sft` (niveles L1-L7, 44 ejecuciones, hasta 4 turnos, `reasoning_effort=low`, `max_tokens=8192`):

| Modelo | pass@1 | Final (tras turnos de correccion) |
|---|---|---|
| Inkling-2-Mini base (esfuerzo bajo) | 0,568 | 0,818 |
| Inkling-2-Mini base (esfuerzo por defecto, 20k tokens) | 0,659 | 0,841 |
| Este adaptador (v0) | 0,477 | 0,591 |

El adaptador empeora ambas metricas respecto al base en esfuerzo bajo: una caida de 9,1 puntos en pass@1 y de 22,7 puntos en el resultado final. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Inkling-2-Mini y de su cuantizacion, no del adaptador LoRA, que anade una sobrecarga minima (rank 16 sobre proyecciones de atencion).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no determinada; el adaptador en si es ligero, pero el requisito real lo marca el modelo base.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) depende de la compatibilidad del modelo base y no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | pass@1 (suite Blender) | Final | Licencia | Estado |
|---|---|---|---|---|---|---|---|
| Este adaptador (v0) | LoRA rank 16 sobre Inkling-2-Mini | no disponible | no disponible | 0,477 | 0,591 | Apache 2.0 | Resultado negativo, no usar |
| Inkling-2-Mini base (esfuerzo bajo) | Modelo completo | no disponible | no disponible | 0,568 | 0,818 | no disponible en esta ficha | Referencia |
| Inkling-2-Mini base (esfuerzo por defecto) | Modelo completo | no disponible | no disponible | 0,659 | 0,841 | no disponible en esta ficha | Mejor opcion de la comparativa |

No se dispone de datos de otros adaptadores LoRA comparables para la tarea de agentes Blender en la informacion proporcionada.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: el adaptador es peor que el modelo base tanto en pass@1 como en el resultado tras correcciones.
- Regresion funcional: reescribe scripts correctos despues de recibir retroalimentacion, lo que rompe flujos de agente que dependen de la estabilidad entre turnos.
- Perdida de informacion: omite materiales y colores presentes en las referencias, y comete errores en detalles numericos al no disponer de razonamiento.
- Mayor alucinacion de APIs: genera llamadas inexistentes en Blender 5, como `Action.fcurves` y flags de `EditBone`.
- Dataset limitado: 128 ejemplos, sin turnos DONE y con poca variedad, lo que explica la degradacion observada.
- Entrenamiento sin razonamiento: el adaptador se entreno con esfuerzo bajo y respuestas sin trazas, por lo que no aprovecha el modo thinking del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el estado de resultado negativo desaconseja su despliegue en produccion.
- Idiomas y contexto: no documentados; cualquier limitacion del modelo base aplica sin cambios.
- Riesgo de sobreajuste: 3 epochs con learning rate 2e-4 sobre 128 ejemplos es una configuracion agresiva para el tamano del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asilarkness/blender-agent-inkling2-mini-lora
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/Asilarkness/blender-agent-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
