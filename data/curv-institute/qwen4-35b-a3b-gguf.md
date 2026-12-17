# curv-institute/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la conversion a formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por curv-institute con cuantizaciones optimizadas para ejecutar un asistente de programacion en local. El modelo base es un MoE (Mixture of Experts) de 35B parametros totales con aproximadamente 3B activos por token, disenado para tareas de coding-agent y entrada de imagen y texto. La ficha se centra en la variante CURV-Q4_K_G2, que ocupa 36,18 GB en disco repartidos en dos ficheros: 24,66 GB de pesos y una tabla de consulta de 11,52 GB que llama.cpp lee bajo demanda.

La relevancia de esta publicacion radica en que ofrece una cuantizacion Q4 medida y validada para hardware de consumo de gama alta, en concreto sistemas AMD Strix Halo con 128 GB de memoria unificada y NVIDIA GB10. El autor reporta 99 tokens/s tras un prompt de 8K y 104 tokens/s tras uno de 32K en un Ryzen AI Max+ 395, usando el cabezal de prediccion multi-token integrado del modelo con el runtime Gufo 0.41. Incluye tambien una variante CURV-Q4_K_3090 de 34,81 GB pensada para una unica GPU de 24 GB (clase RTX 3090) con todas las capas en GPU a 32K de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun la nomenclatura A3B del modelo base |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B segun la nomenclatura del modelo base |
| Parametros activos | ~3B (inferido de la nomenclatura A3B; no confirmado en la informacion) |
| Longitud de contexto | 32K documentado en la variante 3090; 8.192 tokens en el ejemplo de servidor |
| Tipos de cuantizacion | Q4_K_G2, Q4_K_G, Q5_K, Q4_K_3090 (todas GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con componente vision mmproj-BF16.gguf (0,90 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parametros totales y unos 3B activos por token, lo que permite un rendimiento de inferencia propio de un modelo mucho menor manteniendo la capacidad de un modelo de mayor tamano. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base Qwen/Qwen4-35B-A3B y no se incluyen aqui.

La innovacion tecnica destacada en esta publicacion es el empaquetado en dos ficheros de la cuantizacion CURV-Q4_K_G2: el primero contiene 24,66 GB de pesos y el segundo es una tabla de consulta de 11,52 GB que llama.cpp puede leer desde disco segun necesidad, reduciendo la presion sobre la VRAM. Ademas, el modelo incluye un cabezal de prediccion multi-token (MTP) integrado que el runtime Gufo 0.41 aprovecha para decodificacion especulativa, proponiendo varios tokens a la vez que el modelo verifica antes de devolverlos. Tambien se soporta un modelo borrador externo DFlash2 (Qwen4-35B-A3B-DFlash2-Q4_K_M.gguf) como alternativa al MTP.

## Capacidades

- Generacion de texto y razonamiento en el contexto de un asistente de programacion.
- Generacion y edicion de codigo, con soporte para tareas de coding-agent.
- Soporte de tool calling y function calling, segun la evaluacion del autor sobre respuestas y llamadas a herramientas.
- Capacidad de agente y razonamiento multi-paso, orientada a flujos de trabajo de programacion.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el componente vision mmproj-BF16.gguf de 0,90 GB.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo puede servir como backend de un cliente de codigo compatible con OpenAI apuntando a `http://127.0.0.1:8080/v1`, con 8.192 tokens de contexto por defecto y ampliable segun memoria disponible.
- Autocompletado y edicion de codigo en el editor: con 99-104 tokens/s en Strix Halo, es viable para sugerencias interactivas en tiempo real dentro del IDE.
- Agentes de codigo multi-paso: el soporte de tool calling y el razonamiento multi-paso permiten encadenar lecturas de ficheros, ejecuciones y correcciones en pipelines de desarrollo.
- Revision de codigo con entrada de imagen: el componente vision permite analizar capturas de pantalla de errores, diagramas o interfaces junto con el codigo textual.
- Despliegue en estacion de trabajo con GPU unica de 24 GB: la variante CURV-Q4_K_3090 cabe en una RTX 3090 con todas las capas en GPU a 32K de contexto, adecuada para desarrolladores individuales.
- Servidor de inferencia en hardware AMD Strix Halo: con 128 GB de memoria unificada y el runtime Gufo, se obtiene un servidor local de un solo flujo con decodificacion especulativa MTP.
- Evaluacion y reproduccion de resultados: la variante CURV-Q4_K_G permite reproducir los resultados de la release del 10 de diciembre, util para comparativas controladas.

## Benchmarks y rendimiento

El autor publica una comparativa entre CURV-Q4_K_G2 y la cuantizacion UD-Q4_K_XL de Unsloth sobre 30 tareas de coding-agent y codigo de 60 ficheros en 26 repositorios, con ejemplos reservados durante el desarrollo:

| Medicion | CURV-Q4_K_G2 | UD-Q4_K_XL |
|---|---:|---:|
| Tareas superadas de 30 (media de tres ejecuciones) | 27,7 | 27,0 |
| Velocidad tras prompt de 8K, cabezal borrador integrado | 99 tokens/s | 92 tokens/s |
| Velocidad tras prompt de 32K, cabezal borrador integrado | 104 tokens/s | 92 tokens/s |
| Descarga para uso de texto | 36,18 GB | 36,24 GB |

En respuestas y llamadas a herramientas, las predicciones del siguiente token de G2 fueron aproximadamente un 8% mas cercanas al Qwen de precision completa segun divergencia KL. En codigo plano la diferencia fue lo bastante pequena como para considerarse un empate. Con el modelo borrador DFlash2 se midieron 94 tokens/s tras 8K y 91 tokens/s tras 32K. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 36,18 GB en disco para CURV-Q4_K_G2 (24,66 GB de pesos mas 11,52 GB de tabla de consulta); 34,81 GB para CURV-Q4_K_3090; 37,25 GB para CURV-Q5_K.
- GPU recomendadas: sistemas AMD Strix Halo con 128 GB (Ryzen AI Max+ 395) y NVIDIA GB10, segun las pruebas del autor; RTX 3090 de 24 GB para la variante CURV-Q4_K_3090.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) con la variante especifica a 32K de contexto; en G2 con offload completo a 24 GB se excedio la memoria disponible con contexto de 32K, cabezal borrador y cache de contexto de 16 bits.
- Opciones de despliegue: llama.cpp (llama-server con soporte Qwen4 y opcion `-lzm`), runtime Gufo 0.41 con decodificacion especulativa MTP o DFlash2, y endpoint compatible con OpenAI.
- Latencia y throughput: 99 tokens/s tras 8K y 104 tokens/s tras 32K con MTP en Ryzen AI Max+ 395; 94 y 91 tokens/s con DFlash2; 92 tokens/s para UD-Q4_K_XL en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (30 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CURV-Q4_K_G2 (esta ficha) | 35B totales / ~3B activos | 32K documentado | 27,7/30 | apache-2.0 | GGUF en Hugging Face |
| UD-Q4_K_XL (Unsloth) | 35B totales / ~3B activos | no disponible | 27,0/30 | apache-2.0 | GGUF en Hugging Face |
| CURV-Q4_K_3090 | 35B totales / ~3B activos | 32K | no disponible | apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | referencia de precision completa | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La evaluacion de rendimiento se limita a 30 tareas de coding-agent y 60 ficheros de 26 repositorios; no hay benchmarks estandar publicados en la informacion disponible.
- La variante CURV-Q5_K es una preview cuyo rendimiento en tareas de codigo independientes no esta verificado por el autor.
- En una RTX 3090 de 24 GB, CURV-Q4_K_G2 excede la memoria disponible con offload completo a 32K, cabezal borrador y cache de contexto de 16 bits; hay que reducir `-ngl` o usar la variante CURV-Q4_K_3090.
- Las mediciones de calidad cubren solo texto; el componente vision no tiene evaluacion publicada.
- Los idiomas soportados no estan documentados, por lo que no se puede garantizar cobertura multilingue.
- La licencia Apache-2.0 se hereda de Qwen; conviene verificar los terminos del modelo base para uso comercial.
- El modelo puede alucinar en tareas de codigo o razonamiento; se recomienda verificacion en produccion.
- El uso de la tabla de consulta de 11,52 GB desde disco puede introducir latencia adicional segun el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/curv-institute/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Gufo: https://github.com/gufo-org/gufo
- Modelo borrador DFlash2: https://huggingface.co/gufo-org/Qwen4-35B-A3B-DFlash2-GGUF
- Sitio de curv institute: https://curv.institute
- Checksums: SHA256SUMS (en el repositorio de Hugging Face)
- Evaluacion actual: gates/RECORD-qwen4-v2.md (en el repositorio)
- Evaluacion previa: gates/RECORD-qwen4-v1.md (en el repositorio)
