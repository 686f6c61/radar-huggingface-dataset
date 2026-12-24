# iclropen/evidence-audit-timezero7b-iougrpo-pc-lam001-s0

## Resumen

`evidence-audit-timezero7b-iougrpo-pc-lam001-s0` es un adaptador LoRA (PEFT) sobre el modelo base TimeZero-Charades-7B, desarrollado por el autor `iclropen` en el contexto del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027. El adaptador resuelve una tarea concreta de vision-lenguaje: el *video temporal grounding*, es decir, localizar en el tiempo el fragmento de un video que respalda una consulta textual, en el conjunto de datos Charades-STA.

Su relevancia actual no reside en el rendimiento bruto, sino en el metodo de entrenamiento: utiliza GRPO con una recompensa de IoU temporal a 2 fps, complementada con un termino de control de placebo (lambda = 0,01) que penaliza que el modelo responda correctamente por atajos o sesgos del dataset en lugar de depender de la evidencia visual real. El adaptador tiene un tamano de repositorio de 0,2 GB, se distribuye en formato safetensors con configuracion PEFT y modifica exclusivamente el modelo de lenguaje del backbone (los pesos LoRA de la torre de vision quedan a cero).

El modelo base subyacente sigue la arquitectura Qwen2.5-VL de 7.000 millones de parametros, por lo que hereda sus capacidades multimodales de video y su ventana de contexto, aunque el adaptador esta especializado exclusivamente en la tarea de localizacion temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B (modelo base TimeZero-Charades-7B) |
| Parametros totales | Repositorio de 0,2 GB en adaptadores; parametros del modelo base: no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el ejemplo de uso emplea bfloat16 |
| Idiomas soportados | No disponibles en la model card |
| Licencia | other |
| Formato de pesos | safetensors (adaptadores LoRA) |

Configuracion del adaptador LoRA:

| Parametro | Valor |
|---|---|
| Rango (r) | 16 |
| Alpha | 32 |
| Dropout | 0,05 |
| Modulos objetivo | q/k/v/o y gate/up/down |
| Libreria | peft 0.20 |
| Transformers requerido | 4.51 (probado con 4.51.3) |

Hiperparametros de entrenamiento:

| Parametro | Valor |
|---|---|
| lambda (termino placebo) | 0,01 |
| Coeficiente KL | 0,04 |
| Muestras por pregunta | 8 |
| Preguntas por paso | 4 |
| Pasos de warm-up | 20 |
| Pares de entrenamiento | 2.400 (split de entrenamiento de Charades-STA) |
| Pasos del optimizador | 600 |
| Tasa de aprendizaje | 1e-5 |
| Semilla | 0 |
| Entrada de video | 2 fps, maximo 768 fotogramas |
| Plantilla de prompt | `timer1_default` |
| Entrenador | `code/30_grpo_plus_placebo.py` |

## Arquitectura y entrenamiento

El adaptador se monta sobre TimeZero-Charades-7B, un modelo multimodal de la familia Qwen2.5-VL con torre de vision y modelo de lenguaje. El adaptador LoRA afecta unicamente al modelo de lenguaje: segun la model card, durante el entrenamiento con transformers 4.51 y gradient checkpointing los pesos LoRA de la torre de vision no recibieron gradiente y quedaron a cero. El adaptador se entrena con GRPO (Group Relative Policy Optimization) sobre 2.400 pares de Charades-STA, con una recompensa de IoU temporal evaluada a 2 fps, y con muestreo de 8 respuestas por pregunta y 4 preguntas por paso durante 600 pasos del optimizador.

La innovacion tecnica del trabajo es el denominado termino "placebo-controlled", con un peso lambda de 0,01, que segun el articulo mide y penaliza la dependencia de evidencia del modelo: la idea es evitar que el modelo acierte la localizacion temporal por atajos estadisticos del dataset en lugar de por la senal visual real. El adaptador corresponde a una de las variantes de ablacion del articulo, concretamente la que aparece en la Tabla 23 del apendice F de la version revisada.

## Capacidades

- Localizacion temporal de evidencia en video (*video temporal grounding*): dado un video y una consulta textual, predice el intervalo de tiempo que responde a la consulta.
- Evaluacion de dependencia de evidencia: el entrenamiento con termino placebo busca que las respuestas dependan de la senal visual y no de sesgos del conjunto de datos.
- Procesamiento multimodal de video con Qwen2.5-VL subyacente: acepta video muestreado a 2 fps con hasta 768 fotogramas.
- Razonamiento multimodal de la familia Qwen2.5-VL heredado del backbone, aunque no evaluado especificamente con este adaptador.
- Soporte de tool calling y agentes: no documentado en la model card; no disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Modo "thinking": no documentado en la model card.

## Casos de uso

