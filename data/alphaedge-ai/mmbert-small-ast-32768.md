# alphaedge-ai/mmBERT-small-ast-32768

## Resumen

mmBERT-small-ast-32768 es una version recortada (trimmed) del modelo jhu-clsp/mmBERT-small, un encoder multilingue moderno desarrollado por el grupo JHU CLSP. La variante ha sido optimizada especificamente para el idioma asturiano mediante reduccion del vocabulario: pasa de 256.000 a 32.768 tokens, lo que reduce el numero de parametros en un 61,01% (de 140.493.696 a 54.772.608) y el tamano del repositorio a 0,2 GB.

El modelo mantiene la arquitectura ModernBERT del original y esta pensado para tareas de extraccion de caracteristicas y fill-mask en asturiano. Su relevancia actual radica en que permite desplegar un encoder multilingue de calidad en entornos con recursos limitados, a costa de perder cobertura en otros idiomas. La licencia MIT facilita su uso comercial y su integracion en pipelines de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, relacion base_model:quantized) |
| Idiomas soportados | asturiano (ast) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer multilingue presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). No se ha realizado un reentrenamiento completo: la adaptacion consiste en una reduccion del vocabulario (trimming) de 256.000 a 32.768 tokens, eliminando los tokens poco frecuentes en asturiano.

El proceso de minado utilizo 63.347 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del idioma objetivo. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO, ya que el modelo es un encoder y no un modelo generativo.

## Capacidades

- Extraccion de caracteristicas (feature-extraction) para representaciones vectoriales de texto en asturiano.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Procesamiento de texto en asturiano con un vocabulario especializado de 32.768 tokens.
- Integracion con la libreria transformers mediante AutoModel y AutoTokenizer.
- Compatible con endpoints de inferencia del Hub (tag endpoints_compatible).
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales, al ser un encoder.

## Casos de uso

- Clasificacion de texto en asturiano: el modelo puede usarse como backbone para tareas de analisis de sentimiento o categorizacion de documentos en asturiano, aprovechando su vocabulario reducido y su baja huella de memoria.
- Busqueda semantica en corpus asturianos: genera embeddings para indexar y recuperar documentos en asturiano con un coste computacional muy inferior al del modelo original.
- Relleno de huecos en textos administrativos o educativos: la tarea fill-mask permite autocompletar tokens en plantillas y formularios en asturiano.
- Sistemas de moderacion de contenido: clasificacion de comentarios o publicaciones en asturiano con un modelo de 54,7 M de parametros desplegable en CPU.
- Extraccion de entidades y rasgos linguisticos: uso de las representaciones del encoder como entrada para cabezales de NER o POS tagging en asturiano.
- Prototipado en entornos con recursos limitados: al ocupar 0,2 GB, es adecuado para pruebas rapidas en portatiles o contenedores sin GPU, sustituyendo al modelo base de 140 M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (54,7 M de parametros, aproximadamente 220 MB de pesos); en fp16 alrededor de 110 MB.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe en CPU y en GPUs de gama baja como GTX 1650 o superiores.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), endpoints de inferencia del Hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-ast-32768 | 54.772.608 | no disponible | ast | MIT | Hugging Face |
| jhu-clsp/mmBERT-small | 140.493.696 | no disponible | multilingue | no disponible | Hugging Face |
| Modelos encoder especializados en asturiano | no disponible | no disponible | ast | no disponible | no disponible |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en asturiano, por lo que el rendimiento en otros idiomas puede degradarse notablemente respecto al modelo base.
- Al ser un encoder, no genera texto ni soporta razonamiento multi-paso, tool calling o agentes.
- No se han publicado benchmarks que verifiquen el rendimiento tras el trimming; la model card solo afirma que "deberia" comportarse de forma similar al original en asturiano.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la prediccion fill-mask puede producir tokens plausibles incorrectos en contextos ambiguos.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero se recomienda verificar la licencia del modelo base jhu-clsp/mmBERT-small.
- El modelo tiene un uso muy limitado (19 descargas, 0 likes) y fue creado en 2026, por lo que su validacion en produccion es escasa.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre tecnicas de cuantizacion especificas.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-ast-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
