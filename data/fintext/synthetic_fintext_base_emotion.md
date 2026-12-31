# FinText/Synthetic_FinText_Base_Emotion

## Resumen

FinText/Synthetic_FinText_Base_Emotion es un clasificador de emociones a nivel de frase para texto financiero en ingles, desarrollado por el equipo FinText. Se inicializa a partir de FinText-Base-2023, un modelo de lenguaje financiero basado en RoBERTa preentrenado sobre texto del dominio financiero, y se afina sobre una muestra equilibrada de frases financieras sinteticas con etiquetado por consenso que cubren ocho categorias emocionales: Anger, Anticipation, Disgust, Fear, Joy, Sadness, Surprise y Trust.

El modelo resuelve un problema clasico de escasez de etiquetas en analisis de texto financiero: en lugar de depender de anotaciones humanas costosas, utiliza el marco generate-tag-consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*, que genera frases sinteticas, las etiqueta automaticamente y aplica consenso entre etiquetadores. El resultado es un clasificador de 8 clases que recibe una frase del dominio financiero y devuelve una categoria emocional.

Su relevancia practica radica en que permite analizar sentimiento y emocion en comunicados, noticias e informes financieros con un modelo ligero (repo de 1,5 GB, arquitectura RoBERTa base) y sin necesidad de datos etiquetados propios. La designacion 2023 del backbone permite alinearse con la version anual de FinText-Base para mitigar el sesgo de anticipacion (look-ahead bias) en estudios retrospectivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder), fine-tuned para clasificacion de texto |
| Parametros totales | no disponible (backbone RoBERTa base; repo de 1,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por el backbone RoBERTa; valor exacto no publicado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | pesos de transformers (repo de 1,5 GB); no se especifica GGUF ni safetensors de forma explicita |
| Pipeline | text-classification |
| Numero de clases | 8 (Anger, Anticipation, Disgust, Fear, Joy, Sadness, Surprise, Trust) |
| Modelo base | FinText/FinText-Base-2023 |
| Dataset de afinado | FinText/Synthetic_Emotion |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia RoBERTa, inicializado desde FinText-Base-2023, un modelo de lenguaje financiero preentrenado sobre texto del dominio financiero segun el articulo *Re(Visiting) Large Language Models in Finance*. Sobre ese backbone se aplica un ajuste fino supervisado para clasificacion de texto con 8 clases de emocion. No se dispone de datos publicados sobre el numero exacto de tokens de preentrenamiento, la composicion del corpus ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un encoder de clasificacion, no se espera un post-entrenamiento de preferencias.

La innovacion tecnica destacable esta en el procedimiento de supervision: el ajuste fino utiliza datos sinteticos generados y etiquetados mediante el marco generate-tag-consensus, con etiquetado por consenso entre multiples anotadores automaticos sobre frases financieras sinteticas. La muestra de afinado esta equilibrada entre las ocho categorias emocionales. El backbone tiene designacion anual (2023) para permitir estudios que controlen el look-ahead bias; FinText ofrece modelos preentrenados por ano desde 2007 hasta 2023, aunque esta ficha corresponde unicamente a la version 2023.

## Capacidades

- Clasificacion de emociones a nivel de frase en texto financiero en ingles, con 8 categorias: Anger, Anticipation, Disgust, Fear, Joy, Sadness, Surprise y Trust.
- Prediccion de una unica etiqueta por frase con puntuaciones de confianza asociadas (salida estandar del pipeline text-classification).
- Uso directo mediante la libreria transformers (pipeline de text-classification) y compatibilidad con text-embeddings-inference y endpoints compatibles.
- No es un modelo generativo: no produce texto, no hace razonamiento multi-paso, no soporta tool calling ni function calling.
- No dispone de modo de pensamiento (thinking mode), vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- Aplicable a frases financieras individuales; no esta disenado para documentos completos sin segmentacion previa.

## Casos de uso

- Analisis de sentimiento en noticias financieras: el modelo clasifica titulares y frases de noticias economicas en una de las ocho emociones, permitiendo construir series temporales de emocion por activo o sector y correlacionarlas con movimientos de mercado.
- Procesamiento de comunicados de resultados: se segmentan los comunicados en frases y se etiqueta cada una para detectar cambios de tono (por ejemplo, aumento de Fear o Sadness en el lenguaje de la direccion) entre trimestres.
- Monitorizacion de riesgo reputacional: en informes de analistas y transcripciones de llamadas de resultados, la deteccion de Anger, Fear o Disgust en frases concretas sirve como senal temprana de deterioro del sentimiento.
- Investigacion academica en finanzas: al usar el backbone FinText-Base-2023 con designacion anual, el modelo encaja en estudios retrospectivos que necesitan evitar look-ahead bias, clasificando texto historico con un backbone alineado temporalmente.
- Enriquecimiento de datasets para modelos posteriores: las etiquetas emocionales generadas pueden usarse como caracteristicas en modelos de prediccion de volatilidad, riesgo o rendimiento, o para filtrar y priorizar documentos en pipelines de analisis.
- Clasificacion por lotes en pipelines de ingestion: al ser un encoder ligero (repo de 1,5 GB), puede desplegarse en infraestructura modesta para etiquetar grandes volumenes de frases financieras de forma asincrona.
- Filtrado de alertas en sistemas de vigilancia de medios: se aplica a frases de articulos y se escalan solo aquellas con emociones negativas (Anger, Fear, Disgust, Sadness) para revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un backbone RoBERTa base con repo de 1,5 GB, la inferencia en precision completa requiere del orden de 1-2 GB de VRAM, y menos en cuantizacion o en CPU.
- GPU recomendadas: no se especifican; por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, asi como en A100 o H100 si se despliega en lote a gran escala.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM; el dato exacto no esta publicado.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference y endpoints compatibles, segun las etiquetas del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo se posiciona en la categoria de clasificadores de emocion para dominio financiero basados en RoBERTa, con la particularidad del backbone FinText-Base-2023 de designacion anual y la supervision sintetica por consenso. No se han identificado en la informacion disponible alternativas concretas con las que comparar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse sobre datos sinteticos generados y etiquetados automaticamente, los sesgos del generador y de los etiquetadores pueden propagarse al clasificador.
- Riesgo de alucinacion: al ser un clasificador y no un modelo generativo, no produce texto libre; el riesgo se traslada a errores de clasificacion (falsos positivos y negativos) en frases ambiguas o con emociones mixtas.
- Limitaciones de contexto e idioma: solo ingles y frases individuales; no se especifica la longitud maxima de contexto, y frases largas o documentos completos pueden requerir segmentacion previa.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- Caveat de produccion: el modelo se entrena con supervision sintetica; conviene validar su rendimiento en el dominio concreto de aplicacion antes de desplegarlo en produccion.
- La designacion 2023 corresponde al backbone preentrenado, no a los datos sinteticos de afinado; para estudios historicos debe verificarse la alineacion temporal con el periodo analizado.
- El modelo tiene un uso muy limitado en la comunidad (31 descargas, 0 likes en el momento de la consulta), lo que reduce la evidencia publica sobre su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Base_Emotion
- Dataset de afinado: https://huggingface.co/datasets/FinText/Synthetic_Emotion
- Modelo base: https://huggingface.co/FinText/FinText-Base-2023
- Articulo *Re(Visiting) Large Language Models in Finance*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- Articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- Sitio de FinText: https://fintext.ai/
