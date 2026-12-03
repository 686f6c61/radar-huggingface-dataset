# auditdpo/qwen3-0.6b-selective-dpo

## Resumen

auditdpo/qwen3-0.6b-selective-dpo es un checkpoint afinado con DPO (Direct Preference Optimization) sobre el modelo Qwen3-0.6B, publicado por el usuario auditdpo. Se trata de un experimento de alineacion reproducible que parte de un checkpoint SFT previo (auditdpo/qwen3-0.6b-sft) y aplica una variante denominada "selective_dpo" sobre el dataset auditdpo/train, con semilla 42. El modelo conserva la arquitectura original de Qwen3-0.6B, un transformer denso de aproximadamente 596 millones de parametros.

El objetivo del proyecto es auditar el comportamiento de DPO en un modelo pequeno, midiendo no solo la perdida de preferencia sino tambien metricas de longitud, perplejidad y "drop rate" sobre las respuestas elegidas. Con 30.340 pares de entrenamiento, beta 0.01 y una tasa de aprendizaje de 8e-07, el resultado es un checkpoint de investigacion mas que un modelo listo para produccion.

Su relevancia actual es doble: por un lado, ofrece un punto de partida barato para estudiar tecnicas de alineacion en hardware de consumo; por otro, la licencia Apache 2.0 y el formato safetensors facilitan su integracion en pipelines experimentales con transformers, vLLM o llama.cpp tras la conversion correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors se puede cuantizar a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de Qwen3 con 596 millones de parametros. No incorpora mezcla de expertos ni mecanismos hibridos: es la arquitectura base de Qwen3-0.6B sin modificaciones estructurales, sobre la que se ha aplicado un ajuste de preferencias. El checkpoint parte del SFT auditdpo/qwen3-0.6b-sft en el commit 110743850a1f64398f941e530b1511172a367d6d.

El entrenamiento DPO usa el dataset auditdpo/train en su variante selective_dpo (commit 170c3d02551571b22eea2c667e5f73d2b1eb18e0), con 30.340 pares de preferencia, beta 0.01, learning rate 8e-07, batch efectivo 128 y semilla 42. La perdida DPO media de entrenamiento fue 0.468015 y la de validacion 0.691078, con una precision de recompensa en validacion de 0.6365 y una precision normalizada por longitud de 0.653. La perplejidad de las respuestas elegidas en validacion es 5.413477 y la tasa de descarte ("chosen drop rate") es 0.9515, un valor muy alto que conviene interpretar con cautela: sugiere que la mayoria de las respuestas elegidas fueron descartadas o filtradas durante el proceso de auditoria, lo que condiciona la distribucion final del entrenamiento. El gap de precision por verbosidad es -0.05497, lo que indica que el modelo no muestra una preferencia marcada por respuestas mas largas.

## Capacidades

- Generacion de texto autoregresiva en el rango de tamano de 0.6B, adecuada para tareas acotadas y prototipado.
- Razonamiento basico y respuesta a instrucciones heredadas del SFT previo.
- Generacion de codigo sencillo y explicaciones tecnicas breves, limitada por la capacidad del modelo base.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; depende de las capacidades del Qwen3-0.6B original y de las plantillas de chat aplicadas.
- Razonamiento multi-paso y comportamiento agentico: no confirmado; el tamano del modelo limita la fiabilidad en cadenas largas de pasos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking (etiquetas think): no confirmado en la informacion proporcionada para este checkpoint.
- Vision y audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Investigacion en alineacion: sirve como referencia reproducible para estudiar el efecto de DPO selectivo en modelos pequenos, comparando perdidas, precision de recompensa y perplejidad con otros checkpoints del mismo proyecto.
- Evaluacion de sesgos de verbosidad: el gap de precision por longitud reportado (-0.05497) permite analizar si el DPO penaliza o premia respuestas largas, un fenomeno habitual en alineacion.
- Prototipado rapido de asistentes conversacionales: con 596M de parametros se puede desplegar en una unica GPU de consumo para validar flujos de dialogo antes de escalar a modelos mayores.
- Generacion de texto acotada en entornos con recursos limitados: resumenes cortos, clasificacion con justificacion o respuestas FAQ donde no se requiere razonamiento profundo.
- Base para ablaciones de hiperparametros: su configuracion documentada (beta 0.01, LR 8e-07, batch 128) permite reproducir y variar condiciones en estudios comparativos.
- Filtrado y anotacion asistida: puede utilizarse como modelo de bajo coste para preetiquetar datos o generar candidatos que luego se revisan con modelos mayores.
- Educacion y demos: ejemplo didactico de pipeline SFT + DPO completo con dataset, semilla y metricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas reportadas son las del entrenamiento DPO:

