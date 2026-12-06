# josephagossa/KenyaESG-RoBERTa-gov

## Resumen

KenyaESG-RoBERTa-gov es un clasificador binario de frases especializado en contenido de gobernanza (la "G" de ESG) dentro de informes corporativos de empresas cotizadas en la Nairobi Securities Exchange (NSE). Lo desarrolla Joseph Agossa y forma parte de una familia de tres clasificadores independientes por pilar (ambiental, social y gobernanza), todos ellos ajustados finamente desde `roberta-base` sobre el conjunto de datos KenyaESG. La versión v2, publicada en noviembre de 2026, reentrena el modelo con etiquetas revisadas y lo evalúa sobre un conjunto ampliado de 300 frases con etiqueta adjudicada.

El modelo resuelve un problema concreto de medición: cuantificar la intensidad de divulgación de gobernanza por empresa y año. La salida es una etiqueta binaria (1 si la frase aborda materias de gobernanza, 0 en caso contrario) con umbral 0,5 sobre la probabilidad de la clase 1; agregando la proporción de frases positivas en un informe se obtiene una puntuación de intensidad de divulgación. El alcance del pilar cubre composición del consejo, reuniones, comités y nombramientos, remuneración, auditoría y control interno, gestión de riesgos, cumplimiento normativo, derechos de los accionistas y juntas generales, ética y anticorrupción.

