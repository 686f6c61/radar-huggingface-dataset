# austinpatel/pi05_libero_gen_spatial_combination_lora

## Resumen

`pi05_libero_gen_spatial_combination_lora` es un checkpoint de ajuste fino mediante LoRA del modelo de robotica `pi05_base` de Physical Intelligence, entrenado para la tarea LIBERO-Gen Spatial Combination dentro del proyecto Behavior Prompting. Lo publica el usuario austinpatel y se distribuye como checkpoint nativo de openpi en formato Orbax, no como pesos de un modelo de lenguaje convencional.

El modelo resuelve el problema de control robotico guiado por instrucciones y ejemplos en contexto: dado un prompt de comportamiento y una observacion del entorno, predice acciones de manipulacion. Su relevancia radica en que demuestra que un ajuste LoRA de bajo coste sobre la base pi0.5 puede especializarse en una combinacion espacial concreta del benchmark LIBERO-Gen manteniendo la licencia permisiva de openpi.

El repositorio ocupa 9.6 GB e incluye `params/`, `train_state/`, `assets/` y metadatos de un unico paso de entrenamiento (step 99999). No es un modelo de proposito general: es un artefacto de investigacion para reproducir los experimentos del paper asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de politica robotica pi0.5 (base PaliGemma) con adaptadores LoRA; arquitectura exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta ademas a los Gemma Terms of Use) |
| Formato de pesos | Orbax (checkpoint nativo de openpi) |

## Arquitectura y entrenamiento

El checkpoint es un ajuste LoRA sobre `physical-intelligence/pi05_base`, un modelo de politica para manipulacion robotica construido sobre PaliGemma. La model card no detalla la arquitectura interna ni el numero de parametros del backbone; solo indica que se trata de un checkpoint de openpi con estructura de directorio de paso de entrenamiento (`params/`, `train_state/`, `assets/`, `_CHECKPOINT_METADATA`).

El entrenamiento se realizo con la configuracion `pi05_libero_gen_spatial_combination_lora` de un fork de openpi, experimento `pi05_libero_gen_spatial_combination_lora_seed0_v1`, hasta el step 99999, sobre el dataset `austinpatel/libero_gen_spatial_combination_train_openpi`. No se especifican el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El metodo de ajuste es LoRA, lo que reduce el coste de entrenamiento frente a un fine-tuning completo.

## Capacidades

- Generacion de acciones de manipulacion robotica condicionadas por instrucciones en lenguaje natural y observaciones del entorno.
- Behavior prompting: uso de ejemplos de comportamiento en contexto para guiar la politica.
- Especializacion en la tarea LIBERO-Gen Spatial Combination del benchmark LIBERO.
- Integracion con el ecosistema openpi para servir y evaluar el checkpoint.
- Capacidades de vision derivadas del backbone PaliGemma (no detalladas en la model card).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion reproducible en LIBERO-Gen: cargar el checkpoint en el fork `liberogen` de openpi y ejecutar la evaluacion de la tarea Spatial Combination siguiendo `docs/libero_openpi.md`, para comparar resultados con la linea base pi05_base.
- Investigacion en behavior prompting: usar el modelo como referencia para estudiar como los ejemplos en contexto modifican el comportamiento de una politica de manipulacion entrenada con LoRA.
- Punto de partida para nuevos ajustes LoRA: reutilizar `params/` como inicializacion en experimentos de especializacion sobre otras combinaciones del benchmark, aprovechando el bajo coste de LoRA.
- Reanudacion de entrenamiento: el directorio `train_state/` permite continuar el entrenamiento desde el step 99999 en el fork de openpi.
- Validacion de pipelines de robotica: integrar el checkpoint en un entorno de simulacion para probar el flujo completo de observacion, inferencia y ejecucion de acciones antes de pasar a hardware real.
- Reproduccion de resultados del paper: servir el modelo con openpi y ejecutar los scripts del repositorio `real-stanford/behavior_prompting` para verificar las cifras publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 9.6 GB; el espacio en disco necesario para descargar el checkpoint completo es de al menos 10 GB.
- Para inferencia puede excluirse `train_state/` con `--exclude "train_state/*"`, reduciendo el tamano descargado.
- VRAM estimada para inferencia: no disponible (depende del backbone pi05_base y del tipo de cuantizacion, no especificados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi (formato Orbax); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_libero_gen_spatial_combination_lora | no disponible | no disponible | LIBERO-Gen Spatial Combination | Apache-2.0 + Gemma Terms | Hugging Face (austinpatel) |
| pi05_base (Physical Intelligence) | no disponible | no disponible | Politica robotica general | no disponible | Hugging Face (physical-intelligence) |
| Otros checkpoints LoRA de Behavior Prompting | no disponible | no disponible | Otras combinaciones LIBERO-Gen | no disponible | no disponible |

La comparativa se limita al modelo base y a los checkpoints del mismo proyecto; no se dispone de datos de rendimiento ni de especificaciones numericas para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es un checkpoint especializado en una unica tarea del benchmark LIBERO-Gen; no es un modelo de proposito general y su uso fuera de ese dominio no esta validado.
- No hay informacion sobre sesgos, tasas de alucinacion ni robustez fuera de distribucion.
- El formato Orbax requiere el fork `liberogen` de openpi y una configuracion de entrenamiento concreta; no es directamente compatible con herramientas de inferencia estandar de LLM.
- La licencia Apache-2.0 se complementa con los Gemma Terms of Use por derivar de PaliGemma; es necesario revisar ambas para uso comercial.
- El repositorio incluye `train_state/`, innecesario para inferencia y responsable de parte del tamano de 9.6 GB.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/austinpatel/pi05_libero_gen_spatial_combination_lora
- Paper: https://huggingface.co/papers/2606.30457
- Codigo: https://github.com/real-stanford/behavior_prompting
- Documentacion de evaluacion: https://github.com/real-stanford/behavior_prompting/blob/main/docs/libero_openpi.md
- Fork de openpi: https://github.com/austinapatel/openpi
- openpi original: https://github.com/Physical-Intelligence/openpi
- Dataset: https://huggingface.co/datasets/austinpatel/libero_gen_spatial_combination_train_openpi
- Modelo base: https://huggingface.co/physical-intelligence/pi05_base
