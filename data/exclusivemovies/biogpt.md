# ExclusiveMovies/biogpt

## Resumen

BioGPT es un modelo de lenguaje generativo de dominio biomédico desarrollado por Microsoft Research, presentado en el artículo "BioGPT: generative pre-trained transformer for biomedical text generation and mining" publicado en *Briefings in Bioinformatics* (2022). El modelo se preentrena sobre literatura biomédica a gran escala y está diseñado para tareas de generación y minería de texto en el ámbito de la salud, cubriendo el hueco que dejaban modelos discriminativos como BioBERT o PubMedBERT, que carecían de capacidad generativa.

La ficha que nos ocupa corresponde a la réplica `ExclusiveMovies/biogpt`, un repositorio de Hugging Face que redistribuye el modelo original de Microsoft bajo licencia MIT. El repositorio ocupa 1,6 GB y declara soporte únicamente para inglés. La arquitectura es un transformer causal (decoder-only) de la familia GPT adaptado al dominio biomédico, con un vocabulario específico construido sobre el corpus de PubMed.

Su relevancia radica en que demuestra que un modelo de dominio específico puede superar a modelos generalistas más grandes en tareas biomédicas concretas, como la extracción de relaciones (BC5CDR, KD-DTI, DDI) o la respuesta a preguntas sobre literatura científica (PubMedQA), donde alcanzó un 78,2 % de precisión en el momento de su publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) de la familia GPT |
| Parametros totales | no disponible (el repositorio ocupa 1,6 GB; no se detalla el número exacto de parámetros en la información proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan `max_length=1024` en generación, pero no se declara la ventana de contexto oficial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (compatible con `transformers`, clase `BioGptForCausalLM`) |

## Arquitectura y entrenamiento

BioGPT es un transformer causal de tipo decoder-only, inspirado en la arquitectura GPT, pero entrenado específicamente sobre literatura biomédica. A diferencia de los modelos BERT de dominio biomédico (BioBERT, PubMedBERT), que son encoder-only y están orientados a tareas discriminativas, BioGPT incorpora capacidad generativa autorregresiva. El modelo emplea un tokenizador propio (`BioGptTokenizer`) entrenado sobre el corpus biomédico, lo que permite representar de forma más eficiente terminología médica y científica.

El preentrenamiento se realizó sobre grandes volúmenes de literatura biomédica (el artículo cita PubMed como fuente principal), con un objetivo de modelado de lenguaje causal estándar. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron fases de ajuste fino con RLHF o DPO; estos datos no están disponibles en la información proporcionada. La innovación principal del trabajo es la combinación de un objetivo generativo con un dominio altamente especializado, lo que permite tanto generar descripciones fluidas de términos biomédicos como resolver tareas de extracción de relaciones y respuesta a preguntas.

## Capacidades

- Generación de texto en inglés de dominio biomédico (descripciones de términos, resúmenes de literatura, continuaciones de frases científicas).
- Razonamiento y respuesta a preguntas sobre literatura biomédica (PubMedQA).
- Extracción de relaciones biomédicas end-to-end (BC5CDR, KD-DTI, DDI).
- Generación autoregresiva con decodificación por búsqueda de haz (beam search) y muestreo.
- Soporte de extracción de características (features) mediante `BioGptForCausalLM` en PyTorch.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking mode).
- Capacidad multilingüe limitada al inglés según la metadata del repositorio.

## Casos de uso

- Generación de descripciones de términos biomédicos: el modelo puede completar frases como "COVID-19 is" con descripciones fluidas y coherentes, útil para enriquecer fichas de conceptos médicos en bases de conocimiento.
- Respuesta a preguntas sobre literatura científica: con un 78,2 % de precisión en PubMedQA, es adecuado para sistemas de QA sobre artículos de PubMed en inglés.
- Extracción de relaciones entre entidades biomédicas: los resultados en BC5CDR (44,98 % F1), KD-DTI (38,42 % F1) y DDI (40,76 % F1) lo hacen utilizable en pipelines de minería de interacciones fármaco-fármaco y fármaco-diana.
- Asistencia a la redacción científica: generación de continuaciones y resúmenes de pasajes biomédicos en inglés, aprovechando su vocabulario especializado.
- Preprocesamiento y anotación de corpus clínicos: como generador de candidatos para etiquetado de entidades y relaciones antes de revisión humana.
- Investigación en NLP biomédico: modelo base para ajuste fino en tareas downstream específicas del dominio (clasificación, extracción, generación).
- Prototipado de asistentes de búsqueda bibliográfica: combinado con un sistema de recuperación, puede generar respuestas contextualizadas sobre literatura médica en inglés.

## Benchmarks y rendimiento

Los resultados publicados en el artículo original (no en la model card de esta réplica) son los siguientes:

| Tarea | Metrica | Resultado |
|---|---|---|
| BC5CDR (relation extraction) | F1 | 44,98 % |
| KD-DTI (relation extraction) | F1 | 38,42 % |
| DDI end-to-end (relation extraction) | F1 | 40,76 % |
| PubMedQA | Accuracy | 78,2 % |

No se han publicado en la información disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) para esta réplica concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,6 GB en pesos PyTorch, por lo que la inferencia en fp32 requeriría aproximadamente el doble de esa cifra en VRAM (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es plausible su ejecución en GPU consumer de gama media-alta (por ejemplo, RTX 3090 o RTX 4090), pero no hay confirmación en la información proporcionada.
- Cabe en GPU consumer: no confirmado; el tamaño de 1,6 GB sugiere que sí, pero no se detalla.
- Opciones de despliegue: `transformers` (PyTorch) con `BioGptForCausalLM` y `BioGptTokenizer`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioGPT (esta réplica) | no disponible | no disponible | Generativo biomédico | MIT | Hugging Face (`ExclusiveMovies/biogpt`) |
| BioBERT | no disponible en la información | no disponible | Discriminativo biomédico | no disponible | no disponible |
| PubMedBERT | no disponible en la información | no disponible | Discriminativo biomédico | no disponible | no disponible |

BioGPT se diferencia de BioBERT y PubMedBERT en que estos son encoder-only y orientados a tareas discriminativas, mientras que BioGPT es decoder-only y generativo. No se dispone en la información proporcionada de datos comparativos de parámetros, contexto o rendimiento frente a esos modelos.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés; no se declara soporte para castellano ni otros idiomas.
- Es un modelo de dominio biomédico: su uso fuera de ese ámbito puede producir texto incoherente o poco fiable.
- Riesgo de alucinación en generación libre: como todo modelo generativo, puede producir afirmaciones médicas incorrectas; no debe usarse como fuente clínica sin validación humana.
- La réplica `ExclusiveMovies/biogpt` no cuenta con descargas ni likes y no está verificada por el autor original (Microsoft); se recomienda contrastar con el repositorio oficial `microsoft/biogpt`.
- La licencia MIT permite uso comercial, pero el modelo no está diseñado para aplicaciones clínicas ni de diagnóstico.
- No se documentan mecanismos de tool calling, agentes ni modo de razonamiento extendido.
- La longitud de contexto oficial no está declarada; los ejemplos de la model card usan `max_length=1024`, pero no debe asumirse como ventana máxima garantizada.
- No se dispone de información sobre sesgos específicos del modelo en la documentación proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/biogpt
- Repositorio oficial de Microsoft: https://huggingface.co/microsoft/biogpt
- Artículo original (Briefings in Bioinformatics): https://doi.org/10.1093/bib/bbac409
- PDF del artículo: https://academic.oup.com/bib/article-pdf/23/6/bbac409/47144271/bbac409.pdf
