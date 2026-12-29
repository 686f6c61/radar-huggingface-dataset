# lterribili/italian-spacy-ner-lemma

## Resumen

`lterribili/italian-spacy-ner-lemma` es un pipeline de spaCy para italiano que combina reconocimiento de entidades nombradas (NER) y lematización, junto con segmentación en frases. Lo publica el usuario `lterribili` en Hugging Face y está pensado como herramienta de apoyo para extraer entidades y lemas de textos de dominios variados (administrativo, informático, turismo, salud, etc.).

El pipeline se entrena desde cero, sin vectores preentrenados, y utiliza un esquema de 60 etiquetas propio del autor, no el estándar de spaCy. Su relevancia es limitada: el repositorio no tiene descargas ni likes, el tamaño del repositorio es de 0 GB y las métricas reportadas en la model card proceden de un conjunto de validación interno no público, por lo que no son comparables con benchmarks estándar.

Se trata de un modelo pequeño, de uso experimental y de soporte para proyectos personales del autor. No dispone de información pública sobre arquitectura detallada, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy con componentes `tok2vec`, `senter`, `lemmatizer` entrenable y `ner` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por documentos; no se especifica ventana) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Italiano (`it`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos de spaCy (repositorio de spaCy cargable con `spacy.load`); no se indica formato adicional |

## Arquitectura y entrenamiento

El modelo es un pipeline de spaCy (versión requerida: `>=3.8.21,<3.9.0`) formado por cuatro componentes encadenados: `tok2vec` para representaciones a nivel de token, `senter` para segmentación en frases, un `lemmatizer` entrenable y un componente `ner` con 60 etiquetas. El autor indica que el pipeline se ha entrenado desde cero, sin vectores preentrenados, lo que explica buena parte de sus limitaciones de rendimiento.

Los datos de entrenamiento son frases italianas anotadas con entidades y lemas de dominio mixto (personas, lugares, turismo, informática, documentos y procedimientos administrativos, comida, salud). El dataset publicado, `lterribili/italian-spacy-ner-lemma`, contiene 3.893 frases y es una versión más pequeña y más antigua de la usada para el modelo, que según el autor se entrenó con 10.256 frases y 62 etiquetas en sus datos locales. No se documenta el uso de RLHF, DPO ni técnicas de alineación; tampoco se mencionan innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de entidades nombradas en italiano con un esquema propio de 60 etiquetas (por ejemplo, `DATE`, `CMS`, `CODING_LANGUAGE`, `COUNTRY`, `MONTH`, `CONTINENT`, `DOCUMENT_OFFICE`).
- Segmentación de texto en frases mediante el componente `senter` (F1 de 0,900 en validación interna).
- Lematización de tokens italianos con un lemmatizer entrenable (precisión de 0,744 en validación interna).
- Procesamiento de textos de dominio mixto: administrativo, turismo, informática, salud y alimentación.
- Integración directa con el ecosistema spaCy y `huggingface_hub` mediante `snapshot_download` y `spacy.load`.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: limitada al italiano; no se reportan otros idiomas.

## Casos de uso

- Extracción de entidades en documentos administrativos: el modelo reconoce etiquetas como `DATE`, `MONTH` y `COUNTRY`, útil para catalogar expedientes o bandos municipales; su F1 de 0,634 lo hace adecuado para tareas asistidas con revisión humana más que para producción automática.
- Análisis de texto en el ámbito público y local: por ejemplo, procesar noticias o anuncios municipales para extraer fechas, organismos y lugares; el ejemplo de la model card ("Il Comune di Bologna ha pubblicato il bando il 12 marzo 2026") muestra este uso.
- Detección de tecnologías y lenguajes de programación en textos técnicos: la etiqueta `CODING_LANGUAGE` tiene F1 de 0,91, lo que permite indexar documentación técnica o foros en italiano por lenguaje o herramienta.
- Normalización lingüística de corpus italianos: el lemmatizer permite agrupar variantes flexivas para búsqueda, análisis de frecuencias o construcción de tablas terminológicas, siempre asumiendo un error aproximado de un lemma de cada cuatro.
- Clasificación de contenidos por temática y ubicación en proyectos personales o prototipos de investigación: etiquetas de geografía (`COUNTRY`, `CONTINENT`) y fechas (`DATE`, `MONTH`) con F1 por encima de 0,86 facilitan el filtrado de textos.
- Pipeline de preprocesamiento para modelos posteriores: la segmentación en frases y la tokenización con lemas, aunque con limitaciones, pueden servir como paso previo en tareas de extracción de información o recuperación documental en italiano.
- Herramienta docente o de estudio del ecosistema spaCy: el modelo ilustra cómo entrenar `tok2vec`, `senter`, lemmatizer y `ner` desde cero con un esquema de etiquetas propio.

## Benchmarks y rendimiento

Resultados reportados por el autor en su conjunto de validación interno (no es un benchmark público ni comparable con otros modelos):

| Metrica | Valor |
|---|---|
| Segmentación en frases (`senter`), F1 | 0,900 |
| Lematización, precisión | 0,744 |
| Entidades (`ner`), F1 | 0,634 |
| Entidades (`ner`), precisión | 0,671 |
| Entidades (`ner`), recall | 0,601 |

Rendimiento por etiqueta destacado (F1):

| Etiqueta | F1 |
|---|---|
| `DATE` | 0,91 |
| `CMS` | 0,91 |
| `CODING_LANGUAGE` | 0,91 |
| `COUNTRY` | 0,89 |
| `MONTH` | 0,88 |
| `CONTINENT` | 0,86 |

Etiquetas con F1 inferior a 0,3 en la citada validación (16 de 60), consideradas no fiables por falta de ocurrencias: `ANIMAL`, `GPU`, `HEALTH_SUPPLEMENT`, `HEALTH_SYSTEM`, `IT_PROCEDURE`, `LANDFORM`, `LOCATION`, `MOVIE`, `RIVER`, `SEA`, `SHOP_PLACE`, `SINGER`, `SPORT`, `SSD_CAPACITY`, `TERMINAL`, `WEB_ADDRESS`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un pipeline de spaCy relativamente ligero y entrenado desde cero, es previsible que pueda ejecutarse en CPU, pero el autor no publica cifras de tamaño ni de memoria.
- GPU recomendadas: no disponible; no se requiere GPU de forma explícita.
- Cabe en GPU consumer: no se indica. Por el tipo de pipeline (spaCy con `tok2vec` y modelos auxiliares) lo habitual en esta familia es que quepa en cualquier GPU consumer e incluso en CPU, pero no hay datos del autor que lo confirmen.
- Opciones de despliegue: carga directa con `spacy.load` tras `snapshot_download` de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no encajan con un pipeline spaCy).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han encontrado alternativas documentadas en la información proporcionada. Como referencia, existen pipelines NER y lematizadores oficiales de spaCy para italiano y modelos como `it_core_news_*`, pero no se dispone de sus métricas ni de datos que permitan una comparación rigurosa con este repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lterribili/italian-spacy-ner-lemma` | No disponible | No disponible | F1 NER 0,634 (validación interna) | CC-BY-4.0 | Hugging Face, repositorio sin descargas ni likes |
| Alternativas de spaCy para italiano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Métricas modestas: el resultado global de NER y lematización procede de un conjunto de validación interno no público, no comparable con benchmarks estándar.
- Etiquetas poco fiables: 16 de las 60 etiquetas tienen F1 por debajo de 0,3 por escasez de ejemplos, entre ellas `ANIMAL`, `LOCATION`, `MOVIE`, `SPORT`, `RIVER`, `SEA`, `SHOP_PLACE`, `SINGER`, `TERMINAL`, `WEB_ADDRESS`, `GPU`, `SSD_CAPACITY`, `HEALTH_SYSTEM`, `HEALTH_SUPPLEMENT`, `IT_PROCEDURE` y `LANDFORM`.
- Lematización imperfecta: el autor señala que el lemmatizer falla aproximadamente un lemma de cada cuatro y no pasa a minúscula los nombres comunes al inicio de frase (por ejemplo, «Il» permanece «Il»).
- Esquema de etiquetas propio: las 60 etiquetas no siguen el esquema estándar de spaCy (casos como `DOCUMENT_OFFICE` o `CMS`), lo que dificulta la interoperabilidad con otros pipelines.
- Sesgos: no se ha evaluado el sesgo ni la robustez en textos fuera de dominio; las anotaciones pueden contener errores e incoherencias.
- Contexto: no se informa de una ventana máxima; el uso esperado es por documentos con el pipeline `nlp` de spaCy, sin garantías de rendimiento en textos muy largos.
- Licencia: CC-BY-4.0 permite uso comercial con atribución, pero el autor no documenta condiciones adicionales para proyectos derivados ni la procedencia exacta de las frases etiquetadas.
- Madurez: repositorio con 0 descargas y 0 likes, tamaño de 0 GB y actualizado en la misma fecha de creación; no hay evidencia de mantenimiento activo.
- Requisito de versión estricto: `spaCy >=3.8.21,<3.9.0`; versiones fuera de ese rango pueden romper la carga del pipeline.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/lterribili/italian-spacy-ner-lemma)
- [Dataset en Hugging Face](https://huggingface.co/datasets/lterribili/italian-spacy-ner-lemma)
- [spaCy](https://spacy.io)
