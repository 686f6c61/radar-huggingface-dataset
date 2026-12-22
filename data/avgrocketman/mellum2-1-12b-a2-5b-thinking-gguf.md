# avgrocketman/Mellum2.1-12B-A2.5B-Thinking-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-GGUF es la distribucion en formato GGUF del modelo de razonamiento Mellum2.1-12B-A2.5B-Thinking de JetBrains, publicada por el usuario avgrocketman. Se trata de un modelo de mezcla de expertos (MoE) con 12.149.923.072 parametros totales, 64 expertos de los cuales se activan 8 por token, y una ventana de contexto de 131.072 tokens. El modelo emite su cadena de razonamiento dentro de etiquetas think antes de la respuesta final, lo que lo sitúa en la categoria de modelos con modo de pensamiento explicito.

La relevancia de esta publicacion radica en que ofrece compilaciones cuantizadas listas para ejecutar en llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF, ademas de incluir la cabeza de prediccion multi-token (MTP) del modelo para decodificacion especulativa. Esto permite desplegar un MoE de 12B en hardware de consumo con perdidas de calidad medidas y cuantificadas (KL divergence y coincidencia de token principal frente a BF16).

El repositorio tiene un tamano de 8,1 GB y se distribuye bajo licencia Apache 2.0. Los idiomas soportados declarados se limitan al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 64 expertos, 8 activados por token |
| Parametros totales | 12.149.923.072 |
| Parametros activos | 2.500 millones (A2.5B, segun el nombre del modelo) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, MXFP4_MOE |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Mellum2.1 Thinking es un transformer de tipo Mixture-of-Experts con 64 expertos y 8 activos por token, lo que da un total de 12,15B parametros con aproximadamente 2,5B activos por paso de inferencia. La ventana de contexto alcanza los 131.072 tokens. El modelo incorpora un modo de razonamiento que genera la cadena de pensamiento dentro de etiquetas think antes de producir la respuesta final.

Una innovacion tecnica destacable es la cabeza de prediccion multi-token (MTP): un bloque transformer adicional con la misma forma de atencion y MoE que una capa del modelo, entrenado para predecir el token siguiente al recien muestreado. En llama.cpp se emplea como borrador especulativo mediante `--spec-type draft-mtp`, de modo que el modelo completo verifica cada token propuesto y la salida no cambia, pero la generacion se acelera cuando los borradores se aceptan. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento explicito (cadena de pensamiento en etiquetas think).
- Razonamiento multi-paso orientado a problemas de logica, matematicas y analisis.
- Generacion de codigo y tareas de programacion (el modelo base procede de JetBrains).
- Decodificacion especulativa mediante la cabeza MTP incluida en el repositorio.
- Compatibilidad con API OpenAI a traves del servidor de llama.cpp.
- Soporte de cuantizacion agresiva (hasta MXFP4_MOE de 7,0 GB) con perdidas medidas.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se declara soporte de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Razonamiento asistido en local: ejecutar el modelo con llama.cpp u Ollama en una estacion de trabajo para resolver problemas de logica y matematicas con cadena de pensamiento visible, aprovechando la ventana de 131.072 tokens para incluir documentacion extensa como contexto.
- Generacion de codigo en entornos sin conexion: desplegar la variante Q6_K (10,9 GB) en una GPU de consumo para autocompletado y explicacion de codigo, con la cabeza MTP activada para reducir la latencia de generacion.
- Analisis de documentos largos: procesar informes o bases de codigo completas en una sola pasada gracias al contexto de 131.072 tokens, con la traza de razonamiento en etiquetas think para auditar el proceso.
- Servidor de inferencia compatible con OpenAI: levantar `llama serve` y exponer un endpoint en `http://localhost:9931/v1` para integrar el modelo en aplicaciones existentes que usan el SDK de OpenAI sin cambios de codigo.
- Evaluacion de cuantizaciones: utilizar las metricas de KL divergence y coincidencia de token principal publicadas (Q6_K con KLD 0,020 y 93,9% de coincidencia; Q4_K_M con KLD 0,075 y 88,0%) para elegir el equilibrio entre calidad y huella de memoria en funcion del hardware disponible.
- Prototipado de decodificacion especulativa: emplear el archivo MTP independiente (1,8 GB) junto con cualquier cuantizacion para medir la aceleracion de la generacion en llama.cpp sin alterar la salida del modelo.
- Educacion e investigacion: inspeccionar las cadenas de razonamiento del modelo para estudiar como un MoE de 12B con 2,5B activos estructura su pensamiento en tareas de programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye unicamente metricas de fidelidad de cuantizacion frente a BF16 sobre Wikitext-2 (n_ctx=512):

| Cuantizacion | Tamano | KLD vs BF16 | Coincidencia token principal |
|---|---|---|---|
| BF16 | 24,3 GB | referencia | referencia |
| Q8_0 | 12,9 GB | 0,008 | 96,1% |
| Q6_K | 10,9 GB | 0,020 | 93,9% |
| Q4_K_M | 8,1 GB | 0,075 | 88,0% |
| MXFP4_MOE | 7,0 GB | 0,115 | 85,6% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,0 GB (MXFP4_MOE) y 24,3 GB (BF16), pasando por 8,1 GB (Q4_K_M), 10,9 GB (Q6_K) y 12,9 GB (Q8_0); hay que anadir el espacio de la cache KV para el contexto, que con 131.072 tokens puede ser considerable.
- GPU recomendadas: A100 o H100 para BF16 y contextos largos; RTX 4090 (24 GB) para Q8_0 o Q6_K con contexto moderado; RTX 3090 o 4080 para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M (8,1 GB) o MXFP4_MOE (7,0 GB) en tarjetas de 12 GB o superiores; Q6_K (10,9 GB) requiere al menos 16 GB para dejar margen a la cache KV.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama cli`), Ollama, LM Studio y cualquier runtime compatible con GGUF; el servidor expone una API compatible con OpenAI.
- Latencia y throughput: no disponibles; la cabeza MTP permite acelerar la generacion mediante decodificacion especulativa, pero no se publican cifras concretas.
- Ajustes de muestreo recomendados por el autor: `--temp 0.6 --top-p 0.95 --top-k 20`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking-GGUF | 12,15B totales / 2,5B activos | 131.072 | Apache 2.0 | GGUF |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking | 12,15B totales / 2,5B activos | 131.072 | Apache 2.0 | safetensors (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: el modelo declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Alucinacion: como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento largo; la cadena de pensamiento en etiquetas think no garantiza correccion.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de JetBrains.
- Cuantizacion: las variantes de 4 bits (Q4_K_M, MXFP4_MOE) degradan la fidelidad frente a BF16 (KLD 0,075 y 0,115 respectivamente); para tareas sensibles se recomienda Q6_K o superior.
- Contexto: aunque la ventana es de 131.072 tokens, el uso de contextos muy largos incrementa la memoria de la cache KV y puede afectar al throughput.
- Repositorio: el paquete tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente de un usuario tercero, no del equipo de JetBrains, aunque el modelo base si es oficial.
- La cabeza MTP solo acelera la generacion cuando los borradores se aceptan; el beneficio real depende de la carga de trabajo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/avgrocketman/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Repositorio GGUF del modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama.app: https://llama.app
