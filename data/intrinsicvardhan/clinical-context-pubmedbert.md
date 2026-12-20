# intrinsicvardhan/clinical-context-pubmedbert

## Resumen

Clinical context classifier (PubMedBERT, entity markers) es un modelo de clasificacion de texto desarrollado por el usuario intrinsicvardhan, derivado mediante ajuste fino de `microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext` (BERT-base). Resuelve una tarea concreta de procesamiento de lenguaje natural clinico: dado un texto en ingles y un fragmento (span de caracteres) que corresponde a una entidad clinica, determinar si el texto afirma que esa entidad esta **presente**, **ausente** (negada) o es **incierta** (con hedge o posibilidad).

La arquitectura es un encoder BERT-base (109,5 millones de parametros) con marcadores de entidad `[E]` y `[/E]` insertados alrededor del span, y una cabeza de clasificacion lineal que opera sobre el estado oculto del token marcador `[E]`. El modelo se entrena con 8.979 ejemplos extraidos de MACCROBAT2020, un corpus de 200 informes de caso clinico en ingles anotados en formato brat. La longitud maxima de entrada es de 192 tokens, recortados alrededor de la entidad.

Es relevante porque la deteccion de negacion y de incertidumbre es un paso critico en pipelines de extraccion de informacion clinica: sin ella, un sistema puede interpretar "no se observo neumotorax" como evidencia de neumotorax. El modelo reporta un macro-F1 de 0,826 en el conjunto de test (1.786 ejemplos, 30 documentos no vistos), frente a 0,638 de las reglas ConText extendidas, con una ganancia pre-registrada de +0,188 macro-F1 (IC 95 % +0,080 a +0,276). Se distribuye como artefacto de investigacion, no para decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (encoder transformer) con marcadores de entidad `[E]` / `[/E]` y cabeza de clasificacion lineal |
| Parametros totales | 109.486.083 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (max_length, recortados alrededor de la entidad) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Pipeline | text-classification |
| Modelo base | microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext |
| Tamano del repositorio | 0,4 GB |
| Etiquetas de salida | present, absent, uncertain |

## Arquitectura y entrenamiento

El modelo es un clasificador de tres clases construido sobre un encoder BERT-base preentrenado en dominio biomedico (PubMedBERT). La entrada es una frase con el span de la entidad marcado mediante los tokens especiales `[E]` y `[/E]`; la representacion final se obtiene del estado oculto en la posicion del token `[E]`, que pasa por una capa lineal que produce las tres probabilidades (present, absent, uncertain). No se usa `transformers.AutoModel`: el autor expone un modulo PyTorch propio (`clinical_insights.context.model.ContextClassifier`, de unas 100 lineas) que carga `config.json`, `tokenizer.json` y `model.safetensors` sin descargar los pesos del modelo base.

El entrenamiento usa MACCROBAT2020 (200 informes de caso clinico en ingles, anotados en brat, licencia CC BY 4.0), con un ejemplo por evento anotado. La etiqueta se deriva del atributo `POLARITY`: `NEG` se mapea a absent; `UNCERTAIN`, `MAYBE_POS` y `MAYBE_NEG` a uncertain; la ausencia de polaridad a present. El split se hace por documento para evitar fuga entre particiones. Los tipos de entidad que nunca aparecen negados ni inciertos en entrenamiento (Date, Duration, Lab_value, Outcome, Time) quedan fuera del alcance. El conjunto de entrenamiento tiene 8.979 ejemplos (8.045 present, 770 absent, 164 uncertain). Se optimiza con AdamW, learning rate 3e-05, batch size 16, 4 epocas, semilla 0, y se conserva la epoca con mejor macro-F1 en dev (epoca 4). El entrenamiento completo se ejecuto en una Tesla T4 en 258 segundos.

## Capacidades

- Clasificacion de estado de asercion clinica en tres clases: present, absent y uncertain.
- Deteccion de negacion (absent) y de hedging/incertidumbre (uncertain) sobre entidades clinicas en texto biomedico en ingles.
- Funcionamiento a nivel de entidad: requiere la frase y el span de caracteres de la entidad, no solo el texto completo.
- Manejo de casos sin palabra de negacion textual cerca de la entidad: recall de absent de 0,806 frente a 0,514 de las reglas extendidas (n = 72).
- Salida con probabilidades por clase (`scores` para present, absent y uncertain).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Extraccion de informacion clinica: integrar el clasificador como paso posterior a un NER biomedico para etiquetar cada entidad detectada como presente, ausente o incierta antes de poblar una base de datos de pacientes. Es adecuado porque opera sobre spans concretos y esta entrenado en informes de caso clinico reales.
- Filtrado de hallazgos negados en sistemas de alerta: descartar entidades marcadas como absent (por ejemplo, "no evidence of pneumothorax") para evitar falsas alarmas en paneles de monitorizacion.
- Deteccion de incertidumbre para revision humana: enrutar a revision manual las entidades clasificadas como uncertain (por ejemplo, "suspicious for metastasis"), donde el modelo alcanza F1 de 0,615 en test.
- Analisis de informes radiologicos y de laboratorio: procesar texto libre en ingles para separar hallazgos confirmados de descartados, con una precision de 0,991 en la clase present en dev.
- Construccion de cohortes de investigacion: aplicar el clasificador sobre notas clinicas anonimizadas para seleccionar pacientes con una condicion presente y excluir los casos negados o dudosos.
- Evaluacion comparativa de reglas vs modelos: usar el modelo como referencia frente a sistemas basados en reglas ConText (medspaCy), dado que el autor publica la comparacion emparejada a nivel de documento.
- Prototipado de bajo coste: el modelo cabe en una GPU consumer y se entrena en minutos en una T4, lo que permite reentrenar o ajustar sobre corpus propios pequenos (a partir de ~1.000 ejemplos el macro-F1 en dev supera 0,79).

