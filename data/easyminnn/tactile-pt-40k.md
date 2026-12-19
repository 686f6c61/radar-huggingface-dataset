# easyminnn/tactile-pt-40k

## Resumen

Tactile PT 40k es un checkpoint de preentrenamiento tactil derivado de Cosmos3-Nano, publicado por el usuario easyminnn en Hugging Face. El modelo combina la base Cosmos3-Nano con una "tactile tower" adicional y se entrena para predecir latentes tactiles congelados de UTT (preserve_v3_s4_100k) mediante flow matching, dentro de un pipeline de robotica y aprendizaje por imitacion.

El repositorio contiene unicamente los pesos del modelo (sin estado del optimizador) de una ejecucion de preentrenamiento distribuida en 8 GPU, con dos checkpoints: paso 30.000 y paso 40.000 (final). El formato es un checkpoint distribuido de PyTorch (DCP) con 8 shards y fichero de metadatos, tal como lo genera Cosmos Framework.

Su relevancia es acotada pero especifica: es un artefacto experimental de investigacion para quien trabaje en representaciones tactiles multimodales con la receta `action_policy_mt9_utt_nano_robot_focus`. No es un modelo de proposito general y no esta pensado para inferencia de texto o conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3-Nano base + tactile tower adicional; flujo de prediccion de latentes tactiles por flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (licencia del modelo base) |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP), 8 shards + `.metadata` |

## Arquitectura y entrenamiento

El modelo parte de Cosmos3-Nano y anade un modulo tactil ("tactile tower") entrenado para predecir latentes tactiles congelados de UTT `preserve_v3_s4_100k` mediante flow matching. La receta de entrenamiento es `action_policy_mt9_utt_nano_robot_focus`, con batch global de 512, 40.000 pasos y un LR pico de 2e-5, aplicando un multiplicador de 5x a los modulos nuevos.

El entrenamiento se ejecuto en 8 GPU y produjo checkpoints en los pasos 30.000 y 40.000. El codigo asociado esta en la rama `mt9-alin-dev`, tag `tactile-pt-40k-b300x8`. No se detalla en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Prediccion de latentes tactiles mediante flow matching sobre la representacion UTT congelada.
- Preentrenamiento para politicas de accion en entornos robotizados (receta `action_policy_mt9_utt_nano_robot_focus`).
- Integracion con Cosmos Framework para carga de checkpoints distribuidos DCP.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes o multilingue.

## Casos de uso

- Investigacion en representaciones tactiles: usar los latentes UTT predichos como objetivo de entrenamiento para modelos de manipulacion robotica.
- Aprendizaje por imitacion en robotica: partir de este checkpoint como inicializacion para politicas de accion en tareas de contacto fisico.
- Fine-tuning de tacto simulado a real: emplear el checkpoint de paso 40.000 como base y adaptar con datos propios de sensores tactiles.
- Experimentos de flow matching multimodal: reutilizar la arquitectura Cosmos3-Nano + tactile tower para comparar objetivos de prediccion de latentes.
- Reproduccion de la receta: cargar el checkpoint con Cosmos Framework (rama `mt9-alin-dev`, tag `tactile-pt-40k-b300x8`) para validar el pipeline de 8 GPU.
- Analisis comparativo de checkpoints intermedios: contrastar el paso 30.000 frente al 40.000 para estudiar la convergencia del preentrenamiento tactil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 384,7 GB en 8 shards DCP, lo que implica un almacenamiento considerable y una carga en paralelo entre dispositivos.
- El entrenamiento se realizo en 8 GPU (tag `tactile-pt-40k-b300x8` sugiere B300 x8), por lo que la inferencia o continuacion del entrenamiento requiere un entorno multi-GPU equivalente.
- No se dispone de estimaciones de VRAM por cuantizacion ni de rendimiento en GPU de consumo.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencias o throughput.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo listo para produccion ni para tareas generales de lenguaje.
- No se especifican sesgos, tasas de alucinacion ni cobertura idiomatica.
- La licencia aplicable es OpenMDW-1.1 (la del modelo base); conviene revisar sus terminos para uso comercial.
- El formato DCP con 8 shards exige Cosmos Framework o herramientas compatibles; no es directamente cargable en runtimes habituales de inferencia.
- No se incluye estado del optimizador, por lo que reanudar el entrenamiento exactamente desde el paso 40.000 requiere reconstruir el estado.
- El repositorio no documenta pipeline, idiomas ni parametros, lo que limita su evaluacion rapida.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/tactile-pt-40k
- Codigo asociado: rama `mt9-alin-dev`, tag `tactile-pt-40k-b300x8` (repositorio no enlazado en la informacion disponible)
