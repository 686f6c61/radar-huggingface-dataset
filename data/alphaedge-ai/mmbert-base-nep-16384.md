# alphaedge-ai/mmBERT-base-nep-16384

## Resumen

mmBERT-base-nep-16384 es un modelo encoder multilingüe derivado de jhu-clsp/mmBERT-base, especializado para el idioma nepalí (código `ne`) mediante la técnica de trimming o reducción del vocabulario. Lo publica el usuario alphaedge-ai en Hugging Face y conserva la licencia MIT del modelo original. El resultado es un modelo un 59,96 % más pequeño en número de parámetros (122.914.560 frente a 306.939.648) y con un vocabulario reducido un 93,60 % (de 256.000 a 16.384 tokens), lo que reduce drásticamente la huella de memoria y el coste de despliegue.

El modelo está pensado para tareas de extracción de características y fill-mask en nepalí, no como modelo generativo. Su relevancia radica en que permite desplegar un encoder moderno de calidad en entornos con recursos limitados, a cambio de perder cobertura en otros idiomas. La arquitectura subyacente es ModernBERT, un encoder transformer con atención lineal y contexto extendido, según los tags del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el nombre del modelo sugiere 16.384 tokens, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingüe ModernBERT descrito en el paper arXiv:2509.06888. ModernBERT sustituye parte de la atención estándar por atención lineal y emplea posiciones rotatorias, lo que permite contextos largos con menor coste computacional. Sobre esa base, alphaedge-ai aplica trimming: se mina un conjunto de textos en nepalí (29.721 textos del dataset lbourdois/fineweb-2-trimming) para identificar los tokens realmente usados en ese idioma y se recorta el vocabulario de 256.000 a 16.384 entradas, eliminando los tokens poco frecuentes en nepalí.

No se documenta en la información disponible si hubo reentrenamiento adicional tras el recorte, ni detalles sobre datos de entrenamiento originales, RLHF o DPO. El modelo base es un encoder preentrenado, por lo que no se le aplican técnicas de alineación generativa.

## Capacidades

- Extracción de características (embeddings contextuales) para texto en nepalí.
- Relleno de máscaras (fill-mask) para predicción de tokens enmascarados.
- Codificación de texto para tareas downstream: clasificación, NER, similitud semántica y búsqueda.
- Soporte de contexto largo si se confirma la ventana de 16.384 tokens sugerida por el nombre.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso, al ser un encoder.
- Capacidad multilingüe muy limitada: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del nepalí se degrada.

## Casos de uso

- Clasificación de textos en nepalí: usar los embeddings del modelo como entrada a un clasificador ligero (regresión logística o una cabeza fine-tuned) para moderación de contenido o categorización de noticias, aprovechando su reducido tamaño.
- Búsqueda semántica en corpus nepalíes: generar embeddings de documentos y consultas para un motor de recuperación vectorial, con menor coste de memoria que el modelo original.
- Reconocimiento de entidades nombradas (NER): fine-tuning sobre el encoder para extraer nombres, lugares y organizaciones de textos en nepalí.
- Relleno de huecos en formularios o textos: usar la cabeza fill-mask para autocompletar tokens enmascarados en aplicaciones de asistencia de escritura en nepalí.
- Análisis de sentimiento en redes sociales nepalíes: fine-tuning del encoder para clasificar polaridad en publicaciones, con despliegue en CPU o GPU de gama baja.
- Sistemas de detección de duplicados o similitud documental: comparar embeddings de pares de textos para deduplicación en pipelines de datos en nepalí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (122,9 M de parámetros), más overhead de activaciones.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB de pesos.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4; para uso moderado, RTX 4090 o T4.
- Opciones de despliegue: transformers (según la model card), y previsiblemente vLLM, TGI o llama.cpp no aplican al ser un encoder; para serving de embeddings se puede usar Infinity o TEI (Text Embeddings Inference).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-nep-16384 | 122,9 M | no disponible (sugerido 16.384) | nepalí | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306,9 M | no disponible | multilingüe | MIT | Hugging Face |
| xlm-roberta-base | 278 M | 512 | multilingüe | MIT | Hugging Face |
| bert-base-multilingual-cased | 178 M | 512 | multilingüe | Apache 2.0 | Hugging Face |

El modelo trimmed ofrece un tamaño mucho menor que el mmBERT-base original y que los encoders multilingües clásicos, a costa de perder cobertura multilingüe. Frente a bert-base-multilingual-cased, tiene menos parámetros pero está especializado en nepalí y con vocabulario reducido.

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento en idiomas distintos del nepalí; no debe usarse como encoder multilingüe general.
- Al ser un encoder, no genera texto ni soporta instrucciones, tool calling ni razonamiento.
- Riesgo de alucinación bajo en tareas de fill-mask, pero los tokens predichos pueden ser incorrectos en contextos ambiguos.
- La licencia MIT permite uso comercial, pero conviene verificar las obligaciones de atribución del modelo base y del dataset de trimming.
- No se documentan sesgos específicos; al entrenarse sobre FineWeb-2, puede heredar sesgos del corpus web.
- La longitud de contexto real no está confirmada en la model card; el sufijo 16384 sugiere 16.384 tokens, pero debe validarse antes de producción.
- El modelo tiene muy pocas descargas (23) y ningún like, lo que indica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-nep-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
