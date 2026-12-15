# alphaedge-ai/mmBERT-base-mkd-16384

## Resumen

mmBERT-base-mkd-16384 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-base, especializada en macedonio (codigo de idioma `mk`). El autor, alphaedge-ai, aplica la tecnica de trimming de vocabulario para reducir el tokenizador de 256.000 a 16.384 tokens, lo que disminuye el tamano del modelo de 306.939.648 a 122.914.560 parametros (un 59,96 % menos) y reduce la huella de memoria del repositorio a unos 0,5 GB.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye en formato safetensors para la libreria transformers, con pipeline de `fill-mask` y extraccion de caracteristicas (`feature-extraction`). Su relevancia practica radica en que permite desplegar un encoder multilingue moderno en entornos con recursos limitados para tareas en macedonio, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados del vocabulario.

La mineria del vocabulario se realizo sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. La licencia es MIT, lo que facilita su uso comercial y su integracion en pipelines de NLP en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | macedonio (mk) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-base, un encoder multilingue basado en ModernBERT descrito en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). ModernBERT es una evolucion del encoder transformer clasico que incorpora mejoras de eficiencia y soporte para contextos largos, orientada a tareas de comprension y extraccion de representaciones.

Sobre esa base, alphaedge-ai aplica trimming de vocabulario: se reduce el tokenizador de 256.000 a 16.384 tokens (un 93,60 % de reduccion) minando los tokens relevantes para macedonio a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming. Como consecuencia, el numero de parametros baja de 306.939.648 a 122.914.560. No se detalla en la informacion disponible si hubo reentrenamiento adicional, ajuste fino o solo recorte de embeddings; la model card indica que el modelo recortado "deberia comportarse de forma similar al original" con 16.384 tokens y una huella de memoria mucho menor.

## Capacidades

- Generacion de representaciones contextuales para texto en macedonio (feature extraction).
- Relleno de mascaras (`fill-mask`) para prediccion de tokens enmascarados.
- Tareas encoder clasicas: clasificacion de secuencias, NER, similitud semantica, recuperacion de informacion, siempre que se anada una cabeza de tarea o se usen los embeddings.
- Soporte multilingue limitado: el vocabulario recortado elimina tokens poco frecuentes en macedonio, por lo que el rendimiento en otros idiomas puede degradarse.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento (etiquetas think), propias de modelos generativos, no de un encoder.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Clasificacion de textos en macedonio: usar los embeddings del encoder como entrada para un clasificador ligero (por ejemplo, analisis de sentimiento o deteccion de spam) en entornos con poca memoria, aprovechando que el modelo pesa 0,5 GB.
- Extraccion de entidades nombradas (NER): anadir una cabeza de token classification sobre las representaciones de mmBERT-base-mkd-16384 para procesar noticias o documentos administrativos en macedonio.
- Busqueda semantica y recuperacion: generar embeddings de documentos y consultas en macedonio para un motor de busqueda vectorial, con latencia baja gracias al menor tamano del modelo.
- Relleno de mascaras para correccion o autocompletado: usar el pipeline `fill-mask` para sugerir palabras en editores de texto o herramientas de asistencia linguistica en macedonio.
- Similitud semantica y deduplicacion: comparar embeddings de pares de frases para detectar duplicados o agrupar documentos en corpus macedonios.
- Clasificacion de tickets de soporte: procesar conversaciones o incidencias en macedonio con un modelo compacto desplegable en CPU o GPU de gama baja.
- Filtrado de calidad de datos: usar el encoder para puntuar y filtrar textos en macedonio dentro de pipelines de curacion de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de reduccion (vocabulario de 256.000 a 16.384 tokens, parametros de 306.939.648 a 122.914.560, reduccion del 59,96 %) y afirma que el modelo recortado "deberia comportarse de forma similar al original", sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 122.914.560 parametros; en fp32 ocupa aproximadamente 0,5 GB de pesos, y en fp16/bf16 alrededor de 0,25 GB. Con activaciones y overhead de inferencia, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad con el formato safetensors y la arquitectura ModernBERT, deberia poder servirse con TGI, vLLM o convertirse a ONNX; no se documentan integraciones especificas en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-mkd-16384 | 122.914.560 | 16.384 | macedonio | MIT | Version recortada del mmBERT-base |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | multilingue | no disponible en la informacion | Modelo base original, mayor huella |
| mBERT (bert-base-multilingual-cased) | ~178M | ~119.000 | multilingue | Apache 2.0 (segun conocimiento general, no verificado en la informacion) | Encoder multilingue clasico, sin especializacion en macedonio |

La ventaja principal frente al mmBERT-base original es la reduccion del 59,96 % en parametros y del 93,60 % en vocabulario, a cambio de perder cobertura multilingue. Frente a mBERT, el modelo recortado es mas pequeno y esta especializado en macedonio, aunque no se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en macedonio; el rendimiento en otros idiomas puede degradarse notablemente, segun advierte la propia model card.
- Al ser un encoder, no genera texto libre ni soporta razonamiento generativo, tool calling ni agentes.
- No se han publicado benchmarks que validen la afirmacion de que el rendimiento es similar al modelo original.
- Riesgo de sesgos heredados del corpus de entrenamiento original (mmBERT) y del dataset de mineria (fineweb-2-trimming), no evaluados en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede haber predicciones erroneas en `fill-mask` o clasificacion.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/mmBERT-base, cuya licencia no se detalla en la informacion proporcionada.
- El modelo tiene muy poca traccion en el Hub (28 descargas, 0 likes) y fue creado en 2026, por lo que su validacion en produccion es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-mkd-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
