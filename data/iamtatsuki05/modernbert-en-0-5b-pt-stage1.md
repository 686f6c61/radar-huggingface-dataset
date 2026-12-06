# iamtatsuki05/ModernBERT-EN-0.5B-PT-stage1

## Resumen

ModernBERT-EN-0.5B-PT-stage1 es un modelo encoder de tipo ModernBERT entrenado desde inicialización aleatoria por el autor independiente iamtatsuki05, dentro del proyecto MIREI. Está especializado en la tarea de masked language modeling (fill-mask) en inglés y se distribuye como checkpoint de preentrenamiento (stage1), es decir, sin ajuste fino posterior para tareas concretas. Su propósito es servir de columna vertebral (backbone) para representaciones y clasificación en inglés, y forma parte de un estudio comparativo entre arquitecturas encoder y decoder bajo condiciones de entrenamiento idénticas.

El modelo observa aproximadamente 10.000 millones de tokens procedentes del dataset HuggingFaceFW/fineweb-edu, con ventanas de contexto de 1.024 tokens durante el preentrenamiento. Aunque la longitud máxima de secuencia configurada es de 8.192 tokens, el entrenamiento se realizó con contextos más cortos. Cuenta con 810.352.640 parámetros totales según los pesos en safetensors (la model card indica 679M y 548M sin embeddings, cifras que no coinciden con el recuento real de parámetros del repositorio).

Es relevante ahora por dos motivos: por un lado, ofrece un backbone encoder en inglés con licencia MIT y vocabulario SentencePiece de 102.400 tokens, poco habitual en modelos de este tamaño; por otro, se publica junto a un paper (arXiv 2611.41554) que analiza qué hace fuertes a las representaciones de frases según la arquitectura, lo que lo convierte en una pieza de investigación reproducible más que en un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE) |
| Parametros totales | 810.352.640 (recuento real en safetensors); la model card declara 679M totales y 548M sin embeddings |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens máximo configurado; preentrenado con ventanas de 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se documenta uso en bfloat16) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,6 GB); librería transformers |
| Dimensión de embedding | 1.280 |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificación posicional | RoPE |
| Tarea | fill-mask (masked language modeling) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT, una familia de encoders transformer que incorpora codificación posicional rotatoria (RoPE), atención con soporte para FlashAttention-2 y mejoras de eficiencia propias de la línea ModernBERT. La dimensión de embedding es de 1.280 y el tokenizador es SentencePiece con un vocabulario de 102.400 entradas. La cabeza de salida es de masked language modeling, por lo que el modelo predice tokens enmascarados en lugar de generar texto de forma autorregresiva.

El entrenamiento parte de inicialización aleatoria, con los mismos pesos iniciales que iamtatsuki05/ModernBERT-JP-0.5B-init, y se realiza sobre HuggingFaceFW/fineweb-edu, un corpus educativo filtrado en inglés. El autor indica que el modelo observa aproximadamente 10.000 millones de tokens con contextos de 1.024 tokens. No se documentan en la información disponible fases de RLHF, DPO ni ajuste instructivo; se trata de un checkpoint puramente de preentrenamiento. La model card no detalla hiperparámetros, composición exacta del dataset ni estrategias de decodificación especulativa.

## Capacidades

