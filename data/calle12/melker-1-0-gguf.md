# cAlle12/Melker-1.0-GGUF

## Resumen

Melker 1.0 es un ajuste fino en sueco de Hemma v0.7 (a su vez basado en Gemma 4 12B de Google), desarrollado por un particular bajo el identificador cAlle12 y entrenado con GPUs gratuitas mediante QLoRA. El objetivo es mejorar el rendimiento en tareas específicas del sueco (reconocimiento de nombres, gramática, comprensión lectora, razonamiento y lógica) sobre el modelo base, con especial énfasis en los formatos del conjunto de evaluación EuroEval.

El modelo tiene 12 mil millones de parámetros y se distribuye aquí en formato GGUF cuantizado para su uso con llama.cpp, LM Studio y Ollama. Solo genera texto en sueco. Su relevancia radica en mostrar el resultado de un proceso de ajuste fino accesible (QLoRA en Kaggle con 2 GPUs T4) sobre un modelo de 12B, con resultados reportados en pruebas suecas de EuroEval que mejoran sustancialmente al modelo base en varias tareas, aunque con regresiones en conocimiento factual de Suecia y en seguimiento de instrucciones.

El repositorio tiene un tamaño de 17,2 GB y no cuenta todavía con descargas ni valoraciones públicas. La licencia es la de Gemma, lo que condiciona su uso comercial según los términos de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 12B como base; ajuste fino con QLoRA) |
| Parametros totales | 12 000 millones (12B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (recomendada) y Q4_K_M; otras variantes GGUF no confirmadas |
| Idiomas soportados | sueco (sv) |
| Licencia | Gemma |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Melker 1.0 se construye mediante QLoRA de rango 16 aplicado a Hemma v0.7 (Gemma 4 12B, de NAISS). El entrenamiento se realizó en tres fases sobre Kaggle con dos GPUs T4: una primera fase de unos 20 000 ejemplos, una segunda de 7 360 ejemplos y una tercera breve de 196 preguntas de nombre de modelo y 610 ejemplos repetidos para enseñarle su propia identidad. Los datos proceden de geradores propios (lógica, pronombres, herramientas, preguntas sobre Suecia y valoraciones) y de corpus abiertos: sueco-ner-corpus (CC BY 4.0), UNER Swedish-PUD (CC BY-SA 4.0), actas del parlamento sueco (documentos públicos), UD Swedish-PUD (CC BY 4.0 / CC BY-SA 4.0), SweQUAD-MC (CC BY 4.0) y SQuAD v2 traducido al sueco (Apache 2.0 / CC BY-SA 4.0).

El autor declara que no se empleó material de SUC 3, UD Swedish-Talbanken, SweReC, Skolprov ni Winogrande, y que la búsqueda de coincidencias de ocho o más palabras consecutivas entre entrenamiento y fuentes de los exámenes dio 0 de 6 038 textos en Talbanken, 0 de 545 en Skolprov, 0 de 5 001 en MultiWikiQA, 0 de 1 280 en Zebra y un máximo de 5 de 71 915 en SUC 3. No hubo RLHF ni DPO reportados; el ajuste se realizó sobre datos supervisados generados en parte por el propio modelo base.

## Capacidades

- Generación de texto en sueco (único idioma declarado).
- Reconocimiento de nombres y entidades en texto sueco.
- Corrección de gramática y ortografía sobre texto sueco.
- Comprensión lectora y preguntas de opción múltiple.
- Razonamiento lógico y resolución de acertijos, en particular las categorías del examen Zebra en sueco.
- Seguimiento de instrucciones (evaluado con MultiIFEval-sv, con regresión respecto al base).
- Llamada a herramientas (function calling) en sueco (evaluado con MultiBFCL-sv, con regresión respecto al base).
- Conocimiento factual sobre Suecia (evaluado con Swedish Facts, con regresión respecto al base).
- Las capacidades de imagen y audio no están probadas según el autor.

## Casos de uso

- Normalización y etiquetado de entidades en textos suecos: el autor reporta una mejora de 64,9 a 81,8 en SUC 3, lo que lo hace adecuado para pipelines de limpieza o indexación de documentos con nombres de personas y lugares.
- Corrección de gramática en herramientas de redacción en sueco: el salto de 43,5 a 59,1 en ScaLA-sv lo convierte en candidato para validadores de texto o editores asistidos.
- Comprensión lectora sobre documentación interna: MultiWikiQA-sv sube de 79,9 a 84,9, útil para sistemas de preguntas y respuestas sobre corpus organizativos en sueco.
- Clasificación de sentimiento en reseñas y comentarios: SweReC pasa de 70,5 a 73,8, aplicable a análisis de opiniones en plataformas comerciales suecas.
- Prototipos de asistentes conversacionales en sueco: al ser un GGUF de 12B se puede desplegar localmente con llama.cpp u Ollama para desarrolladores que quieran probar diálogos sin infraestructura cloud.
- Investigación sobre ajuste fino eficiente: el propio proceso (QLoRA rango 16, 2 GPUs T4, 20 000 + 7 360 ejemplos) sirve como referencia reproducible para evaluar metodologías de personalización de modelos de 12B.
- Tareas de razonamiento lógico en un contexto lúdico o educativo: el resultado de Zebra easy sv (54,8 a 97,4) resulta prometedor, aunque el autor advierte de que está sobreajustado al formato del examen.

## Benchmarks y rendimiento

Los datos son mediciones propias del autor con el código de EuroEval sobre la parte de práctica de los exámenes suecos, sin ejemplos en la pregunta. No son cifras oficiales de EuroEval. Se midieron antes del breve entrenamiento de nombre propio, con Hemma en formato Q6_K y el ajuste insertado al inicio, no con el archivo fusionado final.

| Prueba | Qué mide | Hemma v0.7 | Melker 1.0 |
|---|---|---|---|
| SweReC | sentimiento en reseñas | 70,5 | 73,8 |
| SUC 3 | nombres en texto | 64,9 | 81,8 |
| ScaLA-sv | gramática | 43,5 | 59,1 |
| MultiWikiQA-sv | comprensión lectora | 79,9 | 84,9 |
| Skolprov | conocimientos escolares | 45,7 | 55,4 |
| Swedish Facts | hechos sobre Suecia | 38,5 | 19,0 |
| Winogrande-sv | sentido común | 12,5 | 43,9 |
| Zebra easy sv | acertijos lógicos | 54,8 | 97,4 |
| MultiIFEval-sv | seguimiento de instrucciones | 90,0 | 87,4 |
| MultiBFCL-sv | llamadas a herramientas | 79,3 | 75,0 |

No se han publicado resultados de benchmarks adicionales fuera de los informados por el autor en la información disponible.

## Requisitos de hardware

- Un modelo de 12B en GGUF ocupa aproximadamente entre 6,5 y 8,5 GB en Q4_K_M y entre 9,5 y 11 GB en Q6_K, según el tamaño exacto de las matrices y el vocabulario; el repositorio declara 17,2 GB en total, lo que incluye varias cuantizaciones.
- Con Q4_K_M cabe en GPUs de consumo con 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4070 Ti), y muy justo en 8-10 GB si se reduce el contexto.
- Con Q6_K se recomienda una GPU de 16 GB o más (RTX 4060 Ti 16GB, RTX 4080, RTX 4090) o cuantizaciones mixtas.
- Para despliegue en servidor con mayor contexto y throughput, A100 40GB, H100 o L40S son opciones holgadas.
- Herramientas de despliegue compatibles: llama.cpp, LM Studio y Ollama (mencionadas por el autor); vLLM y TGI no están confirmados para este GGUF.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en pruebas suecas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Melker 1.0 (GGUF) | 12B | no disponible | Mejor en SUC 3, ScaLA-sv, MultiWikiQA-sv, ScaLA-sv, Winogrande-sv, Zebra; peor en Swedish Facts | Gemma | Hugging Face, GGUF |
| Hemma v0.7 | 12B | no disponible | Base; mejor en Swedish Facts, MultiIFEval-sv, MultiBFCL-sv | Gemma | Hugging Face |
| Gemma 4 12B | 12B | no disponible | Referencia general; no evaluado en el informe para estas pruebas | Apache 2.0 en Hugging Face | Hugging Face |

