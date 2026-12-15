# lorn666/sft_grpo_last1_125_inkling2mini_search_r1_policy

## Resumen

`lorn666/sft_grpo_last1_125_inkling2mini_search_r1_policy` es un conjunto de adaptadores LoRA (PEFT) publicados por el usuario lorn666 sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo completo, sino una serie de snapshots de un proceso de fine-tuning supervisado (SFT) realizado sobre los propios rollouts de una ejecución de RL GRPO orientada a busqueda multi-turno en Wikipedia (Search-R1). El entrenamiento se hizo con la libreria Tinker, con un LoRA de rango 32 inicializado desde cero y el optimizador del run de RL (AdamW con betas 0.9/0.95 y learning rate constante de 1.6e-4).

El interes tecnico del repositorio es metodologico: documenta un ciclo de SFT sobre trayectorias generadas por la propia politica durante un run de RL, con actualizaciones ciclicas sobre los pasos del RL (step 125) y 150 actualizaciones totales. Se publican checkpoints cada 25 pasos (`step-0025/` a `step-0150/`), cada uno con su adaptador LoRA en fp32 y un `export_info.json` con metadatos del checkpoint. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base `thinkingmachines/Inkling-2-Mini` no detalla arquitectura en la informacion proporcionada) |
| Parametros totales | no disponible (adaptador LoRA rango 32 sobre el modelo base; el tamano del repo es 1.5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptadores en fp32; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PEFT LoRA adapters (safetensors) exportados por `save_weights_external` de Tinker, en fp32 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 (inicializado desde cero) sobre `thinkingmachines/Inkling-2-Mini`, entrenado con SFT sobre los rollouts de una ejecucion online de RL GRPO con Search-R1 (busqueda multi-turno en Wikipedia). Cada actualizacion de SFT utiliza todas las trayectorias del paso de RL 125, cicladas en orden a lo largo de 150 actualizaciones (u = 1..150); la perdida es la NLL media por token de los tokens muestreados por el modelo. Se emplea el mismo optimizador del run de RL: AdamW con betas (0.9, 0.95) y learning rate constante de 1.6e-4.

Se publican snapshots cada 25 actualizaciones (`step-0025`, `step-0050`, ..., `step-0150`). Cada carpeta contiene el adaptador LoRA en fp32 tal y como lo exporta `save_weights_external` de Tinker, junto con `export_info.json` (paso, rutas de checkpoint de Tinker y ajustes del run). El `config` del adaptador deja `base_model_name_or_path` vacio, por lo que debe cargarse explicitamente sobre `thinkingmachines/Inkling-2-Mini`. Los datos de entrenamiento (rollouts del run de RL) estan publicados en `lorn666/grpo_inkling2mini_search_r1_bs128_rollout500`, y los snapshots de la politica RL en los mismos pasos en `lorn666/grpo_inkling2mini_search_r1_bs128_policy`.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base `thinkingmachines/Inkling-2-Mini` (capacidades especificas del base no disponibles en la informacion proporcionada).
- Busqueda multi-turno en Wikipedia como habilidad entrenada especificamente en este run (Search-R1): el modelo aprende a emitir consultas y consumir resultados a lo largo de varios turnos.
- Aprendizaje por refuerzo con GRPO sobre trayectorias propias, seguido de SFT sobre esas trayectorias.
- No se documentan capacidades de tool calling generico, agentes, vision, audio ni modo de razonamiento extendido mas alla de lo implicito en el modelo base.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion de metodos de SFT sobre rollouts de RL: el repositorio permite reproducir el ciclo RL (GRPO) -> SFT sobre trayectorias propias y comparar los checkpoints `step-0025` a `step-0150` para estudiar la degradacion o mejora de la politica a lo largo del SFT.
- Estudio de Search-R1: util como referencia para experimentos de busqueda multi-turno en Wikipedia con politicas entrenadas por RL, evaluando el efecto del SFT posterior sobre la calidad de las consultas y respuestas.
- Analisis de checkpoints intermedios: los snapshots cada 25 pasos permiten trazar curvas de rendimiento y detectar sobreajuste o colapso de la politica durante el SFT.
- Reproduccion de pipelines con Tinker: el `export_info.json` y las rutas de checkpoint documentan los ajustes del run (optimizador, learning rate, ciclado de pasos), lo que facilita replicar el entrenamiento en infraestructura Tinker.
- Base para experimentos de adaptadores LoRA de rango 32: sirve como punto de partida para comparar rangos, tasas de aprendizaje o esquemas de ciclado sobre el mismo modelo base.
- Evaluacion de la interaccion entre RL y SFT: al disponer de los rollouts (`grpo_inkling2mini_search_r1_bs128_rollout500`) y de los snapshots de la politica RL (`grpo_inkling2mini_search_r1_bs128_policy`), se pueden medir diferencias entre la politica RL original y la politica tras SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base `thinkingmachines/Inkling-2-Mini` y de la cuantizacion elegida; el adaptador LoRA en fp32 ocupa una fraccion del repositorio de 1.5 GB.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT (safetensors) y debe cargarse sobre `thinkingmachines/Inkling-2-Mini`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores LoRA de SFT sobre rollouts de RL para busqueda multi-turno) en la informacion disponible.

## Limitaciones y advertencias

- El adaptador deja `base_model_name_or_path` vacio en su configuracion: es obligatorio cargarlo explicitamente sobre `thinkingmachines/Inkling-2-Mini` o fallara la carga.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion, ni del adaptador ni del modelo base.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- El entrenamiento se hizo sobre rollouts de un unico run de RL (paso 125, 128 preguntas x 8): el dominio esta acotado a busqueda en Wikipedia y puede no generalizar a otras tareas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un SFT sobre trayectorias propias, puede heredar y amplificar los sesgos del modelo base y de la politica RL.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de validacion ni de calidad en produccion.
- No se documentan resultados de benchmarks, por lo que no hay garantia empirica de rendimiento.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/lorn666/sft_grpo_last1_125_inkling2mini_search_r1_policy
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de rollouts: https://huggingface.co/datasets/lorn666/grpo_inkling2mini_search_r1_bs128_rollout500
- Snapshots de la politica RL: https://huggingface.co/lorn666/grpo_inkling2mini_search_r1_bs128_policy
