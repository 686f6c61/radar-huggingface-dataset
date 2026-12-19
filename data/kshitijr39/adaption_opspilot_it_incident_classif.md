# kshitijr39/adaption_opspilot_it_incident_classif

## Resumen

`adaption_opspilot_it_incident_classif` es un adaptador LoRA publicado por el usuario kshitijr39 sobre el modelo base Qwen/Qwen3.5-4B. El adaptador se ha entrenado mediante ajuste supervisado (SFT) con la plataforma AutoScientist de Adaption Labs sobre un conjunto de datos de clasificacion de incidentes de TI denominado opspilot_it_incident_classification. Su proposito es especializar un modelo generalista de 4B parametros en la tarea concreta de clasificar y etiquetar incidentes tecnologicos.

El artefacto no contiene pesos completos del modelo: es un adaptador PEFT (LoRA) de rango 32 que debe cargarse sobre el modelo base Qwen3.5-4B. El repositorio ocupa 0,2 GB y los pesos del adaptador se guardan en precision completa FP32 (sin cuantizacion), derivados de pesos maestros FP32 entrenados en BF16 con precision mixta.

Su relevancia es acotada: se trata de un adaptador de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a un caso de uso interno de clasificacion de incidentes. No aporta innovaciones arquitectonicas propias; su valor depende enteramente de las capacidades del modelo base y de la calidad de los 1.042 ejemplos de entrenamiento utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA de rango 32; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador guardado en FP32; el modelo base admite las cuantizaciones propias de Qwen3.5-4B |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. El entrenamiento es un LoRA con rango `lora_r=32`, `lora_alpha=64`, `lora_dropout=0.05`, aplicado a los modulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. Se han realizado 5 epocas (`n_epochs=5`) con `learning_rate=0.0002`, scheduler coseno con 0,5 ciclos, `warmup_ratio=0.1`, `weight_decay=0.01`, `max_grad_norm=1` y `train_on_inputs=false` (formato chat). El entrenamiento se ejecuto en precision mixta BF16 y los pesos del adaptador se exportaron en FP32.

Los datos de entrenamiento consisten en 1.042 filas adaptadas, con un 100% de la distribucion en el dominio "technology". No se detalla la composicion interna del dataset ni el numero de tokens. No se menciona uso de RLHF ni DPO; el metodo declarado es exclusivamente SFT. La evaluacion se realizo sobre un conjunto de test held-out in-distribution y un conjunto mas amplio de dominio especifico, sin detalles adicionales sobre su tamano.

## Capacidades

- Clasificacion de incidentes de TI: tarea principal para la que se ha especializado el adaptador.
- Generacion de texto en formato chat, heredada del modelo base Qwen3.5-4B.
- Razonamiento y codigo: capacidades heredadas del modelo base, no verificadas especificamente en este adaptador.
- Soporte de tool calling y function calling: no disponible como capacidad declarada del adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Modo thinking: no disponible como capacidad declarada.

## Casos de uso

- Clasificacion automatica de tickets de soporte TI: el adaptador etiqueta incidentes entrantes por categoria tecnica, aprovechando el entrenamiento especifico sobre el dataset opspilot_it_incident_classification.
- Enrutamiento de incidencias a equipos: a partir de la etiqueta asignada, el sistema puede dirigir cada incidente al equipo responsable (red, aplicaciones, infraestructura, etc.).
- Triaje previo en mesas de ayuda: el modelo pre-clasifica y prioriza incidencias antes de que un operador humano las revise, reduciendo el tiempo de primera respuesta.
- Etiquetado de datos historicos: procesamiento por lotes de registros de incidentes antiguos para construir un dataset etiquetado y entrenar modelos posteriores.
- Monitorizacion de tendencias: clasificacion continua de incidentes nuevos para alimentar dashboards de frecuencia por tipo de fallo.
- Filtrado y enriquecimiento en pipelines de observabilidad: integracion del adaptador en un flujo que recibe alertas y anade una categoria de incidente antes de almacenarlas o notificarlas.
- Pruebas de concepto de especializacion con LoRA: el adaptador sirve como referencia de como Adaption AutoScientist genera adaptadores de dominio sobre Qwen3.5-4B, reutilizable como plantilla para otros dominios.

## Benchmarks y rendimiento

La unica metrica publicada es la tasa de victoria (win rate) frente al modelo base en el dominio technology:

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 25% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El win rate del 25% indica que, en la comparacion realizada, el adaptador supera al modelo base en aproximadamente una de cada cuatro evaluaciones, sin que se detalle el procedimiento de comparacion ni el tamano de la muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-4B. En FP16/BF16, aproximadamente 8-10 GB; en cuantizacion de 4 bits, alrededor de 3-4 GB. El adaptador en si anade una cantidad marginal de memoria (repo de 0,2 GB).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 o RTX 3090 para inferencia en FP16 con holgura.
- GPU de consumo: cabe en GPUs consumer con 8 GB o mas en cuantizacion de 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070).
- Opciones de despliegue: transformers + peft (carga directa del adaptador), con `merge_and_unload()` para fusionar pesos; vLLM y TGI para servir el modelo fusionado; llama.cpp/Ollama si se convierte el modelo base fusionado a GGUF (el adaptador PEFT no se carga directamente en llama.cpp).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_opspilot_it_incident_classif (LoRA sobre Qwen3.5-4B) | 4B (base) + LoRA r=32 | No disponible | Win rate 25% vs. base en technology | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Referencia base | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA de dominio comparables | Variable | Depende del base | No disponible | Variable | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la unica referencia disponible es el propio modelo base.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza rendimiento en castellano u otros idiomas.
- Dominio muy restringido: 1.042 filas, 100% technology. El rendimiento fuera del dominio de incidentes TI sera previsiblemente pobre.
- Win rate del 25% frente al base: la mejora es limitada y no se detalla la metodologia de evaluacion, por lo que debe validarse en el caso de uso concreto antes de produccion.
- Riesgo de alucinacion: al ser un modelo generativo de 4B, puede producir etiquetas o explicaciones incorrectas; conviene validar la salida contra un conjunto de categorias cerrado.
- Licencia "other": es necesario revisar los terminos completos en el repositorio antes de uso comercial, ya que no se especifican restricciones concretas en la informacion disponible.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-4B; no es un modelo autonomo y su licencia y disponibilidad dependen tambien de las del base.
- Sin descargas ni likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- No se especifican longitudes de contexto, datos de cuantizacion del base ni requisitos de version de transformers/peft mas alla de las dependencias del ejemplo.

## Enlaces

- Hugging Face: https://huggingface.co/kshitijr39/adaption_opspilot_it_incident_classif
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption: https://adaptionlabs.ai
