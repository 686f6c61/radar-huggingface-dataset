# JJukic22/fact-attack-bge-m3-ost

## Resumen

fact-attack-bge-m3-ost es un modelo de embeddings multilingue derivado de BAAI/bge-m3, afinado por JJukic22 para una tarea muy concreta: localizar, dentro de los folletos oficiales de votacion suizos (Abstimmungsbüchlein, explications du Conseil federal, spiegazioni del Consiglio federale), la votacion y el pasaje que mejor se relacionan con una afirmacion politica en aleman, frances o italiano. Forma parte del agente de verificacion de afirmaciones *Fact Attack*, desarrollado en el modulo «Generative KI und Agentensysteme» de la FHNW (semestre de otono de 2026), y su funcion es alimentar de contexto a otro modelo (Apertus) que decide si el folleto respalda o contradice la afirmacion.

Tecnicamente es un encoder XLM-RoBERTa de 567.754.752 parametros (unos 568 millones), con ventana de secuencia de 512 tokens durante el entrenamiento, entrenado con Sentence Transformers y la perdida MultipleNegativesRankingLoss sobre tripletas con negativos duros. El ajuste fino es ligero (3 epocas, learning rate 2e-5, una GPU en CSCS Clariden, unos dos minutos de computo) y parte de los pesos de bge-m3, por lo que hereda su soporte multilingue amplio aunque solo se haya evaluado en de, fr e it.

Su relevancia es acotada pero clara: demuestra que un ajuste fino pequeno y bien dirigido sobre un dataset de dominio (1.488 afirmaciones sobre 20 fechas de votacion) mejora de forma medible la recuperacion frente al modelo base, especialmente en italiano (de 0,703 a 0,802 de acierto en la votacion correcta). No es un modelo generativo ni un verificador de hechos: es un componente de recuperacion dentro de un pipeline mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, base de BAAI/bge-m3) |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max sequence length de entrenamiento); contexto nativo de bge-m3 no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | de, fr, it (entrenado y evaluado); herencia multilingue de bge-m3 no medida |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 2,3 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder bi-direccional de la familia XLM-RoBERTa, inicializado desde BAAI/bge-m3 y entrenado con la libreria sentence-transformers. La perdida es MultipleNegativesRankingLoss en modo cacheado, con batch size 128, negativos en el lote y negativos duros, 3 epocas, learning rate 2e-5 y longitud maxima de secuencia 512. El entrenamiento completo se ejecuto en una sola GPU del cluster CSCS Clariden en aproximadamente dos minutos.

Los datos proceden del dataset OST (OSTswiss/MNLIoverSwissVotingBooklets): 1.488 afirmaciones sobre 20 fechas de votacion, restringidas a las etiquetadas como *entailment* o *contradiction* (las neutrales se descartaron porque a menudo aluden a contenido ausente del folleto). La particion se hace por fecha de votacion: 13 fechas (2020-2025) para entrenamiento y 2 fechas (marzo y junio de 2026) para validacion; las fechas de test de OST y la votacion reservada del 27 de septiembre de 2026 nunca se usaron. Cada afirmacion genera tres tripletas, una por idioma del folleto, con el fragmento de la votacion correcta que cubre la referencia oro y el fragmento mas similar de otra votacion como negativo duro. Se eliminaron las afirmaciones cuya referencia aparece tambien en otros folletos (texto plantilla). Resultado: 1.518 tripletas de entrenamiento (506 afirmaciones) y 306 de validacion (102 afirmaciones). La precision de tripletas en validacion subio de 0,64 a 0,80.

Una innovacion practica es el uso de prefijos estilo E5 que el agente espera en produccion: `query: ` para afirmaciones y `passage: ` para texto del folleto, con embeddings normalizados y similitud por producto escalar. No se menciona RLHF ni DPO; es ajuste fino supervisado puro sobre pares de recuperacion.

## Capacidades

- Generacion de embeddings de frases y pasajes para busqueda semantica y recuperacion densa (retrieval).
- Similitud entre una afirmacion politica y fragmentos de folletos oficiales de votacion en aleman, frances e italiano.
- Recuperacion cross-lingue: la afirmacion puede estar en un idioma y el pasaje en otro, ya que las tripletas incluyen las tres versiones linguisticas.
- Discriminacion entre la votacion correcta y votaciones distintas gracias a los negativos duros intra-dominio.
- Integracion con text-embeddings-inference y endpoints compatibles, lo que facilita el despliegue como servicio de embeddings.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es exclusivamente un encoder de recuperacion.
- No emite juicios de veracidad; su salida es una puntuacion de similitud.

## Casos de uso

