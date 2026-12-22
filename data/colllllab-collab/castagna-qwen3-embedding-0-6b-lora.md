# colllllab-collab/castagna-qwen3-embedding-0.6b-lora

## Resumen

`castagna-qwen3-embedding-0.6b-lora` es un adaptador LoRA de PEFT publicado por el usuario `colllllab-collab` sobre el modelo de embeddings `Qwen/Qwen3-Embedding-0.6B`. Su objetivo es mejorar la sensibilidad del encoder base ante cambios minimos de significado: una negacion, un numero distinto o dos roles intercambiados, casos en los que el modelo base tiende a asignar una similitud demasiado alta a frases que no son equivalentes.

El adaptador se entrena sobre Castagna, un dataset abierto de pares minimos con negativos duros en 21 idiomas, y se distribuye como un adaptador de rango 32 aplicado sobre las capas 12 a 27 del modelo base (las doce primeras permanecen congeladas). El autor lo describe explicitamente como un modelo de demostracion, liberado para que se puedan verificar las cifras del dataset, no como un modelo ajustado para produccion.

Su relevancia radica en que ataca un fallo concreto y medible de los modelos de recuperacion: distinguir entre "mas diverso" y "menos diverso" o entre una afirmacion y su negacion. En la tarea NevIR, que consiste en ordenar dos documentos que solo difieren en una negacion, la puntuacion pasa de 12,94 en el modelo base a 26,68 con el adaptador completo, a costa de perder alrededor de 3,5 puntos en ArguAna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre encoder transformer (Qwen3-Embedding-0.6B) |
| Parametros totales | No disponible (adaptador LoRA; rango 32, alpha 64, dropout 0,05, capas 12-27) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento uso longitud maxima de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 21: en, zh, de, fr, es, vi, it, pt, ko, ja, nl, id, ru, sv, ar, pl, tr, cs, hi, el, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el encoder Qwen3-Embedding-0.6B. El adaptador tiene rango 32, alpha 64 y dropout 0,05, y se aplica unicamente sobre las capas 12 a 27; las doce primeras se congelan durante el ajuste. El pooling, los prompts y el resto de capas se heredan del modelo base, por lo que la carga debe hacerse en dos pasos: primero `SentenceTransformer("Qwen/Qwen3-Embedding-0.6B")` y despues `load_adapter(...)`. El autor expone un parametro `alpha` (0,5 o 1,0) para escalar la magnitud de la actualizacion.

El entrenamiento uso 43.654 filas del dataset Castagna (construccion previa a la limpieza final; la version publica tiene un 1,6% menos de filas de entrenamiento), mas 32 pares de texto web general de FineWeb-Edu (ODC-By 1.0) por cada lote de 128, sobre los que se penaliza que las similitudes se alejen de las del modelo base. El schedule consta de 606 pasos divididos en dos tramos (400 y 206) con learning rate 1,2e-4 y luego 6e-5, longitud maxima de 512 tokens, weight decay 0,03 y media exponencial de pesos con factor 0,99. La funcion de perdida combina una contrastiva in-batch entre ancla y positivo (temperatura 0,05), un margen acotado entre el positivo de cada fila y su negativo propio, y terminos de anclaje a los embeddings del modelo base. Todo el ajuste se ejecuto en una unica RTX 3060 en 4 horas y 5 minutos.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion (`pipeline_tag: sentence-similarity`).
- Deteccion de negaciones y cambios minimos de significado, el objetivo principal del ajuste.
- Recuperacion y ranking de documentos en 21 idiomas, incluidos espanol, ingles, chino, aleman, frances, arabe, hindi y bengali.
- Uso como encoder en pipelines de sentence-transformers con codificacion separada de consulta y documento (`encode_query`, `encode_document`).
- Escalado ajustable del adaptador mediante `scale_layer(alpha)`, que permite elegir entre preservar el rendimiento general (alpha 0,5) o maximizar la sensibilidad a cambios finos (alpha 1,0).
- No dispone de tool calling, modo de razonamiento, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Recuperacion sensible a negaciones: en busquedas documentales donde "el estudio no encontro evidencia" debe distinguirse de "el estudio encontro evidencia", el adaptador mejora el ranking de documentos que solo difieren en una negacion (NevIR pasa de 12,94 a 26,68).
- Deduplicacion y control de calidad de datasets: detectar pares de frases casi identicas que en realidad afirman cosas distintas por un numero o un rol intercambiado, evitando fusionar registros erroneamente.
- Filtrado de respuestas en sistemas RAG: comprobar que un fragmento recuperado no contradice la consulta por una negacion o una cifra, usando la similitud con el adaptador como senal de verificacion.
- Moderacion y consistencia de contenidos multilingues: comparar afirmaciones en los 21 idiomas soportados para detectar variaciones de significado introducidas en traducciones o parafraseos.
- Evaluacion de modelos de embeddings: el adaptador sirve como referencia reproducible para comprobar el impacto de negativos duros en el entrenamiento, ya que el autor publica las cifras antes y despues.
- Clasificacion por similitud en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,6B, puede desplegarse en una GPU de gama media o consumer para tareas de similitud de frases en produccion ligera.
- Investigacion sobre pares minimos: base para experimentos de robustez semantica en 21 idiomas usando el dataset Castagna como banco de pruebas.

