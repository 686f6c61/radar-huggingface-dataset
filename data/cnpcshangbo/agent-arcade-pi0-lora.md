# cnpcshangbo/agent-arcade-pi0-lora

## Resumen

`cnpcshangbo/agent-arcade-pi0-lora` es un adaptador LoRA experimental para el modelo vision-lenguaje-accion (VLA) `lerobot/pi0_base`, distribuido por el usuario cnpcshangbo y construido sobre la implementacion de π0 en la libreria LeRobot. El adaptador se ha entrenado para una unica tarea de control simulado denominada "Agent Arcade", con el objetivo de evaluar la capacidad de los modelos VLA para aprender tareas de control a partir de datos de imitacion.

El resultado es debil y el propio autor lo califica como no utilizable en produccion: el adaptador obtiene 37,4 de puntuacion media frente a los 250 del experto scripted que genero los datos y los 241,1 de un ajuste fino de SmolVLA sobre la misma tarea. Aun asi, supera ampliamente la linea base zero-shot de π0 (5,3), lo que indica que ha captado estructura de la tarea.

Su relevancia es principalmente documental: registra un experimento reproducible (configuracion de entrenamiento, datos y evaluacion en `train_config.json`) y deja evidencia empirica sobre las limitaciones de aplicar LoRA de rango 16 a una base de ~3,3B de parametros con 240 episodios (~108k frames) de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre π0 (VLA basado en PaliGemma, transformer con vision-lenguaje-accion); el adaptador modifica proyecciones q/v de atencion del "action expert" y capas de proyeccion de estado/accion |
| Parametros totales | Adaptador de ~5,6 MB de pesos (no se detalla el numero exacto de parametros); modelo base π0 de ~3,3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (derivada de PaliGemma), con las restricciones de la seccion 3.2 y la Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (solo adaptador LoRA; no incluye `model.safetensors` completo) |

Otros datos tecnicos de la configuracion: rango LoRA 16, alpha 8, 20.000 pasos de entrenamiento. El layout de observacion en `config.json` asume tres slots de camara RGB de 224x224 y un vector de estado/accion de 32 dimensiones (formato rellenado de π0 para este setup, no camaras y articulaciones reales).

## Arquitectura y entrenamiento

El adaptador se aplica a `lerobot/pi0_base`, un modelo VLA que combina un backbone vision-lenguaje derivado de PaliGemma (~3,3B parametros) con un "action expert" para generar acciones continuas a partir de observaciones multimodales. La adaptacion LoRA de rango 16 (alpha 8) se aplico unicamente sobre las proyecciones q/v de atencion del action expert y sobre las capas de proyeccion de estado/accion, implementada con LeRobot (`lerobot[pi,peft]`) y PEFT.

Los datos de entrenamiento proceden de un experto scripted que juega la tarea "Agent Arcade": 240 episodios, aproximadamente 108k frames. Se entrenaron 20.000 pasos. El autor advierte de que el entrenamiento partio de una copia migrada localmente de `pi0_base`, que `adapter_config.json` apuntaba originalmente a una ruta local y que se reescribio a `lerobot/pi0_base` para la subida sin re-testear la carga desde una maquina limpia. No se mencionan RLHF, DPO ni tecnicas de optimizacion adicionales.

## Capacidades

