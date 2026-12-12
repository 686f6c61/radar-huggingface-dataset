# crozierm/eyes-and-ears-attribution

## Resumen

Eyes & Ears Attribution es un conjunto de pesos para Core ML derivado de ModernBERT-large, publicado por el usuario crozierm en Hugging Face. Su funcion es resolver la atribucion de hablante en dialogos literarios: dado un texto narrativo con lineas de dialogo, el modelo decide que personaje pronuncia cada intervencion y, ademas, identifica los personajes que aparecen en la obra. Es el motor que alimenta la funcion "Ensemble cast" de la aplicacion iOS Eyes & Ears, un lector de ebooks con lectura acompanada de caracter gratuito y no comercial.

El modelo parte del encoder answerdotai/ModernBERT-large (Apache-2.0) y lo reentrena siguiendo la receta ModernBookNLP de Deezer Research, con una cabeza de puntuacion por pares para la atribucion y dos cabezas auxiliares para el buscador de personajes (detector de nombres y clasificador de misma persona). Los pesos se distribuyen en formato Core ML compilado (`.mlmodelc`) en fp16, junto con las cabezas en float32 little-endian y los ficheros del tokenizador de ModernBERT.

La relevancia de esta ficha es acotada: no es un modelo generalista, sino un artefacto de inferencia en dispositivo para una app concreta, con licencia CC BY-NC 4.0 y sin datos publicos de benchmarks. Resulta util como referencia para quien quiera replicar atribucion de hablante con ModernBERT en el ecosistema Apple, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabezas de clasificacion por pares y cabezas auxiliares de busqueda de personajes |
| Parametros totales | no disponible (el repo pesa 1,6 GB; el encoder base ModernBERT-large tiene 395 M de parametros, dato del modelo base, no confirmado en esta ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT soporta hasta 8192 tokens; el modelo compilado usa longitudes de entrada enumeradas, sin detalle publicado) |
| Tipos de cuantizacion | fp16 para el encoder compilado; float32 little-endian para las cabezas |
| Idiomas soportados | no disponible (entrenado sobre novelas en ingles del corpus PDNC y LitBank) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | Core ML compilado (`.mlmodelc`), binarios `.bin` para las cabezas, tokenizador de ModernBERT |

## Arquitectura y entrenamiento

El encoder es ModernBERT-large reentrenado con la receta ModernBookNLP de Deezer Research. Sobre la representacion del encoder se anade una cabeza de puntuacion por pares (pair-scoring head) con la normalizacion por lotes plegada, que evalua pares de menciones para decidir la atribucion de cada linea de dialogo. El buscador de personajes usa dos cabezas pequenas adicionales: un detector de nombres y un clasificador de misma persona, con un umbral asociado. Las cabezas solo funcionan con este encoder concreto, segun advierte el autor.

El entrenamiento del encoder y la cabeza de atribucion se hizo sobre 16 novelas del Project Dialogism Novel Corpus (PDNC), reservando *The Sign of the Four*, *Pride and Prejudice* y *The Mysterious Affair at Styles* como conjunto de test. El detector de nombres se entreno con LitBank, PDNC y novelas de dominio publico de Project Gutenberg etiquetadas con Claude para este proyecto; el clasificador de misma persona, con PDNC y esas mismas novelas etiquetadas. El autor indica explicitamente que estos no son los pesos publicados por Deezer. No se documentan tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Atribucion de hablante: asigna cada linea de dialogo de una novela al personaje que la pronuncia.
- Busqueda de personajes: detecta menciones de nombres y agrupa las que corresponden a la misma persona.
- Procesamiento en dispositivo: el encoder esta compilado para Core ML con longitudes de entrada enumeradas, pensado para inferencia local en iOS.
- Entrada textual en ingles literario: el entrenamiento se basa en novelas en ingles del corpus PDNC y LitBank.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades multilingues.

## Casos de uso

- Lectura acompanada de ebooks en iOS: la app Eyes & Ears usa el modelo para resaltar quien habla en cada linea de dialogo mientras el usuario lee, sin enviar el texto a un servidor.
- Audiolibros con voces diferenciadas: la atribucion por linea permite asignar una voz sintetica distinta a cada personaje en la narracion.
- Analisis literario asistido: extraer la red de interlocutores de una novela y estudiar la distribucion de dialogos por personaje.
- Creacion de elencos para dramatizaciones: el buscador de personajes genera la lista de personajes de una obra para producciones de radio o teatro leido.
- Etiquetado de corpus de dialogo: usar el modelo como preanotador de atribucion de hablante antes de una revision humana en proyectos de humanidades digitales.
- Herramientas de accesibilidad: mejorar la comprension de pasajes dialogados en lectores con funciones de apoyo cognitivo, indicando visualmente el emisor de cada frase.
- Prototipado de pipelines de NLP literario en Apple Silicon: servir como referencia de integracion de ModernBERT en Core ML con cabezas personalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo Apple: el formato Core ML compilado esta pensado para ejecutarse en iPhone, iPad y Mac con Neural Engine o GPU integrada.
- VRAM o memoria unificada estimada: el repo ocupa 1,6 GB, dominado por el encoder fp16; el consumo real en ejecucion no esta documentado.
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma directa, ya que los pesos estan en formato Core ML y no en safetensors ni GGUF.
- Cabe en hardware de consumo Apple: si, al estar disenado para ello; no hay datos de rendimiento en GPU NVIDIA.
- Opciones de despliegue: Core ML en iOS y macOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eyes & Ears Attribution | ModernBERT-large | Atribucion de hablante y busqueda de personajes | no disponible | CC BY-NC 4.0 | Hugging Face, formato Core ML |
| ModernBookNLP (Deezer Research) | ModernBERT | Atribucion de hablante en narrativa | no disponible | MIT (receta y codigo) | Repositorio GitHub |
| BookNLP | Pipeline propio | Atribucion de hablante y analisis literario | no disponible | no disponible en la informacion | Proyecto open source |

La comparacion con BookNLP y ModernBookNLP se basa en la categoria de tarea, no en resultados medidos; no hay benchmarks publicados de este modelo que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial de los pesos sin autorizacion del autor.
- Entrenado sobre novelas en ingles; el rendimiento en otros idiomas o en textos no literarios no esta documentado.
- Las cabezas solo funcionan con este encoder concreto, segun el autor; no son portables a otros modelos.
- Riesgo de alucinacion y de atribucion erronea en dialogos ambiguos, con hablantes no identificados o con estilos narrativos alejados del corpus de entrenamiento.
- El conjunto de test son solo tres novelas, por lo que la evidencia de generalizacion es limitada.
- Parte del etiquetado de entrenamiento se genero con Claude, lo que puede introducir sesgos del modelo anotador.
- Formato Core ML: requiere herramientas de Apple para su uso; no es directamente consumible por stacks habituales de servidor.
- Sin datos publicados de benchmarks, latencia ni consumo de memoria en ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/crozierm/eyes-and-ears-attribution
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Receta ModernBookNLP: https://github.com/gasmichel/ModernBookNLP_QA
- Project Dialogism Novel Corpus (LREC 2022): https://aclanthology.org/2022.lrec-1.628/
- LitBank: https://github.com/dbamman/litbank