No hay otros modelos comparables suecos de tamaño similar con datos de benchmark disponibles en la información proporcionada.

## Limitaciones y advertencias

- Peor rendimiento que el modelo base en conocimiento factual sobre Suecia (19,0 frente a 38,5 en Swedish Facts); el autor advierte de que hay que verificar cualquier dato importante.
- Regresión en seguimiento de instrucciones (87,4 frente a 90,0) y en llamadas a herramientas (75,0 frente a 79,3).
- La puntuación en lógica está sobreestimada: se entrenó con acertijos generados por el propio autor del mismo tipo que los del examen Zebra.
- Puede generar código incorrecto; se cita un caso en el que una función de conteo de vocales en Python omitió las letras i, o, u y ä.
- Las capacidades de imagen y audio no están probadas, pese a que el modelo base Gemma 4 12B las incluye.
- Los resultados no son oficiales de EuroEval; fueron mediciones propias antes del entrenamiento de nombre propio.
- Licencia Gemma: el uso comercial depende de los términos de Google y no de la licencia del modelo base de Gemma 4 12B en Hugging Face, que figura como Apache 2.0.
- Solo soporta sueco; no hay evidencia de uso multilingüe.
- El autor no está afiliado a NAISS ni a Google.
- Longitud de contexto no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cAlle12/Melker-1.0-GGUF
- Modelo base completo: https://huggingface.co/cAlle12/Melker-1.0
- Hemma v0.7: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- EuroEval: https://euroeval.com
- Términos de la licencia Gemma: https://ai.google.dev/gemma/terms
- swedish-ner-corpus: https://github.com/klintan/swedish-ner-corpus
- UNER Swedish-PUD: https://github.com/UniversalNER/UNER_Swedish-PUD
- Actas del parlamento sueco: https://github.com/swerik-project/riksdagen-records
- UD Swedish-PUD: https://github.com/UniversalDependencies/UD_Swedish-PUD
- SweQUAD-MC: https://github.com/dkalpakchi/SweQUAD-MC
- SQuAD v2 en sueco: https://github.com/susumu2357/SQuAD_v2_sv
