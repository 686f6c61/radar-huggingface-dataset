# intrinsicvardhan/clinical-context-pubmedbert

## Resumen

Clinical context classifier (PubMedBERT, entity markers) es un modelo de clasificacion de texto en ingles desarrollado por el usuario intrinsicvardhan. Partiendo de BiomedBERT (PubMedBERT base), el modelo recibe una oracion clinica junto con la posicion (span de caracteres) de una entidad biomedica y predice si el texto afirma que esa entidad esta presente, ausente (negada) o incierta (hedged o posible). Resuelve un problema clasico del procesamiento de lenguaje natural clinico: la deteccion de negacion y el estado de asercion en informes medicos, donde un sintoma o hallazgo mencionado puede estar negado de forma no trivial ("The patient denied chest pain but reported palpitations").

La relevancia actual radica en que el autor presenta una comparacion pre-registrada frente a reglas ConText (medspaCy) y demuestra una mejora de +0.188 macro-F1 sobre las reglas extendidas en el conjunto de test, con un macro-F1 de 0.826 en test y 0.861 en dev. El modelo usa marcadores de entidad `[E]` y `[/E]` insertados alrededor de la mencion y clasifica a partir del estado oculto de la posicion del marcador.

Es un artefacto de investigacion pequeno (109 millones de parametros, repo de 0.4 GB) con licencia CC BY 4.0, entrenado en una sola pasada de 258 segundos en una Tesla T4 y explicito aviso de que no debe usarse para decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (encoder transformer) con marcadores de entidad `[E]`/`[/E]` y cabecera de clasificacion lineal sobre el estado oculto del marcador `[E]` |
| Parametros totales | 109.486.083 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens (configurado en el entrenamiento, recortado alrededor de la entidad) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (acompanado de config.json y tokenizer.json) |

## Arquitectura y entrenamiento

El clasificador es un modulo PyTorch propio de unas 100 lineas: pasa la oracion con los marcadores de entidad por el encoder PubMedBERT y toma el estado oculto correspondiente al marcador `[E]`, al que aplica una capa lineal de tres clases (present, absent, uncertain). Por ese diseno de cabecera personalizada no se carga con `transformers.AutoModel`, sino a traves del paquete del proyecto (`clinical_insights.context.model.ContextClassifier`). El modelo base es microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext (BERT-base, licencia MIT) y el tokenizer se amplia con los tokens `[E]` y `[/E]`.

Los datos provienen de MACCROBAT2020: 200 informes de caso clinico en ingles anotados en formato brat (figshare, DOI 10.6084/m9.figshare.9764942.v2, CC BY 4.0). Se genera un ejemplo por evento anotado y la etiqueta se deriva del atributo `POLARITY` (NEG -> absent; UNCERTAIN, MAYBE_POS, MAYBE_NEG -> uncertain; ausencia de atributo -> present). El reparto es por documento, de modo que ningun informe aparece en dos particiones. Los tipos de entidad que nunca son negados o inciertos en entrenamiento (Date, Duration, Lab_value, Outcome, Time) quedan fuera del alcance. El conjunto de entrenamiento contiene 8.979 ejemplos dentro del alcance (8.045 present, 770 absent, 164 uncertain). Se entreno con AdamW, learning rate 3e-05, batch size 16, max length 192 tokens, 4 epocas, semilla 0 y se conservo la epoca con mejor macro-F1 en dev (epoca 4). No se menciona RLHF ni DPO; se trata de un ajuste fino supervisado de clasificacion.

## Capacidades

- Clasificacion de estado de asercion en tres clases: present, absent (negacion) y uncertain (hedging o posibilidad).
- Deteccion de negacion contextual no trivial: distingue la entidad negada de la afirmada dentro de la misma oracion ("denied chest pain but reported palpitations").
- Entrada con span de entidad: requiere la oracion y las posiciones de inicio y fin en caracteres de la mencion a evaluar.
- Salidas con probabilidades por clase, utiles para umbralizar o priorizar revision manual.
- Procesamiento en ingles clinico.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio, tool calling ni capacidades de agente; es un clasificador dedicado de una sola tarea.

## Casos de uso

