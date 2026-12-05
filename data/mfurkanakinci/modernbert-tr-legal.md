# mfurkanakinci/modernbert-tr-legal

## Resumen

modernbert-tr-legal es un modelo de lenguaje enmascarado (fill-mask) especializado en turco juridico, desarrollado por mfurkanakinci. Se trata de un ajuste por adaptacion de dominio del modelo base ytu-ce-cosmos/modernbert-tr-base, al que se ha sometido a un preentrenamiento adicional corto con corpus de sentencias judiciales y textos legales turcos. El objetivo es cubrir una carencia concreta: el modelo base domina el turco general pero no ha visto lenguaje forense, por lo que falla en colocaciones tipicas de sentencias ("geregi gorusuldu", "dosya kapsamina gore") y en inferencias que dependen del rol procesal de las partes.

Arquitectonicamente es un transformer encoder de tipo ModernBERT con 149,4 millones de parametros, 22 capas y un vocabulario de 50.008 tokens, manteniendo intactos tanto el tokenizador como la arquitectura del modelo base. El contexto maximo es de 8.192 tokens, lo que permite procesar resoluciones judiciales largas en una sola pasada. La licencia es Apache 2.0.

Su relevancia practica es acotada pero clara: sirve como componente de representacion linguistica para tareas de NLP juridico turco (clasificacion, extraccion, recuperacion), y como sustituto directo del modelo base sin cambios de codigo. El autor documenta mejoras sustanciales en perplexity sobre texto juridico no visto (de 3,30 a 1,96) sin degradacion en turco general (6,27 en ambos casos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), 22 capas |
| Parametros totales | 149.378.392 (aprox. 150 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantizacion no documentada por el autor) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 50.008 tokens (sin cambios respecto al base) |
| Tamano del repositorio | 0,6 GB |
| Tarea | fill-mask (masked language modeling) |
| Modelo base | ytu-ce-cosmos/modernbert-tr-base (revision d16b9da8) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 22 capas y 150 millones de parametros, con tokenizador y arquitectura identicos al base. La adaptacion de dominio consistio en un preentrenamiento adicional con objetivo de modelado de lenguaje enmascarado (MLM), con una tasa de mascara del 30 %, secuencias de 1.024 tokens, 3.000 pasos y 512 secuencias por paso. Se empleo una tasa de aprendizaje de 1e-4 con 100 pasos de calentamiento, mantenida constante hasta el paso 1.500 y posteriormente decaida hasta cero. En total, el modelo vio 1,57 mil millones de tokens, equivalentes al 42 % aleatorio de un pool de 3,72 mil millones de tokens y 5,03 millones de documentos.

La composicion del corpus es marcadamente forense: Yargitay (39 %), juzgados de primera instancia (21 %), Danistay (18 %), tribunales regionales de apelacion (14 %), TEDH en ingles (2 %) y el resto repartido entre otros altos tribunales y legislacion. Para evitar filtraciones en la evaluacion se excluyeron 13.967 sentencias y 413 articulos legales, y se descartaron resoluciones de menos de 200 caracteres y duplicados exactos. No se documenta uso de RLHF ni DPO, algo coherente con un modelo exclusivamente encoder y de tarea fill-mask. El checkpoint final se selecciono con una regla fijada antes de ver resultados: entre los que no empeoraban la perplexity en turco general, el de menor perplexity juridica.

## Capacidades

- Relleno de mascaras (fill-mask) en texto juridico turco: predice el token oculto en sentencias, articulos legales y resoluciones.
- Modelado de colocaciones forenses: aprende formulas fijas del discurso judicial turco que el modelo base no reconoce.
- Inferencia sensible al rol procesal: distingue, por ejemplo, si el recurso de casacion lo interpone la parte demandante o la demandada y ajusta la prediccion en consecuencia.
- Representacion contextual para tareas downstream: al ser un encoder, sirve como extractor de embeddings para clasificacion, NER o recuperacion juridica.
- Procesamiento de documentos largos: ventana de 8.192 tokens, suficiente para resoluciones extensas en una sola pasada.
- No soporta generacion de texto libre, tool calling, agentes ni vision; es exclusivamente un modelo de relleno de mascaras.
- Capacidad multilingue limitada al turco; el corpus incluye un 2 % de TEDH en ingles, pero el modelo no esta disenado para ese idioma.

## Casos de uso

- Clasificacion de parrafos en sentencias: usar los embeddings del encoder para determinar si un fragmento corresponde a la opinion del tribunal o a la cita de las partes, una de las tareas que el autor probo (sin mejora demostrada frente al base, pero sin degradacion).
- Deteccion y normalizacion de citas legales: identificar referencias a articulos (TMK, TBK, TCK) y su funcion argumentativa dentro del texto, aprovechando el conocimiento del vocabulario juridico adquirido.
- Recuperacion de jurisprudencia: generar representaciones densas de sentencias para busqueda semantica en un corpus de Yargitay o Danistay, con contexto de 8.192 tokens que evita truncar resoluciones.
- Preprocesamiento para pipelines de analisis legal: completar o corregir terminos en documentos OCRizados o mal transcritos usando fill-mask sobre contextos juridicos.
- Anonimizacion asistida: detectar y validar nombres, fechas y referencias en resoluciones antes de publicarlas, apoyandose en la representacion contextual del encoder.
- Investigacion academica en NLP juridico turco: punto de partida para fine-tuning en tareas de extraccion de informacion, al estar adaptado al dominio y compartir interfaz con el base.
- Generacion de plantillas y formularios judiciales: sugerir la formula correcta en huecos de escritos procesales ("dosya [MASK] gore"), donde el modelo muestra alta confianza en colocaciones tipicas.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), que ademas no aplican a un encoder fill-mask. Los datos disponibles son evaluaciones propias de perplexity y de acierto en relleno de mascaras.

