# Armaan-king/mccrawl-models

## Resumen

McCrawl models es un conjunto de dos modelos pequenos publicados por Armaan-king para McCrawl, un rastreador web que aprende que enlaces merece la pena seguir y responde preguntas con lo encontrado. El primero, apodado "the judge", es un clasificador binario que asigna a cada pagina una probabilidad entre 0 y 1 de ser una buena pagina tecnica; el segundo, "the link guesser", predice la probabilidad de que un enlace lleve a una buena pagina antes de descargarlo.

El judge es una regresion logistica de 1.536 caracteristicas (pesos en `judge.npz`, 26 KB) sobre las representaciones CLS de cuatro fragmentos de 510 tokens extraidas con el encoder congelado de FineWeb-Edu classifier. El guesser combina una regresion logistica sobre palabras hasheadas con una red de una capa oculta de 256 neuronas que procesa vectores de potion-base-8M, y ejecuta en Rust en unos 0,1 ms por enlace.

Su relevancia radica en mostrar un patron de bajo coste (clasificadores lineales y redes tiny sobre embeddings congelados) para priorizar el rastreo web: el guesser consigue 63,8 paginas buenas por cada 100 descargas frente a 18,1 siguiendo el orden natural de los enlaces en rastreos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Judge: regresion logistica sobre CLS de FineWeb-Edu classifier. Guesser: regresion logistica sobre palabras hasheadas + MLP de una capa oculta (256 unidades) sobre potion-base-8M |
| Parametros totales | Judge: 1.536 pesos + sesgo (26 KB en disco). Guesser: ~35 MB incluyendo tokenizer y vectores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Judge: primera 4 x 510 tokens del texto principal. Guesser: no aplica (texto de enlace y URL) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (tokenizer y vectores de potion-base-8M bajo MIT; encoder FineWeb-Edu bajo Apache 2.0, descargado aparte) |
| Formato de pesos | Judge: `judge.npz` (NumPy). Guesser: `guesser/model.bin` y `guesser/tokenizer.json` |

## Arquitectura y entrenamiento

El judge toma las cuatro primeras porciones de 510 tokens del texto principal de una pagina y las pasa por el encoder congelado de FineWeb-Edu classifier (basado en Snowflake arctic-embed-m). Cada vector CLS se normaliza a longitud 1 y se calculan la media y el maximo, produciendo 1.536 caracteristicas que alimentan una regresion logistica estandarizada (`mu`, `sd`, `w`). Se entreno con 700 paginas puntuadas segun una rubrica propia: 200 anotadas por una persona y 500 por Claude. El objetivo es distinguir paginas con puntuacion 2 o 3 en la rubrica (paginas que ensenan algo utilizable).

El link guesser combina dos ramas: una regresion logistica sobre palabras hasheadas del texto del enlace, host, ruta, query, profundidad y si es del mismo sitio, y una red con una capa oculta de 256 neuronas que lee vectores de potion-base-8M del texto del enlace y de las palabras de la URL. Se entreno con enlaces de cuatro rastreos propios de McCrawl, etiquetados con la salida del judge. En ejecucion real (Rust) tarda unos 0,1 ms por enlace.

## Capacidades

- Clasificacion de paginas web: probabilidad [0,1] de que una pagina sea tecnica y util segun la rubrica del proyecto.
- Prediccion de enlaces: estimacion de la probabilidad de que un enlace no descargado lleve a una buena pagina.
- Integracion con el rastreador McCrawl en Rust para decision de siguiente enlace.
- Clasificacion de texto en ingles exclusivamente.
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento extendido.
- Verificacion de paridad: el repositorio incluye `guesser/parity.jsonl` con 2.000 enlaces y sus puntuaciones en Python para chequeo cruzado con la implementacion Rust.

## Casos de uso

- Priorizacion de cola de rastreo: el guesser filtra enlaces antes de descargarlos y permite ordenar la frontera por probabilidad, obteniendo 63,8 paginas buenas por cada 100 descargas en rastreos reales frente a 18,1 con orden FIFO.
- Limpieza de datasets tecnicos: el judge puntua paginas ya descargadas y descarta las que no superen un umbral p ≥ 0,5, con 94 % de precision y 89 % de recall medidos en test bloqueado.
- Corpus de documentacion tecnica: filtrar resultados de busqueda o feeds antes de almacenar para construir Corpus reducidos de un dominio concreto.
- Investigacion sobre clasificacion low-cost: ejemplo reproducible de regresion logistica sobre embeddings congelados con AUC 0,971 en test bloqueado y 0,926 en validacion cruzada por sitios.
- Evaluacion de enlaces en tiempo real: dentro del crawler Rust, una llamada de 0,1 ms por enlace permite anotar predicciones durante la fase de extraccion sin cuello de botella.
- Monitoreo de calidad editorial: aplicar el judge a paginas de un sitio o dominio para cuantificar proporcionalmente cuantas pasan la rubrica de contenido tecnico.
- Test de paridad de implementaciones: usar `parity.jsonl` como fixture de regresion para portar el guesser a otro lenguaje o entorno.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| AUC test bloqueado (judge) | 0,971 | 100 paginas de 83 sitios nunca vistos, anotadas por persona |
| Precision / recall a p ≥ 0.5 (judge) | 0,94 / 0,89 (acuerdo 94 %) | Mismo test bloqueado |
| AUC validacion cruzada por sitios (judge) | 0,926 | Particion por sitios completos, cifra mas conservadora |
| Paginas buenas por 100 descargas (guesser) | 63,8 | 93 sitios iniciales no vistos, 30.000 descargas |
| Baseline orden de descubrimiento | 18,1 | Mismo escenario |
| Version anterior del guesser | 58,0 | Mismo escenario |
| Latencia del guesser | ~0,1 ms por enlace | Implementacion Rust |

