# IndiaTechTeamSL2/tictactoe-act-lang

## Resumen

`tictactoe-act-lang` es una política de control robótico entrenada con LeRobot y publicada en Hugging Face por el usuario IndiaTechTeamSL2. No se trata de un modelo de lenguaje generativo, sino de un modelo de imitación (imitation learning) del tipo ACT (Action Chunking with Transformers), tal y como indica la etiqueta `act_lang` y la librería `lerobot`. Su función es mapear observaciones (típicamente imágenes de cámara y estado de las articulaciones) a secuencias de acciones motoras, en este caso entrenado sobre el dataset `tictactoe-r2-v2_1`, lo que sugiere una tarea de manipulación relacionada con el juego del tres en raya.

El modelo cuenta con 51.674.294 parámetros (unos 51,7 millones), un tamaño muy reducido en comparación con los grandes modelos de lenguaje, coherente con su naturaleza de política de control para un robot concreto. Los pesos se distribuyen en formato `safetensors` y el repositorio ocupa 6,2 GB, un tamaño elevado respecto al número de parámetros que probablemente se explica por los checkpoints y artefactos adicionales del entrenamiento. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones relevantes.

Su relevancia es acotada: es un artefacto de investigación o experimentación en robótica de imitación, con 18 descargas y sin likes, lo que refleja un uso muy minoritario. No dispone de información sobre idiomas ni de una model card completa (el propio autor dejó la plantilla sin actualizar con el aviso "Model type not recognized"). Resulta útil como ejemplo reproducible de entrenamiento ACT con LeRobot, pero no como componente de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación de LeRobot |
| Parametros totales | 51.674.294 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ACT, un transformer diseñado para aprendizaje por imitación que predice "chunks" de acciones (secuencias de varios pasos de control) a partir de observaciones visuales y propioceptivas, en lugar de una única acción por paso. Esta aproximación reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El sufijo `lang` en el nombre del modelo y la etiqueta `act_lang` sugieren una variante con condicionamiento por lenguaje, aunque la model card no detalla la implementación concreta ni confirma esta hipótesis.

El entrenamiento se realizó con el script `lerobot.scripts.train` sobre el dataset `IndiaTechTeamSL2/tictactoe-r2-v2_1`, presumiblemente compuesto por demostraciones teleoperadas de la tarea. No se especifican el número de episodios, el número de tokens (no aplica), la composición del dataset ni si hubo refinamiento con RLHF o DPO (no procede en este tipo de políticas). La model card no documenta innovaciones técnicas adicionales ni detalles de preprocesado.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones motoras a partir de observaciones visuales y de estado.
- Predicción de chunks de acciones, lo que permite ejecutar varios pasos de control con una sola inferencia.
- Integración nativa con el ecosistema LeRobot (`lerobot.record`, `lerobot.scripts.train`).
- Entrenado específicamente para la tarea del dataset `tictactoe-r2-v2_1`; no se documenta generalización a otras tareas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni de generación de texto.
- No se documentan modos especiales (thinking, visión general, audio); la visión se limita a la observación del entorno robótico.

## Casos de uso

- Reproducción de experimentos de imitación robótica: sirve como checkpoint de referencia para comparar variantes ACT en la tarea del tres en raya dentro de un laboratorio.
- Evaluación de políticas con LeRobot: se puede ejecutar `lerobot.record` con `--policy.path` apuntando a este repositorio para medir la tasa de éxito en el robot `so100_follower`.
- Base para fine-tuning en tareas de manipulación similares: al ser un modelo pequeño (51,7 M de parámetros), es viable reentrenarlo con un dataset propio de demostraciones.
- Docencia y formación: ejemplo práctico y ligero de un pipeline completo de entrenamiento e inferencia con LeRobot.
- Prototipado de control de bajo coste: su reducido tamaño permite desplegarlo en hardware modesto junto a un robot de sobremesa.
- Investigación en condicionamiento por lenguaje para robótica: si la variante `act_lang` incorpora instrucciones textuales, puede usarse para estudiar cómo el lenguaje guía la política de acciones.
- Validación de infraestructura de despliegue: útil para probar flujos de carga de checkpoints `safetensors` en entornos de robótica antes de escalar a políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en fp32 el peso ronda los 0,2 GB, por lo que cabría en cualquier GPU consumer con holgura.
- GPU recomendadas: no disponible; por tamaño, una RTX 3060 o superior sería suficiente, aunque no hay validación publicada.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot.record`) es el método documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tictactoe-act-lang | 51,7 M | no aplica | ACT para tres en raya | apache-2.0 | Hugging Face (18 descargas) |
| Políticas ACT genéricas de LeRobot | variable | no aplica | Imitación robótica | según checkpoint | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | Imitación robótica | según checkpoint | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Model card incompleta: el autor no actualizó la plantilla y no documenta detalles de entrenamiento, dataset ni evaluación.
- Especialización extrema: entrenado para una única tarea (tres en raya) y un robot concreto; no generaliza a otros entornos sin reentrenamiento.
- Sin métricas publicadas: no hay tasas de éxito ni benchmarks que permitan valorar su calidad real.
- Riesgo de sobreajuste al dataset de demostraciones, habitual en políticas de imitación con pocos episodios.
- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o similares.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el comportamiento del robot en producción.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas, ya que no aplican en el sentido habitual a este tipo de modelo.
- Advertencia de seguridad: cualquier despliegue físico debe incluir límites de par, paradas de emergencia y validación en entorno simulado antes de operar con personas cerca.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndiaTechTeamSL2/tictactoe-act-lang
- Dataset de entrenamiento: https://huggingface.co/datasets/IndiaTechTeamSL2/tictactoe-r2-v2_1
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
