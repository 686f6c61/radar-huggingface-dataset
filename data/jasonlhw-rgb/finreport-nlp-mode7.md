# jasonlhw-rgb/finreport-nlp-mode7

## Resumen

FinReport-NLP mode7 es un modelo de reconocimiento de entidades nombradas (NER) para chino, empaquetado como pipeline de spaCy y orientado a la extraccion de secciones objetivo en informes financieros. Lo desarrolla el usuario jasonlhw-rgb como parte del proyecto FinReport-NLP, y su funcion concreta es localizar y delimitar fragmentos como la seccion de gestion y analisis de la direccion (管理层讨论与分析, MD&A) dentro de documentos financieros en texto plano.

No es un modelo generativo ni un LLM: se trata de un componente de extraccion de informacion construido sobre `spacy.blank("zh")` con un componente `ner` entrenado para una unica etiqueta, `TARGET_SECTION`. El modelo representa la iteracion final de una secuencia de desarrollo que va de mode1 a mode7 y, segun el autor, se ha aplicado a aproximadamente 22.800 informes en texto plano en produccion.

Su relevancia es practica y acotada: resuelve el problema de segmentar informes financieros chinos largos y heterogeneos para aislar las secciones de interes antes de un analisis posterior. Es un modelo pequeno, de licencia MIT, con un unico idioma soportado (chino) y un unico tipo de entidad, lo que lo hace adecuado como paso de preprocesado en pipelines de document AI financiero mas que como solucion general de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy (`spacy.blank("zh")`) con componente `ner` de token classification |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del procesamiento por documento de spaCy) |
| Tipos de cuantizacion | no disponible (no se distribuye en formatos cuantizados) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | directorio de modelo spaCy (cargable con `spacy.load`); tamano del repo 0.0 GB |
| Etiquetas NER | `TARGET_SECTION` (unica etiqueta) |
| Version de framework | spaCy `>=3.8.3,<3.9.0` |
| Iteracion | modelo final tras mode1 a mode7 |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de transformer generativo, sino la configuracion estandar de spaCy para chino: un pipeline `blank("zh")` al que se anade un componente `ner` de clasificacion de tokens. La tarea es de etiquetado BIO sobre secuencias de tokens chinos, con una sola clase objetivo (`TARGET_SECTION`), lo que simplifica enormemente el espacio de etiquetas frente a un NER generico de multiples tipos de entidad.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional. El autor indica que el modelo es el resultado de siete iteraciones (mode1 a mode7) y que se ha desplegado sobre aproximadamente 22.800 informes en texto plano, lo que sugiere un ciclo de entrenamiento y validacion sobre un corpus real de informes financieros chinos. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento, ya que no aplican a este tipo de modelo.

## Capacidades

- Extraccion de secciones objetivo en informes financieros chinos mediante la etiqueta `TARGET_SECTION`, por ejemplo la seccion de gestion y analisis de la direccion (MD&A).
- Clasificacion de tokens y reconocimiento de entidades sobre texto plano en chino.
- Segmentacion de documentos largos para aislar fragmentos relevantes antes de un analisis posterior.
- Integracion en pipelines de spaCy y en scripts de procesamiento por lotes (el repositorio incluye `scripts/extract_sections.py`).
- Procesamiento de corpus a escala: el autor reporta su aplicacion a unos 22.800 informes.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingues: solo chino.
- No dispone de vision, audio ni modo de pensamiento.

## Casos de uso

