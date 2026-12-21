# abhishek-1-gglacc/exante-v2-artifacts

## Resumen

ExAnte v2 artifacts es un paquete de artefactos publicados en Hugging Face por el usuario abhishek-1-gglacc que contiene los modelos, el indice de busqueda y las salidas de evaluacion empleados por el Space ExAnte, un proyecto academico de prediccion de resultados judiciales en el Tribunal Supremo de la India. No es un unico modelo generativo, sino un conjunto de clasificadores basados en InLegalBERT (law-ai/InLegalBERT) acompanados de un indice de recuperacion de casos similares y de lineas base clasicas.

El paquete incluye dos variantes de InLegalBERT ajustadas: una para sentencias completas (chunking de la parte inicial mas los tres ultimos fragmentos de 510 tokens con attention pooling, en fp16) y otra entrenada solo con los hechos del caso (FIRAC-APPEALS y NyayaFacts). Ademas incorpora BAAI/bge-small-en-v1.5 para busqueda de casos similares, una matriz BM25, huellas de pasajes, lineas base TF-IDF con regresion logistica, un corpus de 46.578 sentencias y las metricas de evaluacion.

Su relevancia es acotada pero concreta: es uno de los pocos paquetes abiertos que documenta de forma reproducible un pipeline completo de prediccion de decisiones judiciales en el ambito del Tribunal Supremo indio, con resultados de test y evaluacion en subconjuntos limpios para detectar fuga de datos. El proyecto es academico y no constituye asesoramiento juridico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (InLegalBERT) con chunking y attention pooling; BGE-small-en-v1.5 para embeddings de recuperacion |
| Parametros totales | No disponible (repo de 0,8 GB; InLegalBERT base es un modelo tipo BERT base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 510 tokens por fragmento; el modelo de sentencia completa procesa la apertura mas los tres ultimos fragmentos de 510 tokens |
| Tipos de cuantizacion | fp16 (los modelos se distribuyen en fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors y joblib (lineas base scikit-learn 1.6.1) |

## Arquitectura y entrenamiento

El componente principal es un ajuste de law-ai/InLegalBERT, un encoder tipo BERT preentrenado en textos legales indios. Para sentencias completas, el pipeline trocea el documento en fragmentos de 510 tokens, toma el fragmento inicial y los tres ultimos, y combina sus representaciones mediante attention pooling antes de la cabeza de clasificacion. La variante de hechos se ajusta unicamente sobre la seccion de hechos del caso.

Los datos de ajuste proceden de PredEx y L-NLProc (Nigam et al., Findings of ACL 2024), NyayaFacts/TathyaNyaya y FIRAC-APPEALS (mborcin/firac-appeals, Borcin y Jose, NLLP 2026). El paquete incluye un corpus de 46.578 sentencias, leyes citadas y una auditoria de datos. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO (no aplica a un clasificador encoder). La recuperacion de casos similares combina embeddings de BAAI/bge-small-en-v1.5 con una matriz BM25 y huellas de pasajes.

## Capacidades

- Prediccion de resultados judiciales (clasificacion) a partir de sentencias completas del Tribunal Supremo de la India.
- Prediccion a partir de los hechos del caso, sin necesidad de la sentencia completa.
- Recuperacion de casos similares mediante embeddings densos (BGE-small) y coincidencia lexica (BM25).
- Indexacion y busqueda de pasajes con huellas de fragmentos.
- Lineas base clasicas TF-IDF mas regresion logistica para comparacion.
- Evaluacion reproducible con metricas y predicciones de test incluidas.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, vision ni audio.
- Soporte multilingue: solo ingles.

## Casos de uso

- Analisis academico de prediccion judicial: el modelo permite reproducir experimentos sobre PredEx y FIRAC-APPEALS con las metricas y predicciones incluidas en `eval/`, facilitando comparaciones entre variantes.
- Busqueda de precedentes similares: el indice combinado de embeddings BGE-small y BM25 permite recuperar sentencias del corpus de 46.578 casos a partir de una consulta o de un caso nuevo.
- Clasificacion de casos a partir de los hechos: la variante `models/facts` permite estimar el resultado probable cuando solo se dispone del relato factico, util en entornos de investigacion juridica.
- Auditoria de modelos legales: la inclusion de un subconjunto limpio sin copia en el entrenamiento de v1 permite medir fuga de datos y sobreajuste en pipelines de NLP juridico.
- Docencia y formacion en legal tech: el paquete sirve como ejemplo completo de pipeline (datos, modelos, indice, lineas base y evaluacion) para cursos de procesamiento de lenguaje juridico.
- Investigacion sobre sesgos y calidad de datos: el corpus y la auditoria de datos permiten estudiar la cobertura y representatividad de las sentencias del Tribunal Supremo indio.
- Integracion en el Space ExAnte: los artefactos alimentan directamente la demo publica del proyecto para consultas interactivas sobre casos.

## Benchmarks y rendimiento

| Modelo / tarea | Metrica | Resultado | Referencia |
|---|---|---|---|
| Sentencia completa en PredEx test | Macro F1 | 0,783 | v1: 0,762 (McNemar p = 0,005) |
| Sentencia completa en subconjunto limpio (sin copia en v1) | Macro F1 | 0,782 | v1: 0,760 |
| Solo hechos en FIRAC-APPEALS (2024-07 a 2026) | Macro F1 | 0,717 | TF-IDF: 0,615; clase mayoritaria: 0,428 |
| Solo hechos en NyayaFacts (hechos expertos) | Macro F1 | 0,595 | TF-IDF: 0,612 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder tipo BERT base en fp16, el modelo ocupa del orden de cientos de MB; el repo completo pesa 0,8 GB (incluye indice, corpus y lineas base).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia; para procesar lotes grandes se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en GPUs como RTX 3060, RTX 4060 o superiores; tambien puede ejecutarse en CPU para inferencia puntual.
- Opciones de despliegue: inferencia directa con PyTorch/Transformers; el indice de recuperacion y las lineas base requieren scikit-learn 1.6.1 y las dependencias del Space; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un encoder de clasificacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExAnte v2 artifacts (InLegalBERT ajustado) | Clasificador encoder legal (India) | 510 tokens por fragmento, 4 fragmentos por sentencia | Macro F1 0,783 en PredEx; 0,717 en FIRAC-APPEALS | CC-BY-4.0 | Hugging Face (repo abhishek-1-gglacc/exante-v2-artifacts) |
| law-ai/InLegalBERT | Encoder legal preentrenado (India) | 512 tokens | No disponible (modelo base) | MIT | Hugging Face |
| TF-IDF + regresion logistica (linea base incluida) | Clasificador clasico | Bolsa de palabras | Macro F1 0,615 en FIRAC-APPEALS; 0,612 en NyayaFacts | No disponible | Incluido en el repo |
| BAAI/bge-small-en-v1.5 | Modelo de embeddings para recuperacion | No disponible | No disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Proyecto academico: el propio autor indica que no constituye asesoramiento juridico; no debe usarse para decisiones legales reales.
- Solo ingles y solo jurisdiccion india (Tribunal Supremo); no es transferible sin reentrenamiento a otros paises o idiomas.
- Contexto limitado a 510 tokens por fragmento; el modelo de sentencia completa solo ve la apertura y los tres ultimos fragmentos, por lo que puede perder informacion del cuerpo intermedio.
- Riesgo de fuga de datos: el propio autor documenta un subconjunto limpio porque v1 tenia copias en entrenamiento; conviene usar siempre la evaluacion limpia.
- Rendimiento moderado en hechos expertos de NyayaFacts (0,595, por debajo de TF-IDF con 0,612), lo que sugiere que la variante de hechos no siempre supera a lineas base clasicas.
- Sesgos potenciales derivados de la distribucion del corpus de 46.578 sentencias, no auditados en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero los datos de origen tienen licencias propias (PredEx y NyayaFacts Apache-2.0; FIRAC-APPEALS CC-BY-4.0; InLegalBERT y BGE-small MIT) que deben respetarse.
- El repo no documenta parametros exactos, ni latencias, ni cuantizaciones alternativas; el pipeline (joblib, scikit-learn 1.6.1) anade dependencias fragiles para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abhishek-1-gglacc/exante-v2-artifacts
- Space ExAnte: https://huggingface.co/spaces/abhishek-1-gglacc/exante
- Modelo base InLegalBERT: https://huggingface.co/law-ai/InLegalBERT
- Modelo de embeddings BGE-small: https://huggingface.co/BAAI/bge-small-en-v1.5
- Dataset FIRAC-APPEALS: https://huggingface.co/datasets/mborcin/firac-appeals
- PredEx / L-NLProc (Nigam et al., Findings of ACL 2024): no disponible como enlace directo en la informacion proporcionada
- NyayaFacts / TathyaNyaya (L-NLProc): no disponible como enlace directo en la informacion proporcionada
