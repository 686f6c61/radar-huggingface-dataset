# alphaedge-ai/mmBERT-base-fin-16384

## Resumen

mmBERT-base-fin-16384 es una version recortada (trimmed) del encoder multilingue jhu-clsp/mmBERT-base, especializada en finlandes mediante reduccion del vocabulario de 256.000 a 16.384 tokens. El modelo lo publica el usuario alphaedge-ai y conserva la licencia MIT del modelo original. La reduccion del vocabulario elimina el 93,60% de los tokens y reduce el numero de parametros de 306.939.648 a 122.914.560 (un 59,96% menos), lo que se traduce en una huella de memoria mucho menor y un repo de 0,5 GB en formato safetensors.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye para tareas de feature-extraction y fill-mask en finlandes. Es relevante porque permite desplegar un encoder multilingue de calidad en entornos con recursos limitados, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados durante el recorte. El proceso de trimming se documento en el blog de Hugging Face y utiliza 200.000 textos del dataset lbourdois/fineweb-2-trimming para seleccionar el vocabulario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 122.914.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag indica base_model:quantized) |
| Idiomas soportados | finlandes (fi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del checkpoint base jhu-clsp/mmBERT-base, un encoder transformer multilingue presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). No se ha reentrenado desde cero: el proceso aplicado es trimming, una reduccion del vocabulario que elimina los tokens poco frecuentes en finlandes y reajusta las matrices de embedding y de salida en consecuencia.

El vocabulario pasa de 256.000 a 16.384 tokens, lo que explica la reduccion del 59,96% en parametros totales. La seleccion del vocabulario se realizo con 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre si hubo fases de RLHF o DPO, ya que al tratarse de un encoder no es habitual ese tipo de ajuste.

## Capacidades

- Generacion de representaciones (feature-extraction) para textos en finlandes.
- Relleno de mascaras (fill-mask) sobre texto finlandes.
- Clasificacion de secuencias y similitud semantica mediante embeddings derivados del encoder.
- Capacidades multilingues limitadas: el modelo esta optimizado para finlandes y puede degradarse en otros idiomas.
- No dispone de tool calling, function calling ni modo de razonamiento multi-paso, al ser un encoder y no un modelo generativo.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Busqueda semantica en finlandes: generar embeddings de documentos y consultas para un motor de recuperacion vectorial, aprovechando la reduccion de memoria del vocabulario recortado.
- Clasificacion de textos finlandeses: fine-tuning ligero sobre la salida del encoder para tareas de moderacion, etiquetado o enrutado de tickets.
- Relleno de mascaras en herramientas de edicion: usar la cabeza fill-mask para sugerir palabras en textos finlandeses.
- Sistemas de recomendacion de contenido: calcular similitud entre articulos o productos en finlandes con embeddings compactos.
- Deteccion de duplicados y near-duplicates: comparar embeddings de documentos para deduplicar corpus finlandeses.
- Despliegue en entornos con poca VRAM: al ocupar 0,5 GB en safetensors, cabe en GPUs consumer y en CPUs, lo que facilita su uso en entornos de desarrollo locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (122,9 M de parametros), aproximadamente 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer.
- Opciones de despliegue: transformers (AutoModel y AutoTokenizer), y potencialmente ONNX o llama.cpp si se convierte, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmBERT-base-fin-16384 (este) | 122.914.560 | 16.384 | no disponible | MIT | Hugging Face |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | no disponible | MIT (segun el base) | Hugging Face |
| Otros encoders finlandeses | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este modelo recortado y el original en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens de otros idiomas, por lo que el rendimiento multilingue puede degradarse notablemente.
- No se han publicado benchmarks que confirmen que el rendimiento en finlandes sea equivalente al del modelo original.
- Riesgo de alucinacion no aplicable en sentido estricto al ser un encoder, pero si puede producir representaciones pobres en dominios no vistos.
- La licencia MIT permite uso comercial, pero conviene revisar los terminos del modelo base y del dataset de trimming.
- La longitud de contexto no esta documentada en la informacion disponible.
- El modelo tiene muy pocas descargas (22) y 0 likes, lo que indica poca validacion comunitaria.

## Enlaces

- https://huggingface.co/alphaedge-ai/mmBERT-base-fin-16384
- https://huggingface.co/jhu-clsp/mmBERT-base
- https://huggingface.co/blog/lbourdois/introduction-to-trimming
- https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- https://arxiv.org/abs/2509.06888