- Generacion de acciones motoras en un entorno simulado de control de estilo arcade, condicionadas a observaciones visuales y de estado.
- Aprendizaje por imitacion (imitation learning) a partir de demostraciones de un experto scripted.
- Integracion con el ecosistema LeRobot mediante la clase `PI0Policy` y PEFT (`PeftModel.from_pretrained`).
- Soporte de procesadores pre/post y tokenizer incluidos en el repositorio, necesarios para las estadisticas de normalizacion del entrenamiento.
- Capacidades multilingues: no disponibles.
- Vision: tres entradas de camara RGB de 224x224 segun el layout de observacion configurado (relleno de π0 para esta tarea).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Reproduccion de experimentos de investigacion sobre LoRA en modelos VLA: el repositorio incluye `train_config.json` con rutas locales eliminadas y todos los artefactos de LeRobot (config, procesadores, tokenizer), lo que permite reconstruir el pipeline de entrenamiento y evaluar la variabilidad de resultados.
- Estudio de escalado de datos en imitation learning: sirve como punto de referencia para analizar por que 240 episodios (~108k frames) son insuficientes para superar a un SmolVLA ajustado en la misma tarea (37,4 frente a 241,1).
- Analisis de presupuesto de parametros LoRA: con rango 16 y alpha 8 aplicados solo a q/v del action expert y proyecciones de estado/accion, el caso es util para investigar si la capacidad del adaptador es el cuello de botella frente al tamano de datos.
- Linea base en benchmarking interno de control simulado: los valores (π0 zero-shot 5,3; adaptador 37,4; SmolVLA fine-tuned 241,1; experto scripted 250) sirven como referencia en un harness propio para tareas de arcade.
- Validacion de flujos de carga con LeRobot y PEFT: documenta el patron `PI0Policy.from_pretrained` + `PeftModel.from_pretrained` y advierte de los fallos al apuntar directamente al repositorio del adaptador.
- Estudio de diseno de layouts de observacion: el formato de tres slots de 224x224 y vector estado/accion de 32 dimensiones sirve para entender como π0 rellena y adapta entradas heterogeneas a su interfaz fija.
- No es adecuado para despliegue en robot real ni para produccion.

## Benchmarks y rendimiento

Resultados de la evaluacion propia del autor (puntuacion media de episodio en su harness para la tarea, mayor es mejor):

| Politica | Puntuacion media |
|---|---|
| π0 base, zero-shot | 5,3 |
| Este adaptador (LoRA) | 37,4 (mejor episodio individual: 87,3) |
| SmolVLA ajustado en la misma tarea | 241,1 |
| Experto scripted (techo practico) | 250 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base π0 (~3,3B parametros) y del layout de vision con tres camaras a 224x224.
- GPU recomendadas: no disponible. El autor no indica hardware de entrenamiento ni de evaluacion.
- Encaje en GPU de consumo: no disponible; el adaptador por si solo (~5,6 MB) no es ejecutable y requiere cargar `lerobot/pi0_base`.
- Opciones de despliegue: LeRobot con soporte PEFT (`lerobot[pi,peft]`) y PEFT para aplicar el adaptador sobre `PI0Policy`.
- Latencia y throughput: no disponibles.
- El repositorio no contiene un `model.safetensors` completo, por lo que no puede cargarse directamente en stacks de inferencia de texto/VLM genericos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (π0 LoRA) | Adaptador de ~5,6 MB sobre base de ~3,3B | No disponible | 37,4 (mejor episodio 87,3) | Gemma Terms of Use | Hugging Face (`cnpcshangbo/agent-arcade-pi0-lora`) |
| `lerobot/pi0_base` (zero-shot) | ~3,3B | No disponible | 5,3 | Gemma Terms of Use | Hugging Face (`lerobot/pi0_base`) |
| SmolVLA fine-tuned en la misma tarea | No disponible | No disponible | 241,1 | No disponible | No disponible |
| Experto scripted (referencia) | No aplica (politica scripted) | No aplica | 250 | No disponible | No disponible |

No se han encontrado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento muy por debajo del objetivo: 37,4 frente a 241,1 de SmolVLA ajustado y 250 del experto scripted. El propio autor lo declara no utilizable como politica.
- Solo una tarea, un simulador, y sin evaluacion en robot real ni variantes de tarea retenidas; no hay evidencia de generalizacion.
- Causa de la brecha no identificada: el autor maneja como hipotesis la capacidad LoRA, la escasez de datos (240 episodios para una base de ~3,3B) y la duracion del entrenamiento.
- Carga no verificada: `adapter_config.json` se reescribio de una ruta local a `lerobot/pi0_base` y no se ha re-testado la carga desde una maquina limpia.
- Layout de observacion especifico de la tarea (tres slots 224x224 y estado/accion de 32 dimensiones); requiere adaptar las entradas antes de reutilizar el adaptador.
- No contiene pesos completos; no cargar con `PI0Policy.from_pretrained` directamente.
- Licencia Gemma Terms of Use heredada de PaliGemma: sujeto a las restricciones de uso de la seccion 3.2 y a la Gemma Prohibited Use Policy, con obligacion de conservar el archivo `NOTICE`.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cnpcshangbo/agent-arcade-pi0-lora
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Papers, blogs, demo o repositorios adicionales: no disponibles en la informacion proporcionada.
