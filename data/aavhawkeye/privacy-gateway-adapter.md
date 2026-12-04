# aavhawkeye/privacy-gateway-adapter

## Resumen

privacy-gateway-adapter es un adaptador LoRA publicado por el usuario aavhawkeye sobre el modelo base unsloth/gpt-oss-20b-bnb-4bit, una versión cuantizada en 4 bits del modelo gpt-oss-20b de OpenAI preparada por Unsloth. El adaptador está orientado a tareas de ciberseguridad y privacidad, concretamente a la redacción o enmascaramiento de información sensible (redaction), y se distribuye en formato PEFT/safetensors con un tamaño de repositorio de aproximadamente 0,1 GB, lo que corresponde únicamente a los pesos del adaptador, no al modelo completo.

El modelo hereda la arquitectura del gpt-oss-20b subyacente, un transformer de tipo Mixture of Experts (MoE) con 21 000 millones de parámetros totales y aproximadamente 3600 millones de parámetros activos por token, aunque la información disponible en la model card no detalla estos datos de forma explícita y deben considerarse heredados del modelo base. El adaptador añade un ajuste fino específico para clasificación y redacción de entidades sensibles en texto conversacional.

La relevancia del modelo radica en su enfoque vertical: en lugar de un LLM generalista, se presenta como una capa especializada para pipelines de privacidad, lo que puede interesar a equipos que construyen gateways de anonimización o sistemas de cumplimiento normativo. No obstante, el repositorio no incluye métricas, dataset de entrenamiento ni documentación técnica detallada, y el acceso está restringido (gated), lo que limita su evaluación inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (gpt-oss-20b) |
| Parametros totales | no disponible (adaptador LoRA; base: ~21B) |
| Parametros activos | no disponible (base: ~3,6B) |
| Longitud de contexto | no disponible (base gpt-oss-20b: 131 072 tokens) |
| Tipos de cuantizacion | base en bnb-4bit; adaptador en safetensors (fp16/bf16 presumiblemente) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante PEFT (Parameter-Efficient Fine-Tuning) en su variante LoRA, aplicada sobre el modelo base unsloth/gpt-oss-20b-bnb-4bit. Este modelo base es una versión del gpt-oss-20b de OpenAI cuantizada en 4 bits con bitsandbytes y optimizada por Unsloth para entrenamiento e inferencia eficientes. El gpt-oss-20b emplea una arquitectura Mixture of Experts con atención de tipo grouped-query y mecanismos de razonamiento con etiquetas think, aunque la model card del adaptador no detalla la configuración de rangos LoRA, capas objetivo ni hiperparámetros de entrenamiento.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni las técnicas de alineación aplicadas. La model card no documenta el proceso de fine-tuning más allá de las etiquetas de metadatos (cybersecurity, privacy, redaction), por lo que no es posible verificar la calidad ni la cobertura del ajuste. El tamaño del repositorio (0,1 GB) sugiere un adaptador de rango modesto, compatible con despliegue ligero junto al modelo base.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base gpt-oss-20b.
- Redacción y enmascaramiento de información sensible (nombres, identificadores, datos personales), según la orientación declarada del adaptador.
- Clasificación de entidades sensibles en contextos de ciberseguridad y privacidad.
- Soporte de tool calling y function calling, presumiblemente heredado del modelo base (no verificado en el adaptador).
- Razonamiento multi-paso con etiquetas think, presumiblemente heredado del modelo base (no verificado).
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma declarada.
- No se declara soporte de visión, audio ni otras modalidades.

## Casos de uso

- Gateway de anonimización en pipelines de datos: el adaptador puede insertarse como etapa de redacción previa al envío de texto a un LLM principal, sustituyendo entidades sensibles por marcadores antes de que el texto salga del perímetro de confianza.
- Cumplimiento de RGPD en registros de atención al cliente: redacción automática de nombres, direcciones y números de teléfono en transcripciones antes de su almacenamiento o análisis.
- Sanitización de logs y trazas de aplicaciones: eliminación de credenciales, tokens y datos personales embebidos en mensajes de error antes de enviarlos a sistemas de observabilidad.
- Preparación de datasets para entrenamiento: anonimización de corpus conversacionales que se reutilizarán para fine-tuning de otros modelos, reduciendo el riesgo de memorización de datos personales.
- Moderación y revisión de contenido en plataformas: detección y enmascaramiento de información identificable en mensajes de usuario antes de la revisión humana.
- Prototipado de asistentes de privacidad: base para construir herramientas de auditoría que señalen fragmentos sensibles en documentos y sugieran su redacción, aprovechando el contexto largo del modelo base.
- Integración en flujos de ciberseguridad: análisis de incidentes donde se requiere compartir textos con terceros sin exponer datos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa aproximadamente 0,1 GB, pero requiere cargar el modelo base gpt-oss-20b para funcionar.
- VRAM estimada para inferencia del modelo base en 4 bits: en torno a 12-16 GB, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: A100 40 GB, H100, L40S para despliegue en producción con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso en consumer GPU con cuantización 4 bits.
- No cabe en GPUs consumer de 8-12 GB sin cuantización adicional u offloading a CPU.
- Opciones de despliegue: vLLM y TGI para serving del modelo base fusionado con el adaptador; llama.cpp/Ollama si se convierte a GGUF; transformers + PEFT para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| privacy-gateway-adapter (este) | LoRA sobre ~21B MoE | no disponible (base: 131k) | apache-2.0 | gated en HF |
| gpt-oss-20b (OpenAI) | ~21B MoE (~3,6B activos) | 131 072 | apache-2.0 | público en HF |
| Modelos de redacción especializados (p. ej. Presidio de Microsoft) | no aplica (reglas + NER) | no aplica | MIT | open source en GitHub |

La comparación con modelos de la misma categoría (redacción de datos sensibles) es limitada porque la mayoría de soluciones son pipelines deterministas basados en NER y reglas, no LLMs ajustados. El adaptador no publica métricas que permitan comparar su precisión frente a esas alternativas.

## Limitaciones y advertencias

- El repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo, lo que puede bloquear automatizaciones.
- No se documenta el dataset de entrenamiento ni el proceso de fine-tuning, lo que impide evaluar sesgos, cobertura y calidad del adaptador.
- Riesgo de alucinación inherente al modelo base gpt-oss-20b, especialmente en tareas de clasificación fina de entidades.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea deficiente.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse que el modelo base gpt-oss-20b mantiene la misma licencia y que la cuantización bnb-4bit no introduce restricciones adicionales.
- Al ser un adaptador LoRA, requiere cargar el modelo base completo, con el coste de hardware asociado.
- Sin benchmarks publicados, no se recomienda su uso en producción sin una evaluación propia sobre el dominio objetivo.
- El autor no ofrece garantías ni soporte; el repositorio tiene cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/aavhawkeye/privacy-gateway-adapter
- Modelo base (Unsloth): https://huggingface.co/unsloth/gpt-oss-20b-bnb-4bit
- Modelo original gpt-oss-20b de OpenAI: no disponible en la información proporcionada
- Paper o blog del adaptador: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
