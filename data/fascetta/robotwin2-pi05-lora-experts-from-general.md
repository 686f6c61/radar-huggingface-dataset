# Fascetta/robotwin2-pi05-lora-experts-from-general

## Resumen

`Fascetta/robotwin2-pi05-lora-experts-from-general` es una coleccion de adaptadores LoRA (PEFT) para politica robotica basada en pi0.5 (openpi), entrenados sobre el benchmark de manipulacion bimanual RoboTwin 2.0 en su configuracion `aloha-agilex` y `clean_50`. El repositorio contiene un LoRA "general" entrenado conjuntamente sobre las 50 tareas y un LoRA experto por tarea, inicializado desde ese LoRA general en lugar de desde el modelo base `pi05_base`, que es la diferencia clave respecto a la variante `Fascetta/robotwin2-pi05-lora-experts`.

El entrenamiento usa 549.787 fotogramas repartidos en 50 demostraciones por tarea, con observaciones de tres camaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`), 14 dimensiones de articulaciones con deltas para los brazos y valores absolutos para las pinzas, y normalizacion por cuantiles mediante un unico `norm_stats.json` global compartido por todos los adaptadores. El objetivo es transferir la representacion general de manipulacion a politicas especializadas por tarea con muy pocos pasos de ajuste.

Es relevante para equipos de robotica que trabajan con el stack openpi y quieren evaluar estrategias de adaptacion parametro-eficiente (PEFT) en un benchmark estandar de manipulacion bimanual, o reutilizar los adaptadores como inicializacion para tareas propias. El repositorio ocupa 9,4 GB y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base pi0.5 de openpi, para control robotico |
| Parametros totales | Adaptadores LoRA de 46 M de parametros sobre el modelo base (el numero de parametros del base no esta disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen adaptadores en safetensors; no se indica cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json` por carpeta) |

## Arquitectura y entrenamiento

Cada carpeta del repositorio contiene un adaptador LoRA con rango r=16, alpha=16, aplicado a todas las capas lineales, con 46 M de parametros en formato PEFT. El adaptador `general/` se entreno sobre las 50 tareas de RoboTwin 2.0 simultaneamente con batch 32 en 2xA100, optimizador AdamW, planificador coseno de 5e-5 a 5e-6 durante 30.000 pasos con 1.000 de warmup y mantenimiento posterior en 5e-6; el checkpoint exportado corresponde al paso 44.000 y usa la configuracion `pi05_robotwin_general`.

Los adaptadores expertos, uno por cada una de las 50 tareas, parten del LoRA `general/` y se ajustan durante 2.000 pasos sobre los datos de esa tarea con batch 32 y coseno de 2.5e-5 a 2.5e-6 con 100 pasos de warmup, bajo la configuracion `pi05_robotwin_expert`. Los datos provienen de RoboTwin 2.0 (`aloha-agilex`, conjunto `clean_50`, 50 demostraciones por tarea, 549.787 fotogramas, del dataset `TianxingChen/RoboTwin2.0`), con observaciones `AlohaInputs(adapt_to_pi=False)`, 14 dimensiones de articulaciones con deltas para los brazos y pinzas en valores absolutos. La normalizacion usa un unico `norm_stats.json` global calculado con 60.000 fotogramas aleatorios de todas las tareas, compartido entre el LoRA general y todos los expertos.

## Capacidades

- Generacion de acciones motoras para manipulacion bimanual en 14 dimensiones (deltas de articulaciones de brazos y pinzas absolutas).
- Polimorfismo por tarea: un adaptador experto para cada una de las 50 tareas de RoboTwin 2.0 (agarrar, colocar, apilar, abrir, pulsar, verter, transferir, etc.).
- Adaptador general utilizable como inicializacion para tareas nuevas mediante ajuste LoRA.
- Condicionamiento multimodal por vision: tres camaras simultaneas (`cam_high`, `cam_left_wrist`, `cam_right_wrist`).
- Integracion con el stack openpi y la configuracion de entrada `AlohaInputs`.
- No se mencionan en la informacion disponible capacidades de tool calling, agentes textuales, thinking mode, audio o habla.

## Casos de uso

