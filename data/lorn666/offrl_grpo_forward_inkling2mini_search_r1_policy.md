# lorn666/offrl_grpo_forward_inkling2mini_search_r1_policy

## Resumen

`lorn666/offrl_grpo_forward_inkling2mini_search_r1_policy` es una coleccion de adaptadores LoRA (PEFT, fp32) que documentan una replicacion offline de un entrenamiento con aprendizaje por refuerzo (GRPO) sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El autor, `lorn666`, reproduce la actualizacion de politica de una ejecucion online de RL aplicada sobre las trayectorias ya almacenadas de esa misma ejecucion, en lugar de generar rollouts nuevos.

El experimento se enmarca en el paradigma Search-R1: razonamiento multi-turno con busqueda en Wikipedia, donde el modelo alterna pasos de pensamiento con llamadas a una herramienta de busqueda. La relevancia tecnica reside en que demuestra un flujo de RL offline reproducible sobre la infraestructura Tinker, con checkpoints exportados cada 25 actualizaciones (`step-0025/`, `step-0050/`, ...) hasta el paso 125.

No se dispone de informacion publica sobre arquitectura, tamano de parametros, contexto ni licencia del modelo base en la informacion proporcionada; los adaptadores son incrementales y requieren cargarse sobre `thinkingmachines/Inkling-2-Mini`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `thinkingmachines/Inkling-2-Mini`; adaptadores LoRA PEFT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptadores exportados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Adaptadores PEFT LoRA en fp32 (`save_weights_external` de Tinker) + `export_info.json` por carpeta de paso |
| Rango LoRA | 32 |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Pasos exportados | Cada 25 actualizaciones: `step-0025/`, `step-0050/`, ... hasta 125 |

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA de rango 32 sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El entrenamiento es un RL offline que reproduce la actualizacion de una ejecucion GRPO online sobre sus propios rollouts almacenados: para cada paso `t` (de 1 a 125) se hace una pasada SFT sobre todas las trayectorias de ese paso (128 preguntas x 8 muestras, correctas o incorrectas) en el orden original de la ejecucion de RL.

La funcion de perdida es `importance_sampling` de Tinker sin recorte (unclipped), con ratio entre la politica actual y los log-probs almacenados de la politica de RL que genero el rollout, y con las ventajas centradas por grupo almacenadas; las trayectorias con ventaja cero se descartan. El optimizador es AdamW con betas (0.9, 0.95) y learning rate constante de 1.6e-4. La tarea subyacente es Search-R1 multi-turno con busqueda en Wikipedia.

## Capacidades

- Razonamiento multi-turno con llamadas a herramienta de busqueda (Wikipedia), segun la tarea Search-R1 del entrenamiento.
- Generacion de texto y razonamiento intercalado con acciones de busqueda (estilo agente).
- Adaptacion de politica via LoRA sobre el modelo base; las capacidades heredadas dependen de `thinkingmachines/Inkling-2-Mini`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio, tool calling generico o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en RL offline: reproducir y comparar la actualizacion de una politica GRPO a partir de rollouts almacenados sin necesidad de nuevos rollouts, usando los checkpoints cada 25 pasos.
- Estudio de estabilidad de `importance_sampling` sin recorte: analizar como evoluciona la desviacion entre politica actual y politica de muestreo a lo largo de 125 actualizaciones.
- Evaluacion de Search-R1 multi-turno: cargar los adaptadores sobre `thinkingmachines/Inkling-2-Mini` y medir el rendimiento en preguntas que requieren busqueda en Wikipedia.
- Reproducibilidad de experimentos: el dataset de rollouts (`grpo_inkling2mini_search_r1_bs128_rollout500`) y las snapshots de politica online permiten auditar la correspondencia entre RL online y RL offline.
- Fine-tuning incremental de bajo coste: al ser adaptadores LoRA de rango 32, se pueden aplicar sobre el modelo base sin duplicar pesos completos.
- Analisis de trayectorias con ventaja cero: el descarte de estas trayectorias documenta el efecto del filtrado por ventaja en el aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parametros no se especifican).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los adaptadores son PEFT LoRA en fp32; se cargan con la libreria `peft` sobre el modelo base. Opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para estos artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de datos de parametros, contexto, rendimiento ni licencia del modelo base ni de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los adaptadores tienen `base_model_name_or_path` vacio en la configuracion: es obligatorio cargarlos explicitamente sobre `thinkingmachines/Inkling-2-Mini`.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- El entrenamiento es offline sobre rollouts de una unica ejecucion GRPO; el rendimiento fuera de la distribucion de esas trayectorias no esta caracterizado.
- La perdida `importance_sampling` sin recorte puede producir actualizaciones de alta varianza; no se documentan metricas de estabilidad.
- El descarte de trayectorias con ventaja cero reduce el conjunto efectivo de entrenamiento y puede sesgar hacia ejemplos con senal de recompensa no nula.
- No hay benchmarks publicados ni informacion sobre sesgos, alucinacion o cobertura linguistica.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lorn666/offrl_grpo_forward_inkling2mini_search_r1_policy
- Dataset de rollouts: https://huggingface.co/datasets/lorn666/grpo_inkling2mini_search_r1_bs128_rollout500
- Snapshots de politica RL online: https://huggingface.co/lorn666/grpo_inkling2mini_search_r1_bs128_policy
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
