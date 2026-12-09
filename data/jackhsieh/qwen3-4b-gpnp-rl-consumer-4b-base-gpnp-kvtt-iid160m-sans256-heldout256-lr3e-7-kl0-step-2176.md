# JackHsieh/Qwen3-4B.gpnp-rl.consumer-4B-base-gpnp-kvtt-iid160M-sans256.heldout256.lr3e-7-kl0.step-2176

## Resumen

Qwen3-4B.gpnp-rl.consumer-4B-base-gpnp-kvtt-iid160M-sans256.heldout256.lr3e-7-kl0.step-2176 es un ajuste por aprendizaje por refuerzo (RL) del modelo Qwen/Qwen3-4B de Alibaba, publicado por el usuario JackHsieh. El modelo no es un asistente conversacional al uso: ha sido entrenado especificamente como generador de notas de contexto (denominadas "thought" en la model card) que resumen de forma generica que contenido es probable que aparezca a continuacion de un prefijo de documento. El objetivo es producir una nota corta que maximice la verosimilitud del sufijo real del documento bajo un modelo evaluador congelado.

El checkpoint publicado corresponde al mejor paso de validacion (paso 2176) de una tirada de RL de 2560 pasos ejecutada sobre 8 GPU H100 de 80 GB en Nebius. La arquitectura subyacente es la de Qwen3-4B (transformer denso de 4.022.468.096 parametros), y el ajuste se realizo con el algoritmo CISPO, muestreo RLOO con 8 muestras por prompt y una penalizacion lineal de longitud. No se trata de un modelo para uso general, sino de un componente especializado dentro de un pipeline de generacion de notas.

La relevancia de esta publicacion es metodologica: documenta de forma muy detallada el proceso de RL, la linea de ejecucion (con varias reanudaciones desde checkpoints intermedios), la metrica de validacion y las plantillas de chat especificas necesarias para usar el modelo correctamente. Es un ejemplo util para investigadores que quieran reproducir tecnicas de RL sobre modelos pequenos con recompensas basadas en verosimilitud condicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | pesos en fp32 en el repo; servible en bf16 con vLLM; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp32) |
| Modelo base | Qwen/Qwen3-4B |
| Tamano del repo | 16,1 GB |
| Paso de RL | 2176 (de 2560) |
| Algoritmo de RL | CISPO con muestreo RLOO |
| Hardware de entrenamiento | 8 x H100 80 GB (Nebius) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022 millones de parametros, y se somete a un proceso de RL sin KL (kl=0) con tasa de aprendizaje 3e-7. Cada prompt de RL es un prefijo de documento; el modelo debe escribir una nota de parrafo general sobre lo que viene a continuacion, con el modo de razonamiento desactivado. La nota se puntua mediante un evaluador congelado (JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv) que calcula la log-probabilidad por token del sufijo real del documento condicionada a la nota y al prefijo. El evaluador fue entrenado con ajuste continuo sobre 160M tokens de statML-arxiv y ve las notas envueltas en etiquetas de tipo note con claves KEY y THOUGHT.

El algoritmo de RL combina muestreo RLOO con 8 muestras por prompt, 64 prompts por paso, temperatura 1 y top_p 1, con parada por EOS y un limite de 2560 tokens. La recompensa es la recompensa por token menos una penalizacion lineal de longitud que va de 0 a 2048 tokens hasta 0,1 a 2560 tokens. La perdida es CISPO. Los datos de RL son 256 documentos que el evaluador nunca vio (train[38656:38912]), usando todos los fragmentos con stride 1. La validacion se realiza sobre una rejilla iid de 20M tokens de test con stride 32 (72.960 prompts, 1 muestra por prompt). La metrica es la log-probabilidad media por token del sufijo antes de la penalizacion de longitud: el modelo base (paso 0) obtiene -1,20972 y este checkpoint (paso 2176) obtiene -1,206679; con penalizacion de longitud, -1,206716. La mejora es por tanto muy pequena en terminos absolutos.

La linea de ejecucion tuvo varias reanudaciones: los pasos 0-895 provienen de la tirada e5v0d4ht (que fallo al guardar el paso 896), los pasos 833-1536 de una reanudacion completa desde el paso 832 (vx7zd5bl), los pasos 1537-1626 de una reanudacion desde el paso 1536 (2hquxgzd) detenida y reiniciada desde el paso 1600, y los pasos 1601-2560 de esa reanudacion (xqw9ry4z). Las longitudes de completado en la rejilla de validacion del paso 2176 tienen media 702, desviacion tipica 132 y minimo 349; solo el 0,037% de las completaciones alcanzan el limite de 2560 tokens.

