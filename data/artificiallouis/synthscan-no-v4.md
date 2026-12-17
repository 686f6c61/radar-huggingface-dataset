# artificiallouis/SYNTHSCAN-NO-v4

## Resumen

SYNTHSCAN-NO-v4 es un modelo de clasificación de texto desarrollado por artificiallouis, especializado en la detección de texto generado por inteligencia artificial en noruego (bokmål y nynorsk). Se trata de un fine-tuning del modelo base FacebookAI/xlm-roberta-large, un transformer encoder multilingüe de aproximadamente 560 millones de parámetros, adaptado específicamente a la tarea de discriminación entre texto humano y texto sintético en las dos variantes oficiales del noruego.

El modelo se enmarca en la línea de investigación SYNTHSCAN, orientada a la detección de contenido generado por IA en lenguas de bajos recursos. Su relevancia radica en cubrir un nicho poco atendido: la mayoría de detectores de texto sintético se centran en inglés, mientras que el noruego presenta particularidades morfológicas y dos estándares escritos que complican la generalización de modelos entrenados en otros idiomas.

Con un tamaño de repositorio de 0,2 GB, el modelo se distribuye en formato safetensors bajo una licencia de investigación (synthscan-research) y con acceso restringido que requiere aceptar condiciones en Hugging Face. No dispone de descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) |
| Parametros totales | ~560 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Noruego bokmål (nb), noruego nynorsk (nn) |
| Licencia | synthscan-research (licencia de investigación, "other") |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un transformer encoder de 24 capas con 560 millones de parámetros, preentrenado con enmascaramiento de tokens sobre 100 idiomas. La arquitectura resultante es de tipo encoder-only, orientada a clasificación de secuencias, no a generación de texto. La model card también referencia intfloat/multilingual-e5-large como modelo base adicional, lo que sugiere que el pipeline de entrenamiento pudo emplear representaciones o inicializaciones derivadas de ese modelo de embeddings multilingüe.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de ajuste como DPO o RLHF. Dado que la tarea es de clasificación binaria o multiclase (texto humano frente a texto sintético), es probable que el entrenamiento consista en fine-tuning supervisado sobre un corpus etiquetado de textos en noruego, aunque este extremo no está confirmado en la información proporcionada.

## Capacidades

- Clasificación de texto para detección de contenido generado por IA en noruego.
- Discriminación entre texto humano y texto sintético en las variantes bokmål y nynorsk.
- Procesamiento de texto multilingüe heredado del encoder XLM-RoBERTa, aunque su uso previsto se restringe al noruego.
- Integración en pipelines de Hugging Face mediante la tarea text-classification.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso, al ser un modelo encoder-only.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de contenido en plataformas educativas: el modelo puede clasificar redacciones y trabajos académicos en noruego para señalar posibles casos de texto generado por IA, aprovechando su especialización en las dos variantes escritas del idioma.
- Verificación editorial en medios noruegos: permite filtrar artículos o contribuciones externas antes de su publicación, marcando textos sospechosos de haber sido generados automáticamente.
- Detección de spam y reseñas falsas: en comercios electrónicos y plataformas de opinión noruegas, el clasificador puede integrarse en un pipeline de moderación para priorizar revisiones manuales de contenido sospechoso.
- Investigación académica en detección de IA: sirve como línea base para estudios comparativos sobre detectores en lenguas de bajos recursos, dado su enfoque específico en noruego.
- Filtrado de datasets para entrenamiento: los equipos que construyen corpus noruegos pueden emplear el modelo para eliminar muestras sintéticas y mejorar la calidad de los datos de entrenamiento.
- Auditoría de contenidos en administración pública: organismos que publican documentos en bokmål y nynorsk pueden usar el clasificador para revisar material recibido y detectar posible generación automática.
- Análisis forense de texto en entornos periodísticos: como primera capa de triaje en investigaciones sobre desinformación, señalando documentos que requieran revisión humana adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (560 millones de parámetros), alrededor de 560 MB en fp16 y unos 300 MB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe con holgura en tarjetas consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI), ONNX Runtime, y servidores de inferencia compatibles con modelos de clasificación. vLLM y llama.cpp no son aplicables al tratarse de un encoder de clasificación en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en un encoder de este tamaño se esperan latencias de decenas de milisegundos por lote en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SYNTHSCAN-NO-v4 | ~560 M | No disponible | Detección de texto IA en noruego | synthscan-research | Gated en Hugging Face |
| XLM-RoBERTa large (base) | ~560 M | 512 tokens | Clasificación multilingüe general | MIT | Público |
| mDeBERTa-v3-base | ~278 M | 512 tokens | Clasificación multilingüe | MIT | Público |
| Detectores de texto IA en inglés (p. ej. RoBERTa-base fine-tuned) | ~125 M | 512 tokens | Detección de texto IA en inglés | Variable | Público |

El modelo se distingue de los encoders multilingües genéricos por su especialización en detección de texto sintético en noruego, un nicho que los modelos generalistas no cubren. Frente a los detectores centrados en inglés, ofrece cobertura de dos variantes lingüísticas del noruego, aunque con acceso restringido y licencia de investigación.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre un corpus noruego concreto, puede presentar sesgos hacia los estilos y dominios de ese dataset.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente con textos híbridos o editados manualmente.
- Limitaciones de contexto o idioma: el modelo está restringido a noruego (bokmål y nynorsk); su rendimiento fuera de esos idiomas no está garantizado. La longitud máxima de contexto no está documentada.
- Restricciones de licencia: la licencia synthscan-research es de tipo "other" y orientada a investigación; el uso comercial requiere revisar las condiciones específicas y, previsiblemente, obtener autorización.
- Acceso restringido: el modelo es gated en Hugging Face y exige aceptar condiciones antes de la descarga, lo que complica su integración automatizada en pipelines de producción.
- Caveat para producción: no se han publicado benchmarks ni métricas de evaluación, por lo que no es posible validar su precisión antes de desplegarlo; se recomienda evaluarlo sobre un conjunto propio antes de usarlo en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v4
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo base multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large
