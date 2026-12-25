# mradermacher/Infinite-Horizon-26B-A4B-i1-GGUF

## Resumen

Infinite-Horizon-26B-A4B-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix del modelo Infinite-Horizon-26B-A4B, publicada por mradermacher. El modelo original lo desarrolla el usuario Sorihon y se construyo mediante mergekit, es decir, es un merge de pesos de otros modelos, con un total de 25.971.339.550 parametros. La nomenclatura "A4B" corresponde a la convencion habitual de modelos con mezcla de expertos (MoE) o con un numero reducido de parametros activos, aunque la model card no detalla la arquitectura interna.

Esta version resulta relevante porque permite ejecutar un modelo de unos 26.000 millones de parametros en hardware de consumo mediante cuantizaciones que van desde 9,0 GB (IQ1_M) hasta 23,3 GB (Q6_K). La model card indica que el modelo base es un modelo de vision, por lo que los ficheros mmproj se distribuyen en el repositorio estatico hermano. Las cuantizaciones "i1" emplean ficheros imatrix para reducir la perdida de perplexidad en cuantizaciones agresivas.

El repositorio tiene 225,0 GB en total, incluye 24 variantes de cuantizacion e informacion de metadatos en el Hub, y se publico el 25 de diciembre de 2026. El idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; merge de pesos generado con mergekit a partir de Sorihon/Infinite-Horizon-26B-A4B |
| Parametros totales | 25.971.339.550 |
| Parametros activos | No disponible (la nomenclatura A4B sugiere hasta 4B activos, dato no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q6_K (version i1 con imatrix); version estatica adicional en el repositorio mradermacher/Infinite-Horizon-26B-A4B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (transformers en el modelo base; el repositorio GGUF es compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Sorihon/Infinite-Horizon-26B-A4B se distribuye como un merge realizado con mergekit, segun las etiquetas del repositorio ("mergekit", "merge"). Los metadatos del Hub indican 25.971.339.550 parametros totales y la convencion de nombres A4B, coherente con modelos MoE de aproximadamente 26B totales y un subconjunto de parametros activos por token, si bien la model card no documenta el numero exacto de expertos, el ratio de activacion ni el tipo de atencion empleado.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni sobre innovaciones tecnicas concretas del modelo base. La model card del repositorio cuantizado solo documenta el proceso de cuantizacion: cuantizacion estatica con salida cuantizada en tensores (quantize_version 2, output_tensor_quantised 1, convert_type hf) y generacion de cuantizaciones ponderadas con ficheros imatrix, ademas de un fichero `.imatrix.gguf` de 0,2 GB para crear cuantizaciones propias.

La model card indica explicitamente que se trata de un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico (Infinite-Horizon-26B-A4B-GGUF). No se documenta el numero de capas, cabezas de atencion ni dimension de embedding.

## Capacidades

- Generacion de texto en ingles, dado que el unico idioma declarado es "en".
- Procesamiento de vision: la model card indica que el modelo es de vision y que los ficheros mmproj se alojan en el repositorio estatico hermano.
- Inferencia con llama.cpp y otros runtimes compatibles con GGUF.
- Posibles capacidades de mezcla de expertos derivadas de la nomenclatura A4B y de la existencia de un merge kit, no confirmadas en la documentacion.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles; solo se declara ingles.
- Modo de razonamiento extendido (etiquetas think), audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: usando la cuantizacion i1-Q4_K_S (16,0 GB) o i1-Q4_K_M (17,3 GB) se puede ejecutar un modelo de cerca de 26B en una GPU de 24 GB mediante llama.cpp u Ollama, algo imposible con pesos en precision completa.
- Servidores de inferencia en CPU con memoria RAM abundante: las variantes IQ2_M (10,8 GB) y Q3_K_M (13,7 GB) caben en servidores de 16 GB de RAM, utiles para entornos sin GPU dedicada.
- Prototipado de aplicaciones de vision por computador: al tratarse de un modelo de vision cuantizable, los ficheros mmproj del repositorio estatico permiten construir demos de descripcion de imagenes o analisis visual con presupuesto de memoria reducido.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes y un fichero imatrix, lo que facilita analisis de trade-off calidad/memoria/latencia en pipelines de benchmarking internos.
- Entornos con restricciones de disco y ancho de banda: el repo total ocupa 225,0 GB, pero una unica variante como i1-IQ3_XXS (11,7 GB) o i1-Q3_K_S (12,6 GB) se descarga e instala en minutos.
- Integracion en herramientas de terceros compatibles con endpoints: el tag "endpoints_compatible" indica que los pesos pueden servirse a traves de endpoints que consumen GGUF, como servidores basados en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no aporta tablas de MMLU, HumanEval, GSM8K ni cifras de perplexidad. Solo se incluye una grafica externa de ikawrakow que compara la calidad relativa de distintos tipos de cuantizacion (menor es mejor) y un enlace a las notas de Artefact2 sobre cuantizacion.

## Requisitos de hardware

- VRAM aproximada para inferencia, segun la variante descargada: 9,0 GB (IQ1_M), 10,8 GB (IQ2_M), 12,6 GB (Q3_K_S), 17,3 GB (Q4_K_M), 23,3 GB (Q6_K); hay que sumar overhead de contexto y KV cache.
- GPU recomendadas para variantes de alta calidad (Q4_K_M, Q6_K): A100 40/80 GB, H100 80 GB, RTX 4090 24 GB, RTX A6000 48 GB.
- Cabe en GPU de consumo: si. Las variantes IQ1_M a Q3_K_M (hasta 13,7 GB) caben en RTX 4080 16 GB, RTX 4070 Ti 16 GB y RTX 3060 12 GB en el caso de las mas agresivas; Q4_K_S y Q4_K_M (16,0-17,3 GB) encajan en RTX 4090 24 GB y RTX 3090 24 GB.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, servidores compatibles con la libreria llama.cpp, y cualquier runtime que consuma GGUF. TGI y vLLM no son compatibles directamente con GGUF cuantizado.
- Latencia y throughput estimados: no disponibles en la informacion. Dependen de la variante y del hardware; a modo de referencia general del formato, las cuantizaciones Q4_K_M suelen ofrecer el mejor equilibrio calidad/velocidad segun la propia model card ("fast, recommended").

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables concretos. La model card no menciona alternativas del mismo tamano ni de la misma tarea.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Infinite-Horizon-26B-A4B-i1-GGUF | 25.971.339.550 | No disponible | No disponible | Hugging Face (este repositorio) |
| Sorihon/Infinite-Horizon-26B-A4B (modelo base) | 25.971.339.550 | No disponible | No disponible | Hugging Face |
| mradermacher/Infinite-Horizon-26B-A4B-GGUF (cuantizaciones estaticas) | 25.971.339.550 | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia no declarada en la informacion disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base Sorihon/Infinite-Horizon-26B-A4B antes de cualquier despliegue en produccion.
- Solo se declara soporte de ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Al ser un merge de modelos, las propiedades emergentes y la coherencia en tareas de razonamiento pueden degradarse frente a los modelos originales; no se aportan benchmarks que lo aclaren.
- Las cuantizaciones muy agresivas (IQ1_M, IQ2_XXS, Q2_K_S) tienen perdida de calidad documentada por el autor: IQ1_M aparece marcada como "mostly desperate" y Q2_K_S como "very low quality".
- La nomenclatura A4B sugiere parametros activos reducidos, pero no se confirma; asumir inferencia rapida sin medirla puede llevar a expectativas erroneas.
- Riesgo de alucinacion: no hay informacion ni evaluaciones publicadas.
- Los ficheros mmproj para vision no estan en este repositorio, sino en el repositorio estatico; hay que descargarlos por separado para tareas multimodales.
- El repositorio completo ocupa 225,0 GB; seleccionar una unica variante antes de clonar para evitar descargas masivas.
- No hay informacion sobre longitud de contexto, por lo que no se puede garantizar el rendimiento con ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Infinite-Horizon-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Infinite-Horizon-26B-A4B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Infinite-Horizon-26B-A4B-GGUF
- Pagina de resumen y lista de descargas del autor: https://hf.tst.eu/model#Infinite-Horizon-26B-A4B-i1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Perfil de nicoboss: https://huggingface.co/nicoboss
- Empresa del autor: https://www.nethype.de/