Es relevante ahora porque la divulgación ESG obligatoria en Kenia ha convertido la medición rigurosa de la comunicación corporativa en una necesidad para investigadores y analistas, y porque la propia model card documenta una corrección metodológica importante: la primera versión reportaba F1 0,916 sobre un banco de 100 frases extraído del mismo pool que los datos de entrenamiento, una cifra que sobreestimaba el rendimiento real. La v2 reporta F1 0,918 sobre 300 frases con etiqueta adjudicada, con la advertencia explícita de que esa cifra puede ser ligeramente favorable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base), clasificación de secuencias |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de RoBERTa); entrenamiento y uso con max_length 256 |
| Tipos de cuantizacion | no disponible (repo en safetensors fp32/fp16; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | en (inglés; algunas frases en suajili y frases con degradación OCR en los datos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder RoBERTa base con cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`), inicializado desde `FacebookAI/roberta-base` y ajustado finamente para clasificación binaria de frases. El entrenamiento usó 3.900 frases: 1.933 procedentes de informes keniatas (1.068 positivas / 865 negativas) y 1.967 procedentes de Schimanski et al. (2024) (526 / 1.441). El split fue 85/15 estratificado por etiqueta × fuente (3.315 / 585). Las etiquetas de las frases keniatas pasaron por un filtro de palabras clave, revisión del autor y relectura contra la guía de anotación KenyaESG v2; las de Schimanski et al. se mantuvieron tal como las publicaron sus autores.

Los hiperparámetros fueron: learning rate 2e-5, batch size 16, weight decay 0,01, hasta 4 épocas con early stopping (paciencia 2, mejor F1 de validación), max length 256, fp16 y semilla 42. El entrenamiento se ejecutó con Python 3.12.7, PyTorch 2.5.1 (CUDA 12.1), Transformers 4.48.1, Datasets 3.3.2 y scikit-learn 1.5.1 sobre una NVIDIA Quadro RTX 4000. La innovación metodológica de la v2 es la revisión de etiquetas: 124 etiquetas de entrenamiento cambiaron para este pilar y la evaluación pasó a un conjunto de 300 frases con etiqueta adjudicada por desacuerdo entre anotadores.

## Capacidades

- Clasificación binaria de frases: devuelve 1 si la frase trata materias de gobernanza y 0 en caso contrario, con umbral 0,5 sobre la probabilidad de la clase 1.
- Detección de contenido de gobernanza en dominios concretos: composición del consejo, reuniones, comités, nombramientos, remuneración, auditoría, control interno, gestión de riesgos, cumplimiento, derechos de los accionistas, juntas generales, ética y anticorrupción.
- Agregación a nivel de informe: la proporción de frases positivas produce una puntuación de intensidad de divulgación por empresa-año.
- Procesamiento por lotes de frases con tokenización estándar de transformers (`truncation`, `padding`, `max_length=256`).
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según las etiquetas del repositorio.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Medición de intensidad de divulgación de gobernanza: procesar los informes anuales de las empresas de la NSE frase a frase, agregar la proporción de positivos y construir un panel empresa-año para estudios académicos o análisis de reguladores.
- Investigación en finanzas y sostenibilidad: generar la variable dependiente de estudios sobre el coste del cumplimiento y las reacciones del mercado de capitales a la divulgación ESG obligatoria, como el working paper del propio autor.
- Filtrado y priorización de documentos: reducir el volumen de un corpus de informes corporativos a las frases con contenido de gobernanza antes de una revisión manual, aprovechando la precisión alta (0,952) para minimizar falsos positivos.
- Auditoría y seguimiento de cumplimiento: detectar qué empresas mencionan mecanismos de control interno, comités de auditoría o políticas anticorrupción, y en qué medida, para comparar prácticas entre emisores.
- Análisis de derechos de accionistas y gobierno corporativo: identificar menciones a juntas generales, derechos de voto y estructura del consejo en informes de empresas cotizadas keniatas.
- Construcción de datasets etiquetados: usar el modelo como preetiquetador sobre corpus nuevos del mismo dominio para acelerar la anotación humana, dado su sesgo conservador (recall más bajo que la precisión).
- Monitorización de cambios en la comunicación corporativa: aplicar el clasificador a informes de años sucesivos de la misma empresa para medir la evolución de la intensidad de divulgación de gobernanza.

## Benchmarks y rendimiento

Evaluación sobre 300 frases retenidas de informes de la NSE, etiquetadas por dos anotadores (A, B), con intervalos bootstrap del percentil 95 (10.000 remuestreos).

| Referencia | n | Precision | Recall | F1 [IC 95%] | TN / FP / FN / TP |
|---|---|---|---|---|---|
| Etiqueta adjudicada | 300 | 0,952 | 0,887 | 0,918 [0,882, 0,951] | 161 / 6 / 15 / 118 |
| A = B (acuerdo entre anotadores) | 287 | 0,951 | 0,784 | 0,859 [0,812, 0,901] | 133 / 6 / 32 / 116 |

Validación interna sobre 585 frases (acuerdo con las etiquetas de entrenamiento): F1 0,888 global, 0,969 en frases keniatas y 0,718 en frases de Schimanski et al. (2024). La model card advierte que la puntuación adjudicada puede ser ligeramente favorable porque las etiquetas de entrenamiento y las de evaluación se revisaron con la misma guía, y que la puntuación A = B no depende de la adjudicación. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en fp32: aproximadamente 0,5 GB de VRAM solo para los pesos (124,6 M de parámetros); con activaciones y tokenizador, menos de 1 GB en la práctica.
- Inferencia en fp16: aproximadamente 0,25 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA Quadro RTX 4000 (la usada en el entrenamiento) es más que suficiente. Para lotes grandes, A100 o H100 aportan throughput, no capacidad.
- Cabe en GPU consumer: sí, en cualquier modelo con 2 GB o más (GTX 1650, RTX 3060, RTX 4090, etc.), e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference, endpoints compatibles de Hugging Face, y exportación a ONNX o cuantización estándar para CPU.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un encoder de 124 M de parámetros, el coste por frase es bajo y el procesamiento por lotes escala bien.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KenyaESG-RoBERTa-gov (este) | 124,6 M | 512 tokens (uso a 256) | Clasificación binaria de gobernanza ESG en informes de la NSE | apache-2.0 | Hugging Face |
| KenyaESG-RoBERTa-env | no disponible | no disponible | Clasificación del pilar ambiental, misma familia y dataset | apache-2.0 | Hugging Face |
| KenyaESG-RoBERTa-soc | no disponible | no disponible | Clasificación del pilar social, misma familia y dataset | apache-2.0 | Hugging Face |
| roberta-base | 124,6 M | 512 tokens | Modelo base de propósito general (no clasificador ESG) | MIT | Hugging Face |

No se dispone de datos de rendimiento de los modelos env y soc en la información proporcionada, por lo que la comparación cuantitativa entre pilares no está disponible. La alternativa directa para la tarea son los modelos de la misma familia, que comparten procedimiento de entrenamiento y dataset pero cubren pilares distintos y no son intercambiables.

## Limitaciones y advertencias

- Mide la frecuencia con la que se menciona el pilar (intensidad de divulgación), no la calidad ni la credibilidad de lo divulgado.
- La precisión es alta (0,952) pero el recall es más bajo frente a las etiquetas propias de los anotadores (0,784 cuando ambos coinciden), por lo que el modelo es conservador y tiende a omitir frases positivas.
- El F1 de validación sobre frases de Schimanski et al. (2024) es solo 0,718, porque su definición de gobernanza es más estrecha que la guía KenyaESG.
- Entrenado con informes de la NSE predominantemente en inglés (algunas frases en suajili y frases con degradación OCR); la transferencia a otros mercados o idiomas no está probada.
- Los nombres de empresas y personas en los datos de entrenamiento están enmascarados como `[COMPANY]` y `[PERSON]`; para obtener los mejores resultados debe aplicarse el mismo enmascaramiento en inferencia.
- La puntuación de evaluación adjudicada puede ser ligeramente favorable porque las etiquetas de entrenamiento y evaluación se revisaron con la misma guía; la cifra A = B (F1 0,859) es la referencia independiente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es un clasificador de dominio muy específico y no debe emplearse como asesoramiento financiero o regulatorio sin validación humana.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto libre), pero sí existe riesgo de clasificación errónea en frases ambiguas o fuera del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josephagossa/KenyaESG-RoBERTa-gov
- Clasificador del pilar ambiental: https://huggingface.co/josephagossa/KenyaESG-RoBERTa-env
- Clasificador del pilar social: https://huggingface.co/josephagossa/KenyaESG-RoBERTa-soc
- Dataset KenyaESG en Hugging Face: https://huggingface.co/datasets/josephagossa/KenyaESG
- Dataset KenyaESG en Zenodo: https://doi.org/10.5281/zenodo.20608236
- DOI del dataset en Hugging Face: https://doi.org/10.57967/hf/9193
- DOI del modelo: https://doi.org/10.57967/hf/11593
- DOI de la primera versión del modelo: https://doi.org/10.57967/hf/9128
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Referencia metodológica: Schimanski, T., Reding, A., Reding, N., Bingler, J., Kraus, M., & Leippold, M. (2024). Bridging the gap in ESG measurement: Using NLP to quantify environmental, social, and governance communication. Finance Research Letters, 61, 104979.
- Working paper del autor: Agossa, J. (2026). Pricing the Cost of Compliance: Equity Reactions to Mandatory ESG Disclosure in Kenya. SSRN.
