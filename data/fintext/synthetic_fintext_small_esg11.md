# FinText/Synthetic_FinText_Small_ESG11

## Resumen

FinText/Synthetic_FinText_Small_ESG11 es un clasificador de texto financiero ajustado (fine-tuned) para la categorizacion fina de contenido ESG (ambiental, social y de gobernanza) en once clases. Lo desarrolla FinText y parte del modelo base FinText/FinText-Small-2023, un modelo de lenguaje financiero compacto basado en arquitectura RoBERTa y preentrenado sobre texto financiero. El ajuste se realiza sobre una muestra equilibrada de frases financieras sinteticas etiquetadas por consenso, generadas mediante el marco generate–tag–consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*.

El modelo resuelve un problema concreto: la escasez de etiquetas supervisadas para clasificacion ESG granular en texto financiero. En lugar de depender de anotacion humana masiva, utiliza supervision sintetica con etiquetado por consenso para cubrir once categorias ESG. Su relevancia actual radica en que permite analizar informes, noticias y comunicaciones corporativas con una taxonomia ESG detallada usando un backbone compacto (repo de 0,6 GB), lo que facilita el despliegue en entornos con recursos limitados.

La designacion de ano (2023) corresponde al backbone preentrenado, no a los datos sinteticos de ajuste. FinText publica modelos preentrenados por ano (2007–2023) para mitigar el sesgo de anticipacion (look-ahead bias) en aplicaciones de investigacion financiera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,6 GB, libreria transformers) |

## Arquitectura y entrenamiento

El modelo se inicializa desde FinText-Small-2023, un modelo de lenguaje financiero compacto basado en RoBERTa y preentrenado sobre texto financiero, segun el articulo *Re(Visiting) Large Language Models in Finance*. Sobre ese backbone se realiza un ajuste supervisado para clasificacion de texto en once categorias ESG.

El entrenamiento de ajuste utiliza una muestra equilibrada de frases financieras sinteticas etiquetadas por consenso, construidas mediante el marco generate–tag–consensus del articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*. El dataset asociado es FinText/Synthetic_ESG11. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de texto financiero en once categorias ESG: Climate Change, Corporate Behavior, Corporate Governance, Environmental Opportunities, Human Capital, Natural Capital, Non-ESG, Pollution and Waste, Product Liability, Social Opportunities y Stakeholder Opposition.
- Clasificacion de frases financieras individuales como entrada (pipeline text-classification).
- Deteccion de contenido no ESG mediante la clase Non-ESG.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo de clasificacion, no generativo).
- Capacidades multilingues: no; solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Analisis de informes corporativos: clasificar automaticamente frases de memorias de sostenibilidad e informes anuales en las once categorias ESG para construir inventarios tematicos por empresa y ejercicio.
- Monitorizacion de noticias financieras: etiquetar titulares y parrafos de prensa economica segun su tematica ESG, permitiendo filtrar eventos relevantes (por ejemplo, contaminacion o gobernanza corporativa) en flujos de noticias.
- Deteccion de riesgos ESG en carteras: procesar comunicaciones de emisores y clasificar menciones de Product Liability o Stakeholder Opposition como senales de riesgo reputacional.
- Construccion de datasets etiquetados: usar el modelo como etiquetador debil para ampliar corpus ESG en pipelines de investigacion, aprovechando su backbone financiero especializado.
- Filtrado de documentos no ESG: aplicar la clase Non-ESG para descartar contenido irrelevante antes de etapas de analisis mas costosas.
- Investigacion academica en finanzas: analizar la evolucion de tematicas ESG a lo largo del tiempo combinando el modelo con backbones FinText por ano para mitigar look-ahead bias.
- Clasificacion en entornos con recursos limitados: el tamano compacto del repo (0,6 GB) permite desplegar el clasificador en infraestructura modesta o en lotes sobre grandes volumenes de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,6 GB, por lo que la inferencia en precision completa o media deberia caber en GPUs consumer de gama media, aunque no se confirma el dato.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del repo, pero no se especifica.
- Opciones de despliegue: Hugging Face transformers (pipeline text-classification), text-embeddings-inference y endpoints compatibles segun los tags del modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio backbone FinText-Small-2023 es la alternativa natural para tareas financieras generales, mientras que este modelo anade la cabeza de clasificacion ESG de once clases. No se dispone de comparaciones cuantitativas con otros clasificadores ESG.

## Limitaciones y advertencias

- El modelo solo soporta ingles; el texto en otros idiomas no esta cubierto.
- Entrenado con supervision sintetica: las etiquetas provienen de un marco generate–tag–consensus, por lo que puede heredar sesgos y errores del proceso de generacion y etiquetado.
- Riesgo de alucinacion de etiquetas: al ser un clasificador, puede asignar categorias ESG de forma erronea en frases ambiguas o fuera de dominio.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificarlo antes de produccion.
- La designacion de ano (2023) se refiere al backbone preentrenado, no a los datos de ajuste; para analisis temporales hay que tener en cuenta el posible look-ahead bias.
- No se dispone de informacion sobre longitud maxima de contexto, calibracion de probabilidades ni rendimiento en dominios distintos al financiero.
- El modelo es de clasificacion, no generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Small_ESG11
- Dataset: https://huggingface.co/datasets/FinText/Synthetic_ESG11
- Modelo base: https://huggingface.co/FinText/FinText-Small-2023
- Paper *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- Paper *Re(Visiting) Large Language Models in Finance*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- Sitio de FinText: https://fintext.ai/
