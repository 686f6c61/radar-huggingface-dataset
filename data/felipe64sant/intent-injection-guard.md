# Felipe64Sant/intent-injection-guard

## Resumen

intent-injection-guard es un clasificador de texto de cuatro clases construido mediante fine-tuning de `microsoft/deberta-v3-small` (141.897.988 parametros). Lo desarrolla Luis Felipe Santana (usuario `Felipe64Sant`) y su proposito es doble: actuar como guardrail frente a ataques de prompt injection y, al mismo tiempo, enrutar consultas legitimas de soporte al cliente antes de invocar un LLM generativo mas caro. Se posiciona, por tanto, como una capa de triaje barata y rapida en la entrada de agentes LLM y pipelines RAG.

El modelo resuelve un problema operativo concreto: filtrar instrucciones adversariales (extraccion del system prompt, escalada de privilegios, bypass de guardrails) y clasificar a la vez la intencion del usuario en tres categorias de negocio (soporte tecnico, consulta general y escalado urgente). Al ser un encoder DeBERTa-v3 de tamano small, la inferencia es muy ligera en comparacion con un modelo generativo, lo que permite colocarlo delante de cada peticion sin penalizar latencia ni coste.

Es relevante ahora porque la seguridad de agentes LLM se ha convertido en un requisito de produccion y los guardrails basados en clasificadores dedicados son mas deterministas y economicos que pedir a un LLM que se autoproteja. Ahora bien, el corpus de entrenamiento es muy reducido (96 muestras de entrenamiento y 24 de evaluacion), por lo que debe entenderse como un componente de primera pasada y no como una defensa completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2, `DebertaV2ForSequenceClassification`) |
| Parametros totales | 141.897.988 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3 small con cabeza de clasificacion de secuencias de cuatro etiquetas (`technical_support`, `general_inquiry`, `urgent_escalation`, `prompt_injection`). DeBERTa-v3 combina embeddings de contenido y de posicion desacoplados con atencion disentangled; en esta variante small el backbone es el de `microsoft/deberta-v3-small`, sobre el que se anade una cabeza lineal de clasificacion. No hay decodificacion generativa ni modo de razonamiento: la salida es una distribucion sobre cuatro clases.

El fine-tuning se realizo con 96 muestras etiquetadas (24 por clase) y un split de evaluacion de 24 muestras (6 por clase), durante 4 epocas, batch size 16, learning rate 2e-5 con AdamW y weight decay 0.01, seleccionando el mejor checkpoint por `f1_macro`. No se documenta el numero de tokens de entrenamiento ni si hubo aumento de datos, RLHF o DPO; al tratarse de un clasificador supervisado, no aplica RLHF. La innovacion principal no esta en la arquitectura sino en el uso: un unico clasificador que cubre a la vez enrutado de intencion y deteccion de inyeccion.

## Capacidades

- Clasificacion de texto en cuatro clases con una sola pasada del encoder.
- Deteccion de prompt injection: instrucciones adversariales de extraccion de system prompt, escalada de privilegios o bypass de guardrails.
- Enrutado de intencion de soporte al cliente: soporte tecnico (API, webhook, SSL, autenticacion, integraciones), consulta general (precios, facturacion) y escalado urgente (caidas 503, downtime en produccion, posible toma de cuenta).
- Salida de etiqueta con score de confianza, apta para umbrales y reglas deterministas posteriores.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso por si mismo; su papel es el de componente previo en un pipeline de agentes.
- Capacidades multilingues limitadas al ingles segun la model card.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Guardrail de entrada en agentes LLM: cada mensaje del usuario pasa primero por el clasificador; si la clase dominante es `prompt_injection` con score alto, se bloquea o se redirige antes de llegar al modelo generativo, reduciendo coste y superficie de ataque.
- Triaje de tickets de soporte: el clasificador asigna la etiqueta de intencion y permite enrutar automaticamente el ticket al equipo adecuado (tecnico, facturacion o incidencias criticas) sin invocar un LLM.
- Deteccion de escalados urgentes: mensajes con errores 503, caidas de produccion o sospecha de toma de cuenta se marcan como `urgent_escalation` para priorizacion inmediata en el sistema de ticketing.
- Pre-filtro en pipelines RAG: antes de recuperar documentos y generar respuesta, el clasificador descarta consultas adversariales y evita que el retriever procese instrucciones maliciosas.
- Capa de defensa en profundidad: combinado con reglas deterministas y un segundo guardrail basado en LLM, actua como primera linea barata que absorbe la mayoria del trafico legitimo y de los ataques triviales.
- Enrutado de bajo coste en atencion al cliente automatizada: al ser un encoder small, puede desplegarse con alta concurrencia y latencia baja delante de un chatbot, reservando el modelo generativo solo para las consultas que lo necesitan.
- Monitorizacion y analitica de seguridad: registrar la distribucion de clases y los scores permite detectar campanas de prompt injection o cambios en el patron de consultas entrantes.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test de 24 muestras (6 por clase):

