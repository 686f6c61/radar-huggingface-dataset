# marinarosa/pasqualina-1.1

## Resumen

Pasqualina 1.1 es un modelo de correccion gramatical en ingles (GEC, *grammar error correction*) de 1.080.632.832 parametros, desarrollado por el usuario de Hugging Face marinarosa y afinado a partir de openbmb/MiniCPM5-1B-Base. Su proposito concreto es la edicion minima de texto: corrige errores de gramatica, preposiciones, tiempos verbales y formulaciones calco procedentes del portugues brasileno hacia el ingles americano natural, aplicando el menor numero de cambios posible y dejando intactas las frases que ya son correctas.

Frente a modelos de proposito general, que reescriben el texto completo con un registro uniforme, Pasqualina 1.1 esta disenado para operar tanto sobre frases sueltas como sobre parrafos de 2 a 5 frases, con una tasa de falsos cambios declarada del 0,00 % en parrafos negativos duros segun la propia model card. El modelo se publica bajo licencia Apache-2.0 y con datos de entrenamiento y profesores sinteticos de permisividad comercial estricta, sin corpus GEC restringidos a investigacion.

A fecha de creacion de esta ficha (27 de diciembre de 2026) el repositorio no registra descargas ni likes, lo que lo situa como un lanzamiento inicial de nicho. La relevancia practica esta en su huella: el repo ocupa 2,2 GB en pesos completos y existe una variante GGUF de 688 MB (Q4_K_M) a 1,15 GB (Q8_0), pensada para ejecucion local en CPU y portatiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openbmb/MiniCPM5-1B-Base); no disponible el detalle interno de capas y dimensiones |
| Parametros totales | 1.080.632.832 (1,08 B) |
| Parametros activos | No aplica: el modelo no es MoE |
| Longitud de contexto | No disponible oficialmente; los ejemplos de inferencia de la model card usan n_ctx=1024 y max_new_tokens=384 |
| Tipos de cuantizacion | GGUF Q8_0 (1,15 GB), Q5_K_M (787 MB), Q4_K_M (688 MB); pesos completos en safetensors con bfloat16/float32 para inferencia |
| Idiomas soportados | en, pt (el entrenamiento se centra en editar ingles con interferencias del portugues de Brasil) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal) y GGUF (repo marinarosa/pasqualina-1.1-GGUF) |

## Arquitectura y entrenamiento

La arquitectura corresponde al backbone de MiniCPM5-1B-Base, un transformer causal de 1,08 B de parametros afinado para la tarea de generacion tipo instruccion (pipeline text-generation). La model card no detalla numero de capas, dimensiones ocultas, atencion ni composicion exacta del dataset, por lo que esos datos figuran como no disponibles.

El entrenamiento se realizo mediante destilacion con profesores y criticos sinteticos, sin corpus GEC con licencias restrictivas, segun declara el autor. No se mencionan RLHF ni DPO. La innovacion tecnica principal no es arquitectonica sino de comportamiento: el modelo se evalua y optimiza para edicion minima en parrafos, empleando un formato de prompt de dos lineas (`system:` + `user:`) con decodificacion greedy y `repetition_penalty=1.0`. La model card advierte de que muchas engineas de inferencia aplican por defecto una penalizacion de repeticion de 1.1, que empuja al modelo a reformular texto ya limpio. El autor reporta metricas de concordancia exacta frente a la evaluacion de referencia: 97,01 % de paridad exacta con la cuantizacion Q8_0 sobre los 1.805 elementos de Eval Suite v2.

## Capacidades

- Correccion de gramatica, preposiciones, tiempos verbales y formulaciones idiomaticas en ingles americano.
- Correccion de calcos y falsos amigos procedentes del portugues de Brasil (por ejemplo `until Friday` a `by Friday`, `pretend` a `intend`, `have 28 years old` a `am 28 years old`).
- Edicion minima de frases sueltas y de parrafos de 2 a 5 frases, preservando literalmente las frases correctas hermanas.
- Correccion de puntuacion y erratas superficiales (por ejemplo apostrofos ausentes en contracciones).
- Preservacion de jerga tecnica y registro informal cuando no infringen la gramatica (por ejemplo `eval`, dobles signos de interrogacion).
- Generacion de texto generica como capacidad secundaria del pipeline text-generation.
- No dispone de tool calling, function calling, soporte de agentes, modo de razonamiento (*thinking*), vision ni audio; no hay evidencia de ello en la informacion proporcionada.

## Casos de uso

- **Revision de textos escritos por desarrolladores brasileiros**: el modelo corrige preposiciones y tiempos errorios frecuentes en descripciones tecnicas, commits y documentacion en ingles, manteniendo intactos los terminos de dominio.
- **Preprocesado de contenido en plataformas de documentacion**: integrar el modelo en un pipeline de pull requests o wikis para normalizar el ingles de frases generadas por colaboradores no nativos antes de la publicacion.
- **Correccion dentro de suites de evaluacion y datasets**: dado que el modelo trabaja parrafo a parrafo con edicion minima, sirve para limpiar redacciones en ingles de corpus de anotacion sin alterar el resto de frases.
- **Asistente local en portatiles**: con la cuantizacion Q4_K_M (688 MB) o Q5_K_M (787 MB) via llama.cpp u Ollama, permite correccion en un portatil sin GPU, util para redaccion de correos y notas.
- **Integracion en editores y correctores de texto**: usarlo como backend de un boton de "sugerir correccion" sobre una oracion o un parrafo seleccionado, mostrando un diff minimo al usuario.
- **Filtro previo a publicacion en comunidades de habla portuguesa**: aplicacion de pasada unica sobre posts y articulos traducidos o redactados en ingles con estructura de frase en portugues.
- **Generacion de pares de datos para entrenamiento**: aprovechar el comportamiento de edicion minima para construir pares texto corrupto/texto corregido en tareas de fine-tuning descendente.

