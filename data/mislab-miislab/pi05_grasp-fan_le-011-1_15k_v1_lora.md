# MISLab-MiiSLab/pi05_grasp-fan_Le-011-1_15k_v1_Lora

## Resumen

`pi05_grasp-fan_Le-011-1_15k_v1_Lora` es un adaptador LoRA publicado por MISLab-MiiSLab sobre el modelo base `lerobot/pi05_base`, un modelo de robótica de la familia pi0 de LeRobot. El repositorio no contiene un modelo completo, sino los pesos incrementales de un ajuste fino con PEFT (0,2 GB en safetensors), orientado a una tarea concreta de manipulación identificada por el nombre del checkpoint: agarre de un ventilador (`grasp-fan`), aparentemente asociado a una tarea o variante `Le-011-1` y a un entrenamiento de 15.000 pasos (`15k`).

El interés de la ficha es limitado pero claro: se trata de un artefacto experimental de investigación en robótica, con cero descargas y cero likes en el momento de la consulta, y una model card que es la plantilla por defecto de Hugging Face sin rellenar. No hay información pública sobre arquitectura, datos de entrenamiento, licencia ni resultados. Cualquier uso en producción exigiría auditar primero el modelo base `lerobot/pi05_base` y el código de entrenamiento del autor.

La relevancia actual es la del ecosistema LeRobot: adaptadores LoRA pequeños que especializan políticas robóticas generalistas en tareas de manipulación específicas, un patrón cada vez más común para reutilizar modelos de visión-lenguaje-acción sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre `lerobot/pi05_base`; la arquitectura del modelo base no se detalla en la información proporcionada) |
| Parametros totales | no disponible (el repositorio pesa 0,2 GB y contiene solo los pesos del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería PEFT, versión 0.21.0) |
| Modelo base | `lerobot/pi05_base` (referenciado como `base_model:adapter`) |
| Tipo de artefacto | adaptador LoRA (PEFT) |
| Tamano del repositorio | 0,2 GB |
| Fecha de creacion | 2026-12-15 |
| Fecha de actualizacion | 2026-12-15 |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura del modelo base ni sobre el procedimiento de ajuste. Los únicos datos técnicos verificables son los metadatos del repositorio: se trata de un adaptador LoRA entrenado con PEFT 0.21.0 sobre `lerobot/pi05_base`, lo que implica que el modelo completo no se distribuye aquí y que la inferencia requiere cargar el base y aplicar el adaptador.

El nombre del checkpoint sugiere un ajuste fino de 15.000 pasos (`15k`) para una tarea de agarre de ventilador (`grasp-fan`), probablemente dentro de un conjunto de experimentos etiquetado `Le-011-1` y versionado como `v1`. No se especifican hiperparámetros de LoRA (rango, alpha, módulos objetivo), datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovación técnica (decodificación especulativa, atención lineal, etc.). La referencia `arxiv:1910.09700` en los tags corresponde al artículo de Lacoste et al. sobre el calculador de impacto ambiental, no a un paper del modelo.

## Capacidades

- Política robótica de manipulación: por el nombre del checkpoint, el adaptador está especializado en una tarea de agarre (`grasp-fan`), no en generación de texto general.
- Control visuomotor: al derivar de `lerobot/pi05_base`, se espera que consuma observaciones visuales y produzca acciones, aunque la información proporcionada no detalla la interfaz exacta.
- Ajuste ligero: al ser un LoRA, permite cargar el adaptador sobre el base sin duplicar los pesos completos.
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüismo, modo thinking, audio: no disponible. No hay evidencia en la información proporcionada de que el adaptador conserve o exponga estas capacidades.

## Casos de uso

- Investigación en manipulación robótica: el adaptador se cargaría sobre `lerobot/pi05_base` para reproducir o extender un experimento de agarre de un ventilador, comparando el rendimiento del base frente al ajustado en la misma tarea.
- Especialización rápida de políticas: al ser un LoRA de 0,2 GB, permite iterar sobre variantes de una tarea concreta sin almacenar checkpoints completos, útil en laboratorios con presupuesto de almacenamiento y cómputo limitado.
- Benchmarking de adaptadores: sirve como punto de comparación frente a otros LoRA de la misma familia `pi05` para evaluar cuánto aporta el ajuste fino en tareas de grasping.
- Reproducibilidad de experimentos: el identificador `Le-011-1_15k_v1` sugiere una campaña experimental numerada; el adaptador puede usarse para replicar resultados de un informe interno o de un artículo en preparación.
- Integración en pipelines de LeRobot: si el autor publica el script de entrenamiento, el adaptador se puede cargar con PEFT y el stack de LeRobot para evaluar en simulador o en robot real.
- Docencia y formación: como ejemplo práctico de ajuste LoRA sobre un modelo de robótica, el repositorio ilustra el flujo completo de PEFT aplicado a políticas visuomotoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: 0,2 GB de pesos en disco; el adaptador en sí es mínimo. La VRAM real depende del modelo base `lerobot/pi05_base`, cuyo tamaño no está disponible en la información proporcionada.
- GPU recomendadas: no disponible. No se puede estimar sin conocer el tamaño del base.
- Cabe en GPU de consumo: no disponible; depende del base.
- Opciones de despliegue: carga mediante PEFT (`PeftModel.from_pretrained`) sobre `lerobot/pi05_base`; el stack de LeRobot es la vía natural. No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI, que además están orientados a modelos de lenguaje y no a políticas robóticas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma familia ni adaptadores LoRA equivalentes sobre `lerobot/pi05_base` con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Model card sin rellenar: todos los campos de la plantilla están como `[More Information Needed]`; no hay documentación de uso, sesgos, riesgos ni recomendaciones.
- Licencia no disponible: sin licencia explícita no se puede asumir permiso de uso comercial; hay que consultar la licencia de `lerobot/pi05_base` y del código de LeRobot antes de cualquier despliegue.
- Dependencia del modelo base: el adaptador no es autónomo; su comportamiento, sesgos y limitaciones heredan los del base, que no se documentan aquí.
- Especialización estrecha: el nombre del checkpoint indica una única tarea de agarre; no hay evidencia de generalización a otras tareas de manipulación.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible; en políticas robóticas el riesgo equivalente es ejecutar acciones incorrectas o inseguras, y no se documenta ningún protocolo de seguridad.
- Sin métricas de evaluación: no hay resultados de éxito en la tarea, ni en simulación ni en robot real.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- Idiomas y contexto: no aplican o no están documentados; no se debe asumir soporte multilingüe ni una ventana de contexto concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MISLab-MiiSLab/pi05_grasp-fan_Le-011-1_15k_v1_Lora
- Modelo base referenciado: https://huggingface.co/lerobot/pi05_base
- Artículo citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculador de impacto ambiental: https://mlco2.github.io/impact
- Librería PEFT: https://github.com/huggingface/peft
- Proyecto LeRobot: https://github.com/huggingface/lerobot
