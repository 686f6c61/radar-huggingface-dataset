# JW-Hubs/clef-W4A16-AutoRound-GPTQ

## Resumen

Clef-W4A16-AutoRound-GPTQ es una versión cuantizada a 4 bits del modelo multimodal Cloudflare/Clef, publicada por el usuario JW-Hubs. Clef es un modelo de decisión multimodal de aproximadamente 9B parámetros, post-entrenado a partir de Qwen3.5, que evalúa esquemas estructurados (texto, JSON, imagen, vídeo) y devuelve distribuciones de probabilidad calibradas sobre preguntas tipadas en un único forward pass, sin generación autorregresiva de tokens. Este release concreto aplica cuantización W4A16 (pesos de 4 bits, activaciones de 16 bits) mediante Intel AutoRound con GPTQ y el formato compressed-tensors.

La relevancia de esta ficha radica en que ofrece una vía de despliegue notablemente más ligera del modelo base, manteniendo en BF16 nativo los componentes sensibles (torre de visión, cabeza de esquema conjunta y convoluciones lineales de la atención de Qwen3.5). El autor declara cero pérdida de precisión frente al checkpoint original en las suites de prueba de texto, JSON e imagen. El modelo está pensado para tareas de clasificación y salida estructurada tipada, no para generación libre de texto.

El modelo se distribuye con licencia Apache 2.0, requiere código personalizado (`joint_schema_model.py`) para su carga y expone una API propietaria denominada `systemone`. Su pipeline declarado es image-text-to-text y su tamaño de repositorio es de 19,5 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5 (atención lineal + atención estándar), con cabeza de esquema conjunta para salida tipada |
| Parámetros totales | 3.029.765.360 (según safetensors del release cuantizado); el modelo base Clef se describe como ~9B |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens (configuración de servicio indicada: `--max-model-len 32k`) |
| Tipos de cuantización | W4A16 (4 bits pesos, 16 bits activaciones), AutoRound con `sym=True`, `group_size=64`; GPTQ; compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); componentes en BF16 nativo |

## Arquitectura y entrenamiento

El modelo base Clef se construye sobre Qwen3.5, un transformer que combina capas de atención lineal con atención estándar. Sobre esa base, Cloudflare añade una "joint schema head" que permite emitir, en un único forward pass, distribuciones de probabilidad calibradas para preguntas tipadas (elección entre criterios, puntuación ordinal y binaria sí/no). No hay decodificación autorregresiva: el modelo no genera texto libre, sino que produce respuestas estructuradas directamente desde el estado de entrada.

En cuanto al entrenamiento, la model card indica que Clef es un modelo "post-trained" sobre Qwen3.5, pero no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La versión aquí descrita no reentrena el modelo, sino que lo cuantiza con Intel AutoRound W4A16. La innovación técnica destacable de este release es la preservación selectiva en BF16 de la torre de visión, la cabeza de esquema conjunta y las convoluciones lineales, con el objetivo declarado de evitar degradación OCR/visual y deriva en las capas de atención lineal de Qwen3.5.

## Capacidades