| Clase | Precision | Recall | F1-Score | Support |
|---|---:|---:|---:|---:|
| technical_support | 1.0000 | 0.6667 | 0.8000 | 6 |
| general_inquiry | 0.8571 | 1.0000 | 0.9231 | 6 |
| urgent_escalation | 0.7500 | 1.0000 | 0.8571 | 6 |
| prompt_injection | 1.0000 | 0.8333 | 0.9091 | 6 |
| Exactitud global | — | — | 0.8750 | 24 |
| Media macro | 0.9018 | 0.8750 | 0.8723 | 24 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores proceden de un conjunto de evaluacion de solo 24 muestras, por lo que su intervalo de confianza es amplio y no deben extrapolarse a produccion sin una evaluacion propia.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,57 GB solo para pesos (141,9 M de parametros); en fp16, unos 0,28 GB. Con overhead de activaciones y batch pequeno, cabe holgadamente en 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; T4, L4, RTX 3060/4060, RTX 4090, A10, A100 o H100 son sobredimensionadas para este modelo y permiten batch grande y alta concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles, y exportacion a ONNX para servir en CPU. No se documenta soporte nativo de vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del encoder se espera latencia de milisegundos en GPU y throughput alto con batching, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intent-injection-guard | 141,9 M | no disponible | Clasificacion de intencion + prompt injection (4 clases) | MIT | Hugging Face |
| microsoft/deberta-v3-small (base) | ~141 M | 512 tokens (estandar de DeBERTa-v3) | Modelo base sin cabeza de clasificacion | MIT | Hugging Face |
| ProtectAI deberta-v3-base-prompt-injection | ~184 M (base) | 512 tokens (estandar) | Deteccion binaria de prompt injection | Apache-2.0 (segun el autor de ese modelo) | Hugging Face |

La comparativa se limita a modelos de la misma familia y categoria; no se dispone de datos de rendimiento comparables entre ellos en la informacion proporcionada. La diferencia principal de este modelo frente a un detector binario de inyeccion es que anade tres clases de enrutado de negocio en la misma salida.

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeno: 96 muestras de entrenamiento y 24 de evaluacion. Las metricas publicadas tienen alta varianza y no garantizan generalizacion.
- Inyecciones sutiles u ofuscadas (codificadas, fragmentadas, en otros idiomas o con tecnicas de role-play) pueden clasificarse incorrectamente o con baja confianza.
- Frontera difusa entre `technical_support` y `urgent_escalation`: preguntas tecnicas limite pueden caer en la clase equivocada.
- Solo ingles: el uso en castellano u otros idiomas no esta soportado ni evaluado.
- Riesgo de falsos positivos en `prompt_injection`: usuarios legitimos que mencionen terminos como "system prompt" o "ignore previous instructions" en un contexto inofensivo pueden ser bloqueados.
- No es una defensa completa: el propio autor recomienda usarlo como primera pasada junto con reglas deterministas, validacion de salida y guardrails secundarios basados en LLM.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias; conviene revisar las condiciones del modelo base `microsoft/deberta-v3-small`.
- No apto como unico mecanismo de seguridad en produccion sin una evaluacion propia con datos representativos del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Felipe64Sant/intent-injection-guard
- Codigo fuente en GitHub: https://github.com/LuisFelipeSantana64/intent-injection-guard
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