- Verificacion de afirmaciones sobre votaciones suizas: el modelo recupera el pasaje del folleto oficial mas proximo a una afirmacion ciudadana o periodistica, que despues se pasa a un LLM (Apertus en el pipeline original) para clasificar si la respalda o la contradice.
- Busqueda de fuente en herramientas de fact-checking: dado un texto en frances, localizar el fragmento equivalente en el folleto aleman o italiano, aprovechando el entrenamiento cross-lingue con tripletas por idioma.
- Asistencia a redacciones y medios: indexar los folletos de varias fechas de votacion y ofrecer al periodista el pasaje exacto y la votacion a la que pertenece una afirmacion, con la votacion correcta en primera posicion en torno al 65-81 % de los casos segun idioma.
- Construccion de un RAG especializado en material civico oficial: usar los embeddings como capa de recuperacion sobre un corpus acotado de folletos, con prefijos `query: ` y `passage: ` y similitud por producto escalar de vectores normalizados.
- Investigacion en NLP politica multilingue: servir de baseline afinado para experimentos de recuperacion de evidencia en un dominio con vocabulario juridico-administrativo y estructura repetitiva.
- Despliegue como microservicio de embeddings: al ser compatible con text-embeddings-inference y pesar 2,3 GB en safetensors, puede servirse en una GPU modesta para alimentar un buscador interno o una demo docente.
- Filtrado previo en pipelines de moderacion de desinformacion: reducir el espacio de candidatos antes de un verificador generativo, bajando el coste de inferencia del LLM.

## Benchmarks y rendimiento

Los unicos datos publicados miden la proporcion de afirmaciones cuya votacion correcta queda en primera posicion en la busqueda de votaciones del agente (indice sobre folletos en de, fr e it, solo afirmaciones respaldadas y contradichas). Se comparan dos ejecuciones de entrenamiento (semillas 42 y 7) que coinciden en un margen de dos puntos; la tabla muestra la semilla 42, el modelo publicado.

| Conjunto de afirmaciones | bge-m3 | este modelo |
|---|---|---|
| Fechas de test de OST, aleman (89) | 0,753 | 0,809 |
| Fechas de test de OST, frances (75) | 0,600 | 0,653 |
| Fechas de test de OST, italiano (91) | 0,703 | 0,802 |
| Votacion reservada 27.09.2026, aleman (20) | 0,85 | 0,85 |
| Votacion reservada 27.09.2026, frances (20) | 0,55 | 0,55 |
| Votacion reservada 27.09.2026, italiano (20) | 0,70 | 0,75 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,3-3 GB en fp32 para los 568 millones de parametros mas overhead de activaciones; en fp16 aproximadamente 1,2-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; A100, H100 o L4 para servicio de alto throughput con text-embeddings-inference.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU para volumenes bajos.
- Opciones de despliegue: sentence-transformers (Python), text-embeddings-inference (endpoints compatibles), y cualquier servidor de embeddings que cargue safetensors; no se menciona soporte GGUF ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento completo requirio unos dos minutos en una GPU de CSCS Clariden, lo que sugiere un coste de inferencia bajo, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento en la tarea |
|---|---|---|---|---|---|
| fact-attack-bge-m3-ost | 567.754.752 | 512 tokens (entrenamiento) | de, fr, it (evaluado) | MIT | 0,809 / 0,653 / 0,802 (de/fr/it, test OST) |
| BAAI/bge-m3 | no disponible en la informacion | no disponible en la informacion | multilingue amplio | MIT | 0,753 / 0,600 / 0,703 (de/fr/it, test OST) |
| Otros encoders multilingues (p. ej. multilingual-e5, paraphrase-multilingual) | no disponible | no disponible | multilingue | variable | no disponible; no evaluados en esta tarea |

La comparacion directa solo es posible con el modelo base, ya que el autor no publica resultados frente a otros encoders. La mejora sobre bge-m3 es de +5,6 puntos en aleman, +5,3 en frances y +9,9 en italiano en las fechas de test de OST, y de +5 puntos en italiano en la votacion reservada, sin cambios en aleman y frances en ese ultimo conjunto.

## Limitaciones y advertencias

- Entrenado y medido sobre afirmaciones en el estilo de OST, que a menudo citan su fuente («Segun el resumen...»); las afirmaciones libres de ciudadanos no se han medido.
- Datos escasos: unas 500 afirmaciones de entrenamiento. La votacion reservada tiene solo 20 afirmaciones por idioma, de modo que una sola afirmacion equivale a cinco puntos porcentuales.
- El modelo encuentra pasajes, no decide si una afirmacion es verdadera. Sus predicciones describen la relacion entre una afirmacion y el folleto oficial y no constituyen asesoramiento politico.
- Cobertura linguistica limitada en la practica a de, fr e it; el rendimiento en otros idiomas heredado de bge-m3 no se ha evaluado.
- Ventana de 512 tokens en entrenamiento: pasajes mas largos deben trocearse, lo que puede fragmentar referencias.
- Riesgo de falsos positivos por solapamiento lexico en textos plantilla, aunque el autor elimino las afirmaciones con referencias repetidas entre votaciones.
- Licencia MIT, que permite uso comercial, pero sin garantias del autor ni soporte; el modelo se publico con 0 descargas y 0 likes en el momento de la consulta.
- No apto para generacion de texto ni para tareas fuera de la recuperacion densa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JJukic22/fact-attack-bge-m3-ost
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Dataset de entrenamiento: https://huggingface.co/datasets/OSTswiss/MNLIoverSwissVotingBooklets
- Documentacion de sentence-transformers: https://www.sbert.net/
- Documentacion de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