- **Evaluacion de PEFT en manipulacion bimanual**: cargar el adaptador `general/` y los expertos con openpi y medir la tasa de exito en las 50 tareas `clean_50` de RoboTwin 2.0, comparando el arranque desde LoRA general frente al arranque desde `pi05_base`.
- **Punto de partida para tareas propias**: usar `general/` como inicializacion y aplicar 2.000 pasos de ajuste sobre las demostraciones de una tarea nueva con el mismo esquema de normalizacion global.
- **Ajuste fino con recursos limitados**: al entrenar solo 46 M de parametros LoRA sobre un modelo congelado, el coste de ajuste por tarea se reduce frente a reentrenar el modelo completo, con batch 32 y hardware de dos A100 segun la receta.
- **Simulacion de politicas en RoboTwin 2.0**: desplegar los adaptadores expertos en el simulador con el entorno `aloha-agilex` para reproducir resultados antes de transferir a hardware fisico.
- **Investigacion en transferencia entre tareas**: comparar la variante "experto desde general" con la variante "experto desde `pi05_base`" (`Fascetta/robotwin2-pi05-lora-experts`) para estudiar el efecto de la inicializacion intermedia.
- **Estandarizacion de pipelines de datos roboticos**: reutilizar el `norm_stats.json` global (60.000 fotogramas) como esquema de normalizacion comun en pipelines de entrenamiento propios dentro de RoboTwin 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe la receta de entrenamiento y las tareas; no incluye tasas de exito ni metricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 9,4 GB, pero el modelo base pi0.5 al que se aplican los LoRA no se distribuye aqui y su huella de inferencia no se especifica.
- GPU recomendadas: el entrenamiento se realizo con batch 32 en 2xA100. No se indican requisitos de inferencia.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo esta pensado para el stack openpi con configuraciones `pi05_robotwin_general` y `pi05_robotwin_expert`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Fascetta/robotwin2-pi05-lora-experts-from-general` (este) | LoRA sobre pi0.5, experto por tarea desde LoRA general | 46 M por adaptador, sobre base no especificado | No disponible | No disponible | No disponible | Hugging Face |
| `Fascetta/robotwin2-pi05-lora-experts` | LoRA sobre pi0.5, experto por tarea desde `pi05_base` | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Modelo base pi0.5 de openpi | Politica robotica base | No disponible | No disponible | No disponible | No disponible | openpi (referencia por el nombre, no verificable en la informacion) |

La unica diferencia documentada frente a `Fascetta/robotwin2-pi05-lora-experts` es el punto de partida de los adaptadores expertos: en este repositorio parten del LoRA general, no de `pi05_base`.

## Limitaciones y advertencias

- No se declara licencia en la informacion disponible: la reutilizacion comercial y la redistribucion deben aclararse con el autor antes de cualquier uso en produccion.
- Los adaptadores estan especializados en el simulador RoboTwin 2.0 (entorno `aloha-agilex`): su comportamiento fuera de esa configuracion, con otras camaras o con hardware fisico, no esta documentado.
- El control se expresa en 14 dimensiones de articulaciones con normalizacion cuantil dependiente de un `norm_stats.json` global; cambiar el esquema de datos invalida ese archivo y requiere recalcularlo.
- No hay tasas de exito publicadas, por lo que el rendimiento real frente a los expertos desde `pi05_base` no se puede verificar con los datos disponibles.
- No se indica el tamano ni el contexto del modelo base pi0.5, lo que impide estimar requisitos de inferencia solo con la model card.
- El autor indica que los expertos se entrenaron con 2.000 pasos sobre 50 demostraciones por tarea: la generalizacion a variaciones de escena no documentadas no esta garantizada.
- Riesgo de alucinacion o de comportamientos fuera de distribucion en tareas no similares a las 50 listadas: no se aportan datos al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Fascetta/robotwin2-pi05-lora-experts-from-general
- Repositorio relacionado con expertos desde `pi05_base`: https://huggingface.co/Fascetta/robotwin2-pi05-lora-experts
- Dataset RoboTwin 2.0 citado en la model card: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
- Proyecto openpi (referenciado en la model card, sin URL explicita): no disponible
