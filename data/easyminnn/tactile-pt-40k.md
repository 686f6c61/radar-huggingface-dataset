# easyminnn/tactile-pt-40k

## Resumen

Tactile PT 40k es un checkpoint de preentrenamiento táctil derivado de Cosmos3-Nano, publicado por el usuario easyminnn. El modelo parte de la base Cosmos3-Nano (NVIDIA) y anade una torre táctil entrenada mediante flow matching contra latentes congelados del codificador UTT `preserve_v3_s4_100k`. El objetivo es dotar a un modelo generativo de mundo de capacidad para modelar senales de contacto y presion, un modalidad poco cubierta en los modelos fundacionales multimodales habituales.

El repositorio contiene unicamente pesos (sin estado del optimizador) de una ejecucion de preentrenamiento en 8 GPU, con dos checkpoints: paso 20.000 y paso 40.000 (final). La receta empleada es `action_policy_mt9_utt_nano_robot_focus`, con batch global de 512 y 40.000 pasos a un LR pico de 2e-5 (modulos nuevos a 5x). El checkpoint se distribuye en formato PyTorch DCP con 8 shards.

La relevancia actual es acotada: se trata de un artefacto de investigacion, con cero descargas y cero likes en el momento de la consulta, sin model card detallada sobre capacidades, benchmarks o uso previsto. Resulta de interes para equipos que trabajen en robotica con percepcion tactil y quieran reutilizar la inicializacion Cosmos3-Nano con una torre táctil ya preentrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3-Nano (transformer generativo) + torre táctil anadida; flow matching sobre latentes UTT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (licencia del modelo base, segun el autor) |
| Formato de pesos | PyTorch distributed checkpoint (DCP), 8 shards + `.metadata` |

## Arquitectura y entrenamiento

El modelo se construye sobre Cosmos3-Nano, un modelo generativo de la familia Cosmos de NVIDIA, e incorpora una torre táctil adicional entrenada por flow matching contra latentes congelados del codificador UTT `preserve_v3_s4_100k`. La supervision se realiza en el espacio latente de UTT, no en el espacio de senal cruda, lo que condiciona la representacion aprendida a la del codificador congelado. La receta de entrenamiento es `action_policy_mt9_utt_nano_robot_focus`, lo que sugiere un enfoque orientado a politica de accion y robotica.

El preentrenamiento se ejecuto durante 40.000 pasos con batch global de 512 y un LR pico de 2e-5, aplicando un multiplicador de 5x a los modulos nuevos (la torre táctil). Se trata de una ejecucion en 8 GPU con checkpoints intermedios en el paso 20.000 y el paso 40.000 (final). El repositorio ocupa 128,2 GB, coherente con un checkpoint DCP de 8 shards sin estado del optimizador. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Modelado de senales tactiles en el espacio latente de UTT `preserve_v3_s4_100k`.
- Inicializacion a partir de Cosmos3-Nano, por lo que hereda el comportamiento base del modelo generativo de Cosmos (no documentado en la informacion disponible).
- Orientacion a politica de accion en entornos robotizados, segun la receta `action_policy_mt9_utt_nano_robot_focus`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingues en la informacion disponible.
- No se documenta modo thinking, vision, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion en robotica con percepcion tactil: el checkpoint sirve como punto de partida para tareas de manipulacion que requieran modelar contacto y presion, aprovechando la torre táctil ya preentrenada sobre latentes UTT.
- Fine-tuning de politicas de accion: al haberse entrenado con la receta `action_policy_mt9_utt_nano_robot_focus`, es adecuado como inicializacion para políticas que mapeen observaciones (incluida la tactil) a acciones.
- Experimentos de flow matching en espacio latente: util para comparar la calidad de la representacion UTT frente a alternativas en tareas de generacion condicionada por tacto.
- Reproducibilidad de entrenamiento a escala: los checkpoints en pasos 20k y 40k permiten estudiar la evolucion del aprendizaje y validar recetas de preentrenamiento en 8 GPU.
- Base para modelos de mundo multimodales: al partir de Cosmos3-Nano, puede integrarse en pipelines que combinen vision y tacto para simulacion o planificacion.
- Evaluacion de transferencia desde modelos generativos de mundo a robotica: permite medir cuanto de la representacion base de Cosmos se conserva tras anadir la modalidad tactil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 128,2 GB en formato DCP de 8 shards, lo que da una cota inferior del orden de decenas de GB en precision completa, pero no se especifica el desglose por componente.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 8 GPU (tag `b300x8`), pero no se detalla el modelo exacto.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del checkpoint sugiere que no cabe en GPU de consumo sin cuantizacion, y no se documentan formatos cuantizados.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El formato DCP requiere cargarlo con el framework Cosmos o con herramientas de PyTorch Distributed Checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad táctil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tactile PT 40k | no disponible | no disponible | Si (torre UTT) | OpenMDW-1.1 | Hugging Face (0 descargas) |
| Cosmos3-Nano | no disponible | no disponible | No | OpenMDW-1.1 | NVIDIA Cosmos |
| Alternativas tactiles open source | no disponible | no disponible | Parcial | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto de investigacion sin documentacion de uso previsto, sin benchmarks y sin descargas registradas; no hay evidencia de calidad en tareas downstream.
- Solo se distribuyen pesos, sin estado del optimizador, por lo que no es directamente reanudable el entrenamiento desde el paso 40.000 sin reconstruir el estado.
- La licencia indicada es OpenMDW-1.1, heredada del modelo base; conviene verificar los terminos exactos antes de uso comercial, ya que la model card no los detalla.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma.
- El formato DCP de 8 shards exige herramientas especificas de carga; no hay versiones GGUF ni safetensors listas para uso.
- La dependencia de los latentes congelados de UTT `preserve_v3_s4_100k` implica que el modelo esta acoplado a ese codificador concreto.
- No se especifican requisitos de hardware ni recetas de inferencia, lo que dificulta su adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/tactile-pt-40k
- Codigo (rama y tag citados en la model card): rama `mt9-alin-dev`, tag `tactile-pt-40k-b300x8` (repositorio no enlazado en la informacion disponible)
- Modelo base Cosmos3-Nano: no disponible en la informacion proporcionada
- Paper o blog de UTT `preserve_v3_s4_100k`: no disponible
- Demo: no disponible
