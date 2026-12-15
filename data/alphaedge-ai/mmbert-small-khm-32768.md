# alphaedge-ai/mmBERT-small-khm-32768

## Resumen

mmBERT-small-khm-32768 es una version reducida mediante la tecnica de trimming del modelo jhu-clsp/mmBERT-small, un encoder multilingue de la familia ModernBERT desarrollado por el Johns Hopkins University CLSP. La variante ha sido optimizada especificamente para el idioma jemer (khm, codigo ISO 639-3) mediante la reduccion del vocabulario de 256.000 a 32.768 tokens, lo que elimina los tokens poco frecuentes en jemer y reduce el numero de parametros de 140,5 millones a 54,8 millones (un 61,01% menos).

El modelo resultante mantiene la arquitectura ModernBERT del original y esta pensado para tareas de extraccion de caracteristicas y fill-mask en jemer, con una huella de memoria mucho menor que lo hace adecuado para despliegues con recursos limitados. El repositorio ocupa 0,2 GB en formato safetensors y se distribuye bajo licencia MIT.

Su relevancia actual radica en que ejemplifica una estrategia practica de especializacion linguistica: en lugar de reentrenar un modelo desde cero, se recorta el vocabulario para un idioma concreto, obteniendo un encoder compacto y funcional para una lengua de bajos recursos como el jemer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 54.772.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-small, un encoder transformer moderno disenado para tareas de comprension y extraccion de representaciones. La modificacion principal respecto al original es la reduccion del vocabulario: de 256.000 tokens a 32.768 tokens, lo que supone una reduccion del 87,20% en el tamano del vocabulario y del 61,01% en el numero total de parametros.

El proceso de trimming se realizo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas relevantes en jemer y descartar el resto. No se dispone de informacion sobre el numero de tokens de entrenamiento adicionales, el uso de RLHF/DPO ni innovaciones tecnicas especificas mas alla del propio metodo de trimming. El modelo base mmBERT se describe en el paper arXiv:2509.06888, que introduce un encoder multilingue moderno con aprendizaje linguistico anealing.

## Capacidades

- Extraccion de caracteristicas (feature-extraction) para representaciones de texto en jemer.
- Relleno de mascaras (fill-mask) para prediccion de tokens enmascarados.
- Procesamiento de texto en jemer como idioma principal.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta soporte multilingue mas alla del jemer; el propio autor advierte que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens no frecuentes en jemer.

## Casos de uso

- Clasificacion de texto en jemer: el modelo puede utilizarse como encoder para tareas de clasificacion (sentimiento, topicos, spam) en aplicaciones dirigidas a usuarios jemer, aprovechando su representacion compacta y su bajo consumo de memoria.
- Busqueda semantica en jemer: las representaciones generadas por el encoder permiten construir indices vectoriales para recuperacion de informacion en corpus en jemer, con un coste de almacenamiento reducido gracias a los 54,8 millones de parametros.
- Sistemas de preguntas y respuestas extractivas: el modelo puede servir como base para localizar respuestas en documentos en jemer mediante fine-tuning en tareas de span extraction.
- Filtrado y moderacion de contenido en jemer: su capacidad de fill-mask y extraccion de caracteristicas permite construir clasificadores ligeros para detectar contenido inapropiado en plataformas con usuarios jemer.
- Procesamiento de documentos en entornos con recursos limitados: al ocupar 0,2 GB en safetensors, el modelo puede desplegarse en CPUs o GPUs de gama baja para pipelines de procesamiento por lotes en jemer.
- Investigacion linguistica sobre jemer: el modelo sirve como punto de partida para experimentos de analisis morfologico, desambiguacion o estudio de representaciones en una lengua de bajos recursos.
- Preprocesamiento para modelos generativos: las representaciones del encoder pueden alimentar cabezales de clasificacion o sistemas de enrutamiento en pipelines mas complejos que atiendan contenido en jemer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54,8 millones de parametros en precision completa (fp32), el peso ronda los 220 MB; en fp16 aproximadamente 110 MB. La memoria adicional depende de la longitud de secuencia y el tamano de batch.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe en GPUs consumer como GTX 1650, RTX 3060 o superiores, y tambien en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: transformers (libreria indicada en la model card), y potencialmente ONNX Runtime o llama.cpp si se convierte a formatos compatibles, aunque no se documenta soporte explicito.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-khm-32768 | 54,8 M | no disponible | jemer | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140,5 M | no disponible | multilingue | no disponible en la informacion | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | Hugging Face |

El modelo trimmed reduce un 61,01% los parametros respecto a su base, a costa de perder cobertura multilingue y quedarse solo en jemer. Frente a otros encoders multilingues como XLM-R o mBERT, no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del jemer puede degradarse significativamente, ya que se eliminaron tokens no frecuentes en jemer durante el trimming.
- No se han publicado benchmarks que verifiquen que el rendimiento en jemer sea equivalente al del modelo original, pese a la afirmacion del autor de que "deberia comportarse de forma similar".
- Al ser un encoder de fill-mask y feature-extraction, no es adecuado para generacion de texto libre ni para tareas que requieran razonamiento generativo.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de despliegues con secuencias largas.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base jhu-clsp/mmBERT-small, no disponible en la informacion proporcionada.
- El numero de descargas (30) y likes (0) es muy bajo, por lo que no hay evidencia comunitaria de validacion en produccion.
- Riesgo de sesgos y alucinacion no documentado; al ser un encoder, el riesgo de alucinacion es menor que en modelos generativos, pero los sesgos del corpus de entrenamiento pueden persistir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-khm-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888
