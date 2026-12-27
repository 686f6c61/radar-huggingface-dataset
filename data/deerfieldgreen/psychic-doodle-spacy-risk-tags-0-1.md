# deerfieldgreen/psychic-doodle-spacy-risk-tags-0.1

## Resumen

psychic-doodle-spacy-risk-tags-0.1 es un modelo de etiquetado de tokens (token-classification) publicado por el usuario deerfieldgreen en Hugging Face, pensado para analizar parrafos de la seccion de factores de riesgo (Item 1A) de los formularios 10-K de la SEC. El modelo combina dos componentes: un transformer (distilroberta-base ajustado) que clasifica el parrafo en diez tipos de riesgo mediante clasificacion multietiqueta, y un modelo de vectores de palabras que extrae las frases relevantes y sus etiquetas de span, logrando detectar solapamientos entre entidades.

El modelo parte de distilroberta-base y se ha afinado sobre un subconjunto del corpus eloukas/edgar-corpus, etiquetado mediante anotacion automatica con dos modelos generativos (Mistral 5 Nano propone y baseten/mammoth-1 verifica). La relevancia actual radica en que ofrece una solucion ligera y rapida (0,039 segundos por parrafo en CPU de Apple M3 Pro) para extraer senales de riesgo en documentacion financiera, con licencia Apache 2.0 y despliegue via spaCy.

La evaluacion no mide precision humana sino acuerdo con un juez externo, lo que debe tenerse en cuenta al interpretar sus cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: transformer distilroberta-base para clasificacion de tipos de riesgo + modelo de vectores de palabras para extraccion de frases |
| Parametros totales | no disponible (el repo pesa 0,8 GB, sin desglose publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se evalua por parrafo) |
| Tipos de cuantizacion | no disponible (se distribuye en formato spaCy) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | spaCy pipeline (instalacion via snapshot_download de Hugging Face Hub) |

## Arquitectura y entrenamiento

El modelo integra dos sistemas en un unico pipeline de spaCy. El componente transformer, basado en distilroberta-base, se encarga de la clasificacion multietiqueta de tipos de riesgo en el parrafo (doc.cats). El componente de vectores de palabras, procedente de un modelo CPU mas pequeno y sin modificar, se encarga de la extraccion de frases con etiquetas de span (doc.spans["sc"]), incluyendo COMPANY, PRODUCT, COUNTRY, REGULATION, RISK_EVENT e IMPACT. Segun la model card, el transformer aprendio bien los tipos de riesgo pero casi no detectaba frases (recall inferior al 1 % en dev), por lo que se reutilizo el modelo de vectores para esa tarea.

El entrenamiento se realizo sobre 2.497 parrafos del dataset eloukas/edgar-corpus, procedentes de informes 10-K de 2012 a 2020 en ingles. Las etiquetas se generaron sin supervision humana: Mistral 5 Nano propuso tipos y frases, baseten/mammoth-1 verifico cada propuesta y solo se conservaron las coincidencias; donde ambos modelos discrepaban en el tipo, ese ejemplo se excluyo del entrenamiento. La particion train/test se realizo por empresa para evitar fugas de texto reutilizado. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificacion multietiqueta de tipos de riesgo en parrafos financieros: Suppliers and partners, Regulation, Competition, Cyber and data, Economy and abroad, Patents and lawsuits, People, Debt and cash, Owning the shares y Disasters and disease.
- Extraccion de frases relevantes con etiquetas de span: COMPANY, PRODUCT, COUNTRY, REGULATION, RISK_EVENT e IMPACT, con soporte de spans solapados.
- Procesamiento por parrafo de texto financiero en ingles.
- Inferencia rapida en CPU (0,039 s por parrafo en Apple M3 Pro).
- Integracion directa con spaCy 3.8.x mediante spacy-transformers.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento.

## Casos de uso

- Analisis automatizado de secciones Item 1A de 10-K: extraer los tipos de riesgo dominantes de cada parrafo para construir resumenes estructurados por categoria y comparar la evolucion de riesgos entre ejercicios.
- Seguimiento de riesgos por empresa a lo largo del tiempo: procesar los 10-K de una compania entre 2012 y 2020 y medir la frecuencia de cada tipo de riesgo por parrafo para detectar cambios en la exposicion declarada.
- Filtrado y priorizacion de documentacion financiera: clasificar grandes volumentes de parrafos y marcar aquellos con riesgos de alta criticidad (por ejemplo, Disasters and disease o Economy and abroad) para revision manual prioritaria.
- Extraccion de entidades financieras: identificar companias, productos y paises asociados a eventos de riesgo mediante las etiquetas de span COMPANY, PRODUCT y COUNTRY.
- Construccion de datasets etiquetados: usar el modelo como preetiquetador de parrafos de 10-K para acelerar la anotacion humana en proyectos de NLP financiero.
- Integracion en pipelines de analisis de riesgo: incorporar el pipeline de spaCy en aplicaciones de compliance o investigacion academica que necesiten procesar texto regulatorio en ingles a bajo coste computacional.

