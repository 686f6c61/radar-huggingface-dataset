# kantesti/insight-1-normalizer

## Resumen

Kantesti Insight 1 Normalizer es un modelo de clasificación de texto desarrollado por Kantesti, un proyecto que publica modelos abiertos orientados al ámbito sanitario. Su función es mapear nombres de pruebas de laboratorio escritos en distintos idiomas y formatos (por ejemplo "Açlık kan şekeri", "GLU", "S-Kreatinin" o "HGB (Hemoglobin)") a códigos estándar LOINC, además de convertir unidades entre sistemas de medida. Resuelve un problema muy concreto de interoperabilidad clínica: la enorme variabilidad de nomenclatura en informes de laboratorio, agravada por errores de OCR, pérdida de diacríticos y sufijos de unidades.

Técnicamente no es un transformer generativo, sino un modelo de embeddings estáticos de tipo Model2Vec. Se construye sobre `minishlab/potion-multilingual-128M` y añade una cabeza de clasificación de una sola capa. Con 128.090.368 parámetros totales, el repositorio ocupa unos 0,5 GB y está diseñado para ejecutarse exclusivamente en CPU, procesando miles de líneas por segundo en un portátil.

Su relevancia actual radica en que demuestra que tareas de normalización terminológica muy específicas pueden resolverse con modelos pequeños y baratos, sin GPU, con licencia Apache-2.0 y sin datos de pacientes en el entrenamiento. Cubre 36 pruebas analíticas comunes y 15 idiomas, con especial cobertura del turco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Model2Vec (embeddings estáticos) con cabeza de clasificación de una capa |
| Parámetros totales | 128.090.368 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la entrada es un nombre de prueba por línea, no texto completo) |
| Tipos de cuantización | no disponible (modelo estático en safetensors; pensado para CPU) |
| Idiomas soportados | tr, en, de, fr, es, it, pt, nl, pl, ru, ar, ro, el, az, uk (15 idiomas) |
| Licencia | Apache-2.0 (los códigos LOINC se usan bajo licencia LOINC del Regenstrief Institute) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `minishlab/potion-multilingual-128M`, un modelo de embeddings estáticos de la familia Model2Vec, y le superpone una cabeza de clasificación de una sola capa. Model2Vec produce representaciones de tokens mediante tablas de embeddings destiladas, sin atención ni cómputo secuencial, lo que explica su bajo coste de inferencia y su viabilidad en CPU. La salida es una clasificación sobre las 36 pruebas de laboratorio del catálogo, con una puntuación de confianza asociada.

El entrenamiento se realizó sobre el dataset `kantesti/insight-1-lab-synonyms`, con 1.595 sinónimos curados en 15 idiomas más variantes ruidosas generadas sintéticamente (errores de carácter por OCR, pérdida de diacríticos, cambios de mayúsculas, sufijos de unidades y marcas de informe). No se utilizaron datos de pacientes. El entrenamiento se ejecutó en una única CPU y duró pocos minutos. La partición de evaluación se hizo a nivel de grafía, de modo que los sinónimos del conjunto de test no aparecen en entrenamiento, evitando fuga de datos.

## Capacidades

- Normalización de nombres de pruebas de laboratorio a códigos LOINC sobre un catálogo de 36 pruebas (hemograma, bioquímica, lípidos, tiroides, hierro, vitaminas, PCR, VSG).
- Manejo de entradas multilingües en 15 idiomas, con mayor cobertura en turco.
- Robustez ante ruido de OCR, diacríticos perdidos, variaciones de mayúsculas, sufijos de unidad y marcas de informe.
- Conversión de unidades entre sistemas (por ejemplo, glucosa de mmol/L a mg/dL).
- Salida con puntuación de confianza y marca `needs_review` cuando la confianza queda por debajo del umbral (0,5 por defecto).
- Procesamiento por línea: la entrada esperada es un nombre de prueba individual, no texto completo de informe.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un clasificador, no un modelo generativo.
- No dispone de visión, audio ni modo de razonamiento.

## Casos de uso

