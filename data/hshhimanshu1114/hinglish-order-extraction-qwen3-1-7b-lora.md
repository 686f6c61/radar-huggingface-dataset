# hshhimanshu1114/hinglish-order-extraction-qwen3-1.7b-lora

## Resumen

El modelo `hshhimanshu1114/hinglish-order-extraction-qwen3-1.7b-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario hshhimanshu1114 sobre el modelo base Qwen/Qwen3-1.7B. Su proposito es la extraccion estructurada de informacion a partir de mensajes de queja o consulta sobre pedidos escritos en hinglish (mezcla de hindi e ingles, frecuente en India). El modelo devuelve un objeto JSON con seis campos: intent, sentiment, order_id, product_name, city y amount_inr.

El adaptador se ha entrenado con LoRA de rango 16 y alpha 32 en precision fp16 sobre una GPU T4, segun indica la model card. Con solo 1.700 millones de parametros en el modelo base, esta pensado para despliegues ligeros en entornos con recursos limitados, donde la extraccion de entidades y la clasificacion de intencion en texto conversacional multilingue son la tarea principal.

La relevancia actual del adaptador radica en su enfoque especializado: en lugar de un modelo generalista, ofrece una mejora medible en la tasa de JSON valido (del 99,55 % al 100 %) y en el F1 micro de campos (de 0,8264 a 0,9283) respecto al Qwen3-1.7B sin ajuste. El repositorio ocupa 0,1 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors fp16) |
| Idiomas soportados | Hinglish (hindi-ingles); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango 16 y alpha 32, aplicada sobre el modelo Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El entrenamiento se realizo en precision fp16 sobre una GPU NVIDIA T4. No se detalla en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; esa informacion no esta disponible.

La innovacion principal es la especializacion en extraccion de informacion estructurada a partir de texto hinglish, con salida en JSON. El adaptador mejora de forma notable la consistencia del formato (100 % de JSON valido frente al 99,55 % del base) y el rendimiento por campo, especialmente en order_id (F1 de 0,7914 a 0,9969) y en la coincidencia exacta (de 0,4182 a 0,7136). No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de informacion estructurada en formato JSON a partir de mensajes de queja o consulta sobre pedidos.
- Clasificacion de intencion (intent) en texto hinglish.
- Analisis de sentimiento (sentiment) del mensaje.
- Extraccion de identificadores de pedido (order_id).
- Extraccion de nombre de producto (product_name).
- Extraccion de ciudad (city).
- Extraccion de importe en rupias (amount_inr).
- Generacion de salida JSON consistente (100 % de validez en la evaluacion reportada).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Atencion al cliente automatizada: el adaptador procesa mensajes de queja en hinglish y devuelve un JSON con intencion, sentimiento y datos del pedido, lo que permite enrutar tickets o activar respuestas automaticas en un CRM sin parseo adicional.
- Extraccion de entidades en soporte postventa: a partir de un correo o chat, se obtienen order_id, product_name, city y amount_inr para rellenar formularios de reclamacion o devolucion de forma automatica.
- Analisis de sentimiento en resenas y reclamaciones: el campo sentiment permite clasificar la opinion del cliente y priorizar casos negativos en paneles de calidad.
- Enriquecimiento de bases de datos de pedidos: el JSON de salida se puede ingestar directamente en un pipeline ETL para completar registros incompletos con datos extraidos del texto libre.
- Clasificacion y enrutado de tickets: el campo intent permite dirigir cada mensaje al equipo adecuado (devoluciones, envios, facturacion) sin intervencion manual.
- Monitorizacion de importes reclamados: la extraccion de amount_inr facilita la deteccion de discrepancias entre el importe reclamado y el registrado en el sistema.
- Prototipado rapido en entornos con pocos recursos: al ser un adaptador LoRA sobre un modelo de 1.700 millones de parametros, se puede desplegar en una unica GPU T4 o similar para pruebas de concepto.

## Benchmarks y rendimiento

Datos reportados en la model card (comparativa entre Qwen3-1.7B sin ajuste y el adaptador LoRA):

| Metrica | Qwen3-1.7B base | Fine-tuned (LoRA) |
|---|---|---|
| JSON valido (%) | 99,55 | 100,0 |
| F1 micro de campos | 0,8264 | 0,9283 |
| Exact match | 0,4182 | 0,7136 |
| F1 intent | 0,7864 | 0,9591 |
| F1 sentiment | 0,7091 | 0,7545 |
| F1 order_id | 0,7914 | 0,9969 |
| F1 product_name | 0,9451 | 0,9957 |
| F1 city | 0,956 | 1,0 |
| F1 amount_inr | 0,9851 | 1,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB solo para pesos, mas el adaptador LoRA (0,1 GB) y el overhead de activaciones y cache KV.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4, por lo que GPUs de gama media como T4, RTX 3060, RTX 4060 o superiores son suficientes para inferencia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en fp16, o menos si se cuantiza el modelo base.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF. El autor proporciona un script `predict.py` para inferencia por lotes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hinglish-order-extraction-qwen3-1.7b-lora | 1.700 M (base) + LoRA | No disponible | Extraccion JSON en hinglish | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B | 1.700 M | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA especializados en extraccion de entidades | Variable | Variable | NER/IE por dominio | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en hinglish y en la tarea de extraccion de pedidos; su rendimiento fuera de ese dominio no esta documentado.
- No se detalla la composicion del dataset de entrenamiento, por lo que se desconocen posibles sesgos en la extraccion de nombres de producto, ciudades o importes.
- Riesgo de alucinacion en campos como order_id o amount_inr cuando el texto de entrada no contiene la informacion; el modelo podria generar valores plausibles pero incorrectos.
- La longitud de contexto no se especifica en la model card; se hereda del modelo base, pero no se confirma.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base Qwen3-1.7B.
- El repositorio tiene 0 descargas y 1 like, lo que indica que no ha sido validado por la comunidad; conviene evaluarlo en el dominio propio antes de usarlo en produccion.
- No se documentan capacidades multilingues mas alla del hinglish ni soporte de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/hshhimanshu1114/hinglish-order-extraction-qwen3-1.7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
