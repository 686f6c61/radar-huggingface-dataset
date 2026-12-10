# mradermacher/PrismCode-27B-v2-i1-GGUF

## Resumen

PrismCode-27B-v2-i1-GGUF es la coleccion de cuantizaciones GGUF, generadas con imatrix, del modelo PrismCode-27B-v2 desarrollado por flintglass. Se trata de un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) especializado en generacion de codigo, con enfasis particular en Python, y afinado mediante tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO sobre una base de la familia Qwen3. Esta publicacion la firma mradermacher, un conocido creador de cuantizaciones de la comunidad, que distribuye los pesos en multiples niveles de compresion para facilitar su ejecucion en hardware de consumo.

La relevancia de esta ficha radica en que permite desplegar un modelo de codigo de 27B en equipos con recursos limitados, desde configuraciones de 8 GB de VRAM con cuantizaciones agresivas hasta 24 GB con cuantizaciones de alta fidelidad. El repositorio incluye 25 variantes cuantizadas (desde IQ1_S hasta Q6_K) mas un fichero imatrix para generar cuantizaciones propias, lo que cubre un espectro amplio de compromisos entre tamano, velocidad y calidad.

El modelo base esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y se distribuye en formato GGUF compatible con llama.cpp y sus derivados (Ollama, LM Studio, entre otros). La model card indica que se trata de un modelo de vision, aunque los ficheros mmproj, si existen, se alojan en el repositorio estatico hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun etiquetas del autor) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_M, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_0, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base PrismCode-27B-v2 se construye sobre una arquitectura transformer de la familia Qwen3, con 27,3 mil millones de parametros. Segun las etiquetas de la model card, el entrenamiento emplea RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization) sobre el corpus flintglass/PrismCode-Hard-Corpus, un dataset orientado a problemas de codigo de dificultad elevada. La evaluacion durante el entrenamiento se apoya en EvalPlus, un marco de verificacion de codigo generado que comprueba la correccion funcional de las soluciones.

La publicacion que nos ocupa no es el modelo original, sino la coleccion de cuantizaciones GGUF generadas por mradermacher mediante cuantizacion con imatrix (importance matrix), una tecnica que pondera la importancia de cada tensor segun su impacto en la perplejidad y permite obtener cuantizaciones de baja tasa de bits con una degradacion menor que la cuantizacion estandar. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y proporciona el fichero imatrix para que terceros puedan generar sus propias variantes. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de codigo, con especial enfasis en Python segun las etiquetas del autor (coding, python).
- Razonamiento orientado a la resolucion de problemas de programacion de dificultad elevada, entrenado con RLVR y GRPO.
- Verificacion funcional de codigo mediante EvalPlus durante el entrenamiento, lo que sugiere capacidad para producir soluciones ejecutables y correctas.
- Conversacion multi-turno (etiqueta conversational en la model card).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidad de vision declarada por el autor de la cuantizacion, aunque los ficheros mmproj, si existen, se alojan en el repositorio estatico hermano.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles (en); no se confirman otros idiomas.

## Casos de uso

- Generacion de codigo Python en produccion: el modelo esta afinado especificamente para Python y verificado con EvalPlus, por lo que encaja en pipelines de generacion de funciones, tests unitarios y refactorizaciones acotadas, ejecutables en local con cuantizaciones Q4_K_M o Q5_K_M.
- Asistente de programacion en IDE con despliegue local: gracias a las cuantizaciones de 8 a 20 GB, puede ejecutarse en una estacion de trabajo con GPU de consumo y ofrecer autocompletado y explicaciones de codigo sin enviar datos a la nube.
- Resolucion de problemas algoritmicos de dificultad alta: el entrenamiento con RLVR sobre un corpus de problemas dificiles lo hace adecuado para entornos de evaluacion competitiva o generacion de soluciones a retos de programacion, con verificacion posterior mediante tests.
- Generacion y correccion de tests: puede producir casos de prueba y detectar errores en codigo existente, integrándose en pipelines de CI/CD como paso de revision automatizada.
- Prototipado rapido en entornos con recursos limitados: las variantes IQ2 e IQ3 permiten ejecutar el modelo en GPUs de 8 a 12 GB, util para pruebas de concepto y experimentacion sin infraestructura dedicada.
- Educacion y tutoria de programacion: puede explicar fragmentos de codigo, proponer ejercicios y revisar soluciones de estudiantes en ingles, con la ventaja de que el despliegue local preserva la privacidad de los datos.
- Investigacion en tecnicas de cuantizacion: el repositorio incluye el fichero imatrix y 25 variantes, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en la calidad de modelos de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF, mas overhead de contexto y KV cache):
  - IQ1_S (8,3 GB) e IQ1_M (8,7 GB): aptas para GPUs de 10-12 GB, calidad muy degradada.
  - IQ2_XXS a IQ2_M (9,5-11,0 GB): GPUs de 12 GB.
  - IQ3_XXS a IQ3_S (12,0-13,2 GB): GPUs de 16 GB.
  - Q3_K_M a Q3_K_L (14,1-15,3 GB): GPUs de 16-20 GB.
  - IQ4_XS a Q4_K_M (15,9-17,3 GB): GPUs de 20-24 GB.
  - Q5_K_S a Q5_K_M (19,3-19,9 GB): GPUs de 24 GB.
  - Q6_K (22,7 GB): GPUs de 24 GB con margen ajustado o 32 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4 y Q5; RTX 4080 o 4070 Ti Super (16 GB) para IQ3 y Q3; A100 40 GB o H100 para cuantizaciones altas con contexto largo; GPUs de 8-12 GB solo con IQ1/IQ2.
- Cabe en GPU de consumo: si, en RTX 3090, 4090, 4080, 4070 Ti Super y similares, segun la cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base es compatible con transformers y, presumiblemente, con vLLM y TGI en formato safetensors (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismCode-27B-v2 (esta ficha) | 27,3 B | no disponible | Apache 2.0 | GGUF (25 variantes) | Especializado en codigo Python, RLVR/GRPO |
| Qwen3-32B | 32 B | no disponible | Apache 2.0 | safetensors, GGUF | Base de la familia; proposito general |
| Qwen2.5-Coder-32B | 32 B | no disponible | Apache 2.0 | safetensors, GGUF | Especializado en codigo, referencia del sector |

La comparacion cuantitativa de rendimiento no esta disponible en la informacion proporcionada; los modelos alternativos se citan por pertenecer a la misma familia y categoria de tamano.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Las cuantizaciones de muy baja tasa de bits (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en explicaciones de codigo y APIs poco documentadas; se recomienda verificar funcionalmente las soluciones generadas.
- No se dispone de informacion sobre sesgos especificos del modelo ni sobre evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados pueden arrastrar las condiciones de la familia Qwen3; conviene revisar la licencia del modelo base original.
- El repositorio ocupa 316,2 GB en total; descargar todas las variantes no es practico, conviene seleccionar una o dos cuantizaciones.
- La capacidad de vision declarada no esta confirmada para esta coleccion; los ficheros mmproj, si existen, estan en el repositorio estatico hermano.
- No se han publicado benchmarks en la informacion disponible, por lo que las afirmaciones de calidad deben validarse con evaluaciones propias.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/mradermacher/PrismCode-27B-v2-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/PrismCode-27B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-27B-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Pagina de descargas del autor: https://hf.tst.eu/model#PrismCode-27B-v2-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
