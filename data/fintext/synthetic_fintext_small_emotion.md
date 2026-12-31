# FinText/Synthetic_FinText_Small_Emotion

## Resumen

FinTextSmallsyn-Emotion es un clasificador de emociones a nivel de frase para texto financiero en inglés, desarrollado por FinText. Se construye mediante fine-tuning del modelo base FinText-Small-2023 (un modelo de lenguaje financiero compacto basado en arquitectura RoBERTa) sobre un conjunto de frases financieras sintéticas etiquetadas por consenso, cubriendo ocho categorías emocionales: ira, anticipación, asco, miedo, alegría, tristeza, sorpresa y confianza.

El modelo aborda el problema de la escasez de etiquetas en el análisis de texto financiero mediante un marco de supervisión sintética denominado generate-tag-consensus, descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*. La relevancia actual radica en que permite aplicar análisis emocional financiero sin requerir grandes volúmenes de datos etiquetados manualmente, lo que facilita su uso en investigación académica y en aplicaciones de análisis de sentimiento y riesgo en mercados financieros.

El diseño year-specific del backbone (modelos preentrenados por año, de 2007 a 2023) busca mitigar el sesgo de anticipación (look-ahead bias) en estudios financieros retrospectivos, una consideración metodológica importante en investigación cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, fine-tuning para clasificacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | PyTorch / transformers (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de FinText-Small-2023, un modelo de lenguaje financiero compacto basado en RoBERTa preentrenado sobre texto financiero, presentado en el trabajo *Re(Visiting) Large Language Models in Finance*. Sobre ese backbone se realiza un fine-tuning supervisado para clasificación de emociones a nivel de frase, con una cabeza de clasificación de ocho clases.

Los datos de entrenamiento provienen de FinText/Synthetic_Emotion y se generan mediante el marco generate-tag-consensus: se generan frases financieras sintéticas, se etiquetan y se aplica un mecanismo de consenso para obtener etiquetas fiables. La muestra de fine-tuning está balanceada entre las ocho categorías emocionales (Anger, Anticipation, Disgust, Fear, Joy, Sadness, Surprise, Trust). No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

La designación "2023" corresponde al año del backbone preentrenado, no a los datos de fine-tuning sintético; FinText ofrece modelos preentrenados por año (2007-2023) para reducir el sesgo de anticipación en análisis retrospectivos.

## Capacidades

- Clasificación de emociones a nivel de frase en texto financiero en inglés, con ocho categorías: Anger, Anticipation, Disgust, Fear, Joy, Sadness, Surprise y Trust.
- Predicción de una única etiqueta emocional por frase de entrada (tarea de clasificación multiclase).
- Integración directa con la librería `transformers` mediante el pipeline `text-classification`.
- Compatible con text-embeddings-inference y endpoints compatibles de Hugging Face.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de sentimiento en comunicados de resultados: clasificar frases de earnings calls o informes trimestrales para detectar emociones como miedo o anticipación en la comunicación de la dirección.
- Monitorización de riesgo reputacional: procesar noticias financieras y detectar frases con carga emocional negativa (ira, asco, miedo) que puedan indicar deterioro de la confianza del mercado.
- Investigación académica en finanzas conductuales: analizar grandes corpus históricos de texto financiero con modelos por año para evitar look-ahead bias en estudios de comportamiento del mercado.
- Señales para estrategias cuantitativas: incorporar la distribución emocional de noticias y filings como feature en modelos predictivos de volatilidad o retorno.
- Análisis de atención al cliente financiera: clasificar reclamaciones y comunicaciones de clientes para priorizar casos con emociones negativas intensas.
- Enriquecimiento de datasets financieros: etiquetar automáticamente corpus no anotados con categorías emocionales para construir conjuntos de datos supervisados adicionales.
- Filtrado de contenido en pipelines de compliance: detectar lenguaje emocionalmente cargado en comunicaciones internas o externas que requiera revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB, por lo que la inferencia en precisión completa o FP16 requiere aproximadamente 1-2 GB de VRAM, dependiendo de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline text-classification), text-embeddings-inference, endpoints compatibles de Hugging Face. No se menciona soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinTextSmallsyn-Emotion | no disponible (RoBERTa small) | no disponible | Clasificacion emocional financiera (8 clases) | no disponible | Hugging Face |
| FinText-Small-2023 | no disponible (RoBERTa small) | no disponible | Modelo de lenguaje financiero (backbone) | no disponible | Hugging Face / FinText.ai |
| FinBERT | ~110M (BERT-base) | 512 tokens | Sentimiento financiero (3 clases) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre datos sintéticos generados y etiquetados por consenso; el rendimiento en texto financiero real puede diferir del observado en el dominio sintético.
- Solo soporta inglés; no hay capacidades multilingües.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido; es necesario contactar con el autor antes de desplegarlo en producción.
- El backbone corresponde al año 2023; para análisis de periodos anteriores debe usarse el modelo FinText del año correspondiente para evitar sesgo de anticipación.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en frases ambiguas o con emociones mixtas.
- No se han publicado benchmarks que permitan evaluar su precisión frente a alternativas.
- El número de descargas (22) y likes (0) indica un modelo poco validado por la comunidad.
- La asignación de etiquetas depende del mapeo LABEL_0 a LABEL_7 documentado en la model card; es imprescindible respetar ese orden en la integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Small_Emotion
- Paper *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- Paper *Re(Visiting) Large Language Models in Finance*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- Sitio de FinText: https://fintext.ai/
- Dataset FinText/Synthetic_Emotion: https://huggingface.co/datasets/FinText/Synthetic_Emotion
- Modelo base FinText/FinText-Small-2023: https://huggingface.co/FinText/FinText-Small-2023
