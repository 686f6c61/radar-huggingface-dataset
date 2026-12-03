# JW-Hubs/d3-nano-W4A16-AutoRound

## Resumen

d3-nano-W4A16-AutoRound es una versión cuantizada a 4 bits del modelo multimodal d3-nano, desarrollado por el equipo de vLLM Semantic Router (Decision 3.0) y publicado por JW-Hubs. Se trata de un modelo de decisión de aproximadamente 1.061 millones de parámetros (en torno a 1B, pese a la nomenclatura "2B" que emplea la model card) que evalúa entradas de texto, JSON, imágenes y vídeo contra preguntas de decisión (elección múltiple, sí/no y puntuación) y devuelve probabilidades directas en un único paso hacia delante, sin generar tokens.

La relevancia de esta variante reside en la cuantización: se ha aplicado Intel AutoRound con pesos de 4 bits y activaciones de 16 bits (W4A16), grupo de tamaño 32, cuantización simétrica y 1200 iteraciones de calibración sobre 512 muestras. El codificador visual se ha mantenido explícitamente sin cuantizar para preservar la fidelidad en tareas de visión y vídeo. El resultado reduce la huella de pesos del backbone lingüístico en un factor aproximado de 3 a 3,5 veces respecto a BF16, lo que facilita el despliegue en GPUs de gama media, aceleradores de borde y hardware embebido.

El modelo está pensado para enrutamiento semántico y clasificación zero-shot dentro de arquitecturas de agentes y routers de decisión, no para generación de texto libre. Su licencia Apache-2.0 y su integración con transformers 5.17.0 lo hacen adecuado para pipelines de producción que necesiten clasificar intenciones, rutas o criterios de forma determinista y de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base qwen3_5) con codificador visual y atención lineal; modelo de decisión con salida de probabilidades en un solo paso |
| Parametros totales | 1.061.364.544 (aprox. 1,06B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud de calibración declarada; contexto máximo no especificado) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), grupo 32, simétrica; codificador visual en FP16/BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,5 GB; requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo base d3-nano es un transformer multimodal construido sobre la familia qwen3_5, con un codificador visual que procesa imágenes y fotogramas de vídeo y un backbone lingüístico que integra las representaciones multimodales. La innovación principal es su naturaleza de modelo de decisión: en lugar de generar tokens autoregresivamente, evalúa un estado (texto, JSON, imagen o vídeo) contra un conjunto de preguntas tipificadas (choice, noul —sí/no— y score) y emite probabilidades directas en un único forward pass. Esto elimina la latencia de decodificación y hace que la salida sea determinista y fácil de umbralizar. La model card menciona soporte de atención lineal y una dependencia opcional de flash-linear-attention para acelerar ese componente.

Sobre el entrenamiento del modelo base no se proporcionan detalles en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). La variante cuantizada se ha generado con Intel AutoRound usando 1200 iteraciones, 512 muestras de calibración, batch de 4 y secuencia de 4096, con `enable_torch_compile` activado para acelerar la calibración y con `quant_nontext_module` desactivado, de modo que el codificador visual permanece en precisión completa.

## Capacidades

- Clasificación zero-shot y enrutamiento semántico: evalúa entradas contra preguntas de tipo choice, noul (sí/no) y score, devolviendo probabilidades.
- Procesamiento multimodal: acepta texto, JSON, imágenes (rutas, URLs, objetos PIL o base64) y clips de vídeo.
- Salida determinista sin generación de tokens: un único forward pass por consulta.
- Soporte de múltiples preguntas simultáneas en una misma llamada mediante el API `system_one`.
- Capacidad de grounding visual preservada gracias al codificador visual sin cuantizar.
- Integración con vLLM Semantic Router para pipelines de decisión y agentes.
- No dispone de tool calling ni de razonamiento multi-paso generativo; su función es la clasificación y puntuación.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar una consulta de cliente en equipos (devoluciones, facturación, técnico) mediante preguntas de tipo choice, con contexto de hasta 4096 tokens y salida probabilística para umbralizar derivaciones.
- Verificación documental con imágenes: comprobar si un recibo o albarán contiene un producto concreto usando preguntas noul sobre la imagen adjunta, aprovechando el codificador visual sin cuantizar.
- Triaje de urgencia: asignar una puntuación de urgencia (routine, soon, today) a solicitudes entrantes para priorizar colas de atención.
- Moderación y clasificación de contenido: evaluar si un texto o fotograma de vídeo cumple criterios definidos, con salida de probabilidad apta para reglas de negocio.
- Router de agentes LLM: decidir qué herramienta o subagente debe atender una petición dentro de un sistema multiagente, con baja latencia al no generar tokens.
- Despliegue en borde: ejecutar clasificación multimodal en GPUs de gama media o aceleradores embebidos gracias a la reducción de huella de pesos de 3 a 3,5 veces frente a BF16.
- Extracción de señales estructuradas: evaluar JSON de estado contra criterios de negocio para disparar automatizaciones en pipelines de CI/CD o workflows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente afirma que no hay degradación en benchmarks de QA visual (CV-Bench, Perception Test) respecto al modelo base, sin aportar cifras.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,5 GB en safetensors; en inferencia W4A16 se puede estimar en torno a 2-3 GB de pesos más overhead de activaciones y del codificador visual en FP16/BF16.
- GPU recomendadas: tarjetas de gama media con 8-12 GB (RTX 3060, RTX 4060 Ti, RTX 4070), estaciones de trabajo con A10 o L4, y aceleradores de borde.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más, dado el tamaño del modelo.
- Opciones de despliegue: transformers 5.17.0 con `trust_remote_code=True` y `device_map="auto"`; AutoRound para recuantización; integración con vLLM Semantic Router. No se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al no generar tokens, la latencia por consulta debería ser de un único forward pass, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| d3-nano-W4A16-AutoRound (este) | ~1,06B | 4096 (calibración) | Texto, imagen, vídeo | Apache-2.0 | Cuantizado W4A16, salida de probabilidades |
| vllm-sr/d3-nano (base) | ~1,06B (no confirmado) | No disponible | Texto, imagen, vídeo | Apache-2.0 | Precisión completa BF16, mayor huella |
| Modelos de clasificación zero-shot tipo BERT/clásicos | Variable | 512 típico | Solo texto | Variable | Sin capacidad multimodal ni de vídeo |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso; su uso está restringido a clasificación y puntuación.
- Riesgo de calibración sesgada: la cuantización se calibró con 512 muestras y secuencia de 4096; dominios muy distintos pueden degradar la precisión.
- Idiomas soportados no declarados: no se garantiza un rendimiento multilingüe más allá de lo que herede del modelo base.
- El codificador visual sin cuantizar mantiene mayor consumo de memoria y cómputo que el resto del modelo.
- Riesgo de alucinación bajo en la salida (probabilidades), pero las preguntas mal formuladas o criterios ambiguos pueden producir clasificaciones erróneas.
- Requiere `trust_remote_code=True` y transformers 5.17.0, lo que implica revisar el código remoto antes de usarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base vllm-sr/d3-nano.
- No se han publicado evaluaciones independientes de sesgos ni de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JW-Hubs/d3-nano-W4A16-AutoRound
- Modelo base: https://huggingface.co/vllm-sr/d3-nano
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