- Relleno de máscaras (fill-mask): predice el token enmascarado en una secuencia, tal como muestra el ejemplo de la model card.
- Representaciones de secuencia: al ser un encoder, puede emplearse para obtener embeddings de frases y documentos, aunque la model card no documenta un uso específico de sentence embeddings.
- Comprensión de texto en inglés: adecuado para clasificación, etiquetado de secuencias y tareas extractivas tras ajuste fino.
- Manejo de contextos largos: configuración de hasta 8.192 tokens, aunque el entrenamiento se hizo con 1.024.
- No soporta generación autorregresiva de texto, tool calling, function calling ni razonamiento multi-paso, al no ser un modelo causal ni instructivo.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en representaciones de frases: sirve como backbone encoder para experimentos comparativos con arquitecturas decoder dentro del proyecto MIREI y del paper asociado, gracias a que comparte receta de entrenamiento con el checkpoint Llama-EN-0.5B-PT-stage1.
- Ajuste fino para clasificación de texto: partiendo del checkpoint preentrenado, se puede añadir una cabeza de clasificación para detección de spam, análisis de sentimiento o categorización de tickets, aprovechando el vocabulario de 102.400 tokens y la ventana de 8.192 tokens.
- Etiquetado de secuencias (NER, POS): el modelo enmascarado es una base natural para tareas token-level tras un fine-tuning supervisado en inglés.
- Relleno de huecos en pipelines de datos: el ejemplo de la model card (predicción de un token enmascarado en una frase) se puede usar para completar campos faltantes en registros de texto estructurado.
- Experimentos de eficiencia de tokenizadores: su vocabulario SentencePiece de gran tamaño permite estudiar el impacto del tokenizador en tareas de comprensión frente a otros backbones.
- Base para destilación o inicialización de modelos mayores: al ser un checkpoint de preentrenamiento con licencia MIT, puede reutilizarse como punto de partida en investigaciones académicas sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, GLUE, SuperGLUE ni evaluaciones de perplexity, y no se dispone de comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 810M parámetros ocupan aproximadamente 1,6 GB de pesos; con activaciones y overhead de atención, se estima un uso de entre 2 y 4 GB según longitud de secuencia y batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente; se recomiendan A100, H100 o RTX 4090 para lotes grandes y secuencias de 8.192 tokens.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 y superiores; también en GPUs con 8 GB para secuencias cortas.
- Opciones de despliegue: transformers con AutoModelForMaskedLM, accelerate para device_map, FlashAttention-2 (flash-attn>=2.7.3). No se documenta soporte explícito para vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder de fill-mask su encaje en esos motores de generación es limitado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| iamtatsuki05/ModernBERT-EN-0.5B-PT-stage1 | ModernBERT encoder | 810M (real) | 8.192 (entrenado a 1.024) | fill-mask | MIT | Hugging Face |
| iamtatsuki05/Llama-EN-0.5B-PT-stage1 | Llama decoder | 661M | no disponible | preentrenamiento causal | no disponible en la información | Hugging Face |
| ModernBERT-base (referencia de la familia) | ModernBERT encoder | ~149M | 8.192 | fill-mask / encoder | Apache 2.0 (según familia) | Hugging Face |

La comparación con ModernBERT-base se incluye como referencia de familia, pero no se dispone de datos de rendimiento comparativos entre ambos en la información proporcionada. El checkpoint Llama del mismo autor comparte receta de entrenamiento y sirve como contrapunto arquitectónico en el estudio MIREI.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento (stage1): no está ajustado para instrucciones ni para tareas concretas, por lo que su uso directo en producción requiere fine-tuning.
- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- No es un modelo generativo: no puede usarse para chat, generación de código ni razonamiento multi-paso.
- Riesgo de alucinación en la predicción de tokens enmascarados, especialmente con contextos ambiguos o fuera de distribución.
- Sesgos: no se documenta análisis de sesgos; al entrenarse sobre fineweb-edu, puede heredar sesgos del corpus web filtrado.
- Discrepancia de cifras: la model card declara 679M parámetros totales y 548M sin embeddings, mientras que el recuento real en safetensors es de 810.352.640; conviene verificar el uso de memoria antes de desplegar.
- Aunque la longitud máxima es 8.192 tokens, el preentrenamiento usó 1.024 tokens, por lo que el rendimiento en secuencias largas puede degradarse.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo tiene muy poca tracción (82 descargas, 0 likes) y no se han publicado evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/ModernBERT-EN-0.5B-PT-stage1
- Checkpoint de inicialización: https://huggingface.co/iamtatsuki05/ModernBERT-JP-0.5B-init
- Checkpoint Llama de la misma serie: https://huggingface.co/iamtatsuki05/Llama-EN-0.5B-PT-stage1
- Colección MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
