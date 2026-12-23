# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una variante "abliterated" (sin rechazo) de la familia Muse-Glimmer 1.5 de 30B parametros. El repositorio no contiene pesos en precision completa, sino ficheros GGUF cuantizados con el metodo i1 (imatrix) para su uso en llama.cpp y motores compatibles, con un total de 27.854.794.240 parametros en los pesos base.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de ~28B parametros en hardware de consumo mediante cuantizaciones que van desde 6,6 GB (IQ1_S) hasta 23,0 GB (Q6_K), manteniendo el caracter "uncensored" del modelo base. La model card indica que el modelo base es de tipo vision (existen ficheros mmproj en el repositorio estatico), aunque la informacion disponible no detalla la arquitectura interna ni la longitud de contexto.

El modelo esta etiquetado como conversacional, compatible con endpoints y con soporte declarado para vLLM, y se distribuye bajo licencia Apache 2.0. Los datos disponibles no incluyen informacion sobre el proceso de entrenamiento, el dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo vision segun la model card) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); pesos completos en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, uso de MoE o atencion lineal). La model card del repositorio cuantizado unicamente indica que se trata de un "vision model" y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico asociado. El modelo base es OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una version "abliterated" de Muse-Glimmer 1.5 30B, lo que implica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones de este repositorio se han generado con el metodo i1 (imatrix), que emplea una matriz de importancia para preservar mejor la calidad en cuantizaciones de baja precision; el fichero imatrix esta incluido en el repositorio para permitir generar cuantizaciones propias.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Capacidades de vision segun la model card (el modelo base es de tipo vision; los ficheros mmproj estan en el repositorio estatico).
- Comportamiento "uncensored"/"abliterated": el modelo base ha sido modificado para reducir los rechazos ante solicitudes que un modelo alineado rechazaria.
- Compatibilidad declarada con vLLM y con endpoints compatibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de modelos "abliterated" frente a modelos alineados, comparando tasas de rechazo y calidad de respuesta en tareas sensibles.
- Evaluacion de cuantizaciones: los multiples niveles de cuantizacion (de IQ1_S a Q6_K) permiten analizar la degradacion de calidad en funcion del tamano del fichero, util para decidir el equilibrio entre VRAM y rendimiento.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (17,0 GB) o Q5_K_M (19,9 GB) el modelo cabe en GPUs de consumo de 24 GB (RTX 3090/4090) y puede servir como asistente conversacional privado sin conexion.
- Generacion de texto creativo sin filtros: el caracter uncensored lo hace adecuado para tareas de escritura creativa o escenarios de juego de rol donde se requiere menor censura, siempre que el operador asuma la responsabilidad del contenido generado.
- Prototipado de pipelines conversacionales: la compatibilidad declarada con vLLM y endpoints permite integrarlo en entornos de pruebas para validar flujos de dialogo antes de pasar a modelos en produccion.
- Analisis de imagenes (si se usan los ficheros mmproj del repositorio estatico): el modelo base es de tipo vision, por lo que puede emplearse en tareas de descripcion o interpretacion de imagenes en entornos locales.
- Ajuste fino posterior: al estar bajo licencia Apache 2.0, los pesos cuantizados pueden servir de base para experimentos de fine-tuning o destilacion en proyectos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~7 GB (IQ1_S, 6,6 GB de fichero) y ~23 GB (Q6_K, 23,0 GB de fichero), mas el overhead de contexto y de los ficheros mmproj si se usa vision.
- Cuantizaciones recomendadas: Q4_K_M (17,0 GB) para calidad/velocidad equilibrada; Q4_K_S (16,2 GB) como alternativa optima en tamano; Q5_K_M (19,9 GB) si hay margen de VRAM.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M o Q5_K_M; GPUs de 16 GB solo admiten cuantizaciones IQ3/IQ4_XS; A100/H100 para cuantizaciones altas o despliegue con vLLM.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 12-16 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; vLLM segun los tags del repositorio (aunque vLLM requiere normalmente pesos en precision completa o AWQ/GPTQ, no GGUF).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF (este) | ~27,85B | no disponible | apache-2.0 | GGUF (i1) | Cuantizaciones imatrix de un modelo uncensored de tipo vision |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~27,85B | no disponible | apache-2.0 | safetensors (modelo base) | Pesos completos del modelo base |
| mradermacher/Muse-Glimmer-1.5-30B-Uncensored-GGUF | ~27,85B | no disponible | apache-2.0 | GGUF (estatico) | Cuantizaciones estaticas del mismo modelo base, incluye mmproj |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y etiquetado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Al ser una variante "abliterated"/uncensored, el modelo puede generar contenido sensible, ofensivo o inapropiado; el operador debe implementar sus propias salvaguardas si lo despliega en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de lenguaje, puede inventar informacion.
- Las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es una modificacion de un modelo de terceros; conviene verificar las condiciones del modelo original Muse-Glimmer 1.5.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de casos de uso con ventanas largas.
- El repositorio ocupa 303,4 GB en total por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- La model card advierte de que los ficheros mmproj (vision) estan en el repositorio estatico, no en este.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
