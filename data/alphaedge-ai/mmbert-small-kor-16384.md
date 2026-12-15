# alphaedge-ai/mmBERT-small-kor-16384

## Resumen
mmBERT-small-kor-16384 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-small, especializada en coreano mediante la reduccion del vocabulario de 256.000 a 16.384 tokens. Lo publica alphaedge-ai y aplica la metodologia de trimming documentada por Hugging Face, que elimina los tokens poco frecuentes en el idioma objetivo y reasigna los embeddings restantes.

El resultado es un modelo de 48,48 millones de parametros frente a los 140,49 millones del original, una reduccion del 65,49 % en tamano y del 93,60 % en vocabulario, con una huella en disco de aproximadamente 0,2 GB. La arquitectura subyacente es ModernBERT, un encoder transformer con atencion de longitud variable y contexto extendido, orientado a tareas de representacion y feature extraction.

Es relevante porque permite desplegar un encoder coreano de calidad cercana al original con una fraccion del coste de memoria, algo util en entornos con GPU limitada, inferencia en CPU o pipelines de clasificacion y recuperacion a gran escala. La contrapartida es que el modelo pierde cobertura en otros idiomas al haber eliminado del vocabulario los tokens no coreanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del modelo indica 16384) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se etiqueta como quantized) |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small, un encoder transformer disenado para tareas de comprension y representacion, no para generacion autoregresiva. La innovacion principal de esta variante no esta en el entrenamiento sino en el recorte del vocabulario: se minaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes en coreano y descartar el resto, reduciendo el vocabulario de 256.000 a 16.384 entradas.

No se detalla en la informacion disponible si hubo reentrenamiento posterior al recorte, cuantos tokens de entrenamiento se usaron en el modelo base ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en encoders). El modelo base mmBERT se describe en el paper arXiv:2509.06888 como un encoder multilingue moderno con aprendizaje de idiomas por annealing.

## Capacidades
- Feature extraction: genera representaciones vectoriales de texto coreano para tareas downstream.
- Fill-mask: pipeline declarado en el Hub, adecuado para prediccion de tokens enmascarados.
- Clasificacion de texto y analisis de sentimiento mediante fine-tuning sobre las representaciones.
- Similitud semantica y recuperacion de informacion (embeddings para busqueda y clustering).
- Procesamiento de contexto largo (el identificador del modelo sugiere 16.384 tokens, aunque no se confirma en la ficha).
- No soporta generacion autoregresiva, tool calling ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidad multilingue limitada: solo coreano de forma fiable tras el recorte de vocabulario.

## Casos de uso
- Clasificacion de resenas y comentarios en coreano: fine-tuning de una cabeza de clasificacion sobre las representaciones del encoder para moderacion de contenido o analisis de sentimiento, con un coste de memoria muy reducido.
- Busqueda semantica en corpus coreanos: generacion de embeddings para indexar y recuperar documentos en un motor vectorial, aprovechando el contexto extendido para fragmentos largos.
- Reranking en pipelines RAG: puntuacion de pares consulta-documento en coreano con latencia baja gracias al reducido numero de parametros.
- Extraccion de entidades nombradas: fine-tuning para detectar personas, organizaciones y lugares en textos coreanos en entornos de produccion con CPU o GPU modesta.
- Clasificacion de tickets de soporte: enrutamiento automatico de incidencias en coreano por categoria o urgencia en sistemas de atencion al cliente.
- Filtrado de datos a gran escala: procesamiento de millones de documentos coreanos para deduplicacion, deteccion de spam o etiquetado masivo, donde la reduccion del 65 % en parametros abarata el coste por documento.
- Analisis de opinion en redes sociales: monitorizacion de menciones en coreano con inferencia en lote sobre GPU consumer.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de tamano y vocabulario, y afirma que el modelo recortado deberia rendir de forma similar al original en coreano, sin cifras concretas.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,2 GB de pesos, mas overhead de activaciones; en fp16 o bf16 baja a unos 0,1 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) y en CPU.
- GPU recomendadas para produccion a gran escala: A100, H100 o L4 para procesamiento masivo en lote; para uso puntual basta una RTX 4090 o una T4.
- Opciones de despliegue: transformers (libreria declarada), vLLM para encoders, TGI, ONNX Runtime y llama.cpp no aplica de forma nativa por ser un encoder; tambien es compatible con endpoints del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano reducido se espera inferencia muy rapida en GPU y viable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-kor-16384 | 48,48 M | 16.384 | no disponible (sugiere 16.384) | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140,49 M | 256.000 | no disponible | MIT (segun el modelo base) | Hugging Face |
| Modelos encoder coreanos tipo KLUE-BERT | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al mmBERT-small original, esta variante reduce el tamano un 65,49 % y el vocabulario un 93,60 % a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias
- El recorte de vocabulario elimina tokens no coreanos: el rendimiento en otros idiomas puede degradarse notablemente.
- El modelo base se etiqueta como quantized, por lo que puede haber perdida de precision respecto al original.
- No es un modelo generativo: no debe usarse para chat, generacion de texto ni razonamiento.
- Riesgo de alucinacion bajo en tareas de representacion, pero las predicciones fill-mask pueden ser poco fiables en dominios especializados.
- La longitud de contexto no se confirma en la ficha; el identificador 16384 es una indicacion, no un dato verificado.
- Licencia MIT, permisiva para uso comercial, pero conviene revisar la licencia del modelo base y del dataset de minado.
- Solo 35 descargas y 0 likes en el Hub: modelo poco validado por la comunidad, sin evaluaciones independientes conocidas.
- Para produccion conviene validar el rendimiento en coreano frente al mmBERT-small original antes de sustituirlo.

## Enlaces
- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-kor-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