- Extraccion de la seccion MD&A en informes anuales: el modelo localiza el fragmento de gestion y analisis de la direccion dentro de un informe en texto plano, de modo que los analistas pueden revisar solo esa parte sin recorrer el documento completo.
- Preprocesado para analisis financiero automatizado: se usa como primer paso de un pipeline que despues aplica analisis de sentimiento, extraccion de cifras o resumen sobre la seccion aislada.
- Procesamiento por lotes de corpus regulatorios: con el script del repositorio se pueden recorrer directorios completos de informes y volcar las secciones extraidas a una carpeta de salida, lo que encaja en flujos de cumplimiento y auditoria documental.
- Construccion de datasets etiquetados: al aplicar el modelo a un corpus amplio se obtienen segmentos candidatos que pueden revisarse y reutilizarse para entrenar o evaluar otros modelos financieros.
- Indexacion y busqueda documental: las secciones extraidas se pueden indexar por separado, lo que mejora la recuperacion de informacion en sistemas de busqueda sobre informes financieros.
- Monitorizacion de cambios en informes periodicos: al extraer siempre la misma seccion de informes trimestrales o anuales, se pueden comparar versiones y detectar variaciones en el contenido reportado.
- Integracion en herramientas de document AI: el modelo actua como componente de segmentacion dentro de plataformas que necesitan aislar secciones antes de aplicar OCR, resumen o extraccion de tablas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un pipeline de spaCy de tipo `blank("zh")` con un componente NER, el consumo es muy bajo y cabe en CPU.
- GPU recomendadas: no es necesario GPU; puede ejecutarse en CPU para procesamiento por lotes.
- Cabe en GPU consumer: si, aunque no es el escenario tipico; el modelo esta pensado para ejecucion en CPU.
- Opciones de despliegue: `spacy.load` sobre el directorio del modelo, scripts de procesamiento por lotes del repositorio FinReport-NLP y cualquier servicio que envuelva spaCy.
- Latencia y throughput estimados: no disponibles; dependen del tamano de los documentos y del hardware, y el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Etiquetas | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|---|
| FinReport-NLP mode7 | NER spaCy especializado | zh | 1 (`TARGET_SECTION`) | MIT | no disponible | Hugging Face + GitHub |
| spaCy `zh_core_web_trf` | NER generico spaCy | zh | multiple (PERSON, ORG, etc.) | MIT | no disponible | Paquete oficial spaCy |
| Modelos NER financieros chinos genericos | token classification | zh | multiple | variable | no disponible | variable |

La comparativa cuantitativa con alternativas no esta disponible: el autor no publica metricas que permitan contrastar el rendimiento frente a `zh_core_web_trf` u otros modelos NER chinos. La diferencia principal es de especializacion: este modelo solo detecta una seccion objetivo, mientras que los NER genericos cubren multiples tipos de entidad pero no estan disenados para delimitar secciones de informes.

## Limitaciones y advertencias

- Modelo de un unico idioma (chino) y de una unica etiqueta (`TARGET_SECTION`); no sirve como NER generico.
- No es un modelo generativo: no produce texto, no razona y no soporta agentes ni tool calling.
- No se publican metricas de precision, recall o F1, por lo que el rendimiento real en dominios distintos al corpus de entrenamiento es desconocido.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la delimitacion de secciones, especialmente en informes con formatos atipicos.
- Dependencia estricta de la version de spaCy (`>=3.8.3,<3.9.0`); versiones fuera de ese rango pueden no cargar el modelo correctamente.
- El corpus de referencia y los conjuntos de entrenamiento se distribuyen en enlaces externos (caiwushi.net y Google Drive), cuya disponibilidad y condiciones de uso no estan garantizadas por la model card.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento y del corpus de origen antes de un despliegue en produccion.
- El modelo se ha validado sobre informes financieros chinos; su comportamiento en otros generos documentales no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonlhw-rgb/finreport-nlp-mode7
- Repositorio GitHub: https://github.com/jasonlhw-rgb/FinReport-NLP
- README en chino: https://github.com/jasonlhw-rgb/FinReport-NLP/blob/main/README_ZH.md
- Releases: https://github.com/jasonlhw-rgb/FinReport-NLP/releases
- Corpus completo en texto plano: https://caiwushi.net/
- Conjuntos de entrenamiento y test (Google Drive): https://drive.google.com/drive/folders/19Qco5VdHnL1niEejzCE-LQr3aiEFF6E-?usp=drive_link
- Contacto: jason.lhw2025@gmail.com
