# FinText/Synthetic_FinText_Small_FLS

## Resumen

FinTextSmallsyn-FLS es un clasificador de frases para la deteccion de declaraciones prospectivas (*forward-looking statements*, FLS) en texto financiero en ingles. Lo desarrolla el equipo FinText y se construye afinando el modelo base FinText-Small-2023, un modelo de lenguaje financiero compacto basado en la arquitectura RoBERTa y preentrenado sobre texto del dominio financiero.

El modelo resuelve un problema clasico de analisis de texto financiero: distinguir si una frase contiene una declaracion prospectiva especifica, no especifica o si no es prospectiva en absoluto. La novedad principal es la supervision sintetica: en lugar de depender solo de anotaciones humanas escasas, se emplea un marco generate-tag-consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*, que genera frases sinteticas, las etiqueta y aplica consenso para construir un conjunto de entrenamiento equilibrado.

Es relevante porque ofrece una alternativa ligera (repo de 0,6 GB) y de dominio especifico para tareas de clasificacion financiera, con la particularidad de usar un backbone de 2023 para mitigar el sesgo de anticipacion (*look-ahead bias*) en estudios retrospectivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer, base FinText-Small-2023) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors / PyTorch (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone FinText-Small-2023, un modelo de lenguaje financiero compacto basado en RoBERTa y preentrenado sobre texto financiero. Sobre esa base se realiza un ajuste fino supervisado para una tarea de clasificacion de frases con tres clases: Non-specific FLS (etiqueta LABEL_0), Not FLS (LABEL_1) y Specific FLS (LABEL_2).

El entrenamiento utiliza supervision sintetica generada mediante el marco generate-tag-consensus del articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*. El conjunto de datos, FinText/Synthetic_FLS, es una muestra equilibrada de frases financieras sinteticas etiquetadas por consenso. La designacion de ano (2023) se refiere al backbone preentrenado, no a los datos de ajuste sintetico; FinText publica modelos preentrenados por ano (2007-2023) para reducir el sesgo de anticipacion. No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un clasificador encoder no son habituales).

## Capacidades

- Clasificacion de frases financieras en tres categorias de declaraciones prospectivas: especifica, no especifica y no prospectiva.
- Procesamiento de texto en ingles de dominio financiero.
- Salida de etiquetas y puntuaciones de confianza mediante el pipeline `text-classification` de `transformers`.
- Compatible con text-embeddings-inference y endpoints compatibles segun las etiquetas del repositorio.
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio).

## Casos de uso

- Deteccion de declaraciones prospectivas en informes anuales: el clasificador permite etiquetar frase a frase secciones de discusion y analisis (MD&A) para aislar afirmaciones sobre expectativas futuras, facilitando estudios de tono y orientacion temporal.
- Analisis de llamadas de resultados: se puede aplicar sobre transcripciones para separar afirmaciones especificas (con cifras o plazos) de afirmaciones vagas, util para medir la precision de las guias ofrecidas por la direccion.
- Investigacion academica en finanzas: al usar un backbone de 2023 con modelos por ano disponibles, permite construir series historicas sin sesgo de anticipacion en estudios de comportamiento corporativo.
- Filtrado previo en pipelines de extraccion de informacion: actua como primera etapa para decidir que frases pasan a un extractor de entidades o a un modelo generativo, reduciendo coste computacional.
- Monitorizacion de riesgo regulatorio: clasificar comunicaciones publicas para identificar declaraciones prospectivas sujetas a requisitos de advertencia (*safe harbor*) en mercados como el estadounidense.
- Enriquecimiento de datasets financieros: generar etiquetas a escala sobre grandes volumenes de texto para entrenar o evaluar otros modelos posteriores.
- Analisis de sentimiento condicionado: combinar la etiqueta FLS con analisis de sentimiento para distinguir optimismo sobre el futuro de descripcion del pasado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo encoder compacto con repo de 0,6 GB, la inferencia en precision completa o fp16 requiere aproximadamente 1-2 GB de VRAM; en cuantizacion de 8 bits o inferior puede bajar de 1 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer sin problemas dado su tamano reducido.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), text-embeddings-inference y endpoints compatibles; no se mencionan soportes especificos de vLLM, llama.cpp u Ollama (orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinTextSmallsyn-FLS | Clasificador FLS (RoBERTa financiero) | no disponible | no disponible | no disponible | Hugging Face (23 descargas) |
| FinText-Small-2023 | Backbone financiero preentrenado | no disponible | no disponible | no disponible | Hugging Face / FinText.ai |
| FinBERT | Clasificador de sentimiento financiero | ~110 M (RoBERTa-base) | 512 tokens tipico | no disponible en esta ficha | Hugging Face |
| Modelos generativos financieros (p. ej. variantes de LLM ajustadas) | Generativos | miles de millones | variable | variable | Hugging Face |

La comparativa se limita a caracteristicas generales; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue declarado.
- Es un clasificador de frases: no debe usarse para generacion, razonamiento ni tareas fuera de la clasificacion FLS.
- La supervision es sintetica; el rendimiento en texto real puede diferir del obtenido sobre frases generadas, y no se han publicado metricas que lo cuantifiquen.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas en frases ambiguas o con lenguaje figurado.
- La licencia no esta disponible en la informacion proporcionada; debe verificarse antes de cualquier uso comercial.
- El modelo usa el backbone de 2023; para analisis historicos debe seleccionarse el modelo del ano correspondiente para evitar sesgo de anticipacion.
- El numero de descargas (23) y likes (0) es bajo, lo que sugiere poca validacion comunitaria.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de anotacion por consenso (numero de anotadores, acuerdo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_FinText_Small_FLS
- Articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- Articulo *Re(Visiting) Large Language Models in Finance*: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4963618
- Sitio de FinText: https://fintext.ai/
- Dataset: FinText/Synthetic_FLS (referenciado en la model card)
