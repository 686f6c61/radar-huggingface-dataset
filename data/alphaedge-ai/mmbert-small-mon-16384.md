# alphaedge-ai/mmBERT-small-mon-16384

## Resumen

mmBERT-small-mon-16384 es una versión recortada (trimmed) del encoder multilingüe jhu-clsp/mmBERT-small, especializada en mongol mediante reducción del vocabulario. El autor, alphaedge-ai, aplica la técnica de trimming para pasar de un vocabulario de 256.000 tokens a 16.384, lo que reduce el tamaño del modelo de 140.493.696 a 48.481.152 parámetros (un 65,49 % menos) y el espacio en disco a unos 0,2 GB. La arquitectura subyacente es ModernBERT, un transformer encoder con atención lineal y RoPE, orientado a tareas de extracción de características y fill-mask.

El modelo resuelve el problema del coste de despliegue de encoders multilingües con vocabularios enormes cuando solo se necesita un idioma concreto: al eliminar los tokens poco frecuentes en mongol, se obtiene una huella de memoria mucho menor manteniendo un comportamiento cercano al original en ese idioma. Es relevante para pipelines de embeddings, clasificación y búsqueda semántica en mongol que se ejecutan en hardware modesto o en entornos con restricciones de memoria.

Se distribuye en formato safetensors bajo licencia MIT, con 29 descargas y 0 likes en el momento de la consulta, y está etiquetado como compatible con endpoints. El contexto de entrenamiento original de ModernBERT es de 8.192 tokens, aunque el nombre del modelo indica 16.384; no se especifica en la información disponible si se extendió la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, atención lineal, RoPE) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre sugiere 16.384; el modelo base ModernBERT usa 8.192) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers) |
| Idiomas soportados | mn (mongol) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT de jhu-clsp/mmBERT-small: un encoder transformer con atención lineal, codificación posicional rotatoria (RoPE) y capas de normalización modernas, diseñado para tareas de comprensión y extracción de características en lugar de generación autoregresiva. El modelo base mmBERT se entrenó con un esquema de aprendizaje de idiomas con annealing (según el paper arXiv:2509.06888), lo que le permite cubrir un gran número de idiomas con un vocabulario de 256.000 tokens.

Sobre ese base, alphaedge-ai aplica trimming: se minan 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens más relevantes en mongol, se conservan 16.384 y se eliminan el resto, junto con las filas correspondientes de la matriz de embeddings. No se indica en la información disponible si hubo reentrenamiento posterior, ajuste fino o calibración tras el recorte; la model card afirma que el modelo recortado debería comportarse de forma similar al original en el idioma seleccionado.

## Capacidades

- Generación de representaciones (embeddings) para textos en mongol, apta para búsqueda semántica, clustering y recuperación.
- Relleno de máscaras (fill-mask), pipeline declarado en el Hub.
- Extracción de características (feature-extraction), tarea principal del modelo base.
- Clasificación de secuencias y etiquetado de tokens mediante cabezas añadidas sobre el encoder.
- No soporta generación de texto autoregresiva ni razonamiento multi-paso.
- No dispone de tool calling, function calling ni capacidades de agente.
- Capacidad multilingüe limitada al mongol: los tokens de otros idiomas fueron eliminados del vocabulario.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en mongol: el modelo genera embeddings de documentos y consultas con una huella de 48 millones de parámetros, lo que permite indexar corpus mongoles en memoria reducida y servir búsquedas con baja latencia en CPU.
- Clasificación de textos mongoles: añadiendo una cabeza lineal sobre el encoder se pueden construir clasificadores de noticias, reseñas o tickets con un coste de entrenamiento bajo y despliegue en una sola GPU consumer.
- Relleno de máscaras para corrección y autocompletado: el pipeline fill-mask permite sugerir palabras en editores o herramientas de escritura en mongol, aprovechando el vocabulario reducido para acelerar la inferencia.
- Filtrado y deduplicación de corpus: los embeddings del modelo sirven para detectar documentos duplicados o casi duplicados en pipelines de curación de datos en mongol, con un modelo de 0,2 GB que cabe en cualquier entorno.
- Enrutamiento y moderación de contenido: clasificación rápida de mensajes en mongol para detectar spam o contenido no deseado en plataformas con tráfico lingüístico mongol, donde un encoder pequeño reduce el coste por petición.
- Extracción de entidades y etiquetado de tokens: con una cabeza token-classification se pueden construir extractores de nombres, lugares y organizaciones en mongol para pipelines de análisis documental.
- Sistemas de recuperación aumentada (RAG) en mongol: el modelo actúa como bi-encoder para recuperar pasajes relevantes antes de pasarlos a un LLM generador, reduciendo el coste del componente de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,2 GB de pesos más activaciones; en fp16/bf16 alrededor de 0,1 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, A100, H100); también es viable en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en Raspberry Pi o entornos edge con 1-2 GB de RAM.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), vLLM no aplica (no es generativo), TGI no aplica, ONNX Runtime y cuantización dinámica de PyTorch; también puede exportarse a GGUF para llama.cpp aunque el pipeline fill-mask no es el foco habitual de esa herramienta.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (48 M de parámetros) se espera inferencia en milisegundos por secuencia en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mon-16384 | 48,5 M | 16.384 | no disponible (nombre sugiere 16.384) | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140,5 M | 256.000 | 8.192 | MIT (según model card del base) | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible en la información | 256.000 | 8.192 | MIT (según model card del base) | Hugging Face |
| xlm-roberta-base | 278 M | 250.000 | 512 | MIT | Hugging Face |

La ventaja principal del modelo recortado es el tamaño: 48,5 M frente a 140,5 M del mmBERT-small original y 278 M de xlm-roberta-base, con un vocabulario 15 veces menor que el base. La contrapartida es que pierde cobertura multilingüe y solo es adecuado para mongol.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens de otros idiomas; el modelo no debe usarse fuera del mongol, donde su rendimiento caerá de forma significativa.
- No se han publicado benchmarks que verifiquen que el rendimiento en mongol se mantiene respecto al modelo original; la afirmación de la model card es cualitativa.
- Riesgo de alucinación bajo en tareas de embeddings y fill-mask, pero el modelo no es generativo y no debe emplearse para generar texto libre.
- La longitud de contexto efectiva no está documentada; el nombre sugiere 16.384 pero el base ModernBERT usa 8.192, por lo que conviene validar el comportamiento en secuencias largas antes de producción.
- Licencia MIT: permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright.
- El modelo tiene muy poca adopción (29 descargas, 0 likes) y no hay evidencia de validación externa; para producción conviene evaluar frente al mmBERT-small original en el corpus objetivo.
- Al ser un encoder, no soporta instrucciones, chat ni tool calling; su integración requiere cabezas de tarea o uso directo de embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mon-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
