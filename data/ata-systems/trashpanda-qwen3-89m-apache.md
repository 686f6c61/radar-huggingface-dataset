# ata-systems/trashpanda-qwen3-89m-apache

## Resumen

trashpanda-qwen3-89m-apache es un modelo de lenguaje base de 88,7 millones de parametros entrenado desde cero por ata-systems sobre codigo fuente de proyectos de la Apache Software Foundation. No es un modelo instruido ni afinado para chat: su funcion es continuar texto, principalmente codigo Java, a partir de un fragmento de archivo o de un comentario Javadoc. Se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Arquitectonicamente es un transformer de tipo Qwen3 "profundo y estrecho": 24 capas de anchura 512, atencion Qwen3 con 8 cabezas de consulta que comparten 2 cabezas clave/valor, normalizacion de consultas y claves, embeddings atados y una ventana de contexto de 2048 tokens. Con casi 89M de parametros y un repositorio de 0,4 GB, esta pensado para ejecutarse en hardware modesto.

Su relevancia es doble: por un lado demuestra que un modelo diminuto entrenado con presupuesto minimo (27 horas en una estacion de trabajo con dos Titan X Pascal, en fp32) puede igualar a un modelo mas ancho sobre el mismo corpus; por otro, ofrece un punto de partida reproducible y con trazabilidad completa de datos (270 repositorios Apache listados con commit y NOTICE) para tareas de completado y evaluacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (24 capas, anchura 512, atencion Qwen3 con 8 cabezas Q y 2 KV, QK-norm, embeddings atados) |
| Parametros totales | 88.763.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles practicamente solo dentro de comentarios de codigo; el corpus es mayoritariamente Java |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue el diseno Qwen3 en version compacta: 24 capas de anchura 512, atencion con 8 cabezas de consulta que comparten 2 cabezas clave/valor (GQA), normalizacion aplicada a consultas y claves, y embeddings de entrada y salida atados. La ventana de contexto es de 2048 tokens. El entrenamiento se realizo en fp32 durante aproximadamente 27 horas en una unica estacion de trabajo con dos GPU Titan X (Pascal).

Los datos proceden de 300 repositorios muestreados de la organizacion GitHub de Apache, de los cuales una decima parte se reservo por repositorio para evaluacion. El corpus de entrenamiento ronda los 202M de tokens, mayoritariamente Java, y el modelo vio unos 800M de tokens, es decir, aproximadamente cuatro pasadas sobre los datos. La model card no menciona RLHF, DPO ni ninguna fase de alineacion: es un modelo base puro. Como referencia interna, el autor compara con trashpanda-110m-apache, entrenado sobre el mismo corpus y el mismo split pero con 12 capas de anchura 768 y contexto de 512 tokens.

## Capacidades

- Continuacion de codigo: completa fragmentos de archivos Java y otros lenguajes presentes en el corpus Apache.
- Generacion de cuerpos de metodo a partir de un comentario Javadoc y una firma.
- Puntuacion de codigo: dado un fragmento y una variante con un bug de un token, el modelo permite discriminar cual parece correcto (test de pares de codigo con 24 tipos de bug).
- Razonamiento limitado sobre texto en ingles presente en comentarios de codigo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo de chat ni de instrucciones: no acepta peticiones en lenguaje natural.
- Capacidades multilingues practicamente inexistentes fuera del codigo.

## Casos de uso

