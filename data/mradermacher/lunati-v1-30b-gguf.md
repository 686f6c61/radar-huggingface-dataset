# mradermacher/Lunati-V1-30B-GGUF

## Resumen

Lunati-V1-30B es un modelo de lenguaje conversacional de tipo transformer con aproximadamente 27.850 millones de parametros, desarrollado por el usuario deshihito y publicado en Hugging Face junto con una adaptacion multimodal. Esta ficha describe concretamente la cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en entornos locales y en servidores con recursos de GPU limitados.

La model card original lo etiqueta como un modelo orientado a razonamiento con refuerzo, uso de herramientas, codigo, contexto largo y capacidades de agente. El modelo esta disponible bajo licencia Apache 2.0 y en los idiomas ingles y japones. Su relevancia actual radica en que ofrece un conjunto completo de cuantizaciones GGUF, incluyendo variantes pequenas desde 10,8 GB hasta variantes de alta calidad de 29,7 GB, lo que facilita su despliegue en herramientas como llama.cpp u Ollama.

El repositorio incluye ademas archivos mmproj para soporte multimodal y cuantizaciones i1 en un repositorio complementario. La disponibilidad de estas variantes permite adaptar el consumo de memoria al hardware, desde tarjetas graficas de consumo hasta aceleradores profesionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, etiquetada como muse_glimmer |
| Parametros totales | 27.854.794.240 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada; etiquetada como long-context |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer, aunque la informacion proporcionada no detalla el tipo exacto de variante. La model card incluye las etiquetas muse_glimmer, mugen y engramer, que no se explican en el material disponible. El numero de parametros es de aproximadamente 27,85 mil millones, y se distribuye como cuantizaciones GGUF de distintos tamanos.

La informacion disponible indica que el modelo ha sido entrenado con tecnicas de aprendizaje por refuerzo y esta orientado a tareas de agente, uso de herramientas y generacion de codigo. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron procesos especificos como RLHF o DPO. Tampoco se detalla innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Razonamiento y resolucion de tareas complejas, segun las etiquetas de refuerzo y agente.
- Generacion de codigo y asistencia en programacion.
- Uso de herramientas y function calling, segun la etiqueta tool-use.
- Capacidades de agente y razonamiento en varios pasos, segun las etiquetas agent y long-context.
- Manejo de contexto largo, aunque no se especifica la longitud maxima.
- Soporte multimodal, evidenciado por los archivos mmproj incluidos.
- Compatible con endpoints de inferencia, segun la etiqueta endpoints_compatible.

## Casos de uso

- Asistente conversacional multilingue en ingles y japones: el modelo puede mantener conversacionesmulti-turno con contexto largo, aunque no se especifica una longitud exacta; es adecuado para atencion al cliente o asistentes personales en esos idiomas.
- Generacion de codigo en entornos de desarrollo: su orientacion a codigo y uso de herramientas permite integrarlo en editores o pipelines de CI/CD para sugerencias y revisión automatica.
- Automatizacion de agentes: el modelo esta disenado para tareas de agente y multi-step reasoning, por lo que puede emplearse en flujos que requieran planificacion y ejecucion de acciones.
- Uso de herramientas externas: con soporte de function calling, puede consultar APIs, bases de datos o servicios web dentro de agentes.
- Procesamiento de documentos largos: la etiqueta long-context sugiere capacidad para analizar documentos extensos, aunque no se especifica la ventana.
- Despliegue local en hardware de consumo: las cuantizaciones Q2_K a Q4_K_M permiten ejecutar el modelo en equipos con 8-16 GB de VRAM dedicada.
- Aplicaciones multimodales: los archivos mmproj posibilitan tareas con imagen y texto, aunque no se detallan capacidades concretas.
- Inferencia en servidores con GPU profesional: las cuantizaciones Q6_K y Q8_0 ofrecen mayor calidad para despliegues en A100, H100 u similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~10,8 GB, Q3_K_S ~12,6 GB, Q3_K_M ~13,8 GB, Q3_K_L ~14,8 GB, IQ4_XS ~15,4 GB, Q4_K_S ~16,2 GB, Q4_K_M ~17,0 GB, Q5_K_S ~19,4 GB, Q5_K_M ~19,9 GB, Q6_K ~23,0 GB, Q8_0 ~29,7 GB; a estos valores hay que sumar overhead de contexto y KV cache.
- GPU recomendadas: para cuantizaciones Q2_Q4 en consumer GPU de 16-24 GB como RTX 4090 o RTX 4080; para cuantizaciones Q5-Q8 en GPU profesionales como A100 40/80 GB, H100 o similares.
- Cabe en consumer GPU: si, en las cuantizaciones Q2_K hasta Q5_K_M en GPU con 16-24 GB; las variantes Q6_K y Q8_0 requieren aproximadamente 23-30 GB y no caben en tarjetas de consumo de 24 GB sin offloading a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; el modelo base en formato transformers puede desplegarse con vLLM, TGI o transformers siempre que se disponga de la VRAM suficiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lunati-V1-30B-GGUF | 27,85 mil millones | No disponible (etiquetado long-context) | Apache 2.0 | GGUF y modelo base en HF |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks ni de datos concretos de modelos alternativos de la misma categoria, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: solo se confirman ingles y japones; no se garantiza un rendimiento fiable en espanol u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de cualquier componente adicional.
- Caveats para produccion: la model card no detalla el maximo de contexto real ni la calidad de las cuantizaciones de menor bits; las etiquetas muse_glimmer, mugen y engramer no se explican y pueden requerir verificacion.
- Al ser una cuantizacion, el rendimiento puede diferir del modelo base original; se recomienda validar en tareas concretas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lunati-V1-30B-GGUF
- Modelo base: https://huggingface.co/deshihito/Lunati-V1-30B
- Cuantizaciones ponderadas/i1: https://huggingface.co/mradermacher/Lunati-V1-30B-i1-GGUF
- Pagina de descargas del modelo: https://hf.tst.eu/model#Lunati-V1-30B-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