## Capacidades

- Generacion de notas de contexto ("thought") sobre un prefijo de documento, con el modo de razonamiento desactivado.
- Generacion de texto autoregresiva estandar heredada de Qwen3-4B, aunque el ajuste RL la especializa hacia la tarea de notas.
- Produccion de completaciones que continuan el prefijo "The text" impuesto por la plantilla de chat de entrenamiento.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Generacion de notas de contexto para recuperacion aumentada: el modelo produce una nota breve que describe que contenido sigue a un prefijo, util como paso intermedio en pipelines de indexacion o resumen previo a la generacion final.
- Investigacion en RL con recompensas de verosimilitud: sirve como referencia reproducible de un ajuste CISPO con RLOO sobre un modelo de 4B, con configuracion y metricas publicadas.
- Evaluacion de evaluadores ("rewarders"): permite estudiar como un evaluador congelado de 160M guia el comportamiento de un modelo politico de 4B y como se traduce la mejora de recompensa en calidad de nota.
- Experimentos de destilacion de contexto: las notas generadas pueden usarse como senal auxiliar para entrenar modelos mas pequenos en tareas de continuacion de documentos.
- Analisis de estabilidad de entrenamiento: la documentacion de las reanudaciones y de la curva de validacion permite estudiar el efecto de interrupciones y reanudaciones en el RL.
- Prototipado de sistemas de resumen condicionado: con la plantilla correcta, el modelo puede generar descripciones genericas del contenido esperado en un documento cientifico o tecnico.
- No se recomienda su uso como asistente conversacional general, ya que el ajuste RL lo especializa hacia la tarea de notas y desactiva el razonamiento.

## Benchmarks y rendimiento

| Metrica | Modelo base (paso 0) | Este checkpoint (paso 2176) |
|---|---|---|
| Log-probabilidad media por token del sufijo (sin penalizacion) | -1,20972 | -1,206679 |
| Log-probabilidad media por token del sufijo (con penalizacion de longitud) | no disponible | -1,206716 |
| Longitud media de completado en validacion | no disponible | 702 (std 132, min 349) |
| Porcentaje de completaciones al limite de 2560 tokens | no disponible | 0,037% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos, mas memoria para el contexto y el runtime; en bf16, unos 8 GB para pesos.
- GPU recomendadas: H100 80 GB o A100 80 GB para fp32 con margen; en bf16 cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) con contexto moderado.
- Cabe en GPU consumer: si, en bf16 con cuantizacion adicional si se necesita contexto largo; el repo publica pesos fp32, por lo que se recomienda convertir a bf16.
- Opciones de despliegue: vLLM (soporta los pesos en bf16 segun la model card), transformers con safetensors; no se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: es imprescindible usar la plantilla prestar/general-paragraph-nothink-prefill.jinja en lugar de la plantilla de chat estandar de Qwen3 para obtener el comportamiento entrenado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + RL) | 4,02B | no disponible | Generacion de notas de contexto | no disponible | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible | Modelo generalista con modo de razonamiento | no disponible en la informacion | Hugging Face |
| JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv (evaluador) | 160M | no disponible | Evaluador de notas condicionado | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un asistente general; su uso como chatbot producira respuestas degradadas porque el ajuste RL desactiva el razonamiento y fuerza la generacion de notas.
- La mejora de validacion respecto al modelo base es muy pequena (-1,20972 a -1,206679), por lo que el beneficio practico puede ser marginal fuera del pipeline para el que fue entrenado.
- Requiere una plantilla de chat especifica (prestar/general-paragraph-nothink-prefill.jinja); usar la plantilla estandar de Qwen3 produce resultados incorrectos.
- El repositorio contiene solo los pesos de la politica; no incluye el checkpoint reanudable de verl (estado del optimizador, posicion del dataloader), por lo que no se puede continuar el RL desde el.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-4B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, ya que el modelo genera texto libre condicionado a un prefijo; la nota puede describir contenido que no aparece en el documento.
- Limitaciones de contexto e idioma: no documentadas; el entrenamiento se realizo sobre documentos de statML-arxiv, lo que puede limitar la generalizacion a otros dominios.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Los pesos estan en fp32; para produccion conviene convertirlos a bf16 y validar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/Qwen3-4B.gpnp-rl.consumer-4B-base-gpnp-kvtt-iid160M-sans256.heldout256.lr3e-7-kl0.step-2176
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Evaluador: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv
