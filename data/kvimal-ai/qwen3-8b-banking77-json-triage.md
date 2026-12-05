# KVimal-ai/qwen3-8b-banking77-json-triage

## Resumen

KVimal-ai/qwen3-8b-banking77-json-triage es un ajuste fino (fine-tuning) del modelo Qwen3-8B, publicado por el usuario KVimal-ai en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (unsloth/Qwen3-8B-unsloth-bnb-4bit) y se ha entrenado con la librería Unsloth y TRL. Por el nombre y las etiquetas, está orientado a la clasificación y triaje de consultas bancarias en formato JSON, presumiblemente sobre el conjunto de datos Banking77. La model card es mínima y no aporta detalles sobre el proceso de entrenamiento ni sobre el rendimiento.

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con aproximadamente 8.200 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (ampliable según la configuración de Qwen3). El ajuste se ha realizado sobre pesos cuantizados en 4 bits, lo que condiciona tanto la precisión como las opciones de despliegue. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica más allá de la plantilla estándar de Unsloth. Resulta útil como ejemplo de flujo de trabajo de ajuste fino con Unsloth sobre Qwen3, pero no como modelo de producción validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajustado sobre pesos cuantizados en 4 bits (bnb-4bit) |
| Parametros totales | ~8.200 millones (heredados de Qwen3-8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (nativo de Qwen3-8B; no confirmado en la model card) |
| Tipos de cuantizacion | El modelo base está en 4 bits (bitsandbytes); no se especifican otras cuantizaciones publicadas |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB, compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3-8B, un transformer decoder-only denso con atención por cabezas y mecanismos de atención lineal en algunas capas (según la familia Qwen3). El entrenamiento se realizó con Unsloth, que aplica optimizaciones de kernels y gestión de memoria para acelerar el fine-tuning, y con TRL para la orquestación del entrenamiento supervisado. El punto de partida es la versión de Unsloth cuantizada en 4 bits con bitsandbytes, lo que implica que el ajuste se hizo sobre pesos ya comprimidos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El nombre del modelo sugiere el uso del dataset Banking77 (77 intenciones bancarias) y una salida estructurada en JSON para triaje, pero la model card no lo confirma ni detalla el formato exacto de las etiquetas. No se documentan innovaciones técnicas adicionales más allá del uso de Unsloth.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3-8B.
- Clasificación de consultas bancarias y generación de salidas en formato JSON, según el nombre y el propósito inferido del ajuste.
- Soporte de tool calling y function calling, heredado de Qwen3 (no verificado tras el ajuste).
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma de la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.
- No se confirma soporte de agentes multi-paso ni decodificación especulativa.

## Casos de uso

- Triaje de tickets bancarios: el modelo puede clasificar consultas de clientes en las 77 intenciones de Banking77 y devolver un JSON con la categoría, lo que facilita el enrutamiento automático a equipos especializados.
- Extracción de intención en chatbots de atención al cliente: integrado en un pipeline de preprocesamiento, convierte mensajes libres en etiquetas estructuradas antes de pasarlos a un sistema de respuesta.
- Anonimización y normalización de consultas: al generar salidas JSON controladas, se puede usar para estandarizar el formato de las consultas antes de almacenarlas en un CRM.
- Prototipado rápido de clasificadores de dominio: gracias a su licencia Apache 2.0 y a su tamaño de 8B, sirve como base para experimentos internos de clasificación sin coste de licencia.
- Evaluación de flujos de ajuste fino con Unsloth: útil como referencia para equipos que quieran replicar el pipeline de entrenamiento con cuantización 4-bit y TRL.
- Generación de datos sintéticos etiquetados: puede producir ejemplos JSON de consultas bancarias para aumentar datasets de entrenamiento de otros modelos, siempre con revisión humana.
- Filtrado previo en sistemas de moderación: clasificar mensajes como consultas bancarias válidas o fuera de dominio antes de procesarlos con modelos más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar los pesos en 4 bits, el modelo ocupa aproximadamente 4-5 GB en memoria, más overhead de activaciones y caché KV.
- GPU recomendadas: RTX 3090/4090 (24 GB) para inferencia cómoda; A100/H100 para despliegues con mayor concurrencia o contexto largo.
- Cabe en GPU de consumo: sí, en GPUs con al menos 8-12 GB de VRAM en cuantización 4 bits, aunque el contexto largo puede requerir más memoria.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta TGI), vLLM y llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KVimal-ai/qwen3-8b-banking77-json-triage | ~8,2B | 32.768 (heredado) | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | ~8,2B | 32.768 | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community License | Hugging Face |
| Mistral 7B Instruct | 7,3B | 32.000 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para el modelo ajustado, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- La model card no documenta el dataset de entrenamiento, el número de pasos ni las métricas de evaluación, lo que impide verificar la calidad del ajuste.
- El ajuste se realizó sobre pesos cuantizados en 4 bits, lo que puede degradar la precisión respecto a un fine-tuning en precisión completa.
- Riesgo de alucinación inherente a los modelos de 8B, especialmente en la generación de JSON si el esquema no se valida externamente.
- Idioma limitado al inglés según la etiqueta de la model card; no se garantiza un rendimiento adecuado en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Para producción, se recomienda validar el esquema JSON de salida y establecer un fallback ante respuestas mal formadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KVimal-ai/qwen3-8b-banking77-json-triage
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
- Dataset Banking77 (referencia inferida): https://huggingface.co/datasets/PolyAI/banking77
