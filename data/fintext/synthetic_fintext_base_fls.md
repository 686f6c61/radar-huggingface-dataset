# FinText/Synthetic_FinText_Base_FLS

## Resumen

FinText/Synthetic_FinText_Base_FLS (denominado FinTextBasesyn-FLS en la model card) es un clasificador de frases en texto financiero desarrollado por FinText, un grupo de investigacion vinculado a la Universidad de Manchester. Su tarea es la clasificacion a nivel de oracion de declaraciones prospectivas (forward-looking statements, FLS) en tres categorias: no especificas, no FLS y especificas.

El modelo parte del backbone FinText-Base-2023, un modelo de lenguaje de dominio financiero basado en RoBERTa y preentrenado sobre texto financiero, y se afina sobre un conjunto sintetico equilibrado de oraciones financieras etiquetadas por consenso. La supervision sintetica se construye mediante el marco generate-tag-consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*.

Su relevancia radica en dos aspectos: por un lado, aborda la escasez de etiquetas en analisis de texto financiero mediante datos sinteticos; por otro, la designacion de ano del backbone (2023) responde a la existencia de modelos preentrenados especificos por ano (2007-2023) para mitigar el sesgo de anticipacion (look-ahead bias) en estudios financieros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder), backbone FinText-Base-2023 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 1,5 GB, libreria transformers) |
| Tarea | Clasificacion de texto (3 clases) |
| Modelo base | FinText/FinText-Base-2023 |
| Dataset de ajuste | FinText/Synthetic_FLS |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura RoBERTa, es decir, un transformer encoder bidireccional preentrenado con objetivos de modelado de lenguaje enmascarado. El backbone FinText-Base-2023 fue preentrenado sobre texto financiero y procede del trabajo *Re(Visiting) Large Language Models in Finance* (Rahimikia, Zhang y Poon). FinText ofrece variantes anuales del backbone (2007-2023) para evitar que el modelo acceda a informacion posterior al periodo analizado en aplicaciones de investigacion financiera.

El ajuste fino se realizo sobre una muestra equilibrada y especifica de la tarea, compuesta por oraciones financieras sinteticas etiquetadas por consenso. El marco generate-tag-consensus genera oraciones sinteticas, las etiqueta y resuelve las etiquetas mediante consenso entre multiples anotadores o modelos. El resultado son tres etiquetas: LABEL_0 (Non-specific FLS), LABEL_1 (Not FLS) y LABEL_2 (Specific FLS). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Clasificacion de oraciones financieras en tres categorias de declaraciones prospectivas: no especificas, no FLS y especificas.
- Analisis de texto financiero en ingles a nivel de oracion.
- Inferencia mediante la libreria transformers (pipeline de text-classification).
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Deteccion de declaraciones prospectivas en informes anuales: el modelo clasifica cada oracion de un 10-K o informe anual para separar afirmaciones sobre el futuro de las descripciones historicas, facilitando estudios de divulgacion prospectiva.
- Analisis de llamadas de resultados: se procesan transcripciones de earnings calls oracion a oracion para cuantificar la proporcion de FLS especificas frente a no especificas, una metrica habitual en investigacion contable.
- Investigacion academica en finanzas: al usar el backbone de un ano concreto (2023), el modelo permite analizar textos historicos sin contaminacion por informacion futura, reduciendo el look-ahead bias.
- Construccion de datasets etiquetados: el modelo puede preetiquetar grandes volumenes de texto financiero para revision humana posterior, acelerando la creacion de corpus anotados.
- Monitorizacion regulatoria de comunicaciones: en entornos de cumplimiento, clasificar comunicaciones financieras para identificar afirmaciones prospectivas que requieran controles adicionales.
- Screening de noticias financieras: filtrar noticias y comunicados para extraer oraciones con pronosticos de resultados, guiando analisis posteriores de sentimiento o prevision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,5 GB, lo que sugiere que el modelo cabe en GPUs de consumo con memoria suficiente para pesos en precision completa o media.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es plausible su ejecucion en GPUs consumer como RTX 3090 o RTX 4090, aunque no hay datos oficiales.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se basa en RoBERTa y en el backbone FinText-Base-2023, pero no hay cifras que permitan una comparacion cuantitativa con alternativas como FinBERT u otros clasificadores financieros.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza rendimiento en otros idiomas.
- El ajuste fino se realizo sobre datos sinteticos etiquetados por consenso, lo que puede introducir sesgos derivados del proceso de generacion y etiquetado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en oraciones ambiguas o fuera de dominio.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- El modelo esta disenado para clasificacion a nivel de oracion; el rendimiento en documentos completos o contextos largos no esta documentado.
- La designacion de ano (2023) del backbone implica que el modelo puede no ser adecuado para analisis de periodos anteriores sin usar la variante anual correspondiente.
- No se han publicado resultados de benchmarks que permitan evaluar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Base_FLS
- Articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- Articulo *Re(Visiting) Large Language Models in Finance*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- Sitio de FinText: https://fintext.ai/
- Dataset de ajuste: FinText/Synthetic_FLS (en Hugging Face)
- Modelo base: FinText/FinText-Base-2023 (en Hugging Face)
