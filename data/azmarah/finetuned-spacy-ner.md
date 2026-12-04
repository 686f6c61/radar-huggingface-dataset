# Azmarah/finetuned-spacy-ner

## Resumen

`Azmarah/finetuned-spacy-ner` es un modelo de reconocimiento de entidades nombradas (NER) basado en spaCy, ajustado por el autor Azmarah en el contexto del proyecto de investigacion BrandPulseAI (SLIIT, 2025). Su proposito es identificar entidades y palabras clave relacionadas con el sector bancario en textos en ingles, concretamente en opiniones de clientes (customer feedback). Forma parte de un pipeline hibrido de extraccion de palabras clave descrito en un articulo aceptado en ICCCNT 2025.

El modelo se distribuye como componente de spaCy (pipeline `token-classification`) y esta etiquetado para las tareas de named-entity-recognition y keyword-extraction dentro del dominio financiero. El autor lo describe explicitamente como un prototipo de investigacion, no destinado a uso en produccion, entrenado sobre un conjunto de datos pequeno y especifico del dominio.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin especificaciones tecnicas publicadas en la model card. Resulta util como referencia para quien replique el pipeline del paper, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | spaCy (pipeline de token-classification; componente NER) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB, empaquetado como pipeline spaCy) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que es un modelo spaCy ajustado para NER. spaCy emplea tipicamente una red neuronal de tipo CNN o transformer (segun la configuracion del pipeline base) sobre la que se anade un componente de clasificacion de tokens; el autor no especifica cual de estas variantes se uso ni el modelo base de partida.

Respecto al entrenamiento, la informacion disponible es minima: se menciona que el ajuste se realizo sobre un conjunto de datos pequeno y especifico del dominio bancario, compuesto por opiniones de clientes en ingles. No se indican el numero de tokens, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. Los detalles completos de entrenamiento y resultados se remiten al paper (arXiv:2504.10679), que no forma parte de la informacion proporcionada.

## Capacidades

- Reconocimiento de entidades nombradas en ingles orientado al dominio bancario y financiero.
- Extraccion de palabras clave a partir de opiniones de clientes, como componente de un pipeline hibrido.
- Clasificacion a nivel de token mediante el componente NER de spaCy.
- Integracion con el ecosistema spaCy (carga como pipeline, procesamiento por lotes).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta soporte multilingue: solo ingles.

## Casos de uso

- Extraccion de entidades bancarias en encuestas de satisfaccion: el modelo puede etiquetar menciones a productos, servicios o terminos financieros en respuestas de clientes en ingles, alimentando un analisis posterior de aspectos.
- Analisis de opiniones de clientes en banca: sirve como primer paso de un pipeline de extraccion de palabras clave para agrupar quejas y comentarios por tematica.
- Investigacion academica en NLP financiero: util como linea base reproducible para comparar tecnicas de NER en dominios especializados.
- Prototipado de sistemas de voz del cliente (VoC): permite experimentar con la deteccion automatica de terminos relevantes en feedback textual antes de invertir en un modelo en produccion.
- Enriquecimiento de datasets de resenas: se puede usar para anotar automaticamente corpus de opiniones bancarias y reducir el etiquetado manual en fases exploratorias.
- Reproduccion del pipeline BrandPulseAI: quien quiera replicar o extender los resultados del paper puede emplear este componente junto con el resto de etapas descritas en el articulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repo es de 0.0 GB y no se publican parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si, dado que spaCy ejecuta modelos NER ligeros en CPU, pero no se confirma en la informacion disponible.
- Opciones de despliegue: carga como pipeline de spaCy (`spacy.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Azmarah/finetuned-spacy-ner | NER spaCy | en | banca | no disponible | Hugging Face |
| spaCy `en_core_web_sm`/`en_core_web_trf` | NER spaCy | en | general | MIT (spaCy) | spaCy / pip |
| Modelos NER financieros tipo FiNER | NER transformer | en | finanzas | variable | Hugging Face |

No se dispone de datos de rendimiento del modelo de Azmarah que permitan una comparacion cuantitativa con estas alternativas; la comparativa se limita a categoria, idioma y licencia.

## Limitaciones y advertencias

- Prototipo de investigacion: el autor indica explicitamente que no esta pensado para uso en produccion.
- Entrenado sobre un conjunto de datos pequeno y especifico del dominio; puede no generalizar fuera del feedback bancario.
- Solo soporta ingles; no se documenta comportamiento en otros idiomas ni en texto code-mixed.
- Sin licencia declarada: no queda claro el marco legal para uso comercial o redistribucion; conviene contactar con el autor antes de cualquier uso fuera de investigacion.
- Sin especificaciones tecnicas publicadas (parametros, contexto, formato de pesos), lo que dificulta evaluar su idoneidad sin leer el paper.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser un modelo discriminativo de etiquetado, el riesgo se traduce en falsos positivos y falsos negativos de entidades.
- Cero descargas y cero likes en el momento de la consulta: ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Azmarah/finetuned-spacy-ner
- Paper (arXiv): https://arxiv.org/abs/2504.10679
