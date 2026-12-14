# FinText/Synthetic_RoBERTa_Overconfidence

## Resumen

`FinText/Synthetic_RoBERTa_Overconfidence` es un clasificador de texto basado en RoBERTa, desarrollado por FinText, que identifica sobreconfianza directiva (managerial overconfidence) en frases del ambito financiero. El modelo parte de `FacebookAI/roberta-base` y se ha ajustado mediante fine-tuning supervisado sobre un conjunto sintetico y equilibrado de frases financieras etiquetadas por consenso, generadas con el marco generate–tag–consensus descrito en el articulo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026).

La tarea es de clasificacion binaria: dada una frase financiera, el modelo predice si refleja sobreconfianza directiva (`LABEL_1`) o no (`LABEL_0`). Su relevancia radica en que aborda un problema tipico del NLP financiero: la escasez de etiquetas reales para fenomenos psicologicos o conductuales de la direccion, sustituyendolas por supervision sintetica con etiquetado por consenso. El modelo es pequeno (hereda la arquitectura base de RoBERTa, ~125 millones de parametros) y esta orientado a inferencia rapida en pipelines de analisis de textos financieros en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) |
| Parametros totales | ~125 millones (heredados de `FacebookAI/roberta-base`; no se indica cifra exacta en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la de RoBERTa base es de 512 tokens, pero no se confirma explicitamente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | pesos de `transformers` (repo de 1,5 GB; no se detalla si safetensors o binarios) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en el encoder RoBERTa (`FacebookAI/roberta-base`), con una cabeza de clasificacion binaria anadida para la tarea de deteccion de sobreconfianza directiva. Se inicializa desde los pesos preentrenados de RoBERTa base y se somete a fine-tuning sobre una muestra especifica de la tarea, equilibrada entre las clases Non-overconfidence y Overconfidence.

La innovacion principal no esta en la arquitectura sino en el metodo de supervision: las etiquetas se obtienen mediante un marco de generate–tag–consensus que genera frases financieras sinteticas, las etiqueta y resuelve las etiquetas por consenso entre multiples anotadores o modelos. Este enfoque permite entrenar el clasificador sin depender de grandes volumenes de anotaciones humanas reales, que son escasas en este dominio. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en clasificadores encoder).

## Capacidades

- Clasificacion binaria de frases financieras en ingles: distingue sobreconfianza directiva (`LABEL_1`) de no sobreconfianza (`LABEL_0`).
- Analisis de texto financiero de dominio especifico, orientado a lenguaje corporativo y directivo.
- Inferencia ligera compatible con la libreria `transformers` mediante `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference y endpoints compatibles segun las etiquetas del repositorio.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es un modelo exclusivamente discriminativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de transcripciones de llamadas de resultados: procesar frases de directivos para cuantificar el grado de sobreconfianza en el discurso y correlacionarlo con metricas financieras posteriores.
- Screening de informes anuales y cartas a accionistas: detectar automaticamente pasajes que reflejen exceso de confianza en la comunicacion corporativa para estudios academicos o de riesgo.
- Investigacion en finanzas conductuales: construir variables de sobreconfianza directiva a escala sobre grandes corpus de texto financiero en ingles, sustituyendo anotacion manual costosa.
- Senales para modelos de riesgo o prediccion de rendimiento: incorporar la probabilidad de sobreconfianza como feature en pipelines de analisis cuantitativo.
- Monitorizacion de comunicacion corporativa en tiempo casi real: clasificar flujos de noticias o comunicados con un encoder pequeno y rapido, adecuado para volumen alto.
- Filtrado y priorizacion de documentos: prefiltrar grandes colecciones de textos financieros para seleccionar aquellos con mayor probabilidad de contener lenguaje de sobreconfianza antes de una revision humana.
- Analisis comparativo entre empresas o sectores: agregar predicciones por compania para comparar perfiles de sobreconfianza directiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de ~125 millones de parametros, cabe holgadamente en GPUs consumer; en precision FP32 rondaria ~0,5 GB de pesos, y en FP16 ~0,25 GB, mas overhead de activaciones segun longitud de secuencia (estimacion, no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para despliegue a gran escala, A100 o H100 aportan margen de throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para volumen moderado.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles; no se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_RoBERTa_Overconfidence | ~125 M | no disponible | Clasificacion de sobreconfianza financiera | no disponible | Hugging Face |
| FacebookAI/roberta-base | ~125 M | 512 tokens | Modelo base (preentrenamiento) | MIT (segun el modelo base) | Hugging Face |
| FinBERT (ProsusAI/finbert) | ~110 M | 512 tokens | Clasificacion de sentimiento financiero | Apache 2.0 (segun el modelo) | Hugging Face |

La comparativa se ofrece como referencia de categoria; no hay datos de rendimiento publicados para el modelo de FinText en la informacion disponible, por lo que no puede establecerse una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado sobre datos sinteticos etiquetados por consenso: el rendimiento en texto financiero real puede diferir del obtenido en el dominio sintetico.
- Solo ingles: no apto para textos financieros en castellano u otros idiomas.
- Clasificador binario de una tarea muy especifica; no debe usarse como modelo generativo ni para tareas fuera de la deteccion de sobreconfianza.
- Riesgo de falsos positivos y negativos en frases ambiguas o con lenguaje figurado; se recomienda validacion humana en decisiones criticas.
- Licencia no disponible: antes de uso comercial es imprescindible verificar los terminos en el repositorio o contactar con el autor.
- Sesgos potenciales derivados de los datos sinteticos y del modelo base RoBERTa (sesgos de genero, culturales y de dominio presentes en el corpus de preentrenamiento).
- Longitud de contexto no confirmada en la model card; asumir el limite de RoBERTa base (512 tokens) como cota prudente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_RoBERTa_Overconfidence
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Articulo de referencia: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
