# LasagnaS/toti-qwen-1.7b-v15-gguf

## Resumen

toti-qwen-1.7b-v15 es un ajuste fino mediante LoRA sobre el modelo base Qwen3-1.7B de Alibaba, desarrollado por el usuario LasagnaS (repositorio asociado a kevinilhamramadhan). El modelo está especializado en tareas de atención al cliente para un negocio de repostería llamado Toti Cakery, con soporte para llamadas a herramientas (tool calling) y respuestas basadas en FAQ recuperadas mediante RAG. El objetivo es gestionar conversaciones de WhatsApp en indonesio e inglés, invocando funciones externas cuando la consulta lo requiere.

Se distribuye exclusivamente en formato GGUF con cuantización Q4_K_M, orientado a su despliegue mediante Ollama. El repositorio ocupa 1,1 GB y contiene 1.720.574.976 parámetros según los metadatos del Hub. La licencia es Apache 2.0, heredada del modelo base Qwen3-1.7B.

La relevancia de este modelo es acotada: se trata de un ajuste fino de nicho, sin métricas de benchmarks publicadas ni adopción comunitaria (0 descargas, 0 likes en el momento de la consulta). Resulta útil como ejemplo de pipeline de fine-tuning para tool calling en un dominio vertical concreto, más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | indonesio e ingles (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA, cuyos detalles de configuración (rango, alpha, capas objetivo) no se especifican en la model card. El entrenamiento se realizó con un dataset propio de tool calling de Toti Cakery, en su revisión v15, alojado en el repositorio `finetune/data/` del proyecto Chatbot-Cakery en GitHub. Los datos de evaluación corresponden al fichero `data_laporan_v15.json`.

No se indica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que la evaluación se llevó a cabo en un servidor de producción con Ollama y tres repeticiones, pero no se publican los resultados numéricos de dicha evaluación. La innovación técnica se limita al ajuste para invocación de herramientas en un dominio de FAQ con RAG.

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Tool calling / function calling: el modelo está entrenado para invocar herramientas externas según la intención del usuario.
- Respuestas basadas en contexto recuperado (RAG) para preguntas frecuentes del negocio.
- Gestión de conversaciones multi-turno orientadas a atención al cliente.
- Integración con Ollama mediante el comando `ollama pull hf.co/LasagnaS/toti-qwen-1.7b-v15-gguf:Q4_K_M`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se documentan capacidades de visión, audio, razonamiento matemático avanzado ni modo de pensamiento explícito.

## Casos de uso

- Atención al cliente por WhatsApp: el modelo gestiona conversaciones de clientes de Toti Cakery, respondiendo FAQ y derivando a herramientas cuando la consulta requiere datos externos (pedidos, precios, disponibilidad).
- Automatización de respuestas con RAG: se integra en un pipeline que recupera fragmentos de la base de conocimiento de la repostería y el modelo genera la respuesta final en indonesio o inglés.
- Enrutamiento de intenciones con tool calling: clasifica la consulta del usuario e invoca la función adecuada (consulta de pedido, catálogo, horarios) en lugar de responder de memoria.
- Prototipado de asistentes verticales: sirve como referencia para equipos que quieran replicar un fine-tuning LoRA de tool calling sobre un modelo pequeño.
- Despliegue en entornos con recursos limitados: al cuantizarse a Q4_K_M y ocupar 1,1 GB, puede ejecutarse en CPU o GPU modesta para demos y pruebas.
- Chatbot multilingüe de nicho: cubre clientes que escriben en indonesio o inglés dentro del mismo flujo conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación en servidor de producción con Ollama y tres repeticiones, pero no incluye las métricas obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB con cuantización Q4_K_M, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060). Para mayor throughput, RTX 4090 o A100, aunque el modelo es pequeño y no las aprovecha plenamente.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (soporte oficial vía el tag del Hub), llama.cpp, y potencialmente vLLM o TGI si se convierte el GGUF a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| toti-qwen-1.7b-v15 | 1,72 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tune de nicho para tool calling en repostería |
| Qwen3-1.7B (base) | 1,72 B | no disponible en la informacion | Apache 2.0 | safetensors, GGUF | Modelo generalista de Alibaba, sin especialización |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens (referencia del modelo base) | Apache 2.0 | safetensors, GGUF | Alternativa generalista con soporte multilingüe amplio |

La comparativa se limita a modelos de la misma familia y tamaño, ya que no se dispone de datos de rendimiento del modelo evaluado frente a alternativas.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a Toti Cakery; su rendimiento fuera de ese dominio probablemente sea inferior al del modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que dificulta evaluar su idoneidad en producción.
- Idiomas limitados: la model card solo menciona indonesio e inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo generativo pequeño, puede inventar información si el contexto RAG no cubre la consulta.
- Sesgos: no documentados; al derivar de Qwen3-1.7B, hereda los sesgos del modelo base y los del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Adopción nula: 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Contexto no especificado: se desconoce la ventana máxima soportada tras el fine-tuning, lo que condiciona el diseño del pipeline RAG.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/LasagnaS/toti-qwen-1.7b-v15-gguf)
- [Modelo base: unsloth/Qwen3-1.7B](https://huggingface.co/unsloth/Qwen3-1.7B)
- [Repositorio del proyecto Chatbot-Cakery](https://github.com/kevinilhamramadhan/Chatbot-Cakery)
