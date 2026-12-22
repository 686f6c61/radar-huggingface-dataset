# mradermacher/Muse-Glimmer-1.5-30B-LiberShift-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-LiberShift-i1-GGUF es una coleccion de cuantizaciones GGUF en formato imatrix del modelo Muse-Glimmer-1.5-30B-LiberShift, un modelo de lenguaje de aproximadamente 27.854.794.240 parametros (cerca de 30B) derivado de una variante "abliterated" y "uncensored" del modelo base. La publica el usuario mradermacher, especializado en generar cuantizaciones GGUF de terceros para consumo local, y el modelo original pertenece a Dissuade3.

El modelo esta orientado a conversacion en ingles y se distribuye bajo licencia Apache 2.0. La model card indica que es un modelo con capacidad de vision, con ficheros mmproj disponibles en el repositorio estatico complementario (Muse-Glimmer-1.5-30B-LiberShift-GGUF). El repositorio i1-GGUF incluye 25 cuantizaciones con tamanos que van desde 6,6 GB (i1-IQ1_S) hasta 23,0 GB (i1-Q6_K), lo que permite ejecutarlo en un rango amplio de hardware, desde GPUs de consumo hasta servidores.

Su relevancia actual radica en que ofrece una via practica de ejecutar un modelo de ~30B en local con llama.cpp o derivados, con cuantizaciones de calidad variable y un fichero imatrix para generar cuantizaciones propias. La ausencia de datos de entrenamiento, benchmarks o arquitectura detallada en la informacion disponible limita la evaluacion tecnica rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (~30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); modelo base en transformers |
| Tamano del repositorio | 303.4 GB |
| Fichero imatrix | Muse-Glimmer-1.5-30B-LiberShift.imatrix.gguf (0,1 GB) |
| Modelo base | Dissuade3/Muse-Glimmer-1.5-30B-LiberShift |
| Descargas | 4456 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo (tipo de transformer, atencion, posible mezcla de expertos, etc.) en la documentacion proporcionada. Los metadatos del Hub indican unicamente el numero total de parametros (27.854.794.240) y que el modelo base es Dissuade3/Muse-Glimmer-1.5-30B-LiberShift. La model card menciona que es un modelo de vision, lo que sugiere que el modelo base incorpora un codificador visual, pero no se detalla su estructura.

Tampoco hay datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Las etiquetas "abliterated", "uncensored" y "libershift" indican que el modelo base ha sido modificado para reducir o eliminar mecanismos de rechazo (refusal) tipicos de modelos alineados, pero no se especifica la metodologia exacta empleada. La cuantizacion i1 se ha realizado con imatrix (matriz de importancia), lo que mejora la calidad respecto a cuantizaciones estaticas a igualdad de tamano.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, segun las etiquetas "conversational" y "en".
- Capacidad de vision: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico complementario.
- Comportamiento "uncensored" y "abliterated": el modelo base ha sido modificado para reducir rechazos en temas sensibles.
- Compatibilidad con vLLM y endpoints compatibles, segun las etiquetas del Hub.
- Compatibilidad con llama.cpp y derivados al estar en formato GGUF.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones i1-Q4_K_M (17,0 GB) o i1-Q4_K_S (16,2 GB) permiten ejecutar un modelo de ~30B en GPUs con 24 GB de VRAM, como la RTX 4090, con calidad razonable y velocidad aceptable mediante llama.cpp.
- Evaluacion de modelos sin censura en investigacion: las variantes "abliterated" y "uncensored" son utiles para estudiar el comportamiento de modelos sin mecanismos de rechazo en tareas de red teaming, analisis de sesgos o generacion de contenido que modelos alineados rechazan.
- Generacion de cuantizaciones propias: el fichero imatrix incluido (0,1 GB) permite generar cuantizaciones personalizadas con herramientas de llama.cpp para ajustar el equilibrio calidad/tamano a un hardware concreto.
- Despliegue en servidores con vLLM: la etiqueta "vllm" y "endpoints_compatible" sugiere que las cuantizaciones pueden servirse mediante APIs compatibles con OpenAI, util para integrar el modelo en pipelines internos.
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como "conversational" y soporta conversaciones multi-turno, adecuado para prototipos de chat en entornos controlados.
- Analisis de imagenes en local (si se usa el mmproj del repositorio estatico): al ser un modelo de vision, puede emplearse para tareas de descripcion o analisis de imagenes en entornos sin conexion, siempre que se descargue el fichero mmproj correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion elegida. Las cuantizaciones de menor tamano (i1-IQ1_S, 6,6 GB; i1-IQ1_M, 7,2 GB) caben en GPUs de 8 GB, aunque con calidad muy degradada. Las cuantizaciones recomendadas (i1-Q4_K_M, 17,0 GB; i1-Q4_K_S, 16,2 GB) requieren al menos 24 GB de VRAM para cargar el modelo completo en GPU.
- GPUs recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4; A100 (40/80 GB) o H100 (80 GB) para cuantizaciones Q5/Q6 o para servir con vLLM con mayor contexto y concurrencia.
- Cabe en GPU de consumo: si, en GPUs de 24 GB con cuantizaciones Q4, y en GPUs de 8-12 GB con cuantizaciones IQ2/IQ3 de menor calidad.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (segun etiqueta), y cualquier runtime compatible con GGUF. Los ficheros mmproj para vision estan en el repositorio estatico.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. La informacion disponible no incluye modelos comparables con datos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LiberShift-i1-GGUF | ~30B | no disponible | apache-2.0 | GGUF | Cuantizaciones imatrix, uncensored, vision |
| Alternativas de ~30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos del modelo base. Al ser un modelo "uncensored" y "abliterated", es previsible que genere contenido que modelos alineados rechazan, lo que incrementa el riesgo de outputs inapropiados en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el riesgo es el habitual en modelos de ~30B sin datos de benchmarks.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles ("en"); no se garantiza un rendimiento adecuado en castellano u otros idiomas. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es una modificacion "uncensored" de un modelo de terceros; conviene verificar la licencia y condiciones del modelo original Dissuade3/Muse-Glimmer-1.5-30B-LiberShift antes de uso comercial.
- Caveats para produccion: las cuantizaciones de menor tamano (IQ1, IQ2) degradan notablemente la calidad; la model card las etiqueta como "for the desperate" o "mostly desperate". El repositorio pesa 303,4 GB, por lo que conviene descargar solo la cuantizacion necesaria. No hay datos de latencia ni throughput para planificar capacidad.
- La model card advierte de que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico; sin ellos, las capacidades de vision no estaran disponibles en el repositorio i1-GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-LiberShift-i1-GGUF
- Modelo base: https://huggingface.co/Dissuade3/Muse-Glimmer-1.5-30B-LiberShift
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-LiberShift-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-LiberShift-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