## Benchmarks y rendimiento

La informacion disponible incluye cifras declaradas por el autor en la model card, no tablas de benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen). Los datos reportados son:

| Metrica | Valor | Contexto |
|---|---|---|
| F0.5 en calco de fecha con `by` (`until` a `by`) | 93,3 (frente a 24,7 en v1.0) | Ejemplos de calco temporal |
| F0.5 en falso amigo `pretend` a `intend` | 80,8 (frente a 34,5 en v1.0) | Ejemplos de falso amigo verbal |
| Tasa de falsos cambios en parrafos negativos duros | 0,00 % | Preservacion de texto limpio |
| Paridad exacta del GGUF Q8_0 frente a Eval Suite v2 | 97,01 % | 1.805 elementos de evaluacion |

No se han publicado resultados de benchmarks estandar adicionales en la informacion disponible.

## Requisitos de hardware

- **Pesos completos**: en bfloat16 requieren aproximadamente 2,2 GB de peso, con overhead de activaciones y cache KV; en float32 el requisito ronda los 4,3 GB.
- **GGUF Q8_0 (1,15 GB)**: cabe en CPU y en tarjetas como RTX 3060 o superiores; ejecutable en Mac con Apple Silicon.
- **GGUF Q5_K_M (787 MB) y Q4_K_M (688 MB)**: caben holgadamente en CPU, portatiles sin GPU y GPUs consumer de cualquier generacion reciente; el propio autor lo describe como apto para portatil.
- **GPU recomendadas**: no se especifican; para los pesos completos en GPU basta una RTX 3060 de 8 GB o superiores; no se requiere A100, H100 ni RTX 4090.
- **Opciones de despliegue**: transformers con `trust_remote_code=True`, llama-cpp-python sobre GGUF, y por extension cualquiera de las herramientas basadas en llama.cpp (Ollama, por ejemplo). No hay mencion explicita de vLLM, TGI o SGLang.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.
- **Configuracion de inferencia recomendada**: decodificacion greedy (`temperature=0.0` o `do_sample=False`) y `repetition_penalty=1.0`; contexto de ejemplo de 1024 tokens y hasta 384 tokens generados.

## Comparativa con modelos similares

No hay en la informacion proporcionada modelos comparables con datos de rendimiento verificables; se indican las referencias que el propio autor cita en la model card:

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina 1.1 | 1,08 B | No disponible (uso con 1024) | F0.5 de 93,3 y 80,8 en dos categorias; 97,01 % paridad Q8_0 | Apache-2.0 | Hugging Face (repo principal y GGUF) |
| Pasqualina 1.0 | No disponible | No disponible | Referencia previa: F0.5 de 24,7 y 34,5 en las mismas categorias | No disponible | Hugging Face |
| openbmb/MiniCPM5-1B-Base | 1,08 B (modelo base) | No disponible | No disponible | No disponible | Hugging Face |

Otros sistemas de correccion gramatical en ingles (por ejemplo, modelos GEC dedicados) no aparecen en la informacion disponible con datos comparables.

## Limitaciones y advertencias

- El modelo esta especializado en edicion minima de ingles; no es un asistente general y no cubre razonamiento, codigo, matematicas ni agentes.
- Sesgos: la model card no documenta evaluacion de sesgos demograficos, sociales o culturales; se trata de un modelo de nicho con evaluacion centrada en GEC.
- Riesgo de alucinacion en la tarea: aunque el objetivo es la edicion minima, no se reporta una evaluacion independiente de la tasa de reescrituras no solicitadas fuera del conjunto de evaluacion del autor.
- Sensibilidad a la configuracion de inferencia: con `repetition_penalty` superior a 1.0 o temperatura distinta de cero, el modelo reescribe texto ya limpio; esto invalida la promesa de edicion minima.
- Cobertura linguistica restringida: incluso con el tag `pt`, la tarea es editar ingles afectado por interferencias del portugues, no corregir portugues ni traducir.
- Longitud: el uso declarado es por frase o por parrafo de 2 a 5 frases; no hay evidencia de comportamiento fiable en documentos largos.
- Restricciones de licencia: Apache-2.0; el autor declara que los profesores y datos sinteticos son permisivos comercialmente y que no hay corpus GEC restringidos a investigacion.
- Madurez: el modelo no registra descargas ni likes; no existen evaluaciones independientes publicadas.
- Requiere `trust_remote_code=True` en transformers para cargar el modelo.

## Enlaces

- Modelo principal en Hugging Face: https://huggingface.co/marinarosa/pasqualina-1.1
- Variante GGUF (Q8_0, Q5_K_M, Q4_K_M): https://huggingface.co/marinarosa/pasqualina-1.1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Predecesor v1.0: https://huggingface.co/marinarosa/pasqualina-1
- Codigo fuente y cuadernos: https://github.com/amphetamarina/pasqualina-1 (etiqueta v1.1)
- No se han encontrado otros enlaces (papers, blogs o demos) en la informacion disponible.
