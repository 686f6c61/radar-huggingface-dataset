# gouravshah/k8s-rca-qwen3-1.7b-lora

## Resumen

El modelo `gouravshah/k8s-rca-qwen3-1.7b-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-1.7B` para realizar analisis de causa raiz (RCA) en incidentes de Kubernetes. Lo desarrolla el usuario de Hugging Face `gouravshah` como material docente del modulo 13 del curso "How to Fine-Tune a Model" de School of DevOps & AI. El adaptador lee evidencias de un incidente de cluster Kubernetes y responde en un formato JSON predefinido indicando el componente defectuoso, la causa, la evidencia en la que se basa, comprobaciones seguras recomendadas o una declaracion de evidencia insuficiente.

El repositorio contiene dos checkpoints (`step-200` y `step-600`) de un mismo adaptador LoRA de rango 16 entrenado durante 600 pasos sobre 600 registros de entrenamiento en una unica epoca. El tamano del repositorio es de 0,1 GB y no incluye los pesos completos del modelo base, que debe descargarse por separado desde `Qwen/Qwen3-1.7B`. La relevancia actual es limitada: se trata de material didactico de un curso, no de una herramienta lista para produccion, y el propio autor lo advierte explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA sobre transformer Qwen3 (modelo base `Qwen/Qwen3-1.7B`) |
| Parametros totales | 1,7 mil millones en el modelo base; 17.432.576 parametros entrenables en el adaptador (1,00 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | El adaptador se entrega en safetensors; el modelo base se cargo en 4-bit `nf4` durante el entrenamiento |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), compatible con PEFT y Transformers |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32, dropout 0, aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Qwen3-1.7B (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), cargado en cuantizacion 4-bit `nf4`. El adaptador anade 17.432.576 parametros entrenables, un 1,00 % del total del modelo base.

El entrenamiento se realizo con 600 registros, 1 epoca, un registro por paso, tasa de aprendizaje constante de 0,0002, semilla 453 y gradient checkpointing activado. Se ejecuto en una unica Tesla T4 (15.360 MiB) durante 50,1 minutos, con un pico de memoria GPU de 10,7 GB. El hash SHA-256 de los registros de entrenamiento es `f25adb1a9aa388f6e6071b7abc381d49856a94a4ea95b6137667b3926bc933e4`. El autor advierte que el entrenamiento en GPU no es reproducible bit a bit.

Se publican dos checkpoints: `step-200` (perdida de validacion 0,1310, precision conjunta 44 de 60, respuestas validas 79 de 80, abstencion 11 de 12, falsos positivos en casos sanos 0 de 8) y `step-600` (perdida 0,1330, precision conjunta 56 de 60, respuestas validas 78 de 80, abstencion 12 de 12, falsos positivos 0 de 8). Las puntuaciones se obtuvieron sobre 80 incidentes de validacion (60 con fallo, 12 con evidencia insuficiente y 8 sanos) en una unica ejecucion; las respuestas de referencia son borradores mecanicos no revisados por un ingeniero, por lo que las cifras sirven para comparar checkpoints entre si y no como evaluacion definitiva. No se publica puntuacion de test.

## Capacidades

- Analisis de causa raiz sobre evidencias de incidentes de Kubernetes.
- Generacion de respuestas en un formato JSON propio del curso, con componente defectuoso, causa, evidencia, comprobaciones seguras recomendadas o declaracion de abstencion.
- Capacidad de abstencion cuando la evidencia es insuficiente (12 de 12 aciertos en el checkpoint `step-600`).
- Generacion de texto en general, heredada del modelo base Qwen3-1.7B.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues: no disponibles (no declaradas).

## Casos de uso

