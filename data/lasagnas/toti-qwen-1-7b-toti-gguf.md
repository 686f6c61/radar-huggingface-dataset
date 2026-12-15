# LasagnaS/toti-qwen-1.7b-toti-gguf

## Resumen

Toti-qwen-1.7b es un ajuste fino (LoRA) del modelo Qwen3-1.7B de Alibaba, publicado por el usuario LasagnaS en formato GGUF y orientado específicamente a tareas de tool calling y respuestas FAQ basadas en RAG para el chatbot de WhatsApp de Toti Cakery. El modelo está entrenado sobre un dataset propio de tool calling en indonesio e inglés (revisión v15), y se distribuye cuantizado en Q4_K_M para su uso directo con Ollama.

Con 1.720.574.976 parámetros (aproximadamente 1,7 mil millones), el modelo hereda la arquitectura transformer de Qwen3-1.7B y la licencia Apache 2.0. Su relevancia radica en ser un ejemplo de especialización vertical de un modelo pequeño para un caso de uso concreto de atención al cliente, desplegable en hardware modesto mediante cuantización GGUF.

La información pública disponible es limitada: el repositorio tiene 30 descargas y 0 likes, no se publican idiomas soportados de forma explícita ni resultados de benchmarks detallados más allá de una mención a una evaluación en servidor de producción con Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (aproximadamente 1,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras variantes no disponibles |
| Idiomas soportados | No disponibles de forma explícita; el dataset de entrenamiento es en indonesio e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamaño del repo: 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre `unsloth/Qwen3-1.7B`, una versión del Qwen3-1.7B de Alibaba optimizada para entrenamiento con Unsloth. La arquitectura subyacente es un transformer denso de 1,7 mil millones de parámetros. El ajuste se realizó sobre un dataset de tool calling específico de Toti Cakery (revisión v15, archivo `data_laporan_v15.json`), orientado a la invocación de herramientas en indonesio e inglés y a la generación de respuestas FAQ a partir de contexto recuperado mediante RAG.

No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que la evaluación se realizó en un servidor de producción con Ollama (tres repeticiones), pero no se publican los resultados numéricos de dicha evaluación.

## Capacidades

- Generación de texto conversacional en el dominio del chatbot de Toti Cakery.
- Tool calling / function calling en indonesio e inglés, según el dataset de entrenamiento.
- Respuestas FAQ condicionadas a contexto RAG.
- Capacidad multilingüe limitada al indonesio y al inglés según los datos de entrenamiento (no confirmada para otros idiomas).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Atención al cliente automatizada en WhatsApp: el modelo está entrenado específicamente para gestionar conversaciones de pedidos y consultas de Toti Cakery, invocando herramientas para consultar productos, precios o disponibilidad.
- Respuestas FAQ con RAG: al recibir contexto recuperado de una base documental, el modelo genera respuestas basadas en ese contexto, adecuado para preguntas frecuentes sobre pedidos, envíos o políticas del negocio.
- Integración con Ollama en producción: el formato GGUF Q4_K_M permite desplegar el modelo con `ollama pull` en un servidor modesto, como se describe en la model card.
- Prototipado de agentes conversacionales en indonesio: sirve como base para experimentar con tool calling en un idioma distinto del inglés con un modelo de 1,7B parámetros.
- Clasificación e invocación de funciones en pipelines ligeros: el modelo puede decidir qué herramienta invocar en un flujo de atención al cliente, reduciendo la necesidad de modelos más grandes.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo gracias a la cuantización Q4_K_M, es viable para PYMES que necesitan un chatbot local sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación en servidor de producción con Ollama (tres repeticiones) sobre el archivo `data_laporan_v15.json`, pero no se incluyen métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 1,1 GB de pesos, por lo que se estima un uso de VRAM de entre 1,5 y 2,5 GB incluyendo overhead de contexto (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: Ollama (mencionado explícitamente en la model card), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| toti-qwen-1.7b (este modelo) | 1,7B | No disponible | Apache 2.0 | GGUF en Hugging Face | Ajuste fino para tool calling en indonesio/inglés |
| Qwen3-1.7B (base) | 1,7B | No disponible en la información proporcionada | Apache 2.0 | Hugging Face | Modelo base generalista sin ajuste específico |
| Modelos de 1-2B para tool calling | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos publicados |

No se dispone de benchmarks comparativos publicados para este modelo frente a alternativas.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy concreto (chatbot de Toti Cakery); su rendimiento fuera de ese dominio no está documentado y probablemente sea limitado.
- No se publican métricas de evaluación numéricas, por lo que no es posible verificar su calidad frente al modelo base.
- Los idiomas soportados no están declarados oficialmente; el entrenamiento se realizó en indonesio e inglés, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros, especialmente en respuestas fuera del contexto RAG.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B también debe cumplir su propia licencia (Apache 2.0 según los metadatos).
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones multi-turno largas.
- El repositorio tiene muy pocas descargas (30) y ningún like, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LasagnaS/toti-qwen-1.7b-toti-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
- Repositorio del dataset y proyecto: https://github.com/kevinilhamramadhan/Chatbot-Cakery
- Comando de descarga con Ollama: `ollama pull hf.co/LasagnaS/toti-qwen-1.7b-v15-gguf:Q4_K_M`
