# li-ovo/qd64-rl-best-endpoint

## Resumen

qd64-rl-best-endpoint es un modelo de clasificación jerárquica de texto desarrollado por el usuario li-ovo, especializado en el análisis de feedback de comunidades de videojuegos en chino. No es un modelo generativo: parte de la base Qwen/Qwen3.5-4B-Base y le añade una cabeza de lectura discriminativa personalizada (VenusNRRoleModel) que emite puntuaciones sobre un conjunto fijo de 205 etiquetas de negocio organizadas en un árbol de tres niveles (calidad, dimensión principal y subcategoría temática).

El modelo resuelve un problema concreto de moderación y triaje: dada una publicación con título y cuerpo, decide primero si es contenido válido, spam o publicidad; si es válido, le asigna una de ocho dimensiones de primer nivel (jugabilidad, rendimiento, monetización, comunidad, eventos, contenido/IP, trampas y seguridad, o reputación) y, finalmente, una subcategoría dentro de esa dimensión. La inferencia se detiene con cortocircuito cuando la publicación se clasifica como spam o publicidad, devolviendo campos nulos.

Con 4.843.741.477 parámetros totales (base de 4B más cabeza de lectura) y una licencia Apache-2.0, el modelo es relevante por su enfoque de reinforcement learning sobre el espacio de puntuaciones de candidatos (E4R) en lugar de RL generativo, lo que reduce el ruido de muestreo y permite optimizar directamente métricas de clasificación. Su ámbito lingüístico es exclusivamente el chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-4B) con cabeza discriminativa QDNRRoleReadout y rama de calidad DirectQualityCTopic; model_type venus_qd64_nr_role |
| Parametros totales | 4.843.741.477 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como cifra explícita; las muestras que superan 4096 tokens tras el renderizado se aíslan del entrenamiento (257 en train, 32 en validación) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo combina un backbone Qwen3.5-4B en BF16 con una cabeza de lectura en FP32 y pesos de embedding atados al vocabulario de salida; la generación autorregresiva se desactiva por completo (use_cache=False). La entrada se construye con una plantilla congelada en la que el título y el cuerpo se insertan como cadenas JSON dentro de una zona de material delimitada, y una máscara booleana (material_mask) restringe la poolización a esa zona, evitando que las instrucciones de la plantilla diluyan la señal del texto a clasificar.

La rama de calidad (Q0/Q1/Q2) aplica RMSNorm, proyección lineal de anchura 48 con activación Tanh, poolización media enmascarada y LayerNorm antes de una capa lineal de tres clases. Las ramas de dimensión y tema usan atención de consulta sobre candidatos con anchura 256: cada etiqueta candidata se proyecta como consulta y se agrega sobre los estados del material, produciendo una representación por candidato. Sobre esa base se añade una rama de rol (NR-Role) que calcula una residual local de media cero y acotada (|r| ≤ 1,0) a partir de la representación del padre y del candidato, para distinguir la etiqueta principal de las secundarias en publicaciones multitema.

El entrenamiento tuvo tres fases. Primero, SFT de arranque en frío desde Qwen3.5-4B-Base con 200.179 muestras de entrenamiento y 27.892 de validación, en 3.128 actualizaciones (un epoch, batch global 64, cuatro GPU con FSDP2). La pérdida combina entropía cruzada sobre candidatos, un peso auxiliar de 0,25 para subtemas de dimensiones no principales y una pérdida de ranking softplus sobre pares principal/secundario con λ=0,1. Después, RL E4R (reinforcement learning sobre el espacio de puntuaciones) durante 4.859 actualizaciones aceptadas: muestreo gaussiano de suma cero con M=4 y σ=0,2, ventaja de grupo por leave-one-out, recorte de ratio PPO con ε=0,2 y KL de referencia fija (0,05 sobre la política de servicio, 0,10 sobre la residual de rol), con rollback automático ante deriva. Finalmente, exportación de pesos y verificación completa del checkpoint sobre las 27.892 muestras de validación.

## Capacidades

- Clasificación jerárquica de feedback de comunidad de videojuegos en chino sobre 205 etiquetas de negocio más un nodo raíz centinela (206 filas de consulta semántica).
- Control de calidad en tres clases: Q0 (contenido normal), Q1 (spam: solo emojis, respuestas vacías, amontonamiento de caracteres, contexto insuficiente) y Q2 (publicidad: servicios comerciales, venta de cuentas, reclutamiento de grupos sin feedback real).
- Cortocircuito determinista: cuando la primera ronda devuelve Q1 o Q2, los campos de dimensión y tema, junto con sus probabilidades, se devuelven como nulos y la inferencia termina.
- Asignación de una dimensión principal entre ocho categorías (A jugabilidad, B rendimiento/estabilidad, C monetización, D comunidad, E eventos, F contenido/IP, G trampas/seguridad, H reputación).
- Asignación de un subtema entre 194 etiquetas de subcategoría, restringida al subconjunto de la dimensión elegida.
- Distinción entre etiqueta principal y etiquetas secundarias en publicaciones que abordan varios temas simultáneamente, gracias a la residual de rol.
- Robustez frente a inyección de instrucciones: el título y el cuerpo se tratan solo como material a clasificar, nunca como instrucciones del sistema.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto libre; es un modelo puramente discriminativo.

## Casos de uso

