# alphaedge-ai/mmBERT-base-msa-32768

## Resumen

mmBERT-base-msa-32768 es una version podada (trimmed) del encoder multilingue jhu-clsp/mmBERT-base, desarrollada por alphaedge-ai y optimizada especificamente para malayo (codigo de idioma `ms`). La poda consiste en reducir el vocabulario original de 256.000 tokens a 32.768, lo que disminuye el numero total de parametros un 55,86% (de 306.939.648 a 135.497.472) y el tamano del repositorio hasta 0,5 GB. El resultado es un modelo de extraccion de caracteristicas y fill-mask mucho mas ligero, pensado para despliegue en entornos con recursos limitados.

El modelo conserva la arquitectura ModernBERT del original, que combina atencion con rotacion posicional (RoPE), atencion lineal y ventanas de contexto largas, y se distribuye bajo licencia MIT con pesos en formato safetensors. Es relevante ahora porque demuestra una tecnica practica de compresion de vocabulario para idiomas de recursos medios: mantiene el rendimiento en el idioma objetivo a costa de degradar el resto de idiomas, un compromiso util cuando se despliega un encoder especializado en un solo idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 135.497.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el sufijo 32768 se refiere al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malayo (`ms`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base, mmBERT-base, es un encoder multilingue presentado en el paper arXiv:2509.06888 ("mmBERT: A Modern Multilingual Encoder with Annealed Language Learning"). Emplea la arquitectura ModernBERT, con atencion lineal y ventanas locales para manejar secuencias largas de forma eficiente, y fue entrenado con un esquema de aprendizaje de idiomas con annealing. El modelo derivado no se reentrena: se obtiene mediante la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming", que elimina del vocabulario los tokens poco frecuentes en el idioma objetivo y recorta las filas correspondientes de la matriz de embeddings.

Para determinar que tokens conservar se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming. La reduccion de vocabulario pasa de 256.000 a 32.768 tokens (87,20% menos), lo que explica la caida del 55,86% en parametros totales. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre fases de RLHF o DPO, ya que se trata de un encoder y no de un modelo generativo.

## Capacidades

- Extraccion de caracteristicas (feature-extraction) para embeddings de texto en malayo.
- Relleno de mascaras (fill-mask) mediante la cabeza de lenguaje enmascarado.
- Codificacion de secuencias para tareas downstream de clasificacion, NER o similitud semantica.
- Soporte nativo en la libreria transformers mediante `AutoModel` y `AutoTokenizer`.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- Capacidad multilingue muy reducida: el vocabulario podado elimina tokens de otros idiomas, por lo que su uso fuera del malayo no esta recomendado.

## Casos de uso

- Clasificacion de textos en malayo: usar los embeddings del modelo como entrada de un clasificador ligero (regresion logistica o una cabeza fine-tuned) para moderacion de contenido o analisis de sentimiento en un corpus malayo, aprovechando el menor consumo de memoria frente al modelo original.
- Busqueda semantica en malayo: generar embeddings de documentos y consultas para un motor de recuperacion vectorial; el modelo cabe en CPU y reduce el coste de indexacion gracias a sus 135 millones de parametros.
- Relleno de huecos en plantillas: aplicar la cabeza fill-mask para autocompletar palabras en formularios o textos malayos, util en herramientas de asistencia editorial.
- Extraccion de entidades nombradas (NER): fine-tuning de la cabeza de token classification sobre el encoder para detectar nombres, lugares y organizaciones en documentos malayos.
- Despliegue en entornos edge o servidores modestos: al ocupar 0,5 GB en safetensors, puede servirse en contenedores pequenos o incluso en CPU para tareas de inferencia por lotes.
- Pipeline de preprocesado en un sistema RAG: usar el modelo como encoder de recuperacion en un sistema de preguntas y respuestas en malayo, donde la ventana de contexto larga de la arquitectura ModernBERT permite procesar pasajes extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,54 GB solo para pesos; en FP16/BF16 alrededor de 0,27 GB, mas el coste de activaciones segun la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en GPU de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer y en CPU: si, con holgura; es viable incluso en portatiles sin GPU dedicada para inferencia por lotes.
- Opciones de despliegue: transformers (metodo oficial), vLLM no aplica al ser un encoder, TGI y ONNX Runtime son alternativas razonables.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia |
|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-msa-32768 | 135.497.472 | 32.768 | malayo | MIT |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | multilingue | MIT |
| XLM-RoBERTa-base | ~278.000.000 | 250.000 | multilingue | MIT |

El modelo podado es un 55,86% mas pequeno que su base y que XLM-RoBERTa-base, a cambio de perder cobertura multilingue. Para tareas exclusivamente en malayo ofrece el mejor compromiso tamano/rendimiento; para cualquier otro idioma conviene usar el modelo base o XLM-RoBERTa.

## Limitaciones y advertencias

- El vocabulario podado elimina tokens de otros idiomas: el rendimiento fuera del malayo sera degradado y no debe asumirse cobertura multilingue.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero la cabeza fill-mask puede producir rellenos poco plausibles en contextos ambiguos.
- No se han publicado evaluaciones cuantitativas del impacto de la poda en tareas downstream; el autor indica que "deberia rendir de forma similar" al original, sin datos que lo respalden.
- El sufijo 32768 del nombre alude al tamano de vocabulario, no a la longitud de contexto; no confundir con modelos de 32K de contexto.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia del modelo base jhu-clsp/mmBERT-base por si impone condiciones adicionales.
- El modelo tiene muy pocas descargas (29) y ningun like en el Hub, lo que sugiere poca validacion comunitaria; conviene evaluarlo en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-msa-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper mmBERT: https://arxiv.org/abs/2509.06888
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