## Benchmarks y rendimiento

Resultados en el conjunto de test (1.786 ejemplos dentro del alcance, 30 documentos no vistos), puntuados una sola vez tras congelar el plan de evaluacion:

| Metodo | Macro-F1 test | IC 95 % | F1 absent | F1 uncertain |
|---|---|---|---|---|
| Siempre "present" | 0,315 | 0,310–0,319 | 0,000 | 0,000 |
| Reglas ConText (medspaCy por defecto) | 0,577 | 0,514–0,659 | 0,655 | 0,118 |
| Reglas ConText extendidas | 0,638 | 0,572–0,713 | 0,721 | 0,227 |
| Este modelo | 0,826 | 0,758–0,885 | 0,879 | 0,615 |

Comparacion primaria pre-registrada frente a las reglas extendidas: +0,188 macro-F1 (IC 95 % +0,080 a +0,276, bootstrap emparejado a nivel de documento). Precision global (accuracy) de 0,967. Recall de absent sin palabra de negacion textual cerca de la entidad: 0,806 para este modelo frente a 0,514 para las reglas extendidas (n = 72).

Resultados en dev (1.748 ejemplos dentro del alcance):

| Etiqueta | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| present | 0,991 | 0,988 | 0,989 | 1605 |
| absent | 0,878 | 0,923 | 0,900 | 117 |
| uncertain | 0,692 | 0,692 | 0,692 | 26 |

Macro-F1 en dev de 0,861 y accuracy de 0,979. El autor senala que el macro-F1 es la metrica principal porque el 92 % de los ejemplos de dev son present (responder siempre "present" ya da 0,918 de accuracy pero solo 0,319 de macro-F1). Media de 3 semillas en dev: 0,855 (rango 0,846–0,861).

Curva de aprendizaje (subconjuntos aleatorios de entrenamiento, macro-F1 en dev):

| Ejemplos de entrenamiento | Macro-F1 medio | Rango | Semillas claramente mejores / peores |
|---|---|---|---|
| 50 | 0,411 | 0,329–0,458 | 0 / 3 |
| 100 | 0,459 | 0,319–0,577 | 0 / 3 |
| 200 | 0,579 | 0,543–0,627 | 0 / 2 |
| 500 | 0,724 | 0,675–0,753 | 0 / 0 |
| 1.000 | 0,792 | 0,734–0,854 | 2 / 0 |
| 2.000 | 0,796 | 0,779–0,812 | 1 / 0 |
| 8.979 | 0,855 | 0,846–0,861 | 3 / 0 |

Comprobacion de exportacion: tras la conversion a safetensors, el archivo recargado en CPU (torch 2.16.0+cpu) coincide con las predicciones de dev del entrenamiento en el 100,00 % de los ejemplos (macro-F1 0,861 frente a 0,861).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 109,5 millones de parametros, el modelo en fp32 ocupa aproximadamente 0,44 GB de pesos, y en fp16 aproximadamente 0,22 GB, mas el overhead de activaciones para secuencias de hasta 192 tokens.
- GPU recomendadas: el autor entreno en una Tesla T4 (258 s para 4 epocas); cualquier GPU con al menos ~2 GB de VRAM es suficiente para inferencia en fp16.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; tambien en CPU.
- Opciones de despliegue: el modelo no se carga con `transformers.AutoModel`, sino mediante el modulo propio `clinical_insights.context.model.ContextClassifier` (repositorio del proyecto privado en el momento de la publicacion). No hay informacion sobre integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible; solo se reporta el tiempo de entrenamiento (258 s en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clinical-context-pubmedbert (este modelo) | 109,5 M | 192 tokens | 0,826 | cc-by-4.0 | Hugging Face |
| Reglas ConText (medspaCy por defecto) | no aplica (basado en reglas) | no aplica | 0,577 | no disponible | medspaCy |
| Reglas ConText extendidas | no aplica (basado en reglas) | no aplica | 0,638 | no disponible | no disponible |
| Clasificador trivial "siempre present" | no aplica | no aplica | 0,315 | no aplica | no aplica |

No se dispone de datos de otros modelos neuronales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de dev son optimistas: la epoca se eligio sobre dev y las reglas extendidas se escribieron tras leer errores de dev; la comparacion limpia es la del conjunto de test.
- Un solo modelo entrenado: solo se reporta la semilla 0 como modelo publicado (aunque se ofrecen medias de 3 semillas en dev).
- Artefacto de investigacion: el autor indica explicitamente que no es para decisiones clinicas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza; la clase uncertain tiene el F1 mas bajo (0,615 en test) y solo 164 ejemplos de entrenamiento.
- Alcance limitado: solo ingles; solo entidades de tipos que aparecen negadas o inciertas en entrenamiento (Date, Duration, Lab_value, Outcome y Time quedan fuera).
- Dependencia de codigo externo: no se carga con `transformers.AutoModel`; requiere el paquete del proyecto, cuyo repositorio estaba privado en el momento de la publicacion.
- Licencia: cc-by-4.0, que permite uso comercial con atribucion; el modelo base (PubMedBERT) tiene licencia MIT.
- No hay informacion sobre sesgos, cuantizacion ni despliegue en servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/intrinsicvardhan/clinical-context-pubmedbert
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Dataset MACCROBAT2020 (figshare): https://doi.org/10.6084/m9.figshare.9764942.v2
- Repositorio del proyecto: privado en el momento de la publicacion, se enlazara cuando se publique (segun la model card).