- Completado de codigo en el editor: dado el inicio de un archivo o un bloque Java, el modelo continua con hasta 2048 tokens de contexto, suficiente para cubrir un metodo o una clase pequena.
- Generacion de cuerpos de metodo desde Javadoc: se le pasa el comentario de documentacion y la firma del metodo y produce una implementacion candidata, util como borrador en revision humana.
- Deteccion de bugs por comparacion de pares: el modelo puntua cual de dos versiones de un fragmento parece correcta, lo que permite construir un filtro de bajo coste en pipelines de revision de parches.
- Filtrado y ranking de candidatos en busqueda de codigo: al puntuar la verosimilitud de fragmentos, sirve para reordenar resultados de un indice de codigo antes de presentarlos.
- Docstring y comentarios a partir de codigo: aunque su fuerte es el sentido inverso, puede generar comentarios plausibles sobre metodos existentes en proyectos Java.
- Educacion y experimentacion: su tamano (0,4 GB de pesos, 89M de parametros) permite entrenarlo, evaluarlo y desplegarlo en una sola GPU de consumo, lo que lo hace util para estudiar el efecto del ancho frente a la profundidad en modelos de codigo.
- Evaluacion de corpus de codigo: al estar entrenado sobre un subconjunto reproducible de Apache, sirve como linea base controlada para medir tecnicas de tokenizacion o de entrenamiento sobre el mismo dato.

## Benchmarks y rendimiento

Los unicos datos publicados son comparaciones internas del autor contra trashpanda-110m-apache, sobre los mismos repositorios reservados y las mismas ventanas de 512 tokens.

| Metrica | trashpanda-qwen3-89m-apache | trashpanda-110m-apache |
|---|---|---|
| Bits por byte en codigo (menor es mejor) | 0,738 | 0,735 |
| Test de pares de codigo con bug de un token (24 tipos) | 0,848 | 0,898 |
| SciQ (exactitud) | 0,45 | 0,38 |
| Parametros | 88,7M | 110M |
| Contexto | 2048 tokens | 512 tokens |

El autor senala que la diferencia en el test de pares esta dentro del ruido entre ejecuciones. No se han publicado resultados frente a modelos externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los pesos ocupan unos 0,35 GB; en fp16 alrededor de 0,18 GB; en cuantizacion de 8 bits, unos 0,09 GB. Con cache KV para 2048 tokens el consumo adicional es minimo por el bajo numero de cabezas KV.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entreno en dos Titan X (Pascal) de 12 GB, pero la inferencia no requiere ese hardware.
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060, RTX 4090, e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el modelo lleva la etiqueta endpoints_compatible), llama.cpp y Ollama si se generan pesos GGUF a partir de los safetensors; vLLM es viable aunque sobredimensionado para este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera latencia de milisegundos en GPU moderna y throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trashpanda-qwen3-89m-apache | 88,7M | 2048 | Codigo Java, base | Apache 2.0 | Hugging Face |
| trashpanda-110m-apache | 110M | 512 | Codigo Java, base | no disponible | Hugging Face (mismo autor) |
| Modelos de codigo de ~100M de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con trashpanda-110m-apache, que emplea el mismo corpus y el mismo split. Frente a el, este modelo iguala el rendimiento en bits por byte con un 20% menos de parametros y cuadruplica el contexto.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene conversaciones y no responde preguntas en lenguaje natural.
- Alucina hechos con facilidad; el autor lo advierte explicitamente en la model card.
- El ingles es debil y solo aparece de forma marginal en comentarios de codigo; no debe usarse para tareas en ingles general.
- El contexto maximo es de 2048 tokens; fragmentos mas largos se truncan.
- El corpus es mayoritariamente Java de proyectos Apache, por lo que el rendimiento en otros lenguajes o en codigo fuera de ese estilo sera inferior.
- No hay datos publicados sobre sesgos; al entrenarse solo con codigo, los sesgos sociales tipicos no estan caracterizados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los NOTICE de los 270 repositorios de entrenamiento si se redistribuye el modelo o derivados, ya que el autor los enlaza precisamente para facilitar esa trazabilidad.
- No apto para produccion en tareas de generacion de codigo sin revision humana: su tamano y su naturaleza base implican errores frecuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ata-systems/trashpanda-qwen3-89m-apache
- Repositorio del framework de entrenamiento trashpanda: https://github.com/AtA-Systems/trashpanda
- Organizacion Apache en GitHub (origen de los datos): https://github.com/apache
