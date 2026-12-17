# artificiallouis/SYNTHSCAN-NO-v1

## Resumen

SYNTHSCAN-NO-v1 es un modelo de clasificación de texto desarrollado por artificiallouis, especializado en la detección de texto generado por inteligencia artificial. Está construido como un fine-tuning del modelo base FacebookAI/xlm-roberta-base, una arquitectura transformer encoder multilingüe de aproximadamente 278 millones de parámetros. El modelo se distribuye bajo el identificador artificiallouis/SYNTHSCAN-NO-v1 y está orientado a tareas de investigación en detección de texto sintético.

El modelo se enmarca dentro de la categoría de clasificadores binarios o multietiqueta para distinguir contenido humano de contenido generado por máquinas, un problema de creciente relevancia a medida que los modelos generativos de lenguaje se masifican. Su pipeline declarado es text-classification y su acceso está restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de la descarga. El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato safetensors con pesos PyTorch.

La relevancia actual del modelo radica en la necesidad de herramientas de detección robustas para plataformas educativas, medios de comunicación y sistemas de moderación de contenido. Sin embargo, la información pública disponible es muy limitada: no se han publicado métricas de rendimiento, detalles del dataset de entrenamiento ni documentación técnica extensa en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de FacebookAI/xlm-roberta-base) |
| Parametros totales | No disponible (el modelo base XLM-RoBERTa-base tiene aproximadamente 278 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base XLM-RoBERTa-base soporta 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Noruego bokmål (nb) y noruego nynorsk (nn) |
| Licencia | synthscan-research (licencia personalizada "other") |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa-base, un transformer encoder entrenado originalmente por Facebook AI con 100 idiomas y aproximadamente 278 millones de parámetros. XLM-RoBERTa utiliza atención bidireccional y está diseñado para tareas de comprensión del lenguaje, lo que lo hace adecuado para clasificación de texto. Sobre esta base, artificiallouis ha aplicado un proceso de fine-tuning específico para la tarea de detección de texto generado por IA, orientado a los idiomas noruegos (bokmål y nynorsk).

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas como RLHF o DPO, ni innovaciones técnicas específicas del fine-tuning. Tampoco se documentan detalles sobre el proceso de anotación, el equilibrio de clases del dataset o si se emplearon técnicas de aumento de datos. La ausencia de esta información limita la evaluación rigurosa de la calidad y generalización del modelo.

## Capacidades

- Clasificación de texto para detectar contenido generado por IA en noruego bokmål y nynorsk.
- Tarea de text-classification según el pipeline declarado en Hugging Face.
- Soporte multilingüe limitado a los dos estándares escritos del noruego (nb y nn), heredado parcialmente del modelo base XLM-RoBERTa.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, dado que es un modelo encoder de clasificación y no un modelo generativo.
- No se documentan capacidades de visión, audio ni modos de razonamiento extendido (thinking mode).
- No se documenta capacidad de generación de texto, código o matemáticas, al no ser un modelo causal de lenguaje.

## Casos de uso

- Moderación de contenido en plataformas noruegas: el modelo puede clasificar publicaciones y comentarios en bokmål y nynorsk para señalar posible texto generado por IA, ayudando a equipos de confianza y seguridad a priorizar revisiones manuales.
- Detección de ensayos generados por IA en entornos educativos noruegos: instituciones académicas podrían integrar el clasificador en flujos de revisión para marcar trabajos sospechosos antes de la evaluación humana.
- Verificación de contenido en medios de comunicación: redacciones noruegas podrían usar el modelo para filtrar artículos o comunicados de prensa sospechosos de haber sido generados automáticamente.
- Investigación académica en detección de texto sintético: el modelo sirve como baseline para estudios comparativos sobre detección de IA en lenguas de bajos recursos como el noruego.
- Filtrado de datasets para entrenamiento: equipos que construyen corpus noruegos pueden emplear el clasificador para depurar conjuntos de datos y reducir la contaminación con texto generado.
- Sistemas de auditoría de contenido en foros y comunidades online: el modelo puede integrarse en pipelines de moderación para clasificar mensajes en tiempo casi real y generar alertas cuando se detecte texto sintético.
- Análisis de integridad en plataformas de reseñas: comercios electrónicos noruegos podrían usar el clasificador para detectar reseñas generadas automáticamente y proteger la fiabilidad de sus valoraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo basado en XLM-RoBERTa-base (aproximadamente 278 M de parámetros), se estima un consumo de entre 1 y 2 GB en precisión FP32 y menos de 1 GB en FP16 o cuantización de 8 bits. Esta estimación es orientativa, ya que no se han publicado mediciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para inferencia. Para despliegues de alto throughput se podrían usar A100 o H100, aunque el modelo es pequeño y no las requiere.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para cargas bajas.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors, puede servirse con Hugging Face Transformers, Text Embeddings Inference (TEI) o convertirse a ONNX para inferencia optimizada. No se documenta compatibilidad con llama.cpp ni Ollama, al no ser un modelo GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un encoder de este tamaño, se esperan latencias de decenas de milisegundos por lote en GPU consumer, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| artificiallouis/SYNTHSCAN-NO-v1 | No disponible (base ~278 M) | No disponible (base 512) | nb, nn | synthscan-research | Gated en Hugging Face |
| FacebookAI/xlm-roberta-base | ~278 M | 512 | 100 idiomas | MIT | Pública |
| Modelos de detección de IA multilingües (p. ej. basados en RoBERTa) | Variable | Variable | Variable | Variable | Variable |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas específicas de detección de texto generado por IA en noruego. El modelo base XLM-RoBERTa es la referencia arquitectónica más directa, pero no es un detector de IA por sí mismo. No se han identificado en la información proporcionada otros clasificadores comparables especializados en noruego.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al entrenarse sobre datos noruegos y heredar sesgos de XLM-RoBERTa, es probable que presente sesgos lingüísticos y culturales propios del corpus de entrenamiento.
- Riesgo de alucinación: no aplica directamente al ser un clasificador, pero existe riesgo de falsos positivos y falsos negativos en la detección, especialmente en textos híbridos o editados.
- Limitaciones de contexto o idioma: el modelo está orientado a noruego bokmål y nynorsk; su rendimiento fuera de estos idiomas no está documentado y probablemente sea deficiente.
- Restricciones de licencia: la licencia "synthscan-research" es personalizada y el acceso está restringido (gated), por lo que el uso comercial puede estar limitado o requerir autorización explícita. Es imprescindible revisar los términos antes de cualquier despliegue en producción.
- Caveats para producción: no se han publicado métricas de precisión, recall ni F1, lo que impide validar el rendimiento real. La ausencia de documentación sobre el dataset de entrenamiento dificulta evaluar la robustez frente a modelos generativos recientes. Además, el acceso gated añade fricción a la integración automatizada en pipelines.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v1
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