- Investigacion en grounding temporal de video: evaluar y replicar los resultados de la Tabla 23 (apendice F) del articulo mediante los scripts de evaluacion del repositorio `iclropen/evidence-audit-code`, pasando `--model wwwyyy/TimeZero-Charades-7B --adapter` con esta ruta; es el uso previsto por los autores.
- Auditoria de dependencia de evidencia: analizar si un modelo de grounding acierta por la senal visual o por sesgos del dataset, usando la infraestructura de auditoria del articulo.
- Estudio de tecnicas de RL para localizacion temporal: linea base para comparar GRPO con recompensa de IoU temporal mas termino placebo frente a variantes sin termino placebo u otros valores de lambda.
- Busqueda de momentos concretos en grabaciones: dado un video y una frases consulta, recuperar el intervalo temporal relevante, por ejemplo en revision de material audiovisual de archivo.
- Anotacion asistida de datasets temporales: generar propuestas de intervalos sobre videos con estructura similar a Charades-STA (actividades humanas de interior) para revision humana.
- Analisis de sesgos en benchmarks de video: usar Charades-STA a 2 fps como escenario controlado para estudiar cuanto contribuyen los atajos del dataset al IoU reportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla 23 del apendice F del articulo arXiv:2611.30320 para los resultados de esta variante.

## Requisitos de hardware

- VRAM estimada: depende completamente del modelo base Qwen2.5-VL-7B. En bfloat16 se estiman aproximadamente 14-16 GB solo para pesos; con 768 fotogramas a 2 fps la memoria de activaciones en la torre de vision puede elevar el consumo sustancialmente. Estimacion orientativa, no disponible en la informacion proporcionada.
- GPU recomendadas para el modelo base: A100 40/80GB, H100, L40S; en consumer GPU, RTX 4090 24GB puede ser insuficiente en bfloat16 con 768 fotogramas, por lo que requeriria reducir el numero de fotogramas o cuantizar.
- Capacidad en GPU de consumo: no confirmada en la informacion proporcionada; el adaptador en si ocupa 0,2 GB y puede cargarse en cualquier GPU que soporte el modelo base.
- Opciones de despliegue: el ejemplo de la model card usa transformers 4.51.3 y peft 0.20.0 con `Qwen2_5_VLForConditionalGeneration` y `PeftModel`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Adaptador | Formato | Licencia |
|---|---|---|---|---|---|
| evidence-audit-timezero7b-iougrpo-pc-lam001-s0 | TimeZero-Charades-7B | Grounding temporal con termino placebo (lambda=0,01) | LoRA r=16 | safetensors PEFT | other |
| evidence-audit-qwen7b-iougrpo-2fps-s0 | Qwen2.5-VL-7B | Grounding temporal, GRPO 2 fps sin placebo | LoRA | safetensors PEFT | no disponible |
| wwwyyy/TimeZero-Charades-7B | Qwen2.5-VL-7B | Grounding temporal en Charades-STA | Modelo completo | no disponible | no disponible |
| TimeZero | Qwen2.5-VL-7B | Grounding temporal zero-shot | Modelo completo | no disponible | no disponible |

La comparativa con otros modelos de grounding temporal fuera de esta familia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de licencia: la licencia es "other" y no se detallan los terminos; debe consultarse el repositorio original antes de cualquier uso comercial.
- Compatibilidad estricta de versiones: el adaptador se guardo con transformers 4.51 (probado con 4.51.3 y peft 0.20). Cargarlo en transformers 5 no lanza error pero deja los pesos LoRA sin usar; el repositorio de codigo incluye `tools/check_lora_keys.py` para verificar la carga.
- El adaptador solo modifica el modelo de lenguaje: los pesos LoRA de la torre de vision son cero, por lo que no hay adaptacion visual.
- Dominio limitado: entrenado exclusivamente con 2.400 pares del split de entrenamiento de Charades-STA (actividades humanas en interiores), por lo que la generalizacion a otros dominios de video no esta documentada.
- Muestreo de video fijo a 2 fps y maximo 768 fotogramas; fuera de ese regimen el comportamiento no esta caracterizado.
- Es una copia anonima hecha para la revision de ICLR 2027; la version mantenida por los autores esta en `jinzijie-bupt/evidence-audit-timezero7b-iougrpo-pc-lam001-s0` y conviene preferirla.
- Riesgo de alucinacion y sesgos: no documentados en la model card; el propio trabajo mide dependencia de evidencia, lo que sugiere que el modelo base puede apoyarse en atajos del dataset.
- Idiomas soportados: no disponibles en la model card; no asumir multilingue sin verificar.

## Enlaces

- Repositorio Hugging Face (copia anonima): https://huggingface.co/iclropen/evidence-audit-timezero7b-iougrpo-pc-lam001-s0
- Repositorio Hugging Face (copia de los autores): https://huggingface.co/jinzijie-bupt/evidence-audit-timezero7b-iougrpo-pc-lam001-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Codigo y scripts de evaluacion: https://huggingface.co/iclropen/evidence-audit-code
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Repositorio de codigo en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Modelos y datos de los autores: https://huggingface.co/jinzijie-bupt
