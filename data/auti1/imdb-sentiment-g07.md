# auti1/imdb-sentiment-g07

## Resumen

`auti1/imdb-sentiment-g07` es un clasificador binario de sentimiento en ingles obtenido al afinar (fine-tuning) `roberta-base` sobre resenas de peliculas del conjunto de datos Stanford IMDB. Lo publica el usuario de Hugging Face `auti1` en el contexto de un trabajo academico (CSC4233, grupo G07) y devuelve una de dos etiquetas: negativa o positiva. El modelo cuenta con 124.647.170 parametros de pesos completos segun los metadatos del Hub y un repositorio de 0,5 GB en formato safetensors.

Su interes practico es acotado pero claro: sirve como linea base reproducible de clasificacion de sentimiento en ingles, con una metodologia de entrenamiento documentada (7.000 / 1.500 / 1.500 de split, semilla 42) y una metrica de test reportada de exactitud 0,9460 y macro-F1 0,9460, ademas de una media de macro-F1 de 0,9427 ± 0,0042 sobre tres semillas. No es un modelo de proposito general ni multilingue: es un cabezal de clasificacion de dos clases.

La relevancia actual es limitada: se trata de un checkpoint pequeno, con 60 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin idiomas declarados en los metadatos del Hub (aunque la model card indica `language: en`). Resulta util como ejemplo docente, como punto de partida para comparativas o como componente de un pipeline de analisis de opinion en dominios proximos al de resenas cinematograficas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder-only) afinado para clasificacion de secuencias; modelo base `roberta-base` |
| Parametros totales | 124.647.170 (pesos completos, metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento uso longitud maxima 384 tokens (truncando entradas mas largas) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles segun la model card (`language: en`); los metadatos del Hub no declaran idiomas |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `roberta-base`, un transformer encoder-only con atencion bidireccional y tokenizacion BPE, al que se le anade un cabezal de clasificacion de dos clases (negativo / positivo). El afinamiento se realizo sobre `stanfordnlp/imdb` con un subconjunto de 10.000 resenas equilibradas procedentes de IMDB deduplicado, divididas en 7.000 de entrenamiento, 1.500 de validacion y 1.500 de test con semilla 42. Los hiperparametros reportados son: tasa de aprendizaje 3e-5, 3 epocas, tamano de lote 16 y longitud maxima de 384 tokens.

No se documenta en la informacion disponible el numero total de tokens vistos durante el entrenamiento, la composicion detallada del dataset mas alla de su origen, ni el uso de tecnicas de alineacion como RLHF o DPO (poco habituales en un clasificador de este tipo). Tampoco se describe ninguna innovacion tecnica especifica: el procedimiento es un fine-tuning supervisado estandar de un encoder preentrenado para una tarea de clasificacion binaria.

## Capacidades

- Clasificacion binaria de sentimiento (negativo / positivo) sobre texto en ingles, orientada a resenas de peliculas.
- Generacion de embeddings de texto mediante la representacion del encoder, lo que permite reutilizar el modelo como extractor de caracteristicas o para similitud semantica.
- Compatibilidad con la libreria `transformers` y con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible` en el Hub).
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas ni vision.
- No hay indicios de soporte de tool calling, function calling ni uso como agente.
- Capacidad multilingue: no disponible; la model card limita el alcance al ingles.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Analisis de opinion en resenas cinematograficas: el modelo esta entrenado exactamente sobre esa distribucion (IMDB), por lo que es adecuado para clasificar resenas nuevas de peliculas en ingles con una precision reportada del 94,6 % en su conjunto de test.
- Filtrado y moderacion de comentarios: permite etiquetar rapidamente comentarios de usuarios en ingles como positivos o negativos para priorizar revisiones humanas o enrutar reclamaciones.
- Monitorizacion de reputacion de marca en medios: aplicado a articulos y criticas en ingles, sirve para construir series temporales de sentimiento por producto o titulo, siempre que el dominio no se aleje demasiado del cinematografico.
- Componente de un pipeline de analisis de encuestas abiertas: las respuestas textuales en ingles pueden clasificarse en dos polaridades para agregar resultados cuantitativos por cohorte.
- Linea base en experimentos academicos: su metodologia documentada (split, semilla, hiperparametros y media sobre tres semillas) lo hace util como referencia reproducible frente a otros clasificadores.
- Extraccion de caracteristicas para recuperacion semantica: las representaciones del encoder pueden indexarse para busqueda por similitud sobre resenas, por ejemplo para agrupar opiniones similares.
- Deteccion preliminar de resenas potencialmente negativas en un flujo de atencion al cliente: con un umbral de confianza, se pueden escalar automaticamente los casos negativos a un agente humano.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de la model card sobre el conjunto de test de 1.500 resenas:

| Metrica | Valor |
|---|---|
| Exactitud (checkpoint, semilla 42) | 0,9460 |
| Macro-F1 (checkpoint, semilla 42) | 0,9460 |
| Macro-F1 medio (3 semillas) | 0,9427 ± 0,0042 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,5 GB para 124,6 millones de parametros, mas el overhead de activaciones y del entorno de ejecucion; en fp16/bf16 el peso baja a unos 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo se ejecuta sin problemas en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y tambien en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna, e incluso en equipos sin GPU dedicada con latencias mayores.
- Opciones de despliegue: `transformers` (libreria nativa), Text Embeddings Inference (soportado segun los tags del Hub) y servidores compatibles con `endpoints_compatible`; no se han publicado pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles. Al tratarse de un encoder de ~125 millones de parametros con secuencias de hasta 384 tokens, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `auti1/imdb-sentiment-g07` | 124.647.170 | No disponible (entrenado con max. 384 tokens) | Exactitud 0,9460 y macro-F1 0,9460 en test propio | No disponible | Hugging Face (60 descargas) |
| `roberta-base` (modelo base) | ~125 millones | 512 tokens | No aplica como clasificador sin afinamiento | MIT (segun la documentacion de RoBERTa) | Hugging Face |
| Clasificadores de sentimiento IMDB genericos de la comunidad | No disponible | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas; la comparacion con `roberta-base` es estructural (mismo encoder de partida) y no de rendimiento.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado exclusivamente con resenas polarizadas de un unico sitio web (IMDB); el rendimiento puede degradarse en textos de otros dominios (redes sociales, resenas de productos, prensa) o en resenas mixtas.
- Truncamiento: las resenas mas largas que 384 tokens se recortan, con lo que la opinion emitida en la parte final del texto puede no tenerse en cuenta.
- Sarcasmo y opiniones mixtas: la model card advierte explicitamente de que pueden clasificarse de forma erronea.
- Riesgo de alucinacion: no aplica en el sentido generativo (no produce texto libre), pero si existe riesgo de clasificaciones erroneas con alta confianza en entradas fuera de distribucion.
- Restricciones de licencia: la licencia no esta declarada en los metadatos del Hub ni en la model card, por lo que no se puede asumir su uso comercial sin contactar con el autor.
- Uso etico: la model card indica que no debe emplearse para tomar decisiones sobre personas.
- Idiomas: no se garantiza el funcionamiento en castellano ni en otros idiomas distintos del ingles.
- Madurez: checkpoint academico con 60 descargas y 0 likes, sin versiones cuantizadas ni soporte documentado; conviene validarlo en el dominio objetivo antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/auti1/imdb-sentiment-g07
- Dataset utilizado: https://huggingface.co/datasets/stanfordnlp/imdb
- Modelo base: https://huggingface.co/roberta-base
