# haeratunnisa/llama3-8b-kardiovaskular-lora

## Resumen

llama3-8b-kardiovaskular-lora es un ajuste fino (fine-tuning) del modelo Llama 3 8B Instruct, desarrollado por el usuario haeratunnisa y publicado en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (unsloth/llama-3-8b-Instruct-bnb-4bit) y se ha entrenado con la librería Unsloth, que el autor destaca por ofrecer un entrenamiento "2x más rápido". El nombre sugiere una especialización en el dominio cardiovascular, aunque la model card no documenta el conjunto de datos ni el proceso de entrenamiento empleado.

Se trata de un modelo de generación de texto basado en la arquitectura transformer de Llama 3, con 8.000 millones de parámetros y una ventana de contexto de 8.192 tokens (heredada del modelo base). El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador LoRA o con pesos parciales más que con los pesos completos del modelo en precisión completa.

La relevancia de esta ficha es limitada: el modelo no registra descargas ni interacciones, no incluye resultados de evaluación y su model card es prácticamente la plantilla por defecto de Unsloth. Cualquier uso en producción debería ir precedido de una validación propia, dado que no hay evidencia publicada de su calidad ni de su comportamiento en el dominio médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parámetros totales | 8.000 millones (heredados del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada del modelo base Llama 3) |
| Tipos de cuantización | El modelo base está en 4 bits (bnb-4bit); el adaptador publicado no especifica cuantización propia |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | transformers |
| Tamaño del repositorio | 0,2 GB |
| Modelo base | unsloth/llama-3-8b-Instruct-bnb-4bit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3 8B Instruct: un transformer decoder-only con atención por múltiples cabezas, normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). El modelo base de Unsloth aplica cuantización de 4 bits (bitsandbytes) para reducir los requisitos de memoria durante el ajuste fino. El ajuste se realizó con la librería Unsloth, que según el autor acelera el entrenamiento aproximadamente 2 veces respecto a un pipeline convencional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de ninguna innovación técnica adicional. La model card no incluye hiperparámetros, configuración de LoRA (rango, alpha, módulos objetivo) ni detalles sobre si el repositorio contiene el adaptador o los pesos fusionados. Tampoco se documenta qué datos cardiovasculares se emplearon, pese a que el nombre del modelo lo sugiere.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Llama 3 8B Instruct.
- Razonamiento general y respuesta a instrucciones, en la medida en que el ajuste fino no lo haya degradado.
- Generación de código y matemáticas básicas, capacidades propias del modelo base.
- Soporte de tool calling y function calling: no documentado en esta variante; el modelo base Llama 3 Instruct sí lo soporta, pero el ajuste fino puede haberlo alterado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base Llama 3 fue entrenado con datos multilingües.
- Capacidad especial en dominio cardiovascular: sugerida por el nombre, pero no verificada ni documentada.

## Casos de uso

- Prototipado de asistentes clínicos en inglés: el modelo puede emplearse para generar borradores de respuestas sobre terminología cardiovascular, siempre con revisión humana y sin uso diagnóstico directo, dado que no hay evaluación publicada.
- Investigación sobre ajuste fino con Unsloth: sirve como ejemplo reproducible de un pipeline de fine-tuning de Llama 3 8B en 4 bits con LoRA, útil para equipos que quieran replicar la metodología.
- Generación de material divulgativo sobre salud cardiovascular: redacción de textos explicativos en inglés a partir de indicaciones, con verificación posterior por especialistas.
- Extracción y resumen de información de documentos clínicos en inglés: el contexto de 8.192 tokens permite procesar informes de longitud moderada, aunque la fiabilidad en dominio médico no está validada.
- Base para experimentos de ajuste adicional: al ser un adaptador ligero (0,2 GB), puede servir como punto de partida para otros fine-tunings de dominio con recursos limitados.
- Evaluación comparativa de modelos especializados: útil en entornos de investigación para medir el efecto de un ajuste fino de dominio sobre un modelo base conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 8.000 millones de parámetros, en FP16 requiere aproximadamente 16 GB de VRAM; en cuantización de 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con concurrencia; RTX 4090 (24 GB) para FP16 en una sola GPU; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits cabe en GPUs con 8 GB o más (RTX 3060 Ti, RTX 4060, etc.), y en 8 bits en GPUs de 12-16 GB.
- Opciones de despliegue: transformers, vLLM, TGI (el tag text-generation-inference está presente), llama.cpp y Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| llama3-8b-kardiovaskular-lora | 8.000 M | 8.192 | Apache 2.0 | Hugging Face (0 descargas) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.000 M | 8.192 | Llama 3 Community License | Hugging Face, ampliamente usado |
| mistralai/Mistral-7B-Instruct-v0.3 | 7.000 M | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| unsloth/llama-3-8b-Instruct-bnb-4bit | 8.000 M | 8.192 | Apache 2.0 | Hugging Face (modelo base de este ajuste) |

No hay datos de rendimiento publicados para el modelo ajustado, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay benchmarks, métricas ni validación clínica publicada; no debe usarse en decisiones médicas.
- Model card incompleta: no se documentan datos de entrenamiento, hiperparámetros ni el contenido exacto del repositorio (adaptador frente a pesos fusionados).
- Sesgos desconocidos: al no documentarse el dataset, no es posible evaluar sesgos de dominio, demográficos o lingüísticos.
- Riesgo de alucinación: inherente a los modelos de 8.000 millones de parámetros y especialmente crítico en dominio sanitario.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado.
- Contexto limitado a 8.192 tokens, inferior al de alternativas como Mistral 7B Instruct v0.3.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Llama 3 de Meta tiene su propia licencia comunitaria que puede imponer condiciones adicionales; conviene revisar la compatibilidad antes de un despliegue comercial.
- Sin mantenimiento aparente: 0 descargas y 0 interacciones sugieren un proyecto personal sin soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haeratunnisa/llama3-8b-kardiovaskular-lora
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