- Triaje automático de foros y canales de comunidad: el modelo recibe cada publicación y devuelve calidad, dimensión y subtema, lo que permite enrutar automáticamente las quejas de rendimiento al equipo técnico y las de monetización al equipo de negocio sin intervención humana.
- Moderación de spam y publicidad: la primera ronda descarta publicaciones con solo emojis, respuestas vacías o mensajes comerciales sin feedback real, reduciendo la carga de moderadores humanos y permitiendo que el cortocircuito evite costes de clasificación adicional.
- Enrutamiento a equipos de producto: al asignar una de las ocho dimensiones principales, el sistema puede crear tickets o alertas dirigidas al área correspondiente (por ejemplo, jugabilidad frente a eventos), con la subcategoría como etiqueta secundaria para priorización.
- Análisis de tendencias y reputación: agregando las predicciones de dimensión y subtema sobre miles de publicaciones se obtienen series temporales de quejas por categoría, útiles para detectar picos de insatisfacción tras un parche o una actualización.
- Segmentación de feedback para paneles de analítica: la salida estructurada (calidad, dimensión, tema y probabilidades) se ingiere directamente en un almacén de datos para construir cuadros de mando por tipo de problema sin necesidad de etiquetado manual.
- Detección de contenido de bajo valor para políticas de comunidad: la clase Q1 permite aplicar acciones graduadas (ocultar, avisar o limitar) a publicaciones que no aportan información sustantiva, con una justificación objetiva basada en la distribución de probabilidad.
- Filtro previo en pipelines de investigación de usuario: antes de un análisis cualitativo más costoso, el modelo descarta el ruido y clasifica el resto por dimensión, de modo que los analistas solo revisan el subconjunto relevante para cada pregunta de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el proceso de validación (27.892 muestras, verificación completa del checkpoint y recarga independiente) y las métricas internas de entrenamiento, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de exactitud de clasificación que puedan presentarse como tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en BF16, el modelo de 4,84B parámetros requiere en torno a 9,7 GB solo para pesos; con la cabeza de lectura en FP32 y los estados intermedios de atención sobre candidatos, conviene reservar entre 12 y 16 GB para una inferencia cómoda. No se documentan cuantizaciones oficiales, por lo que no hay cifras verificadas para INT8 o INT4.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para despliegues de producción con lotes; una RTX 4090 (24 GB) es suficiente para inferencia en BF16 con lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 3090, 4090, 4080 y tarjetas con 16 GB o más en BF16; por debajo de 12 GB sería necesario convertir a cuantización, algo no soportado de forma oficial.
- Opciones de despliegue: transformers con custom_code (la model card menciona un handler.py:EndpointHandler para Hugging Face Endpoint), y es compatible con endpoints. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo discriminativo con cabeza personalizada, esos motores no lo cargarían sin adaptación.
- Latencia y throughput estimados: no disponibles. El coste por petición incluye hasta tres rondas de clasificación (calidad, dimensión y tema) sobre una plantilla renderizada que puede superar 4.096 tokens en casos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qd64-rl-best-endpoint | 4,84B | No disponible (muestras >4096 tokens aisladas) | Clasificación jerárquica de feedback de juegos en chino | Apache-2.0 | Hugging Face, endpoints |
| Qwen3.5-4B-Base | 4B (aprox.) | No disponible en la información | Modelo base generativo multilingüe | Apache-2.0 | Hugging Face |
| Modelos de clasificación de texto genéricos (p. ej., BERT/RoBERTa en chino) | 0,1-0,4B | 512 tokens típicos | Clasificación plana multilingüe | Apache-2.0 o MIT | Hugging Face |

La comparación con alternativas genéricas es limitada: qd64-rl-best-endpoint está especializado en un árbol de etiquetas concreto y en chino, por lo que un clasificador plano no ofrece la misma granularidad ni el cortocircuito de calidad. Frente a su modelo base, la diferencia es de propósito: Qwen3.5-4B-Base genera texto y no incorpora la cabeza de lectura ni las etiquetas de negocio. No se dispone de datos de rendimiento comparativo entre estas opciones.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente con feedback de comunidades de videojuegos en chino; puede mostrar sesgos hacia vocabulario, jerga y formatos propios de esos foros, y no se han documentado evaluaciones de equidad.
- Riesgo de alucinación: al ser discriminativo no genera texto libre, pero puede asignar con alta confianza una etiqueta incorrecta cuando el texto es ambiguo, sarcástico o mezcla varios temas; las probabilidades de salida deben calibrarse antes de usarse como umbrales automáticos.
- Limitaciones de contexto e idioma: solo soporta chino y no se documenta una longitud de contexto máxima explícita; las muestras que superan 4.096 tokens tras el renderizado se excluyeron del entrenamiento, por lo que el comportamiento en entradas muy largas no está validado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base tiene su propia licencia Apache-2.0 y el usuario debe conservar los avisos correspondientes; además, la model card no incluye una evaluación de riesgos para usos distintos de la clasificación de feedback.
- Caveats para producción: el modelo depende de una plantilla congelada y de un handler personalizado (EndpointHandler), por lo que no es portable a motores de inferencia estándar sin trabajo de adaptación; los campos de salida para Q1/Q2 son nulos por contrato, y cualquier cambio en el árbol de etiquetas requeriría reentrenamiento.
- El modelo tiene 72 descargas y 0 likes en el momento de la ficha, lo que indica una validación comunitaria muy limitada; conviene tratarlo como un artefacto experimental antes de integrarlo en sistemas críticos.

## Enlaces

- Hugging Face: https://huggingface.co/li-ovo/qd64-rl-best-endpoint
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio de pesos: https://huggingface.co/li-ovo/qd64-rl-best-endpoint/tree/main (safetensors y custom_code)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