- Analisis post-mortem en entornos de laboratorio: el adaptador permite practicar la identificacion de componentes defectuosos en incidentes simulados de Kubernetes y comparar respuestas con las referencias del curso.
- Formacion de ingenieros de fiabilidad (SRE) en un entorno docente: sirve como ejemplo reproducible de fine-tuning de un modelo pequeno para una tarea de diagnostico estructurado.
- Prototipado de formatos de salida estructurados para RCA: el JSON del curso puede servir de plantilla para disenar esquemas de respuesta en futuros sistemas de diagnostico.
- Evaluacion de tecnicas de abstencion en modelos pequenos: el checkpoint `step-600` muestra 12 de 12 abstenciones correctas y 0 falsos positivos en 8 casos sanos, lo que puede usarse para estudiar el comportamiento ante evidencia insuficiente.
- Investigacion sobre adaptadores LoRA de bajo coste: el entrenamiento completo cabe en una T4 con 10,7 GB de pico de memoria, lo que facilita replicar el experimento en hardware modesto.
- Integracion en pipelines de analisis offline de logs y eventos de cluster en un entorno de pruebas, siempre que se validen las evidencias antes de actuar y no se use en produccion.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el conjunto de validacion del curso (80 incidentes, una ejecucion por checkpoint):

| Checkpoint | Perdida de validacion | Precision conjunta (de 60 con fallo) | Respuestas validas (de 80) | Abstencion (de 12) | Falsos positivos en sanos (de 8) |
|---|---|---|---|---|---|
| `step-200` | 0,1310 | 44 de 60 | 79 de 80 | 11 de 12 | 0 de 8 |
| `step-600` | 0,1330 | 56 de 60 | 78 de 80 | 12 de 12 | 0 de 8 |

No se publcan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que las respuestas de referencia son borradores mecanicos no revisados y que no se publica puntuacion de test.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0,1 GB en safetensors; el modelo base Qwen3-1.7B debe descargarse aparte.
- Entrenamiento de referencia: una Tesla T4 de 15.360 MiB, con pico de 10,7 GB y 50,1 minutos para 600 pasos.
- Inferencia en precision completa o 16-bit: el modelo base de 1,7 mil millones de parametros requiere aproximadamente 3,4 GB de VRAM solo para pesos, mas la memoria de contexto y activaciones.
- Con cuantizacion 4-bit `nf4` (la usada en el entrenamiento) la huella de pesos se reduce a aproximadamente 1 GB, lo que facilita su ejecucion en GPU de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4090 o superiores.
- Opciones de despliegue: el repositorio esta etiquetado como PEFT y Transformers; la model card documenta su uso mediante la herramienta `ft predict` del curso y la descarga con `hf download`. No se documenta soporte explicito para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gouravshah/k8s-rca-qwen3-1.7b-lora` | 1,7B base + 17,4M adaptador | no disponible | 56 de 60 aciertos conjuntos en validacion del curso (step-600) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `Qwen/Qwen3-1.7B` (modelo base) | 1,7B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de RCA para Kubernetes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables adicionales con la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con incidentes de una unica aplicacion pequena en un cluster de laboratorio; no se espera que generalice a otras cargas de trabajo.
- En el paso 600 produjo 2 respuestas invalidas de 80 y nombro mal el componente o la causa en 4 de 60 incidentes con fallo.
- Puede sonar seguro cuando se equivoca; el autor recomienda verificar la evidencia antes de actuar sobre una respuesta.
- Material didactico: el propio autor declara que no es una herramienta de produccion.
- Las respuestas de referencia del conjunto de validacion son borradores mecanicos sin revision de un ingeniero, por lo que las metricas no constituyen una evaluacion definitiva.
- El entrenamiento en GPU no es reproducible bit a bit.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas descritas desaconsejan su uso en produccion sin validacion adicional.
- No se documentan sesgos conocidos ni idiomas soportados.
- Riesgo de alucinacion no cuantificado de forma independiente; el formato JSON puede dar una falsa sensacion de fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gouravshah/k8s-rca-qwen3-1.7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de laboratorios del curso (tag `v0.13.0`): https://github.com/schoolofdevops/453-finetuning-labs
- Sitio del curso: https://schoolofdevops.github.io/453-finetuning-site/
