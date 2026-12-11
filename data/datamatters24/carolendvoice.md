# datamatters24/CaroleNDVoice

## Resumen

CaroleNDVoice es un ajuste fino (fine-tune) del modelo meta-llama/Meta-Llama-3.1-8B-Instruct, desarrollado por el usuario datamatters24. El modelo está orientado a la generación de texto conversacional con una persona específica y a la representación de voces neurodivergentes, según indican sus etiquetas ("persona", "neurodivergent", "conversational"). Se distribuye tanto en formato safetensors como en GGUF, lo que permite su despliegue en entornos de inferencia local y en pipelines compatibles con endpoints.

Técnicamente, hereda la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.030.261.312 parámetros totales y una ventana de contexto de 128.000 tokens (la nativa de la familia Llama 3.1). El ajuste se realizó mediante QLoRA, una técnica de fine-tuning eficiente en parámetros que entrena adaptadores de bajo rango sobre una base cuantizada. El resultado es un modelo de 8B con comportamiento conversacional especializado.

Su relevancia es limitada pero concreta: es un ejemplo de fine-tuning de persona sobre una base abierta de Llama 3.1, útil para quienes investigan adaptación de estilo conversacional, representación de identidades neurodivergentes o despliegue de modelos pequeños en hardware de consumo. El acceso está restringido (gated) y requiere aceptar la licencia comunitaria de Llama 3.1 en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B) |
| Tipos de cuantizacion | GGUF (cuantizaciones no especificadas en la informacion disponible); safetensors en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3.1-8B-Instruct, un transformer decoder-only con atención por grupos (GQA), RoPE y una ventana de contexto de 128.000 tokens. Sobre esta base se aplicó un ajuste fino con QLoRA, lo que implica que la base se cuantizó a 4 bits durante el entrenamiento y se entrenaron adaptadores de bajo rango. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO posteriores al ajuste supervisado.

La innovación principal es el enfoque de persona: el modelo está diseñado para mantener una voz conversacional consistente y representar perspectivas neurodivergentes, según las etiquetas de la model card. No se documentan innovaciones arquitectónicas propias (no hay atención lineal, SSM ni decodificación especulativa más allá de lo que ofrece la base Llama 3.1). El repo pesa 22,4 GB, coherente con pesos safetensors en bf16 más las cuantizaciones GGUF incluidas.

## Capacidades

- Generación de texto conversacional multi-turno, con estilo de persona consistente.
- Razonamiento general y respuesta a instrucciones heredados de Llama 3.1 8B Instruct.
- Generación de código y matemáticas básicas (capacidad de la base, no específicamente reforzada).
- Soporte de tool calling / function calling heredado de la base Instruct.
- Capacidad de razonamiento multi-paso y uso en agentes, limitada por el tamaño de 8B.
- Capacidades multilingües limitadas: el modelo está etiquetado solo para inglés, aunque la base soporta varios idiomas.
- Representación de voces neurodivergentes como rasgo diferencial de la persona ajustada.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación sobre personalidad en modelos: permite estudiar cómo un fine-tune QLoRA sobre Llama 3.1 8B modifica el estilo conversacional sin cambiar la arquitectura, comparando respuestas base vs. ajustadas en un mismo prompt.
- Prototipado de asistentes conversacionales con voz definida: útil para demos de chatbots con una persona concreta, desplegables en local con GGUF y llama.cpp sin infraestructura cloud.
- Evaluación de representación neurodivergente: sirve para analizar sesgos y calidad de respuestas en contextos de diversidad cognitiva, comparando con la base Instruct.
- Despliegue en hardware de consumo: al ser un 8B en GGUF, puede ejecutarse en una RTX 4090 o incluso en GPUs de 12-16 GB con cuantización Q4, lo que facilita pruebas offline.
- Generación de diálogos sintéticos: puede usarse para producir conversaciones con un estilo concreto como datos de entrenamiento o evaluación de otros sistemas.
- Integración en pipelines compatibles con endpoints: la etiqueta endpoints_compatible permite servirlo con TGI o vLLM para pruebas de integración en aplicaciones de chat.
- Estudio de eficiencia de QLoRA: caso práctico para medir la degradación o mejora respecto a la base tras un ajuste de bajo rango en un dominio acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB en bf16/fp16 para los 8B parámetros; ~5-6 GB en cuantización GGUF Q4_K_M; ~4-5 GB en Q3.
- GPU recomendadas: A100 40GB o H100 para servicio en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 o Q8; RTX 3090/4080 para Q4/Q5.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con cuantización GGUF.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y cualquier runtime compatible con GGUF o safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán de la cuantización y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CaroleNDVoice | 8,03B | 128k | Llama 3.1 Community | safetensors, GGUF | Fine-tune QLoRA de persona, solo inglés, gated |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128k | Llama 3.1 Community | safetensors, GGUF | Base oficial, multilingüe, benchmarks públicos |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa abierta con licencia permisiva |
| Qwen2.5-7B-Instruct | 7,6B | 128k | Apache 2.0 | safetensors, GGUF | Multilingüe, buen rendimiento en código y matemáticas |

La comparativa se basa en datos públicos de las fichas de cada modelo; no hay benchmarks del modelo evaluado para comparar rendimiento real.

## Limitaciones y advertencias

- Solo está etiquetado para inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a un modelo de 8B, especialmente en dominios especializados.
- El ajuste de persona puede introducir sesgos de estilo y respuestas menos neutrales que la base Instruct.
- Licencia Llama 3.1 Community: restricciones para uso comercial, obligación de atribución y cláusulas de uso aceptable; revisar antes de producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que complica la automatización de descargas en CI/CD.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora o degradación frente a la base.
- Comunidad y soporte mínimos: 3 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento.
- El contexto de 128k es el teórico de la base; el fine-tune no documenta evaluación en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/datamatters24/CaroleNDVoice
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- DOI asociado: 10.57967/hf/9412
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