| Metrica | Valor |
|---|---|
| Perdida DPO media (train) | 0.468015 |
| Perdida DPO (validacion) | 0.691078 |
| Precision de recompensa (validacion) | 0.6365 |
| Precision normalizada por longitud (validacion) | 0.653 |
| Perplejidad de respuestas elegidas (validacion) | 5.413477 |
| Tasa de descarte de respuestas elegidas (validacion) | 0.9515 |
| Gap de precision por verbosidad | -0.05497 |

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 2-3 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,7-1 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): en torno a 0,4-0,6 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es mas que suficiente; tambien cabe en GPUs de gama baja e incluso en CPU para inferencia lenta.
- Despliegue: transformers (snippet oficial en la model card), vLLM y TGI tras verificar compatibilidad con la arquitectura Qwen3; llama.cpp y Ollama requieren conversion previa a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| auditdpo/qwen3-0.6b-selective-dpo | 596M | no disponible | Apache 2.0 | Checkpoint DPO de investigacion sobre Qwen3-0.6B |
| Qwen3-0.6B (base oficial) | ~0,6B | segun model card oficial de Qwen | Apache 2.0 | Modelo base sin alineacion DPO adicional |
| auditdpo/qwen3-0.6b-sft | ~0,6B | no disponible | Apache 2.0 (heredada) | Checkpoint SFT del que parte este modelo |
| SmolLM2-360M-Instruct | ~0,36B | no disponible | Apache 2.0 | Alternativa de tamano similar para prototipado |

La comparacion con modelos de mayor tamano (por ejemplo, la familia Qwen3 de 1.7B o 4B) no es directa por diferencias de capacidad; se incluye solo como referencia de categoria.

## Limitaciones y advertencias

- Modelo de 0.6B: capacidad limitada para razonamiento complejo, matematicas avanzadas y generacion de codigo extenso; no debe usarse como sustituto de modelos mayores en produccion.
- La tasa de descarte de respuestas elegidas (0.9515) es muy alta y puede indicar un dataset de preferencias fuertemente filtrado; los resultados pueden no generalizar a otras distribuciones.
- Precision de recompensa en validacion de 0.6365: solo moderadamente por encima del azar, lo que sugiere que la alineacion DPO no es especialmente fuerte en este checkpoint.
- Riesgo de alucinacion inherente a modelos pequenos; no hay evaluaciones de factualidad publicadas.
- Idiomas soportados no documentados; el comportamiento multilingue puede degradarse respecto al Qwen3-0.6B original.
- Soporte de tool calling y modo thinking no confirmados para este checkpoint concreto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica como experimento de investigacion.
- No se han publicado evaluaciones de sesgo, toxicidad o seguridad; se recomienda auditoria previa a cualquier despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-0.6b-selective-dpo
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-0.6b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del proyecto audit_dpo: https://github.com/IvanDobrovolsky/audit_dpo
- Modelo base Qwen3-0.6B: no disponible en la informacion proporcionada (referencia habitual: https://huggingface.co/Qwen/Qwen3-0.6B)
