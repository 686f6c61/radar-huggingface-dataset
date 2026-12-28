# Helsinki-NLP/opus-mt-bcl-es

## Resumen

`Helsinki-NLP/opus-mt-bcl-es` es un modelo de traduccion automatica neuronal desarrollado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce texto del bicolano (bcl), lengua regional de Filipinas, al castellano (es), y esta distribuido bajo licencia Apache 2.0.

Se trata de un modelo de tipo transformer-align con preprocesamiento basado en normalizacion y SentencePiece, entrenado sobre corpus paralelos del proyecto OPUS (incluido JW300). Su relevancia radica en que cubre un par linguistico de bajos recursos (bajo-resource) para el que existen muy pocas alternativas open source, y en que su licencia permisiva permite uso comercial e integracion en pipelines de produccion.

El modelo ocupa 0.9 GB en el repositorio de Hugging Face, esta disponible en formato original en el archivo `opus-2020-01-15.zip` y es compatible con la libreria `transformers` y con endpoints inference-compatible. La model card no declara idiomas adicionales ni datos de arquitectura detallados mas alla de los indicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer-align (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bicolano (bcl) como origen, castellano (es) como destino |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio de 0.9 GB; pesos originales en `opus-2020-01-15.zip`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Marian, tal como indica la etiqueta `marian` y la model card, en la variante `transformer-align`. El preprocesamiento combina normalizacion de texto y tokenizacion con SentencePiece, lo que permite segmentar el bicolano y el castellano con un vocabulario subword compartido.

El entrenamiento se realizo sobre corpus paralelos del proyecto OPUS; la model card cita explicitamente el conjunto de datos `opus` y el test set JW300.bcl.es, sobre el que se reportan metricas BLEU y chr-F. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los pesos originales publicados corresponden a la version `opus-2020-01-15`.

## Capacidades

- Traduccion automatica unidireccional de bicolano a castellano.
- Generacion de texto de tipo seq2seq (`text2text-generation`), con soporte para lotes de frases.
- Compatible con la libreria `transformers` y con la pipeline `translation`.
- Compatible con endpoints inference-compatible.
- No dispone de tool calling, function calling, modo de razonamiento, vision ni audio.
- No declara capacidades multilingues mas alla del par bcl-es.

## Casos de uso

- Traduccion de documentacion administrativa filipina: el modelo permite convertir textos oficiales redactados en bicolano al castellano para su revision por personal no bilingue, aprovechando que su licencia Apache 2.0 permite integracion en entornos gubernamentales o privados.
- Localizacion de contenido web regional: para sitios de noticias o portales locales filipinos, el modelo permite generar versiones en castellano de articulos en bicolano como paso previo a edicion humana.
- Traduccion de testimonios y entrevistas: en proyectos de investigacion social o linguistica, traducir transcripciones en bcl al castellano para analisis cualitativo en equipos hispanohablantes.
- Poblacion de memoria de traduccion: el modelo puede generar borradores con los que alimentar bases terminologicas y memorias de traduccion en pares bcl-es.
- Aplicaciones de atencion al ciudadano: en servicios que atiendan a comunidades bicolhablantes, el modelo puede ofrecer traduccion automatica de consultas hacia el castellano para su derivacion a asistentes humanos.
- Investigacion en traduccion de lenguas de bajos recursos: por su licencia acotada y su disponibilidad de metricas en JW300, sirve como linea base para comparar con modelos entrenados con nuevas tecnicas de data augmentation o transferencia.

## Benchmarks y rendimiento

| Test set | BLEU | chr-F |
|---|---|---|
| JW300.bcl.es | 37.0 | 0.551 |

Los resultados anteriores son los publicados por el autor en la model card. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0.9 GB, por lo que la huella en disquera y memoria es reducida.
- GPU recomendadas: no disponibles en la informacion aportada; por el tamano del repositorio, el modelo deberia ejecutarse en GPUs de gama media o consumer con facilidad, aunque no se han publicado recomendaciones del autor.
- Cabe en consumer GPU: previsiblemente si, dado el tamano del repositorio; no hay datos oficiales confirmados.
- Opciones de despliegue: `transformers` (pipeline `translation`), endpoints inference-compatible; no se documentan formatos GGUF ni despliegue con vLLM, llama.cpp o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay informacion suficiente en la documentacion aportada sobre modelos comparables del mismo par linguistico o de la misma familia OPUS-MT para establecer una tabla comparativa fiable. No disponible.

## Limitaciones y advertencias

- Traduccion unidireccional: solo traduce de bcl a es; no soporta la direccion inversa (es a bcl).
- Cobertura linguistica limitada: el autor declara unicamente los idiomas bcl y es; no hay garantia sobre variantes dialectales del bicolano.
- Riesgo de alucinacion: como todo modelo de traduccion neuronal, puede generar traducciones plausibles pero incorrectas, especialmente en frases largas o con terminologia especializada.
- Sesgos: no se han documentado analisis especificos de sesgo; el entrenamiento con JW300 puede introducir sesgos propios del corpus.
- Restricciones de licencia: Apache 2.0 es permisiva y permite uso comercial, pero el usuario debe evaluar cumplimiento de las condiciones de distribucion de OPUS.
- Uso en produccion: se recomienda revision humana en dominios sensibles (legal, medico) y evaluacion en el dominio concreto, ya que las metricas de la model card provienen exclusivamente del test set JW300.bcl.es.
- No hay datos sobre longitud maxima de contexto; conviene segmentar entradas largas manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bcl-es
- OPUS-MT train README (bcl-es): https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bcl-es/README.md
- Pesos originales (opus-2020-01-15.zip): https://object.pouta.csc.fi/OPUS-MT-models/bcl-es/opus-2020-01-15.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/bcl-es/opus-2020-01-15.test.txt
- Metricas del test set: https://object.pouta.csc.fi/OPUS-MT-models/bcl-es/opus-2020-01-15.eval.txt
- Paper de OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
