# martaherce/vinoner-es

## Resumen

VinoNER-es es un modelo experimental de reconocimiento de entidades nombradas (NER) especializado en textos enológicos en español. Lo desarrolla martaherce en el marco de la asignatura de Aprendizaje Automático del Máster en Procesamiento del Lenguaje y Aplicaciones de la Inteligencia Artificial a la Lingüística de la Universidad de La Rioja. El modelo parte de ALBERT Tiny Spanish de dccuchile y se afina sobre un corpus sintético propio para extraer cinco categorías semánticas del dominio del vino: regiones vitivinícolas, variedades de uva, añadas, productores y descriptores aromáticos.

Se trata de un modelo de clasificación de tokens con 5.249.610 parámetros, etiquetado BIO de diez clases y vocabulario de 31.000 tokens. Su relevancia es acotada: no compite con modelos de propósito general, sino que ejemplifica el flujo de trabajo de anotación y fine-tuning aplicado a un dominio terminológico concreto, útil como referencia metodológica y como base para prototipos de extracción de información en el sector vitivinícola.

El proyecto surge de una motivación profesional de traducción especializada y emplea un corpus generado con asistencia de IA y revisión parcial de anotaciones, por lo que debe considerarse una prueba de concepto y no un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ALBERT (transformer encoder ligero con factorización de embeddings y compartición de capas) |
| Parametros totales | 5.249.610 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (español) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en ALBERT Tiny Spanish, un encoder transformer de la familia ALBERT que reduce el número de parámetros mediante factorización de embeddings y compartición de parámetros entre capas. Sobre esa base se aplica un fine-tuning de clasificación de tokens con una cabeza de diez etiquetas BIO: `O`, `B-REGION`, `I-REGION`, `B-UVA`, `I-UVA`, `B-ANADA`, `B-PRODUCTOR`, `I-PRODUCTOR`, `B-AROMA` e `I-AROMA`. Se prescinde de `I-ANADA` porque todas las añadas del corpus son años de un único token.

El entrenamiento utiliza el corpus sintético VinoNER Corpus ES, compuesto por 730 frases de entrenamiento y 135 de validación (865 en total), generadas a partir de 20 y 12 plantillas respectivamente, con 60 entidades distintas en entrenamiento y 32 en validación, sin frases duplicadas ni compartidas entre conjuntos. La distribución de etiquetas está fuertemente desbalanceada: `O` domina con 5.265 tokens en entrenamiento frente a, por ejemplo, 55 de `I-UVA`. La alineación de etiquetas sigue la metodología de Hugging Face: la etiqueta se asigna al primer subtoken de cada palabra y el resto recibe -100, excluyéndose de la pérdida y de las métricas. El tokenizador se carga directamente desde `tokenizer.json` mediante `PreTrainedTokenizerFast` para evitar incompatibilidades con AutoTokenizer. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Reconocimiento de entidades nombradas en español sobre cinco categorías del dominio enológico: región o denominación de origen, variedad de uva, añada, productor o bodega y descriptor aromático.
- Etiquetado a nivel de token con esquema BIO, incluyendo entidades multi-token (por ejemplo, "frutos del bosque" como `B-AROMA` + `I-AROMA` + `I-AROMA`).
- Extracción de información estructurada a partir de texto libre enológico.
- Manejo de frases sin entidades y de casos de ambigüedad contextual, como años de fundación de bodegas frente a añadas o referencias a alimentos en maridajes.
- Capacidad de generalización limitada a entidades y plantillas no vistas, según el diseño del split de validación.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Extracción terminológica para traductores especializados: el modelo identifica variedades de uva, regiones y productores en fichas de cata y notas de vendimia, alimentando glosarios y memorias de traducción de forma semiautomática.
- Catalogación de bodegas y añadas: procesar descripciones de producto para poblar bases de datos con campos estructurados (región, uva, añada, productor) a partir de texto no estructurado.
- Análisis de reseñas y notas de cata: detectar descriptores aromáticos y variedades mencionadas para construir perfiles sensoriales agregados por vino o región.
- Normalización de entidades en catálogos de e-commerce: mapear menciones libres de denominaciones de origen y variedades a vocabularios controlados.
- Prototipado rápido de pipelines NER de dominio: servir como base ligera (5,2 M de parámetros) para validar una arquitectura de extracción antes de invertir en anotación y modelos mayores.
- Material docente y de investigación: ejemplo reproducible de fine-tuning de clasificación de tokens con esquema BIO, alineación de subtokens y evaluación con precision, recall, F1 y accuracy.
- Filtrado y enriquecimiento de corpus: preetiquetar textos enológicos para acelerar la anotación humana en proyectos de mayor alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara métricas de precision, recall, F1 y accuracy, pero no incluye sus valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5,2 M de parámetros, aproximadamente 21 MB de pesos) y del orden de decenas de MB en fp16; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para volúmenes moderados. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer: sí, en todas las gamas, e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con pipeline de token-classification, ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte; también es compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por frase en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VinoNER-es | 5,2 M | no disponible | NER enológico (es) | no disponible | Hugging Face |
| dccuchile/albert-tiny-spanish | ~5,2 M (base) | no disponible | Modelo base en español | no disponible en esta ficha | Hugging Face |
| Modelos NER generales en español (p. ej. RoBERTa-BNE afinados) | 100-500 M típicamente | 512 típicamente | NER general (PER, LOC, ORG, MISC) | variable | Hugging Face |

La comparación directa con alternativas de NER general no es homogénea: VinoNER-es cubre categorías de dominio que los modelos generales no contemplan, pero carece de las clases estándar y de la cobertura léxica de modelos mayores. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Corpus sintético generado con asistencia de IA y revisión parcial: las combinaciones de productores, añadas y características son ficticias, y el modelo puede aprender patrones artificiales poco representativos de texto real.
- Tamaño de datos muy reducido (865 frases, 20 y 12 plantillas): riesgo alto de sobreajuste a las estructuras de plantilla y baja robustez ante estilos de escritura no vistos.
- Desbalance severo de etiquetas: clases como `I-UVA` (55 tokens en entrenamiento) o `B-ANADA` (250 en entrenamiento, 12 en validación) tienen soporte escaso, lo que compromete su fiabilidad.
- Riesgo de alucinación de entidades: al ser un modelo discriminativo de etiquetado, el error se manifiesta como falsos positivos de entidades, especialmente en años y nombres propios ambiguos.
- Cobertura limitada al español y al dominio enológico; no debe usarse fuera de ese ámbito sin reentrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con la autora antes de cualquier despliegue en producción.
- Modelo experimental de práctica académica: no hay garantías de mantenimiento, soporte ni evaluación independiente.
- Longitud de contexto no documentada: no se especifica la ventana máxima de tokens de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/martaherce/vinoner-es
- Corpus de entrenamiento: https://huggingface.co/datasets/martaherce/vinoner-corpus-es
- Modelo base: https://huggingface.co/dccuchile/albert-tiny-spanish
- Guía de clasificación de tokens de Hugging Face: https://huggingface.co/docs/transformers/tasks/token_classification