Perplexity (menor es mejor), medida sobre 2.000 secuencias juridicas no vistas y 1.000 secuencias de Wikipedia turca:

| Modelo / paso | Hukuk (juridico) | Turkce general |
|---|---|---|
| Base (paso 0) | 3,295 | 6,274 |
| Paso 1.000 | 2,103 | 6,106 |
| Este modelo (paso 3.000) | 1,961 | 6,274 |

Relleno de mascaras en 25 frases juridicas con respuesta conocida:

| Metrica | Base | Este modelo |
|---|---|---|
| Aciertos en primera prediccion | 17/25 | 23/25 |
| Probabilidad media de la respuesta correcta | 0,66 | 0,86 |

Reconstruccion de articulos legales (434 fragmentos enmascarados de 10 articulos):

| Conjunto | Base | Este modelo |
|---|---|---|
| TMK m. 2 | 83 % | 96 % |
| TMK m. 6 | 81 % | 90 % |
| TBK m. 1 | 82 % | 86 % |
| TBK m. 49 | 91 % | 98 % |
| TBK m. 112 | 80 % | 97 % |
| TCK m. 21 | 89 % | 90 % |
| TCK m. 81 | 88 % | 88 % |
| HMK m. 27 | 78 % | 99 % |
| Anayasa m. 36 | 90 % | 97 % |
| FSEK m. 8 | 78 % | 78 % |
| Total | 84 % | 91 % |

El autor advierte que estos articulos estaban en el corpus de entrenamiento, por lo que la cifra esta inflada. En un conjunto fuera de distribucion (tres reglamentos, dos resoluciones de la autoridad de proteccion de datos y una del organismo de competencia, 672 fragmentos) la diferencia casi desaparece: 82 % frente a 84 %, con mejora apreciable solo en la resolucion del organismo de competencia (59 % frente a 64 %).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,6 GB de pesos; en fp16, alrededor de 0,3 GB. Con overhead de activaciones para secuencias de 8.192 tokens, el consumo realista se situa en 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060 (12 GB), RTX 4060, RTX 4090 o incluso una GPU integrada con suficiente memoria pueden ejecutarlo. Para lotes grandes en produccion, A100 o H100 aportan margen pero no son necesarias.
- Cabe holgadamente en GPU consumer; tambien puede ejecutarse en CPU con latencias aceptables para inferencia por lotes.
- Opciones de despliegue: transformers (pipeline fill-mask), Text Embeddings Inference (TEI) para servir embeddings, ONNX Runtime para optimizacion, y vLLM o TGI no estan orientados a encoders fill-mask, por lo que no son la via natural.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano (150 M de parametros) se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-tr-legal | 149 M | 8.192 | Juridico turco | Apache 2.0 | Hugging Face |
| ytu-ce-cosmos/modernbert-tr-base | 149 M | 8.192 | Turco general | no disponible en la informacion | Hugging Face |
| BERTurk (dbmdz/bert-base-turkish-cased) | 110 M | 512 | Turco general | no disponible en la informacion | Hugging Face |
| XLM-RoBERTa base | 278 M | 512 | Multilingue | no disponible en la informacion | Hugging Face |

Frente al modelo base, la comparativa es directa: misma arquitectura, mismo tokenizador y mismo contexto, con perplexity juridica reducida de 3,30 a 1,96 y sin perdida en turco general. Frente a BERTurk o XLM-RoBERTa, la ventaja es la ventana de 8.192 tokens y la adaptacion al dominio legal turco; la desventaja es que no hay benchmarks publicados que permitan comparar en tareas downstream estandar.

## Limitaciones y advertencias

- No es un modelo generativo: solo rellena mascaras. No puede usarse para chat, resumen, traduccion ni generacion de texto.
- Las mejoras en tareas downstream no estan demostradas: en tres clasificadores juridicos entrenados con la misma receta, la diferencia frente al base quedo dentro del margen de error de la medicion.
- El rendimiento decae fuera de distribucion: en reglamentos y resoluciones de organismos reguladores la mejora es marginal (82 % frente a 84 %), y en algunas resoluciones apenas hay diferencia.
- Riesgo de reproduccion de datos personales: el corpus de entrenamiento son sentencias judiciales que pueden contener informacion personal; el modelo puede regenerar expresiones literales de los textos de entrenamiento al rellenar mascaras.
- Sesgos: no documentados por el autor, pero el corpus esta dominado por decisiones de Yargitay y Danistay, lo que puede reflejar sesgos de esas jurisdicciones.
- Limitacion idiomatica: disenado solo para turco; el 2 % de corpus en ingles no implica capacidad real en ese idioma.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el tratamiento de datos personales presentes en el corpus.
- El checkpoint se selecciono con una regla fijada a priori, pero el autor reconoce que el modelo no es superior al base en todos los casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mfurkanakinci/modernbert-tr-legal
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
