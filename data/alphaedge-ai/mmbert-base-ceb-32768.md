# alphaedge-ai/mmBERT-base-ceb-32768

## Resumen

mmBERT-base-ceb-32768 es una version "trimmed" (podada por vocabulario) del encoder multilingue jhu-clsp/mmBERT-base, especializada en el idioma cebuano (codigo ISO `ceb`). El modelo lo publica alphaedge-ai aplicando la tecnica de trimming descrita por Loick Bourdois en el blog de Hugging Face, que consiste en reducir el vocabulario del tokenizador a los tokens realmente relevantes para un idioma concreto y recortar las filas correspondientes de la matriz de embeddings.

El resultado es un modelo de 135.497.472 parametros frente a los 306.939.648 del original (un 55,86 % mas pequeno) y un vocabulario de 32.768 tokens frente a 256.000 (una reduccion del 87,20 %). El pipeline declarado es `fill-mask` y tambien es utilizable como extractor de caracteristicas (`feature-extraction`), ya que la arquitectura subyacente es un encoder ModernBERT.

Su relevancia radica en que permite desplegar un encoder multilingue de calidad en entornos con recursos limitados para tareas en cebuano (clasificacion, NER, similitud semantica, reranking), a costa de perder cobertura en otros idiomas. La licencia es MIT y el repo ocupa unos 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base) |
| Parametros totales | 135.497.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el tag `base_model:quantized` indica que el recorte se considera una forma de cuantizacion estructural del vocabulario) |
| Idiomas soportados | Cebuano (`ceb`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Vocabulario | 32.768 tokens (original: 256.000) |
| Tamano del repositorio | 0,5 GB |
| Modelo base | jhu-clsp/mmBERT-base |
| Pipeline | fill-mask / feature-extraction |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base: un encoder transformer con mejoras modernas (atencion con RoPE, alternancia de atencion local y global, capas optimizadas para eficiencia) descrito en el paper "mmBERT: A Modern Multilingual Encoder with Annealed Language Learning" (arXiv:2509.06888). No se ha entrenado desde cero: es un derivado del modelo base al que se le ha aplicado trimming.

El proceso de trimming consistio en minar 173.644 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas frecuentes en cebuano, conservar los 32.768 mas relevantes y eliminar el resto del vocabulario, recortando en consecuencia las filas de la matriz de embeddings. No se dispone de informacion sobre reentrenamiento posterior, ajuste fino, RLHF/DPO ni datos adicionales de entrenamiento en la informacion proporcionada.

## Capacidades

- Generacion de representaciones contextuales de texto en cebuano (feature extraction) para tareas downstream.
- Relleno de mascaras (`fill-mask`): prediccion de tokens enmascarados en una frase.
- Clasificacion de secuencias, etiquetado de tokens (NER, POS) y similitud semantica mediante fine-tuning sobre las representaciones del encoder.
- Reranking y recuperacion de informacion (retrieval) usando embeddings del encoder.
- Capacidad multilingue muy reducida: el vocabulario se ha recortado para cebuano, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No dispone de modo de razonamiento, tool calling, capacidades de agente, vision ni audio: es un encoder, no un modelo generativo de chat.

## Casos de uso

- Clasificacion de texto en cebuano: fine-tuning de una cabeza de clasificacion sobre las representaciones del encoder para moderacion de contenido, analisis de sentimiento o categorizacion de noticias, aprovechando el menor tamano del modelo para iterar rapido.
- Reconocimiento de entidades nombradas (NER) en cebuano: etiquetado de tokens con una cabeza lineal sobre las salidas del encoder, util para extraer nombres, lugares y organizaciones de textos locales.
- Busqueda semantica y reranking en corpus en cebuano: generacion de embeddings para indexar documentos y recuperar los mas relevantes en un motor de busqueda o sistema RAG, con un coste de memoria muy inferior al del modelo original.
- Sistemas de preguntas y respuestas extractivas: combinacion del encoder con un modulo de span prediction para localizar respuestas en pasajes en cebuano.
- Analisis de resenas y encuestas: procesamiento por lotes de opiniones de usuarios en cebuano para extraer temas y polaridad en entornos con GPU modestas.
- Investigacion linguistica y recursos de bajo recurso: uso como base para experimentos de NLP en cebuano, donde el recorte de vocabulario reduce el coste de entrenamiento y despliegue.
- Despliegue en el borde o en CPU: al ocupar 0,5 GB en safetensors y tener 135 M de parametros, es viable ejecutarlo en CPU para inferencia por lotes de baja latencia en tareas de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia comportarse de forma similar al original" con 32.768 tokens y una huella de memoria mucho menor, sin aportar cifras de MMLU, GLUE, XNLI ni evaluaciones especificas en cebuano.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,55 GB solo de pesos (135 M de parametros), mas activaciones y overhead; en FP16/BF16 baja a unos 0,27 GB.
- Cabe con holgura en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, etc., e incluso en CPU para inferencia por lotes.
- GPU recomendadas para entrenamiento/fine-tuning: cualquier GPU con 8 GB o mas (RTX 3060 8 GB, RTX 4070, A10, L4); para entrenamiento a mayor escala, A100 o H100.
- Opciones de despliegue: transformers (libreria nativa), vLLM no aplica de forma estandar para encoders, pero si es compatible con TGI, Infinity, Optimum y ONNX Runtime; tambien es posible exportarlo a ONNX para CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (135 M de parametros) se espera inferencia muy rapida en GPU consumer y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-ceb-32768 | 135.497.472 | 32.768 | Cebuano | MIT | Version trimmed del mmBERT-base |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | Multilingue | No disponible en la informacion proporcionada | Modelo original; mayor cobertura idiomatica y mayor huella |
| Encoders multilingues tipo XLM-R base | ~278 M | 250.000 | Multilingue | No disponible en la informacion proporcionada | Alternativa clasica para NLP multilingue; no especializada en cebuano |

## Limitaciones y advertencias

- El recorte de vocabulario a 32.768 tokens elimina tokens poco frecuentes en cebuano, por lo que el rendimiento en otros idiomas puede degradarse de forma significativa.
- Es un encoder, no un modelo generativo: no sirve para chat, generacion libre de texto ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir predicciones erroneas en `fill-mask` o en tareas downstream si el dominio se aleja de los datos de minado.
- La longitud de contexto no esta documentada en la informacion proporcionada; conviene verificar la configuracion del modelo base antes de usarlo con secuencias largas.
- El modelo tiene muy pocas descargas y likes (5 descargas, 0 likes en el momento de la consulta), por lo que no cuenta con validacion comunitaria extensa.
- Aunque la licencia es MIT, el modelo base jhu-clsp/mmBERT-base puede tener sus propias condiciones; conviene revisar la licencia del modelo original antes de uso comercial.
- No se han publicado evaluaciones en cebuano que confirmen que el rendimiento se mantiene respecto al original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-ceb-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
