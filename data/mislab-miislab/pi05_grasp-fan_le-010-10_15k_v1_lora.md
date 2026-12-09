# MISLab-MiiSLab/pi05_grasp-fan_Le-010-10_15k_v1_Lora

## Resumen

El modelo `pi05_grasp-fan_Le-010-10_15k_v1_Lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario MISLab-MiiSLab en Hugging Face. No se trata de un modelo base independiente, sino de un conjunto de pesos de ajuste fino que se aplica sobre el modelo `lerobot/pi05_base`, un modelo de robotica de la familia pi05 desarrollada por Physical Intelligence (pi05 se asocia habitualmente al proyecto de robotica de LeRobot/Physical Intelligence). El adaptador esta empaquetado con la libreria PEFT y almacenado en formato safetensors, con un tamano de repositorio de 0,2 GB.

La nomenclatura del identificador (`grasp-fan_Le-010-10_15k_v1`) sugiere un ajuste fino orientado a una tarea de agarre (grasp) sobre un objeto o configuracion concreta, probablemente un ventilador (fan), con 15.000 pasos o muestras de entrenamiento (15k) y una version v1. El sufijo `Le-010-10` no esta documentado y no puede interpretarse con certeza a partir de la informacion disponible.

La model card del autor esta practicamente vacia: todos los campos relevantes (descripcion, datos de entrenamiento, hiperparametros, evaluacion, licencia) aparecen como "[More Information Needed]". Por tanto, esta ficha se limita a documentar los metadatos verificables del repositorio y a advertir explicitamente de la ausencia de informacion tecnica. No se dispone de datos sobre arquitectura del modelo base, numero de parametros, contexto, idiomas ni rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre `lerobot/pi05_base`) |
| Parametros totales | no disponible (repo de 0,2 GB, incluye solo pesos del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (PEFT 0.21.0) |
| Modelo base | `lerobot/pi05_base` |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `lerobot/pi05_base` en la documentacion proporcionada. Por la convencion de nombres de LeRobot y de la familia pi0/pi05, cabe esperar un modelo de politica visomotora (vision-language-action) para control robotico, pero este dato no esta confirmado en la informacion disponible y no debe tomarse como especificacion verificada.

El adaptador es un LoRA entrenado con PEFT 0.21.0. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, el regimen de precision (fp32, bf16, etc.), hiperparametros, ni si hubo RLHF/DPO. El identificador sugiere 15.000 pasos o muestras, pero no se especifica la unidad. La tag `arxiv:1910.09700` corresponde al paper de Lacoste et al. sobre estimacion de emisiones de carbono (citado en la plantilla de la model card), no a un paper del modelo.

## Capacidades

- No se documentan capacidades explicitas en la model card.
- Por ser un adaptador sobre un modelo de robotica, se infiere un uso orientado a control de manipulacion (agarre), pero no esta confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion en manipulacion robotica: el adaptador podria emplearse para reproducir o extender un ajuste fino de agarre sobre el modelo base `lerobot/pi05_base`, siempre que se disponga del modelo base y del entorno de simulacion o robot correspondiente.
- Prototipado de politicas de agarre en laboratorio: util para equipos que ya trabajan con la familia pi05 y quieren comparar un ajuste especifico frente al modelo base.
- Reproducibilidad de experimentos: al ser un adaptador ligero (0,2 GB), facilita la distribucion de pesos de ajuste entre investigadores sin transferir el modelo completo.
- Fine-tuning incremental: punto de partida para nuevos ajustes LoRA sobre la misma tarea u objetos similares.
- Evaluacion comparativa de adaptadores: permite medir el efecto de un ajuste de 15k pasos frente a otros adaptadores de la misma familia.
- Docencia y formacion: ejemplo practico de flujo PEFT/LoRA aplicado a robotica, aunque la falta de documentacion limita su valor didactico directo.

En todos los casos, la ausencia de model card detallada obliga a validar el comportamiento empiricamente antes de cualquier uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base `lerobot/pi05_base`, cuyos requisitos no se documentan).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el modelo base.
- Opciones de despliegue: el adaptador es compatible con PEFT; el despliegue del modelo base requeriria el stack de LeRobot/pi05, no documentado en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores comparables de la misma familia ni datos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Model card practicamente vacia: sin descripcion, datos de entrenamiento, evaluacion ni hiperparametros.
- Licencia no especificada: no se puede garantizar el uso comercial; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Sin resultados de evaluacion: no hay evidencia publicada de que el adaptador funcione correctamente en la tarea declarada.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Dependencia del modelo base `lerobot/pi05_base`: el adaptador no es util por si solo y hereda las limitaciones y la licencia del modelo base.
- Ambiguedad en el identificador (`Le-010-10`, `15k`): no se puede confirmar el significado exacto de los parametros de entrenamiento.
- Riesgo de sobreajuste a un objeto o configuracion concreta (agarre de un ventilador) que no generalice a otras tareas.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma, al no ser un modelo de lenguaje de proposito general documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MISLab-MiiSLab/pi05_grasp-fan_Le-010-10_15k_v1_Lora
- Modelo base referenciado: https://huggingface.co/lerobot/pi05_base
- Paper citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
