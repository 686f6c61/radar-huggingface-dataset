# Ilyha12/CardExpert

## Resumen

CardExpert es un ajuste fino mediante LoRA del modelo base Qwen2.5-3B, desarrollado por el usuario Ilyha12 y publicado en Hugging Face. Se trata de un asistente conversacional de dominio específico orientado a consultas sobre tarjetas bancarias en ruso: retrocesos de cargo (chargebacks), bloqueos impuestos por el banco central y reglas de los sistemas de pago. El modelo no es un entrenamiento desde cero, sino la fusión de los pesos del Qwen2.5-3B original con un adaptador LoRA entrenado sobre pares pregunta-respuesta del ámbito bancario.

Con 3.085.938.688 parámetros y un repositorio de 6,2 GB en precisión F16, el modelo está pensado para integrarse en un pipeline de generación aumentada por recuperación (RAG): el modelo aporta el estilo de respuesta y el conocimiento del dominio, mientras que el contexto documental se inyecta en el prompt. Su relevancia es limitada y muy acotada: es un artefacto de nicho, con cero descargas en el momento de la consulta, un solo «like» y una licencia que restringe el uso comercial.

La arquitectura subyacente es la de Qwen2.5-3B, un transformer decoder-only denso de la familia Qwen2.5, con una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 en la familia, aunque el ajuste no documenta cambios en este aspecto). El modelo está etiquetado como compatible con text-generation-inference y endpoints, lo que facilita su despliegue en infraestructura estándar de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), ajuste fino con LoRA fusionado |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el base Qwen2.5-3B soporta 32.768 tokens nativos |
| Tipos de cuantizacion | no disponible (pesos publicados en F16; convertible a GGUF) |
| Idiomas soportados | Ruso (ru) |
| Licencia | qwen-research (Qwen Research License), uso no comercial para la variante 3B |
| Formato de pesos | safetensors (F16), con tokenizer.json, tokenizer_config.json y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B, un transformer decoder-only denso con atención de múltiples cabezas y las optimizaciones estándar de la familia Qwen2.5 (RoPE, RMSNorm, SwiGLU). Sobre esta base se aplicó un adaptador LoRA con rango r=16, alpha=32 y dropout de 0,05, dirigido a las proyecciones q_proj, k_proj, v_proj y o_proj. Posteriormente los pesos del adaptador se fusionaron con los del modelo base, dando como resultado un checkpoint único en F16 de aproximadamente 5,9 GB.

Los datos de entrenamiento consisten en pares «pregunta → respuesta» sobre tarjetas bancarias y chargebacks, según la model card. No se documenta el volumen de tokens, la composición del dataset, la procedencia de los datos ni si hubo etapas de RLHF o DPO. Tampoco se especifican hiperparámetros de entrenamiento más allá de los del LoRA (tasa de aprendizaje, épocas, tamaño de lote) ni se menciona ninguna innovación técnica adicional, como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso sobre temática bancaria.
- Respuesta a consultas de dominio: retrocesos de cargo, bloqueos del banco central y reglas de sistemas de pago.
- Integración en pipelines RAG: el modelo está etiquetado explícitamente como rag y se espera que reciba contexto documental en el prompt.
- Soporte de plantilla de chat mediante chat_template.jinja, lo que permite formatear turnos de conversación multi-turno.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multilingües: solo ruso declarado; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Atención al cliente en banca: el modelo puede gestionar conversaciones multi-turno sobre incidencias con tarjetas, apoyándose en el contexto documental recuperado por el pipeline RAG para responder con la terminología correcta.
- Asistente interno para agentes de soporte: se usaría como generador de borradores de respuesta que el operador revisa antes de enviar, reduciendo el tiempo de redacción en consultas repetitivas de chargeback.
- Base de un sistema RAG documental: dado que el ajuste se entrenó sobre pares pregunta-respuesta del dominio, encaja como componente generador de un pipeline que recupera normativa de sistemas de pago y la inyecta en el prompt.
- Clasificación y reformulación de consultas: puede reescribir la pregunta del usuario en términos técnicos del dominio antes de pasarla al recuperador, mejorando la precisión de la búsqueda.
- Prototipado rápido en local: al ser un modelo de 3B en F16, se puede ejecutar en una GPU de consumo para validar flujos conversacionales antes de escalar a un modelo mayor.
- Generación de FAQ y material de formación: a partir de la normativa introducida en el contexto, el modelo puede redactar respuestas de referencia para bases de conocimiento internas.
- Despliegue en Ollama o llama.cpp: la model card incluye instrucciones para crear un Modelfile y para convertir los pesos a GGUF, lo que permite probar el asistente en estaciones de trabajo sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB para pesos.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): alrededor de 2-2,5 GB para pesos.
- GPU recomendadas: A100 o H100 para despliegue con concurrencia y contextos largos; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en F16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en F16 (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070) y en tarjetas con 4-6 GB usando cuantización de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), Ollama (la model card documenta un Modelfile), llama.cpp tras conversión a GGUF con convert_hf_to_gguf.py, y vLLM como opción estándar para el formato safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CardExpert (este modelo) | 3,09B | no disponible (base: 32.768) | qwen-research, no comercial | Hugging Face, 0 descargas | Ajuste LoRA de dominio bancario en ruso |
| Qwen/Qwen2.5-3B | 3,09B | 32.768 nativos | qwen-research, no comercial | Hugging Face, ampliamente usado | Modelo base generalista multilingüe |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 nativos | qwen-research, no comercial | Hugging Face | Variante alineada para instrucciones |
| Qwen/Qwen2.5-7B-Instruct | 7,62B | 32.768 nativos | apache-2.0 | Hugging Face | Alternativa de mayor tamaño con licencia permisiva |

La comparación con alternativas especializadas en ruso y banca no está disponible: no se han identificado en la información proporcionada otros ajustes equivalentes de dominio con los que contrastar rendimiento.

## Limitaciones y advertencias

- Licencia qwen-research: el uso comercial está restringido para la variante de 3B; es imprescindible revisar los términos antes de cualquier despliegue en producción.
- Ámbito muy reducido: el ajuste se limita a tarjetas bancarias y chargebacks; fuera de ese dominio el comportamiento puede degradarse respecto al modelo base.
- Idioma único: solo se declara ruso; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: al ser un ajuste de dominio sobre un modelo de 3B, puede inventar normativa, plazos o procedimientos si el contexto RAG no los contiene; toda respuesta debe validarse contra la fuente documental.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que no se puede comparar objetivamente con alternativas.
- Sesgos: no documentados por el autor; al entrenarse sobre datos bancarios rusos, puede reflejar sesgos del corpus y de la normativa local.
- Metadatos incompletos: la model card no detalla el dataset, el volumen de entrenamiento ni los hiperparámetros completos, lo que dificulta la reproducibilidad.
- Madurez: cero descargas y un solo «like» en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento.
- Fechas de creación y actualización en el futuro (2026): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ilyha12/CardExpert
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia Qwen Research (referenciada en la model card): https://huggingface.co/Qwen/Qwen2.5-3B