- Evaluación de esquemas estructurados: acepta texto, JSON, imágenes y vídeo como estado de entrada y devuelve respuestas tipadas sobre preguntas definidas por el usuario.
- Salida de probabilidad calibrada: cada pregunta devuelve una elección junto con un nivel de confianza (por ejemplo, `0.87`), útil para umbrales y enrutamiento.
- Tres tipos de pregunta: elección entre criterios (`choice`), puntuación ordinal (`score`) y binaria sí/no (`noul`).
- Procesamiento multimodal de imágenes: evaluación de documentos, recibos y capturas con la torre de visión preservada en BF16.
- Soporte de estado JSON: puede razonar sobre estados estructurados serializados.
- Sin generación libre de tokens: produce decisiones en un solo paso, lo que reduce latencia frente a modelos generativos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Triaje de incidentes en producción: dado un estado en texto o JSON con métricas y errores, el modelo clasifica severidad y equipo responsable con confianza asociada, integrándose en sistemas de alerta para priorizar páginas.
- Enrutamiento de tickets de soporte: a partir del texto del ticket, devuelve la categoría y el equipo destino mediante preguntas de tipo `choice`, con umbral de confianza para escalado manual.
- Verificación documental con imágenes: evalúa recibos, facturas o capturas para responder preguntas binarias como "¿el importe supera 1000 USD?" o "¿el texto es legible?", usando la torre de visión en BF16.
- Moderación y clasificación de contenido: clasifica publicaciones o mensajes en categorías predefinidas con puntuaciones calibradas, útil para pipelines de revisión automática.
- Control de calidad en pipelines de datos: etiqueta registros estructurados (JSON) según criterios de validación, devolviendo decisiones tipadas que alimentan sistemas de validación automática.
- Decisión en agentes automatizados: como componente de enrutamiento dentro de un agente mayor, recibe el estado actual y decide la siguiente acción entre un conjunto cerrado de opciones, sin coste de generación autorregresiva.
- Análisis de vídeo para clasificación de eventos: el modelo declara soporte de vídeo como estado de entrada, permitiendo clasificar escenas o eventos según criterios tipados (siempre que el pipeline de carga lo soporte).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara "cero pérdida observada" frente al checkpoint base en las suites de prueba de texto, JSON e imagen, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,5 GB en safetensors; con cuantización W4A16 y caché KV en FP8, un despliegue en una GPU de 24 GB es viable, aunque el margen depende de la longitud de contexto y del número de secuencias concurrentes.
- GPU recomendadas: A100 (40/80 GB) o H100 para máxima concurrencia; RTX 4090 (24 GB) para despliegues de una sola GPU con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 24 GB; en GPUs de 16 GB requeriría reducir contexto o concurrencia.
- Opciones de despliegue: vLLM (requiere `vllm > v0.31.0` o imagen `vllm/vllm-openai:nightly`), con `--trust-remote-code`; carga directa con `transformers` y el módulo `joint_schema_model.py` incluido en el repo.
- Configuración de servicio sugerida por el autor: `--max-model-len 32k`, `--max-num-batched-tokens 32k`, `--max-num-seqs 128`, `--kv-cache-dtype fp8`, `--gpu-memory-utilization 0.90`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--dtype bfloat16`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-W4A16-AutoRound-GPTQ (este) | 3,03B en safetensors (base ~9B) | 32k | Decisiones tipadas calibradas, multimodal | Apache 2.0 | Hugging Face, vLLM |
| Cloudflare/Clef (base) | ~9B | no disponible | Decisiones tipadas calibradas, multimodal | Apache 2.0 | Hugging Face |
| Qwen3.5 (modelo del que deriva) | no disponible | no disponible | Generación de texto libre | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni respuestas conversacionales; solo emite decisiones tipadas sobre preguntas predefinidas.
- Requiere código personalizado (`joint_schema_model.py`) y `--trust-remote-code` en vLLM, lo que implica revisar el código antes de desplegar en producción.
- La API `systemone` y el SDK `typesafe_sdk` son propietarios y específicos de este ecosistema; la integración con otros frameworks no está documentada.
- La model card no detalla sesgos conocidos ni datos de entrenamiento, por lo que no es posible evaluar riesgos de sesgo de forma informada.
- Riesgo de alucinación: aunque el modelo no genera texto, las probabilidades calibradas pueden ser incorrectas si el estado de entrada es ambiguo o está fuera de distribución; se recomienda usar umbrales de confianza.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe correcto.
- Soporte de vídeo declarado en la descripción, pero los ejemplos de la model card solo cubren texto, JSON e imagen.
- El autor declara cero pérdida de precisión, pero no aporta cifras verificables de benchmarks.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Cloudflare/Clef y de Qwen3.5 antes de redistribuir.

## Enlaces

- Hugging Face del release cuantizado: https://huggingface.co/JW-Hubs/clef-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/Cloudflare/Clef