- Extraccion estructurada de hallazgos clinicos: en un pipeline de NLP clinico, tras el reconocimiento de entidades sobre notas o informes, el modelo determina si cada hallazgo mencionado esta presente, negado o incierto antes de poblar una base de datos de problemas del paciente.
- Filtrado de afirmaciones en revision de literatura biomedica: sobre texto de articulos y resumenes, se usa para separar menciones negadas de menciones afirmadas de entidades como enfermedades o hallazgos, mejorando la precision de busquedas y resumenes.
- Limpieza de resultados en sistemas de fenotipado: al construir cohortes a partir de informes de casos, se aplica para descartar hallazgos negados y evitar falsos positivos en la constitucion de la cohorte.
- Preprocesado para tareas posteriores de extraccion de relaciones: la etiqueta de asercion se incorpora como metadato antes de alimentar modelos de relacion entidad-relacion, reduciendo relaciones espurias sobre entidades negadas.
- Deteccion de incertidumbre para triaje de revision humana: las predicciones con probabilidad baja o clase uncertain se enrutan a revision manual, priorizando los casos ambiguos sobre los que el modelo clasifica con alta confianza.
- Benchmarking y reproducibilidad metodologica: su esquema de evaluacion pre-registrado (bootstrap pareado a nivel de documento, curva de aprendizaje con subconjuntos de 50 a 8.979 ejemplos) sirve como plantilla para comparar clasificadores neuronales frente a reglas ConText en el mismo corpus.
- Investigacion sobre aprendizaje con pocos datos: la curva de aprendizaje publicada (macro-F1 de 0.459 con 100 ejemplos y 0.792 con 1.000) permite planificar el presupuesto de anotacion en proyectos clinicos nuevos.

## Benchmarks y rendimiento

Test split (1.786 ejemplos dentro del alcance, 30 documentos no vistos, evaluado una sola vez):

| Metodo | Macro-F1 test | IC 95% | F1 absent | F1 uncertain |
|---|---|---|---|---|
| Siempre "present" | 0.315 | 0.310-0.319 | 0.000 | 0.000 |
| Reglas ConText (medspaCy default) | 0.577 | 0.514-0.659 | 0.655 | 0.118 |
| Reglas ConText extendidas con errores de train | 0.638 | 0.572-0.713 | 0.721 | 0.227 |
| Este modelo | 0.826 | 0.758-0.885 | 0.879 | 0.615 |

Comparacion primaria pre-registrada: este modelo frente a reglas extendidas, bootstrap pareado a nivel de documento, +0.188 macro-F1 (IC 95% +0.080 a +0.276). Precision (accuracy) 0.967. Recall de absent cuando no hay ninguna palabra de negacion de manual cerca de la entidad: 0.806 frente a 0.514 de las reglas extendidas (n = 72).

Dev split (1.748 ejemplos dentro del alcance):

| Etiqueta | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| present | 0.991 | 0.988 | 0.989 | 1605 |
| absent | 0.878 | 0.923 | 0.900 | 117 |
| uncertain | 0.692 | 0.692 | 0.692 | 26 |

Macro-F1 dev 0.861 y accuracion 0.979 con semilla 0; media de 3 semillas 0.855 (rango 0.846-0.861). Frente a reglas extendidas, diferencia +0.178 (IC 95% +0.104 a +0.264). Comparativa dev de metodos: siempre "present" 0.319, medspaCy default 0.594, reglas extendidas 0.682, este modelo 0.861.

Curva de aprendizaje en dev (media de 3 subconjuntos aleatorios por tamano):

| Ejemplos de entrenamiento | Macro-F1 medio | Rango | Semillas claramente mejores/peores |
|---|---|---|---|
| 50 | 0.411 | 0.329-0.458 | 0/3 |
| 100 | 0.459 | 0.319-0.577 | 0/3 |
| 200 | 0.579 | 0.543-0.627 | 0/2 |
| 500 | 0.724 | 0.675-0.753 | 0/0 |
| 1.000 | 0.792 | 0.734-0.854 | 2/0 |
| 2.000 | 0.796 | 0.779-0.812 | 1/0 |
| 8.979 | 0.855 | 0.846-0.861 | 3/0 |

