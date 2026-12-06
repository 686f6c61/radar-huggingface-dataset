# mradermacher/Qwen3.5-9B-Kimi-k3-Distilled-i1-GGUF

## Resumen

Qwen3.5-9B-Kimi-k3-Distilled-i1-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo khazarai/Qwen3.5-9B-Kimi-k3-Distilled, preparada por el usuario mradermacher. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) derivado de la familia Qwen3.5, afinado mediante destilacion sobre un conjunto de trazas de codigo y depuracion generadas a partir de Kimi-k3 (dataset greghavens/kimi-k3-coding-and-debugging-traces). El resultado es un modelo orientado a tareas de programacion, razonamiento y uso como agente.

La relevancia de esta publicacion es practica: ofrece cuantizaciones con imatrix (etiquetadas i1) en un rango que va desde IQ1_S (3,3 GB) hasta Q6_K y superiores, lo que permite ejecutar un modelo de 9B en hardware de consumo modesto. El repositorio ocupa 115,6 GB en total por la acumulacion de todas las variantes, aunque cada archivo individual es mucho mas pequeno.

El modelo base esta pensado para conversacion, generacion de codigo y flujos de agente. La model card del cuantizador menciona que se trata de un modelo de vision, si bien los archivos mmproj (proyector multimodal) no se incluyen en este repositorio sino en el repositorio de cuantizaciones estaticas del mismo autor. La licencia declarada es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-Q2_K, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-IQ3_XS, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K y superiores |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix incluido); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 con 9,2 mil millones de parametros. No se dispone de informacion detallada sobre el numero de capas, dimension oculta, mecanismo de atencion ni longitud de contexto nativa en la informacion proporcionada. El proceso de entrenamiento consistio en una destilacion sobre trazas de codigo y depuracion (dataset kimi-k3-coding-and-debugging-traces), lo que orienta el ajuste hacia tareas de programacion, correccion de errores y razonamiento paso a paso. No se detalla si hubo RLHF, DPO ni la composicion exacta del dataset.

Esta publicacion concreta no reentrena el modelo: aplica cuantizacion GGUF con imatrix (variantes i1) sobre los pesos del modelo base. Las cuantizaciones con imatrix usan una matriz de importancia calculada a partir de datos de calibracion para preservar mejor los pesos relevantes en tasas de bits bajas, lo que mejora la calidad frente a cuantizaciones estaticas del mismo tamano. El autor indica que las variantes IQ suelen rendir mejor que las no-IQ de tamano equivalente. La model card menciona que el modelo es multimodal (vision), pero el proyector mmproj no se incluye en este repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Generacion y depuracion de codigo, con enfasis en trazas de razonamiento y correccion de errores.
- Razonamiento paso a paso orientado a tareas de agente (etiquetas think, segun los tags del modelo).
- Soporte declarado para uso como agente y flujos de multiples pasos.
- Capacidad multimodal (vision) segun la model card, supeditada a disponer de los ficheros mmproj del repositorio estatico.
- Idiomas: unicamente ingles declarado.
- Compatibilidad con endpoints (tag endpoints_compatible) y con text-generation-inference.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.

## Casos de uso

- Asistente de programacion en local: con la cuantizacion i1-Q4_K_M (5,9 GB) el modelo cabe en una GPU de consumo de 8-12 GB y puede resolver tareas de autocompletado, explicacion de codigo y correccion de errores sin enviar codigo a terceros.
- Depuracion automatizada en CI/CD: integrado via llama.cpp o un servidor compatible con la API de OpenAI, puede analizar trazas de fallo y proponer parches en pipelines internos, aprovechando su ajuste sobre trazas de depuracion.
- Agente de refactorizacion: con soporte declarado de agentes, puede encadenar pasos de lectura de repositorio, identificacion de errores y propuesta de cambios en tareas acotadas.
- Prototipado de herramientas de razonamiento: util para experimentar con modos de razonamiento y etiquetas think en entornos de investigacion sin coste de API.
- Asistencia educativa en programacion: generar explicaciones de codigo y ejercicios en ingles para plataformas de aprendizaje, ejecutandose en hardware modesto.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable en local, encaja en organizaciones que no pueden usar servicios en la nube para su codigo.
- Pruebas de pipelines multimodales: si se descargan los ficheros mmproj del repositorio estatico, puede emplearse para tareas basicas de comprension de imagenes junto con texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, incluye overhead de contexto): i1-IQ1_S ~3,3 GB; i1-IQ2_XS ~3,8 GB; i1-IQ3_S ~4,6 GB; i1-Q4_K_M ~5,9 GB; i1-Q5_K_M ~6,7 GB; i1-Q6_K y superiores por encima de 7 GB. A estas cifras hay que anadir el espacio para la cache KV, que depende de la longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para cuantizaciones altas y contextos largos; A100/H100 solo si se necesita mucho throughput o contextos muy grandes.
- Cabe en GPU de consumo: si. Las cuantizaciones Q4 caben en tarjetas de 8 GB con contexto moderado; las Q2/IQ2 caben en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, servidores compatibles con la API de OpenAI (llama-server), y TGI para las variantes no GGUF del modelo base.
- Latencia y throughput: no disponibles. Como referencia cualitativa, un 9B en Q4 en una RTX 4090 suele superar decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Kimi-k3-Distilled-i1-GGUF (este) | 9,2B | no disponible | Apache 2.0 | GGUF | Destilado sobre trazas de codigo; solo ingles |
| Qwen3.5-9B-Kimi-k3-Distilled (base) | 9,2B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| Qwen3.5-9B-Kimi-k3-Distilled-GGUF (estatico, mismo autor) | 9,2B | no disponible | Apache 2.0 | GGUF | Cuantizaciones sin imatrix; incluye mmproj para vision |

No se dispone de datos de benchmarks para establecer una comparacion de rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- Solo ingles declarado: el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Riesgo de alucinacion propio de modelos destilados de 9B, especialmente en tareas de codigo complejas o APIs poco frecuentes.
- Las cuantizaciones por debajo de Q4 (especialmente IQ1 e IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La capacidad de vision requiere descargar los ficheros mmproj del repositorio estatico; en este repositorio no estan incluidos.
- No se detalla la longitud de contexto soportada, lo que dificulta planificar despliegues con ventanas largas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del dataset de destilacion antes de un uso comercial a gran escala.
- El repositorio completo ocupa 115,6 GB; descargar solo la variante necesaria para evitar consumo innecesario de disco.
- El modelo base es una destilacion de terceros (khazarai) sobre Qwen3.5; no hay validacion independiente publicada de su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-9B-Kimi-k3-Distilled-i1-GGUF
- Modelo base: https://huggingface.co/khazarai/Qwen3.5-9B-Kimi-k3-Distilled
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen3.5-9B-Kimi-k3-Distilled-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-9B-Kimi-k3-Distilled-i1-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/greghavens/kimi-k3-coding-and-debugging-traces
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
