# lorn666/grpo_inkling2mini_search_r1_bs128_policy

## Resumen

`lorn666/grpo_inkling2mini_search_r1_bs128_policy` es una coleccion de adaptadores LoRA (PEFT, fp32) que constituyen los puntos de control de una ejecucion de aprendizaje por refuerzo en linea con GRPO sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El entrenamiento se realizo en la plataforma Tinker y sigue el esquema Search-R1 aplicado a busqueda multi-turno en Wikipedia: el modelo aprende a emitir llamadas de busqueda, incorporar los resultados y encadenar varios turnos de razonamiento antes de responder.

El repositorio no contiene un modelo completo, sino instantaneas de la politica en distintos pasos (`step-0050/`, `step-0075/`, ..., `step-0200/`), cada una con su `export_info.json` (paso, rutas de checkpoint en Tinker y ajustes de la ejecucion). La configuracion del adaptador deja `base_model_name_or_path` vacio, por lo que debe cargarse explicitamente sobre `thinkingmachines/Inkling-2-Mini`.

Su relevancia es acotada pero especifica: documenta una receta reproducible de RL para agentes de busqueda con LoRA de rango 32, 200 pasos de GRPO con 128 preguntas x 8 muestras por paso, y publica ademas los rollouts completos en un dataset separado. No hay licencia, idiomas ni ficha tecnica del modelo base declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador LoRA de rango 32; el repo ocupa 8,9 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores exportados en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA, fp32), con `export_info.json` por paso |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 entrenado sobre `thinkingmachines/Inkling-2-Mini` mediante GRPO (Group Relative Policy Optimization) en Tinker. La ejecucion comprende 200 pasos de optimizacion con lotes de 128 preguntas y 8 muestras por pregunta, es decir, 1024 rollouts generados por paso. El entorno de entrenamiento es Search-R1 con busqueda multi-turno en Wikipedia, de modo que la politica aprende a intercalar llamadas a la herramienta de busqueda con razonamiento intermedio.

Se publican instantaneas en `step-0050/` y, a partir de ahi, cada 25 pasos hasta `step-0200/`. Cada carpeta contiene el adaptador tal cual lo exporta `save_weights_external` de Tinker, junto con metadatos del paso y de los ajustes de la ejecucion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de preguntas ni si hubo fases adicionales de SFT o DPO previas al RL.

## Capacidades

- Generacion de texto con razonamiento multi-turno orientado a busqueda: la politica esta entrenada para emitir consultas de busqueda, leer resultados y continuar el razonamiento.
- Uso de herramientas (tool calling) en el formato propio de Search-R1 para consultas a Wikipedia.
- Encadenamiento de pasos (multi-step reasoning) con varias llamadas a la herramienta antes de la respuesta final.
- Aprendizaje por refuerzo aplicado sobre el modelo base: las capacidades heredadas de `Inkling-2-Mini` (codigo, matematicas, multilingue) no estan documentadas en la informacion disponible.
- No se declaran capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Investigacion sobre RL para agentes de busqueda: el repositorio sirve como referencia reproducible de una ejecucion GRPO con Search-R1, con hiperparametros y rollouts publicados para analizar la curva de aprendizaje entre `step-0050` y `step-0200`.
- Evaluacion de politicas intermedias: cargando distintos adaptadores por paso sobre el mismo modelo base se puede comparar como evoluciona la tasa de exito en preguntas que requieren busqueda antes y despues del entrenamiento.
- Respuesta a preguntas con recuperacion (RAG agentico): el adaptador puede integrarse en un pipeline que exponga una herramienta de busqueda tipo Wikipedia y deje que el modelo decida cuando consultarla y cuantas veces.
- Analisis de trayectorias de entrenamiento: el dataset de rollouts asociado (`grpo_inkling2mini_search_r1_bs128_rollout500`) permite estudiar recompensas, longitud de las trayectorias y patrones de uso de la herramienta.
- Punto de partida para ajuste posterior: al ser un adaptador PEFT de rango 32, se puede continuar el entrenamiento o combinarlo con otros adaptadores sobre el mismo modelo base sin duplicar el peso completo.
- Experimentos de ablacion sobre el numero de pasos de RL: la granularidad de 25 pasos entre instantaneas facilita seleccionar el checkpoint con mejor compromiso entre precision y coste de inferencia.
- Docencia y formacion en RL aplicado a LLM: los ficheros `export_info.json` y los rollouts permiten reconstruir la ejecucion paso a paso en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones de 7 benchmarks con 700 preguntas x 16 muestras, pero los resultados no se incluyen en el repositorio ni en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base `Inkling-2-Mini`, cuyos parametros no se detallan; el adaptador LoRA en fp32 anade una sobrecarga pequena respecto al peso base.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no se puede determinar sin conocer el tamano del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse con la libreria `peft` sobre `thinkingmachines/Inkling-2-Mini`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lorn666/grpo_inkling2mini_search_r1_bs128_policy` | Adaptador LoRA GRPO para busqueda | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| `thinkingmachines/Inkling-2-Mini` | Modelo base | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas Search-R1 sobre otros modelos base | Adaptadores LoRA GRPO | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican terminos de uso comercial ni restricciones, lo que impide asumir su reutilizacion en produccion sin consultar al autor y al modelo base.
- El adaptador no es autonomo: requiere `thinkingmachines/Inkling-2-Mini` y la configuracion deja `base_model_name_or_path` vacio, por lo que hay que fijar el modelo base manualmente al cargarlo.
- Especializacion estrecha: el RL se limita a busqueda multi-turno en Wikipedia; el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad de las respuestas ni de uso correcto de la herramienta.
- Sin datos de sesgos, idiomas ni contexto maximo: no es posible valorar su comportamiento multilingue ni su robustez en conversaciones largas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.
- Los pesos del adaptador estan en fp32, lo que incrementa el espacio en disco respecto a una exportacion en precision reducida.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/lorn666/grpo_inkling2mini_search_r1_bs128_policy
- Dataset de rollouts y evaluaciones: https://huggingface.co/datasets/lorn666/grpo_inkling2mini_search_r1_bs128_rollout500
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
