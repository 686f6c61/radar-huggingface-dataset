# hadeis/customer-support-qwen25-3b-dpo-v2

## Resumen

El modelo `hadeis/customer-support-qwen25-3b-dpo-v2` es un ajuste fino (fine-tuning) de Qwen2.5-3B-Instruct orientado a tareas de atencion al cliente. Lo desarrolla el usuario hadeis y se distribuye con licencia Apache 2.0. Parte del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit`), sobre el que se aplico un entrenamiento adicional, presumiblemente con DPO (asi lo sugiere el sufijo `-dpo-v2` del identificador), aunque la model card no documenta el procedimiento.

Se trata de un modelo denso de 3.085.938.688 parametros (unos 3,09 mil millones) con arquitectura transformer Qwen2, disenado para generacion de texto conversacional. Su interes practico radica en que ofrece un tamano contenido que cabe en GPUs de consumo, lo que permite desplegar un asistente de soporte en infraestructura modesta. No obstante, la documentacion publicada es minima: no se detallan datos de entrenamiento, hiperparametros, composicion del dataset ni resultados de evaluacion.

La relevancia del modelo es limitada y muy especifica: sirve como ejemplo de ajuste fino ligero con Unsloth y TRL sobre una base ya capaz, pero carece de la trazabilidad y validacion que se exigen en entornos de produccion. Con 68 descargas y sin likes en el momento de la consulta, es un artefacto de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 3.085.938.688 (3,09 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct, 32.768 tokens segun la familia base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint base de Unsloth es bnb-4bit; el repo pesa 7,4 GB y contiene safetensors) |
| Idiomas soportados | en (segun la model card; la familia Qwen2.5 soporta mas idiomas, no confirmado para este ajuste) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2 en configuracion densa de aproximadamente 3 mil millones de parametros, la misma del modelo base Qwen2.5-3B-Instruct. Se trata de un transformer decoder-only con atencion por causalidad, disenado para generacion autorregresiva de texto. El ajuste se realizo a partir del checkpoint de Unsloth cuantizado en 4 bits, lo que implica que el entrenamiento partio de pesos comprimidos con bitsandbytes.

Segun la model card, el entrenamiento se hizo con Unsloth y la libreria TRL de Hugging Face, lo que permitio, en palabras del autor, un entrenamiento "2x mas rapido". No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO (aunque el sufijo del nombre lo sugiere, no se documenta), ni los hiperparametros empleados. Tampoco se detalla si se aplico LoRA o un ajuste completo. Esta ausencia de informacion impide reproducir el entrenamiento o auditar sus datos, lo que constituye una limitacion seria para cualquier uso en produccion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de atencion al cliente.
- Razonamiento basico y respuesta a preguntas, heredados de Qwen2.5-3B-Instruct.
- Generacion de codigo y matematicas a nivel basico, limitado por el tamano del modelo.
- Soporte de tool calling / function calling: heredado potencialmente de la base Qwen2.5, no confirmado ni documentado para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: la model card declara unicamente ingles; el soporte multilingue de la familia base no esta confirmado para este checkpoint.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Etiquetas think: no documentadas en la model card.

## Casos de uso

- Atencion al cliente automatizada de primer nivel: el modelo puede gestionar conversaciones multi-turno en ingles sobre consultas frecuentes (estado de pedidos, devoluciones, horarios), aprovechando el ajuste especifico y su tamano reducido para desplegarse en una sola GPU.
- Clasificacion y enrutado de tickets: dado su entrenamiento orientado a soporte, puede etiquetar la intencion de un mensaje entrante y derivarlo al departamento adecuado, con latencia baja gracias a sus 3 mil millones de parametros.
- Generacion de respuestas sugeridas para agentes humanos: integrado en un panel de atencion, propone borradores de respuesta que el operador revisa y edita, reduciendo el tiempo de gestion.
- Chatbot embebido en aplicaciones web o moviles: al caber en GPUs de consumo y cuantizarse a 4 bits, puede servirse con llama.cpp u Ollama en infraestructura de bajo coste para asistencia basica.
- Prototipado rapido de asistentes verticales: sirve como base para experimentar con ajustes adicionales mediante LoRA sobre un dominio concreto, dado que el flujo Unsloth + TRL esta documentado por el autor.
- Extraccion de informacion de conversaciones: puede resumir hilos de soporte o extraer entidades (numero de pedido, producto, motivo de reclamacion) para alimentar un CRM, aunque la precision en tareas estructuradas no esta validada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 6,2 GB solo para pesos (3,09 B x 2 bytes), mas overhead de KV cache y activaciones; en cuantizacion 4 bits, en torno a 2-3 GB de pesos.
- GPU recomendadas: para FP16, una RTX 3090, RTX 4090, A10G o A100 40GB ofrecen margen holgado; para 4 bits, una RTX 3060 de 12 GB o incluso GPUs de 8 GB son suficientes.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090 y similares, especialmente con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama mediante conversion a GGUF (no se proporciona GGUF en el repo).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hadeis/customer-support-qwen25-3b-dpo-v2 | 3,09 B | no disponible | Apache 2.0 | Hugging Face (68 descargas) |
| Qwen2.5-3B-Instruct (Alibaba) | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente documentado |
| Llama 3.2 3B Instruct (Meta) | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, con restricciones de uso |
| Phi-3.5-mini-instruct (Microsoft) | 3,8 B | 128.000 tokens | MIT | Hugging Face |

El modelo ajustado no aporta mejoras documentadas frente a su base Qwen2.5-3B-Instruct; su ventaja seria la especializacion en soporte, no verificada con benchmarks. Frente a Llama 3.2 3B y Phi-3.5-mini, ofrece menor contexto declarado y menos documentacion, aunque una licencia permisiva (Apache 2.0) mas favorable que la de Llama.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, hiperparametros y evaluacion: no es posible auditar sesgos ni verificar la calidad del ajuste.
- Riesgo de alucinacion inherente a un modelo de 3 mil millones de parametros, agravado por la falta de evaluacion en el dominio de soporte.
- Sesgos conocidos: no documentados; el modelo base Qwen2.5 presenta sesgos de genero, culturales y geograficos habituales, que el ajuste no corrige necesariamente.
- Limitacion idiomatica: la model card declara solo ingles; no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base y de los datos de ajuste, no declarados.
- El checkpoint base de Unsloth esta cuantizado en 4 bits, lo que puede introducir perdida de precision respecto al modelo original; no se indica si el ajuste se consolido en precision completa.
- Nombre con sufijo `-dpo-v2` sin confirmacion de que se aplicara DPO: posible discrepancia entre el nombre y el procedimiento real.
- Para produccion: sin benchmarks, sin model card detallada y con 68 descargas, no se recomienda su uso en entornos criticos sin una evaluacion propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hadeis/customer-support-qwen25-3b-dpo-v2
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