## Benchmarks y rendimiento

Las cifras publicadas miden acuerdo con un juez externo, no precision humana. Se evaluan 300 parrafos de Apple, Nvidia, Tesla y Meta no vistos en entrenamiento; macro-F1 para tipos y micro-F1 para frases.

| Modelo | Tipos de riesgo | Frases |
|---|---|---|
| Transformer para tipos, vectores para frases (este modelo) | 0,770 | 0,428 |
| Vectores de palabras, CPU | 0,725 | 0,428 |
| Laya, sin entrenar | 0,587 | 0,342 |

Ganancia frente a Laya sin entrenar (rango al 95 %): tipos de riesgo +0,183 (+0,133 a +0,237); frases +0,086 (+0,043 a +0,122).

Desglose de F1 de acuerdo por tipo de riesgo:

| Tipo de riesgo | F1 de acuerdo |
|---|---|
| Suppliers and partners | 0,713 |
| Regulation | 0,829 |
| Competition | 0,693 |
| Cyber and data | 0,710 |
| Economy and abroad | 0,833 |
| Patents and lawsuits | 0,848 |
| People | 0,750 |
| Debt and cash | 0,457 |
| Owning the shares | 0,871 |
| Disasters and disease | 1,000 |

Desglose de F1 de acuerdo por frase:

| Frase | F1 de acuerdo |
|---|---|
| COMPANY | 0,000 |
| PRODUCT | 0,000 |
| COUNTRY | 0,660 |
| REGULATION | 0,000 |
| RISK_EVENT | 0,457 |
| IMPACT | 0,587 |

Velocidad: 0,039 segundos por parrafo en CPU de Apple M3 Pro.

## Requisitos de hardware

- Inferencia en CPU con spaCy: viable; el autor reporta 0,039 s por parrafo en Apple M3 Pro.
- VRAM estimada: no disponible explicitamente; el repo pesa 0,8 GB, por lo que cabe en memoria de cualquier GPU consumer actual.
- GPU recomendadas: no especificadas; al ser un modelo de 0,8 GB, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: si, sin problemas de memoria.
- Opciones de despliegue: spaCy 3.8.x con spacy-transformers 2.0.x, descarga via huggingface_hub (snapshot_download). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 0,039 s por parrafo en Apple M3 Pro CPU; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipos de riesgo | Frases | Licencia / disponibilidad |
|---|---|---|---|
| Este modelo (transformer + vectores) | 0,770 | 0,428 | Apache 2.0, Hugging Face |
| Vectores de palabras, CPU | 0,725 | 0,428 | Disponible en el mismo proyecto |
| Laya, sin entrenar | 0,587 | 0,342 | Disponible en el mismo proyecto |

No se dispone de comparativas con otros modelos externos de etiquetado de factores de riesgo en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas se generaron automaticamente con dos modelos; ambos anotadores pueden compartir sesgos y el modelo aprende esos sesgos.
- Una frase que Mistral 5 Nano no propuso nunca fue etiquetada, por lo que existe infracobertura de frases.
- Las cifras publicadas miden acuerdo con un juez externo, no accuracy frente a anotacion humana.
- Rendimiento bajo en varias etiquetas de frase: COMPANY, PRODUCT y REGULATION con F1 de acuerdo 0,000; RISK_EVENT 0,457; IMPACT 0,587. La clase Debt and cash obtiene 0,457.
- Cobertura limitada a informes 10-K en ingles de 2012 a 2020.
- No debe usarse como asesoramiento financiero ni de inversion; el propio autor lo declara como proyecto de aprendizaje.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial, pero sin garantias de exactitud.

## Enlaces

- Hugging Face: https://huggingface.co/deerfieldgreen/psychic-doodle-spacy-risk-tags-0.1
- Dataset: https://huggingface.co/datasets/eloukas/edgar-corpus
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