Verificacion de exportacion: tras la conversion a safetensors, el archivo se recargo y ejecuto en dev (CPU, torch 2.16.0+cpu) con coincidencia del 100.00% respecto a las predicciones de entrenamiento (0 diferencias; el entrenamiento evaluo en fp16 sobre GPU) y macro-F1 0.861 frente a 0.861.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; por tamano (109 millones de parametros) se situa en el orden de cientos de MB en fp16/fp32, aunque no se publican cifras medidas.
- GPU recomendadas: no se especifican; el entrenamiento se ejecuto en una Tesla T4 en 258 segundos, por lo que cualquier GPU con memoria suficiente para inferencia de un BERT-base (incluidas GTX/RTX consumer) deberia ser viable.
- Cabe en GPU consumer: si, por tamano; no se publican pruebas concretas con modelos de GPU especificos.
- Opciones de despliegue: el modelo no se carga con `transformers.AutoModel`; se carga con el paquete del proyecto via `pip install "clinical-insights-pipeline[model] @ git+https://github.com/aadityadas-procDNA/clinical-insights-pipeline"` y `ContextClassifier.load(...)`. No hay soporte documentado para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles. Solo se reporta el tiempo de entrenamiento (258 s en Tesla T4) y una comprobacion de inferencia en CPU (torch 2.16.0+cpu) sobre el split de dev, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo / metodo | Parametros | Contexto | Macro-F1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clinical context classifier (PubMedBERT, entity markers) | 109,5 M | 192 tokens | 0.826 | CC BY 4.0 | Hugging Face + repo GitHub MIT |
| Reglas ConText (medspaCy default) | no aplica | no aplica | 0.577 | no disponible en la informacion | medspaCy |
| Reglas ConText extendidas con errores de train | no aplica | no aplica | 0.638 | no disponible en la informacion | no disponible |
| Clasificador trivial "siempre present" | no aplica | no aplica | 0.315 | no aplica | linea base |

Nota: las tres alternativas son metodos basados en reglas o lineas base, no modelos neuronales comparables en tamano; no se ofrecen datos de otros modelos biomedicos de clasificacion de asercion en la informacion disponible.

## Limitaciones y advertencias

- Advertencia explicita del autor: es un artefacto de investigacion, no debe usarse para decisiones clinicas.
- Sesgo de clase en los datos: el 92% de los ejemplos de dev son "present" (1605 de 1748), lo que explica que la exactitud sea enganosamente alta (siempre "present" logra 0.918) y que macro-F1 sea la metrica relevante.
- La clase "uncertain" es la mas debil: F1 0.692 en dev con solo 26 ejemplos de soporte y F1 0.615 en test; su fiabilidad es limitada.
- Alcance de entidades restringido: los tipos nunca negados o inciertos en el entrenamiento (Date, Duration, Lab_value, Outcome, Time) estan fuera de alcance y no deben clasificarse con este modelo.
- Dependencia del span: el modelo exige las posiciones exactas de inicio y fin de la entidad; errores en la deteccion previa de entidades degradan la clasificacion.
- Solo ingles; no hay soporte multilingue, ni en castellano.
- Entrenado con 200 documentos de un unico corpus (MACCROBAT2020); la generalizacion a otros dominios clinicos o formatos de informe no esta validada.
- Revision independiente limitada: 30 documentos en test, incertidumbre apreciable en el IC de macro-F1 (0.758-0.885), y un unico run con semilla 0 (aunque se reporta la media de 3 semillas en dev).
- Restricciones de licencia: el modelo se publica con CC BY 4.0, que permite uso comercial con atribucion; el modelo base BiomedBERT es MIT y el corpus MACCROBAT2020 es CC BY 4.0. Conviene respetar la atribucion en ambos.
- Requiere codigo externo del autor (paquete GitHub con licencia MIT) para cargar el modelo; no es un checkpoints estandar de transformers.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos "present"/"absent" en contextos linguisticos no vistos; umbralizar y muestrear para revision manual en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intrinsicvardhan/clinical-context-pubmedbert
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Repositorio del proyecto (codigo, experimentos y evaluacion, MIT): https://github.com/aadityadas-procDNA/clinical-insights-pipeline
- Dataset MACCROBAT2020 (figshare, CC BY 4.0): https://doi.org/10.6084/m9.figshare.9764942.v2