- Normalización de informes de laboratorio en pipelines de integración: cada línea de prueba se clasifica a un código LOINC antes de almacenarse en una historia clínica electrónica, lo que permite interoperabilidad entre laboratorios con nomenclaturas distintas.
- Procesamiento de documentos escaneados con OCR: al tolerar errores de carácter y pérdida de diacríticos, el modelo puede normalizar nombres extraídos de PDFs o imágenes sin un paso previo de corrección ortográfica.
- Enrutamiento con revisión humana: las filas con confianza inferior a 0,5 se marcan como `needs_review` y se derivan a un revisor, lo que permite automatizar la mayoría del volumen dejando los casos dudosos a validación manual.
- Estandarización de unidades en resultados: la función de conversión permite unificar magnitudes (por ejemplo, glucosa en mg/dL) antes de comparar o agregar resultados entre fuentes.
- Despliegue en entornos con recursos limitados: al ejecutarse solo en CPU, puede integrarse en servidores modestos, dispositivos de borde o contenedores sin GPU dentro de un laboratorio o clínica.
- Investigación y desarrollo de herramientas clínicas: sirve como componente de normalización en prototipos de análisis de datos de laboratorio, dado que no se usaron datos de pacientes y la licencia es permisiva.
- Localización multilingüe de catálogos: permite mapear sinónimos en 15 idiomas a un catálogo común, útil en redes de laboratorios internacionales.
- Preprocesado para tareas posteriores: la salida normalizada puede alimentar sistemas de alertas, detección de valores anómalos o generación de resúmenes.

## Benchmarks y rendimiento

Resultados publicados en la model card. El conjunto de test consta de 1.152 entradas generadas a partir de 240 grafías retenidas en 15 idiomas.

| Métrica | Valor |
|---|---|
| Accuracy top-1 | 96,6% |
| Accuracy top-3 | 99,6% |
| Macro F1 | 96,5% |
| Accuracy en entrada limpia / ruidosa | 97,1% / 96,5% |
| Cobertura / accuracy con umbral 0,5 | 96,0% / 98,2% |

La accuracy por idioma oscila entre el 90% (francés) y el 100% (neerlandés, portugués, rumano y ucraniano). No se han publicado comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en CPU de portátil o servidor.
- Cabe en GPU de consumo: sí, aunque no es necesario; el tamaño del repositorio es de 0,5 GB.
- Opciones de despliegue: la librería `model2vec` y el paquete `labnorm` incluido en el repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: la model card indica que procesa miles de líneas por segundo en un portátil; no se publican cifras exactas de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo se apoya en `minishlab/potion-multilingual-128M` (Model2Vec), del que hereda la arquitectura de embeddings estáticos, pero no se han publicado comparativas de rendimiento frente a alternativas de normalización LOINC.

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Kantesti Insight 1 Normalizer | 128.090.368 | no disponible | Apache-2.0 | Clasificación estática a LOINC |
| minishlab/potion-multilingual-128M | no disponible | no disponible | no disponible | Embeddings estáticos multilingües (base) |
| Alternativas de normalización LOINC | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico y no diagnostica; solo mapea nombres de pruebas y convierte unidades. Su uso previsto es investigación y desarrollo.
- Una prueba fuera del catálogo puede asignarse a la prueba más cercana de la lista, por lo que conviene usar el umbral de confianza y la revisión humana.
- No distingue tipos de muestra (suero, sangre total, orina) ni diferencias de método analítico.
- Puede confundir pruebas de nombre parecido con alta confianza; la model card cita el caso de grafías árabes de AST mapeadas a ALT, o "Low density lipoprotein cholesterol" mapeado a HDL. En uso clínico debe mostrarse siempre el código junto al resultado.
- Los factores de conversión de unidades son valores estándar y deben validarse con el laboratorio propio antes de uso clínico.
- La cobertura es limitada a 36 pruebas; el rendimiento por idioma es desigual (90% en francés frente a 100% en neerlandés, portugués, rumano y ucraniano).
- La entrada debe ser un nombre de prueba por línea; no está pensado para texto completo de informe.
- Los códigos LOINC son propiedad del Regenstrief Institute y están sujetos a su propia licencia, independiente de la Apache-2.0 del modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantesti/insight-1-normalizer
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-1-lab-synonyms
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Sitio del autor: https://www.kantesti.net
- Licencia LOINC: https://loinc.org/license/