No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia del judge: requiere ejecutar el encoder de FineWeb-Edu classifier (arctic-embed-m), con VRAM de GPU o CPU suficiente para un modelo de embedding de ese tamano; el modelo no se incluye en el repositorio y McCrawl lo descarga por separado. El clasificador final, en cambio, es un npz de 26 KB.
- Inferencia del guesser: archivo de 35 MB; puede ejecutarse en CPU sin GPU, con ~0,1 ms por enlace en Rust.
- GPU recomendadas: no aplica de forma especifica; el guesser cabe en cualquier CPU y el judge depende del encoder de embeddings base.
- Caben en consumer GPU: si, tanto el guesser (trivial) como el encoder subyacente (modelo de embeddings mediano).
- Opciones de despliegue: integracion en McCrawl via `hf download` y ejecucion nativa en Rust; no hay paquetes para vLLM, llama.cpp, Ollama ni TGI porque no son modelos generativos.
- Latencia y throughput: ~0,1 ms por enlace para el guesser; no disponible para el judge mas alla del coste del encoder de embeddings.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Uso |
|---|---|---|---|---|---|
| McCrawl judge + guesser | Clasificadores de paginas y enlaces | 1.536 pesos + 256 ocultas | 4 x 510 tokens (judge) | Apache 2.0 | Filtrado de rastreo |
| HuggingFaceFW/fineweb-edu-classifier | Clasificador de calidad educativa | No disponible | No disponible | Apache 2.0 | Filtrado de corpus |
| minishlab/potion-base-8M | Embeddings estaticos de palabras | 8M | No aplica | MIT | Representacion de texto |
| No disponible (alternativas end-to-end de link priority) | Prediccion de enlaces | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El judge solo lee los primeros 4 x 510 tokens del texto principal; paginas cuyo contenido util aparece mas adelante pueden puntuarse mal.
- Solo ingles; no hay soporte declarado para otros idiomas.
- La rubrica es especifica del proyecto (paginas tecnicas utiles); el modelo no sirve como clasificador general de calidad web.
- Riesgo de sobreajuste al estilo de las 700 paginas de entrenamiento (200 humanas y 500 de Claude) y al dominio de los rastreos propios.
- El guesser se entreno con etiquetas generadas por el propio judge: sus metricas dependen de la calidad de este y heredan sus sesgos.
- En la metrica AUC bloqueado, el autor advierte de que parte de las paginas de test se discutieron mientras se escribia la rubrica, por lo que 0,926 (validacion cruzada por sitios) es la cifra mas conservadora.
- Repositorio con 0 descargas y 0 likes: sin comunidad ni validacion externa en el momento de la ficha; el repo ocupa 0 GB segun Hugging Face.
- Licencias: el paquete es Apache 2.0, pero `guesser/tokenizer.json` y los vectores de `guesser/model.bin` derivan de potion-base-8M (MIT) y el encoder de FineWeb-Edu (Apache 2.0); conservar los avisos correspondientes.
- No es un modelo conversacional ni generativo; no debe usarse para tareas distintas de clasificacion y priorizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Armaan-king/mccrawl-models
- Repositorio del rastreador McCrawl: https://github.com/Armaan-king/McCrawl
- Rubrica de calidad: https://github.com/Armaan-king/McCrawl/blob/main/ml/rubric.md
- Formato del archivo del guesser: https://github.com/Armaan-king/McCrawl/blob/main/src/guesser.rs
- Dataset de puntuaciones: https://huggingface.co/datasets/Armaan-king/mccrawl-ratings
- Modelo base del judge: https://huggingface.co/HuggingFaceFW/fineweb-edu-classifier
- Encoder subyacente: https://huggingface.co/Snowflake/snowflake-arctic-embed-m
- Modelo base del guesser: https://huggingface.co/minishlab/potion-base-8M