## Benchmarks y rendimiento

Puntuaciones MTEB main multiplicadas por 100, comparando el modelo base con el adaptador a alpha 0,5 y alpha 1,0:

| Benchmark | Base | alpha = 0,5 | alpha = 1,0 |
|---|---:|---:|---:|
| NevIR | 12,94 | 18,87 | 26,68 |
| XNLI | 68,62 | 74,42 | 77,19 |
| PAWS-X | 59,48 | 59,02 | 58,46 |
| STS-B | 84,64 | 85,25 | 84,32 |
| AskUbuntu | 60,78 | 60,87 | 61,44 |
| SciFact | 70,03 | 69,77 | 69,94 |
| NFCorpus | 35,70 | 35,81 | 35,68 |
| ArguAna | 67,56 | 66,61 | 64,07 |
| NanoFEVER | 90,99 | 91,15 | 91,89 |
| Castagna test (3.705 triples), % | 51,7 | 62,8 | 75,0 |
| Castagna test, `gold_hard` only, % | 10,1 | 18,6 | 51,9 |

El autor advierte de que estos benchmarks guiaron la eleccion de la mezcla de datos y de la receta, por lo que deben leerse como resultados de desarrollo; diferencias de 1 a 2 puntos estan dentro del ruido. Con alpha 1,0 la perdida es de 3,5 puntos en ArguAna y 1,0 en PAWS-X; con alpha 0,5 ninguna tarea pierde mas de un punto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 0,6B parametros y el adaptador LoRA anade una fraccion minima, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU de entrenamiento utilizada: una RTX 3060, con 4 horas y 5 minutos para 606 pasos.
- GPU recomendadas para inferencia: cualquier GPU consumer con suficiente VRAM para un encoder de 0,6B (RTX 3060 o superior); tambien A100, H100 o T4 para despliegues en servidor.
- Cabe en GPU consumer: si, el propio autor entreno en una RTX 3060.
- Opciones de despliegue: sentence-transformers (probado con la version 6.3), transformers 5.17 y peft 0.22. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| castagna-qwen3-embedding-0.6b-lora | Adaptador LoRA sobre 0,6B | No disponible (entrenado a 512 tokens) | Apache 2.0 | Mejora NevIR de 12,94 a 26,68; demo, un solo seed |
| Qwen/Qwen3-Embedding-0.6B (base) | 0,6B | No disponible | Apache 2.0 | Referencia de partida; mejor en ArguAna (67,56 frente a 64,07) |
| Otros modelos del dataset Castagna | No disponible | No disponible | No disponible | El dataset card menciona otros tres modelos entrenados, sin detalle en la informacion disponible |

## Limitaciones y advertencias

- Modelo de demostracion: un unico entrenamiento con un solo seed y sin busqueda del mejor checkpoint ni del mejor alpha.
- Entrenamiento interrumpido y reanudado: 400 de los 606 pasos planificados y despues 206 con un schedule nuevo a la mitad del learning rate.
- El modelo base es uno de los tres encoders usados para definir el nivel `gold_hard` del test de Castagna, por lo que su puntuacion en ese nivel parte baja por construccion.
- Las puntuaciones de distintos modelos en el test de Castagna no constituyen un ranking: el test se diseno para resultar dificil a algunos encoders.
- No se comprobo el solapamiento de los nueve benchmarks con los datos de entrenamiento, salvo en NevIR (sin frases ni secuencias de 8 palabras compartidas).
- Riesgo de sobreajuste a negativos duros: con alpha 1,0 se pierden 3,5 puntos en ArguAna y 1,0 en PAWS-X; el autor recomienda alpha 0,5 si importa la recuperacion general.
- Al ser un adaptador, requiere cargar primero el modelo base y despues el adaptador para conservar pooling y prompts originales.
- El dataset de entrenamiento es ODC-By, por lo que debe mantenerse el aviso de atribucion correspondiente.
- No hay datos publicados sobre sesgos, tasas de alucinacion (no aplica a un encoder) ni comportamiento fuera de los 21 idiomas listados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colllllab-collab/castagna-qwen3-embedding-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset Castagna: https://huggingface.co/datasets/colllllab-collab/castagna-minimal-pairs-hard-negatives
- Seccion de impacto medido del dataset card: https://huggingface.co/datasets/colllllab-collab/castagna-minimal-pairs-hard-negatives#measured-impact
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Banner del proyecto: https://huggingface.co/datasets/colllllab-collab/castagna-minimal-pairs-hard-negatives/resolve/main/assets/castagna_banner.png
