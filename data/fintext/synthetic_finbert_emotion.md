# FinText/Synthetic_FinBERT_Emotion

## Resumen

FinText/Synthetic_FinBERT_Emotion es un clasificador de emociones financieras a nivel de frase desarrollado por FinText. Se obtiene mediante fine-tuning del encoder financiero `yiyanghkust/finbert-pretrain` (BERT de 12 capas con tamano oculto 768) sobre el conjunto sintetico FinText/Synthetic_Emotion, compuesto por 4.000 frases en ingles etiquetadas en ocho categorias de emocion (enfado, anticipacion, asco, miedo, alegria, tristeza, sorpresa y confianza).

El problema que aborda es la escasez de etiquetas humanas en analisis de texto financiero. Para sortearla, los autores aplican un procedimiento de generacion, etiquetado y consenso: uno de cuatro modelos de lenguaje (GPT-4 Turbo, Gemini 1.5 Pro, Claude 3 Sonnet y Mistral Large) genera la frase financiera y los otros tres la etiquetan de forma independiente, reteniendose solo las frases con unanimidad valida. El resultado es un corpus uniforme de 500 frases por clase.

Es relevante para investigadores que necesitan un clasificador ligero y desplegable localmente para analizar tono emocional en comunicados, transcripciones de resultados o informes financieros en ingles, asi como para estudiar la viabilidad de la supervision sintetica frente a anotacion humana. Al estar construido sobre un encoder BERT de 12 capas, su coste de inferencia es bajo y cabe en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), 12 capas, tamano oculto 768 |
| Parametros totales | no disponible (arquitectura BERT de 12 capas; tamano exacto no indicado en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (limitada por la configuracion de BERT; no se indica cifra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Pesos de transformers (repo de 1,3 GB); no se indica soporte explicito de GGUF |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT heredado de `yiyanghkust/finbert-pretrain`, un modelo preentrenado especificamente sobre texto financiero en ingles. Sobre esa base se realiza fine-tuning directo para clasificacion en ocho clases de emocion, sin cambios arquitectonicos mas alla de la cabeza de clasificacion.

El conjunto de fine-tuning es FinText/Synthetic_Emotion: 4.000 frases generadas y etiquetadas por consenso entre cuatro modelos de lenguaje (GPT-4 Turbo, Gemini 1.5 Pro, Claude 3 Sonnet y Mistral Large), con 500 frases por clase. El reparto estratificado usado por los autores es de 3.240 frases de entrenamiento, 360 de validacion y 400 para seleccion interna del modelo. Se empleo una tasa de aprendizaje de 2e-5, un tamano de lote de 32 y hasta cinco epocas; se ejecutaron diez semillas y se eligio el checkpoint mediante el conjunto de validacion y la seleccion interna. El checkpoint publicado corresponde a la epoca 4 (paso 408). El procedimiento de etiquetado por consenso exige unanimidad de los tres modelos etiquetadores sobre una etiqueta valida, lo que reduce el ruido de las anotaciones sinteticas.

## Capacidades

- Clasificacion de emocion dominante a nivel de frase en ocho categorias: enfado, anticipacion, asco, miedo, alegria, tristeza, sorpresa y confianza (IDs 0 a 7).
- Salida de una unica etiqueta con una puntuacion de confianza relativa.
- Procesamiento de texto financiero en ingles (comunicados, informes, transcripciones).
- Integracion sencilla con el pipeline de transformers (`pipeline("text-classification", ...)`).
- No dispone de clase neutral ni de emocion mixta.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Analisis de sentimiento y tono en comunicados financieros: clasificar frases de notas de prensa o "earnings calls" y detectar la emocion dominante (miedo, confianza, sorpresa) para construir series temporales de tono por compania o trimestre.
- Investigacion academica sobre supervision sintetica: el modelo sirve como referencia entrenada solo con datos sinteticos para comparar frente a clasificadores entrenados con anotacion humana.
- Monitorizacion de riesgo reputacional en ingles financiero: procesar informes y transcripciones para marcar frases con predominio de miedo o enfado que requieran revision humana.
- Punto de partida para un analisis de senales de mercado: agregar las etiquetas por documento y correlacionar la distribucion de emociones con eventos o variaciones de precio en estudios retrospectivos.
- Subclasificacion en pipelines de NLP financiero: como etapa previa a analisis mas profundos de entidades o extraccion de relaciones sobre subconjuntos filtrados por emocion.
- Benchmarking de modelos de emocion en dominios financieros: por su bajo coste, puede ejecutarse sobre gran volumen de frases para generar etiquetas de referencia y evaluar otros encoders o LLMs.
- Docencia y prototipado rapido: ejemplo reproducible de fine-tuning de BERT con datos sinteticos en un entorno financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; un BERT de 12 capas con tamano oculto 768 ocupa tipicamente unos cientos de MB en precision completa y menos en precision reducida, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible; al ser un encoder pequeno es plausible su ejecucion en CPU y en GPUs de consumo, pero la model card no detalla modelos recomendados.
- Cabe en GPU de consumo: no confirmado en la model card (repo de 1,3 GB).
- Opciones de despliegue: transformers (pipeline de text-classification); se menciona `text-embeddings-inference` y endpoints compatibles en las etiquetas del repositorio. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks en la informacion proporcionada que permitan comparar rendimiento frente a alternativas. La model card menciona que los autores publicaron 30 clasificadores en total ("All 30 classifiers", en FinText/models) sobre el mismo reparto de datos, por lo que la comparacion natural es con esos clasificadores (distintos encoders fine-tuneados sobre FinText/Synthetic_Emotion), pero no se aportan cifras concretas.

| Modelo | Parametros | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|
| FinText/Synthetic_FinBERT_Emotion | no disponible (base BERT 12 capas, oculto 768) | no disponible | no disponible | no disponible |
| Otros clasificadores FinText (30 modelos) | no disponible | no disponible | no disponible | no disponible |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No existe clase neutral ni de emocion mixta: cualquier frase sin emocion clara recibe igualmente una etiqueta, lo que puede generar falsos positivos de emocion en texto neutro.
- La puntuacion de confianza debe interpretarse como medida relativa; la propia model card advierte de que puede estar mal calibrada en fuentes nuevas.
- El resultado describe la forma de hablar del texto, no el estado emocional real del hablante.
- Los datos de entrenamiento son sinteticos y pueden no reflejar el vocabulario ni las frecuencias de clase de documentos reales; se recomienda validar el modelo sobre una muestra anotada por humanos del dominio y periodo de aplicacion.
- Solo ingles: no apta para textos en castellano ni otros idiomas.
- Licencia no disponible: debe verificarse antes de cualquier uso comercial.
- El modelo clasifica frases aisladas; no se recomienda asumir coherencia entre etiquetas de frases consecutivas de un mismo documento sin agregacion.
- Es un modelo de investigacion de bajo numero de descargas (24 en la fecha de consulta) y sin likes, por lo que no hay evidencia de adopcion amplia ni de auditorias independientes.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_FinBERT_Emotion
- Modelo base: https://huggingface.co/yiyanghkust/finbert-pretrain
- Dataset: https://huggingface.co/datasets/FinText/Synthetic_Emotion
- Articulo en arXiv: https://arxiv.org/abs/2612.48738
- Preprint en SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- ResearchGate: https://www.researchgate.net/publication/419862776_When_Labels_Are_Scarce_Synthetic_Supervision_for_Financial_Text_Analysis
- Pagina del proyecto: https://fintext.ai/?page_id=826
- Podcast: https://soundcloud.com/eghbal-rahimikia/when-labels-are-scarce
- Listado de los 30 clasificadores: https://huggingface.co/FinText/models?search=synthetic_
- Coleccion de datasets: https://huggingface.co/collections/FinText/synthetic-datasets
- Protocolo de fine-tuning (anexo del articulo): https://arxiv.org/html/2612.48738v1#A2
- Prompts de generacion y etiquetado: https://arxiv.org/html/2612.48738v1#A1a
