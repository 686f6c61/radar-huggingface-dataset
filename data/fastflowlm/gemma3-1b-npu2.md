# FastFlowLM/Gemma3-1B-NPU2

## Resumen

Gemma3-1B-NPU2 es una variante del modelo Gemma 3 de 1B parámetros publicado por el usuario FastFlowLM en Hugging Face, construido sobre `google/gemma-3-1b-it`. Se trata de un modelo de lenguaje de tipo transformer decoder-only, ajustado para generación de texto conversacional, que hereda las capacidades del Gemma 3 original de Google DeepMind. El sufijo "NPU2" y el tag `gemma3_text_only` sugieren una adaptación orientada a la inferencia en unidades de procesamiento neuronal (NPU), con el componente de visión eliminado para reducir el tamaño del repositorio a 2,5 GB.

El modelo base Gemma 3 1B forma parte de la familia Gemma 3, publicada por Google en 2025, que incluye variantes de 1B, 4B, 12B y 27B parámetros. La versión de 1B fue entrenada con 2 billones de tokens y dispone de una ventana de contexto de 32K tokens (frente a los 128K de las variantes mayores). Está diseñada para despliegues en entornos con recursos limitados, como portátiles y estaciones de trabajo sin GPU dedicada de gran capacidad.

La relevancia de esta ficha radica en que se trata de un fine-tune comunitario de un modelo pequeño y de licencia abierta (Gemma License), pensado para ejecución local eficiente. No obstante, la información publicada por el autor es mínima: la model card reproduce la documentación genérica de Gemma 3 y no detalla el proceso de ajuste, los datos utilizados ni los benchmarks específicos de esta variante.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3) |
| Parametros totales | 1B (aproximado, según familia Gemma 3 1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens de entrada para la variante 1B; salida de 8192 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en transformers; se desconoce si incluye GGUF u otras) |
| Idiomas soportados | en (según metadatos); el modelo base declara soporte multilingüe en más de 140 idiomas |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Gemma 3 1B es un transformer decoder-only entrenado por Google DeepMind sobre 2 billones de tokens de datos que combinan documentos web, código, matemáticas e imágenes. El entrenamiento se realizó con hardware TPU (TPUv4p, TPUv5p y TPUv5e) y software JAX junto con ML Pathways. El pipeline de datos incluyó filtrado de CSAM, filtrado de datos sensibles y controles de calidad y seguridad.

Esta variante concreta, Gemma3-1B-NPU2, es un fine-tune comunitario sobre `google/gemma-3-1b-it`. La model card no especifica el número de tokens de ajuste, la composición del dataset de fine-tuning, ni si se aplicaron técnicas de RLHF o DPO adicionales. El tag `gemma3_text_only` indica que se ha eliminado la torre de visión del modelo original, de modo que solo procesa texto. El tag `unsloth` sugiere que el ajuste se realizó con la librería Unsloth, orientada a fine-tuning eficiente en memoria, aunque no se detalla la configuración.

## Capacidades

- Generación de texto conversacional en inglés, con capacidad de respuesta a preguntas, resumen y razonamiento básico.
- Procesamiento de contexto de hasta 32K tokens de entrada y generación de hasta 8192 tokens de salida.
- Capacidades de código y matemáticas heredadas del modelo base, aunque limitadas por el tamaño de 1B parámetros.
- Soporte multilingüe del modelo base (más de 140 idiomas), si bien los metadatos de esta variante declaran únicamente inglés.
- No incluye capacidades de visión: el componente multimodal ha sido eliminado (tag `gemma3_text_only`).
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta un modo de razonamiento extendido (thinking mode) ni etiquetas think en la información disponible.

## Casos de uso

- Asistente conversacional local en portátiles: el modelo de 1B parámetros puede ejecutarse en CPU o en NPUs integradas, permitiendo un chatbot privado sin conexión a la nube.
- Clasificación y extracción de información en textos cortos: con 32K tokens de contexto, puede procesar documentos moderados para tareas de resumen y extracción de entidades.
- Prototipado rápido de aplicaciones de PLN: su tamaño reducido y su integración con transformers facilitan iterar sobre prompts y pipelines en entornos de desarrollo.
- Generación de texto asistida en editores: autocompletado y redacción de borradores en inglés con latencia baja en hardware de consumo.
- Filtrado y moderación de contenido: puede emplearse como clasificador ligero de texto en pipelines de preprocesamiento, dado su bajo coste de inferencia.
- Educación y experimentación: adecuado para investigadores que necesitan un modelo pequeño de licencia abierta para estudiar comportamiento, sesgos o técnicas de ajuste sin grandes recursos de cómputo.
- Despliegue en dispositivos edge: la orientación a NPU del fine-tune lo hace candidato para aplicaciones embebidas donde no hay GPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reproduce la documentación genérica de Gemma 3 pero no incluye métricas específicas de esta variante (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada: en FP16, un modelo de 1B parámetros requiere aproximadamente 2 GB de pesos más overhead de activaciones y KV cache; en cuantización de 4 bits, alrededor de 0,7-1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo con holgura; también es viable en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con al menos 4 GB de VRAM en FP16, y en menos de 2 GB con cuantización.
- Opciones de despliegue: transformers (formato del repo); llama.cpp, Ollama y vLLM son viables si se generan pesos en los formatos correspondientes, aunque no se documenta su disponibilidad en el repo.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia baja en hardware consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma3-1B-NPU2 (esta ficha) | 1B | 32K | Gemma | Hugging Face (643 descargas) |
| google/gemma-3-1b-it | 1B | 32K | Gemma | Hugging Face (oficial) |
| Llama 3.2 1B Instruct | 1B | 128K | Llama 3.2 Community License | Hugging Face (oficial) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de rendimiento comparativo para esta variante concreta. Frente al Gemma 3 1B oficial, esta versión elimina la visión y se orienta a NPU, por lo que su comparación directa depende de factores de despliegue más que de calidad del modelo. Qwen2.5-1.5B-Instruct ofrece licencia Apache 2.0, más permisiva para uso comercial, y un tamaño ligeramente mayor.

## Limitaciones y advertencias

- La model card no documenta el proceso de fine-tuning, los datos empleados ni las métricas de evaluación, lo que dificulta validar la calidad del ajuste.
- Riesgo de alucinación inherente a modelos de 1B parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- El modelo declara únicamente inglés en sus metadatos, aunque el base soporte más idiomas; el rendimiento en castellano no está garantizado ni evaluado.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de un despliegue en producción.
- Al ser un fine-tune comunitario con 0 likes y 643 descargas, carece de validación por parte de la comunidad y de soporte oficial de Google.
- La eliminación del componente de visión limita su uso a tareas de texto; no debe emplearse para análisis de imágenes.
- No se documenta soporte de tool calling, agentes o modos de razonamiento extendido, por lo que no es adecuado para pipelines agénticos sin validación previa.
- El repositorio tiene un tamaño de 2,5 GB, lo que sugiere pesos posiblemente en precisión completa o con componentes adicionales; conviene verificar el formato exacto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Gemma3-1B-NPU2
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Página del modelo Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico de Gemma 3: https://goo.gle/Gemma3Report
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible
- Gemma en Kaggle: https://www.kaggle.com/models/google/gemma
- Gemma en Vertex Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/gemma3
- Términos de uso: https://ai.google.dev/gemma/terms
