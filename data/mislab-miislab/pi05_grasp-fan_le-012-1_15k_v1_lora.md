# MISLab-MiiSLab/pi05_grasp-fan_Le-012-1_15k_v1_Lora

## Resumen

`pi05_grasp-fan_Le-012-1_15k_v1_Lora` es un adaptador LoRA (PEFT) publicado por el laboratorio MISLab-MiiSLab sobre el modelo base `lerobot/pi05_base`. No se trata de un modelo de lenguaje generativo al uso, sino de un ajuste fino de bajo rango orientado a una tarea concreta de robotica: el agarre de un ventilador (grasp-fan) en un entorno identificado como `Le-012-1`. El nombre sugiere un entrenamiento con 15 000 pasos o muestras (15k) en su version 1.

El modelo base, `lerobot/pi05_base`, pertenece a la familia LeRobot de Hugging Face, centrada en politicas de robotica (vision-language-action, VLA) para control de brazos roboticos. El adaptador hereda por tanto la arquitectura del modelo base y solo anade un conjunto reducido de pesos entrenados para la tarea especifica. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo.

La relevancia de esta ficha es limitada: el autor no ha rellenado la model card (todos los campos aparecen como "More Information Needed"), no hay benchmarks, no hay licencia declarada y el repositorio registra cero descargas y cero likes. Se trata de un artefacto de investigacion interno, probablemente un checkpoint intermedio de un experimento de robotica, sin documentacion publica asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre `lerobot/pi05_base` (politica VLA de robotica; arquitectura del base no documentada en esta ficha) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,2 GB; el modelo base no se incluye) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT (version 0.21.0 segun la model card) sobre `lerobot/pi05_base`. No se especifica el rango, el alpha, los modulos objetivo ni la tasa de aprendizaje del adaptador. El nombre del repositorio indica una tarea de agarre (`grasp-fan`) en un entorno `Le-012-1` con un volumen de entrenamiento de `15k` y version `v1`.

No hay informacion sobre el dataset de entrenamiento, la composicion de las trayectorias, el tipo de observaciones (imagenes de camara, estados de las articulaciones, acciones) ni si se aplico algun esquema de aumento de datos. Tampoco se documenta la infraestructura de computo ni el numero de horas de entrenamiento. La model card es la plantilla por defecto de Hugging Face sin rellenar.

## Capacidades

- Control de robotica para la tarea especifica de agarre de un ventilador (`grasp-fan`) en el entorno `Le-012-1`, presumiblemente mediante la politica VLA del modelo base.
- Al ser un adaptador sobre `lerobot/pi05_base`, hereda las capacidades del base en la medida en que el ajuste LoRA no las degrade; dichas capacidades no estan documentadas en esta ficha.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision, audio ni capacidades multilingues.
- No hay evidencia publicada de generalizacion a otras tareas de manipulacion distintas de la entrenada.

## Casos de uso

- Reproduccion de experimentos de robotica: cargar el adaptador sobre `lerobot/pi05_base` con PEFT para replicar la politica de agarre del ventilador en el entorno `Le-012-1` y comparar con otros checkpoints del mismo laboratorio.
- Punto de partida para ajuste fino adicional: el adaptador puede servir como inicializacion para entrenar variantes sobre objetos o entornos similares dentro de la misma familia de tareas de grasping.
- Evaluacion comparativa interna: util para medir la degradacion o mejora respecto al modelo base en la tarea concreta, siempre que se disponga del entorno de simulacion o del banco de pruebas original.
- Docencia e investigacion en robotica: ejemplo de como se estructura un adaptador LoRA para politicas VLA y como se publica en Hugging Face con PEFT.
- Analisis de artefactos PEFT: estudio de como se empaquetan los pesos de un adaptador (safetensors, 0,2 GB) y de las dependencias de version (PEFT 0.21.0) para pipelines de integracion.
- Despliegue en robot real o simulado: solo si se dispone del entorno `Le-012-1` y del modelo base; no es un modelo de proposito general ni sustituye a un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador pesa 0,2 GB, pero el consumo real depende del modelo base `lerobot/pi05_base`, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base.
- Opciones de despliegue: carga mediante la libreria `peft` (version 0.21.0 segun la model card) junto con el framework de LeRobot; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi05_grasp-fan_Le-012-1_15k_v1_Lora` (este) | No disponible (adaptador 0,2 GB) | No disponible | Agarre de ventilador en `Le-012-1` | No disponible | Publico en HF, 0 descargas |
| `lerobot/pi05_base` | No disponible | No disponible | Politica VLA generalista de robotica | No disponible | Publico en HF |
| Otros adaptadores del mismo laboratorio (MISLab-MiiSLab) | No disponible | No disponible | Variantes de tareas de manipulacion | No disponible | Publicos en HF |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card sin rellenar: no hay informacion sobre sesgos, riesgos, datos de entrenamiento ni evaluacion.
- Licencia no declarada: no se puede garantizar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en produccion.
- Especificidad extrema: el adaptador esta entrenado para una unica tarea (`grasp-fan`) en un unico entorno (`Le-012-1`); no se espera generalizacion fuera de ese contexto.
- Dependencia del modelo base: sin `lerobot/pi05_base` el adaptador es inutilizable, y las condiciones de uso del base condicionan las del adaptador.
- Riesgo de sobreajuste: con 15k pasos o muestras sobre una tarea concreta, es plausible un sobreajuste al entorno de entrenamiento; no hay metricas que lo confirmen o descarten.
- Cero validacion externa: cero descargas y cero likes implican ausencia de verificacion por parte de la comunidad.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, codigo, matematicas ni atencion al cliente.
- Fecha de creacion futura (2026-12-12) en los metadatos: posible inconsistencia en el registro de Hugging Face que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MISLab-MiiSLab/pi05_grasp-fan_Le-012-1_15k_v1_Lora
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Paper de referencia de PEFT/LoRA citado en los tags (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML (Lacoste et al., 2019): https://mlco2.github.io/impact
- Organizacion del autor: https://huggingface.co/MISLab-MiiSLab
