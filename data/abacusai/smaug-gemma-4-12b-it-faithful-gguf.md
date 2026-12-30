# abacusai/Smaug-gemma-4-12B-it-faithful-GGUF

## Resumen

Smaug-gemma-4-12B-it-faithful-GGUF es la distribucion cuantizada en formato GGUF de Smaug-gemma-4-12B-it-faithful, un modelo de 11,9 mil millones de parametros desarrollado por Abacus.AI a partir de google/gemma-4-12B-it. La particularidad del modelo es la tecnica DIAL (Dynamic Inference-Time Activation Levels): un fichero pequeno de niveles de activacion que modifica el comportamiento del modelo sin necesidad de un fine-tune, un adaptador o un system prompt. En la variante faithful, ese DIAL se ha fusionado directamente en los pesos del modelo base.

El resultado principal que declara el autor es una caida de la tasa de alucinacion medida con HHEM en el conjunto publico de Vectara, del 3,68 % al 0,50 %, manteniendo un tamano de 12B parametros. La release se orienta a inferencia local y en servidores modestos: los ficheros van de 6,64 GB (IQ4_XS) a 12,67 GB (Q8_0), con un proyector multimodal separado de 0,21 GB, y la ventana de contexto de referencia usada en las mediciones de memoria es de 32.768 tokens.

Es relevante ahora porque ofrece una via practica para reducir alucinaciones en despliegues sobre llama.cpp, Ollama o LM Studio, sin reentrenar el modelo y manteniendo licencia Apache 2.0. La repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creada el 29 de diciembre de 2026, por lo que se trata de una publicacion muy reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de google/gemma-4-12B-it, transformer; detalles de atencion no publicados en la informacion disponible) |
| Parametros totales | 11.907.350.576 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto usado en la tabla de memoria de GPU del autor; no se declara el maximo del modelo base) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (construidos con importance matrix, imatrix.gguf incluido) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); proyector multimodal en GGUF F32 |

Tabla de ficheros y memoria:

| Fichero | Cuantizacion | Tamano | Memoria GPU a 32K |
|---|---|---:|---:|
| Smaug-gemma-4-12B-it-faithful-IQ4_XS.gguf | IQ4_XS | 6,64 GB | 7,8 GiB |
| Smaug-gemma-4-12B-it-faithful-Q4_K_M.gguf | Q4_K_M | 7,38 GB | 8,5 GiB |
| Smaug-gemma-4-12B-it-faithful-Q5_K_M.gguf | Q5_K_M | 8,55 GB | 9,6 GiB |
| Smaug-gemma-4-12B-it-faithful-Q6_K.gguf | Q6_K | 9,79 GB | 10,7 GiB |
| Smaug-gemma-4-12B-it-faithful-Q8_0.gguf | Q8_0 | 12,67 GB | 13,4 GiB |
| imatrix.gguf | matriz de importancia | 0,01 GB | - |
| mmproj-Smaug-gemma-4-12B-it-faithful-F32.gguf | proyector multimodal | 0,21 GB | - |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de su identificador (google/gemma-4-12B-it) y de su naturaleza multimodal, evidenciada por la presencia de un fichero proyector mmproj en formato GGUF. No se publican numero de capas, tipo de atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica declarada es DIAL (Dynamic Inference-Time Activation Levels), de Abacus.AI. Un DIAL es, segun la model card, un fichero pequeno de niveles de activacion que cambia el comportamiento del modelo sin fine-tune, sin adaptador y sin system prompt. En esta variante concreta (faithful) el DIAL se ha fusionado en los pesos en lugar de aplicarse en tiempo de inferencia, de modo que el comportamiento ajustado queda fijo en el binario cuantizado. Las cuantizaciones se han generado con llama.cpp b12969 a partir de los pesos bf16 del repositorio principal y con una matriz de importancia (imatrix.gguf) para reducir el error de cuantizacion. No se detalla el procedimiento de calibracion ni los datos usados para construir la matriz.

## Capacidades

- Generacion de texto conversacional en un unico turno o en multi-turno, con plantilla de chat aplicada via `--jinja` en llama.cpp.
- Reduccion de alucinacion especificamente en tareas de tipo fiel a la fuente: el autor reporta una caida de la tasa HHEM del 3,68 % al 0,50 % en el conjunto publico de Vectara.
- Soporte de tool calling / function calling: el autor indica que cada fichero fue probado en llama-server respondiendo tambien a una llamada a herramienta.
- Modo de razonamiento (thinking mode) conmutable: la model card distingue "thinking on" y "thinking off" y senala que los numeros de cabecera se obtuvieron con thinking desactivado. Las etiquetas think forman parte del formato de chat del modelo base.
- Capacidad multimodal de entrada de imagen via el proyector `mmproj-Smaug-gemma-4-12B-it-faithful-F32.gguf`, que se carga con `--mmproj`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatible con endpoints y con los formatos nativos de llama.cpp, Ollama y LM Studio.

## Casos de uso

- Generacion aumentada por recuperacion (RAG) con control de alucinacion: el modelo puede usarse como generador final en pipelines RAG donde la fidelidad al contexto recuperado es critica; el autor justifica su uso precisamente con la bajada de la tasa de alucinacion HHEM (3,68 % → 0,50 %), y la ventana de 32K permite insertar varios documentos completos junto con la pregunta.
- Resumenes y extraccion verifica de documentos largos: con 32K tokens de contexto se pueden procesar informes, contratos o articulos extensos; el modo faithful reduce el riesgo de inventar cifras o citas no presentes en el texto.
- Asistente con acceso a herramientas: la repo indica soporte y prueba de tool calling en llama-server, lo que permite integrarlo como agente que consulta APIs, bases de datos o buscadores y luego redacta la respuesta.
- Inferencia local en estacion de trabajo con una sola GPU consumer: la variante Q4_K_M ocupa 7,38 GB y requiere 8,5 GiB de memoria GPU a 32K de contexto, por lo que cabe en GPUs de 12 GB o mas y permite uso offline de un modelo de casi 12B parametros.
- Analisis de imagenes acompanadas de texto: cargando el proyector mmproj de 0,21 GB, el modelo acepta imagenes como entrada; es util para extraer informacion de capturas, formularios o diagramas en flujos locales donde no se quieren subir datos a la nube.
- Despliegue en entornos CPU/edge via Ollama o LM Studio: la disponibilidad de cuantizaciones IQ4_XS y Q4_K_M, junto con las instrucciones de ejecucion directa con `ollama run hf.co/...`, facilita prototipos en maquinas sin GPU dedicada o con memoria limitada.
- Clasificacion y extraccion estructurada con modo thinking desactivado: el autor indica que el modo sin razonamiento es el ajuste detras de los resultados principales, lo que reduce latencia en tareas de extraccion repetitivas y de alto volumen.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / fuente |
|---|---|---|
| Tasa de alucinacion HHEM (base, sin DIAL) | 3,68 % | Conjunto publico de Vectara, medicion del autor |
| Tasa de alucinacion HHEM (Smaug faithful) | 0,50 % | Conjunto publico de Vectara, medicion del autor |

Notas importantes: los valores de HHEM se midieron sobre los pesos bf16 del repositorio principal, no sobre los ficheros GGUF, y con thinking desactivado. El autor advierte de que las versiones cuantizadas pueden comportarse de forma ligeramente distinta. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria GPU a 32.768 tokens de contexto, con todas las capas en GPU y sin proyector: 7,8 GiB (IQ4_XS), 8,5 GiB (Q4_K_M), 9,6 GiB (Q5_K_M), 10,7 GiB (Q6_K) y 13,4 GiB (Q8_0).
- Sumar aproximadamente 0,21 GB si se carga el proyector multimodal F32 para entrada de imagenes.
- GPU consumer: cabe en RTX 4090 (24 GB) con cualquier cuantizacion y margen amplio; en tarjetas de 12 GB como RTX 3060 12 GB o RTX 4070 solo entran IQ4_XS y Q4_K_M a 32K; en tarjetas de 16 GB entran hasta Q6_K. Q8_0 requiere 13,4 GiB, por lo que queda justo en 16 GB y holgado en 24 GB.
- GPU de datacenter: A100 40/80 GB, H100 o L40S soportan sin problema Q8_0 e incluso contextos superiores a 32K; no hay datos publicados de throughput ni de latencia.
- Opciones de despliegue documentadas: llama.cpp (`llama-server -hf ... --jinja -c 32768 --temp 0`), Ollama (`ollama run hf.co/...`) y LM Studio. vLLM y TGI no aparecen en la informacion disponible (los ficheros son GGUF, no safetensors).
- Temperatura recomendada por el autor para la configuracion de referencia: `--temp 0`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abacusai/Smaug-gemma-4-12B-it-faithful-GGUF | 11,9B | 32K (usado en mediciones) | Reduccion de alucinacion via DIAL fusionado | Apache 2.0 | GGUF en Hugging Face (0 descargas) |
| abacusai/Smaug-gemma-4-12B-it-faithful | 11,9B | no disponible | Version bf16 del mismo modelo | Apache 2.0 | Repositorio principal (bf16) |
| google/gemma-4-12B-it | no disponible | no disponible | Modelo base multimodal | no disponible en la informacion | Repositorio de Google |
| abacusai/gemma-4-12B-it-GGUF | no disponible | no disponible | Base sin modificar, mismas cuantizaciones para comparacion lado a lado | no disponible en la informacion | GGUF en Hugging Face |

Los tres primeros comparten el mismo linaje (gemma-4-12B-it) y la principal comparacion relevante es frente al modelo base y a la repo GGUF de la base sin modificar, ambas referenciadas por el autor. No se dispone de datos para comparar contra otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- Los numeros de HHEM proceden de ejecuciones del propio autor y no de una evaluacion independiente; no se indica tamano de muestra ni intervalo de confianza del conjunto de Vectara.
- Los benchmarks se midieron sobre pesos bf16, no sobre los GGUF: el comportamiento de las versiones cuantizadas, en especial IQ4_XS y Q4_K_M, puede diferir.
- El modo de razonamiento (thinking) desactivado es el ajuste que produce los resultados principales; activarlo puede alterar la tasa de alucinacion y la latencia.
- La ventana de contexto de 32.768 tokens es la usada en las cifras de memoria del autor, no necesariamente el maximo del modelo base; con contextos mayores la memoria crecera y la calidad puede degradarse.
- No hay informacion sobre idiomas soportados ni sobre sesgos; al heredar el comportamiento de gemma-4-12B-it, los sesgos del modelo base son aplicables.
- La repo tiene 0 descargas y 0 likes y fue creada el 29 de diciembre de 2026: no existe validacion de la comunidad ni evidencia externa de produccion.
- La licencia declarada es Apache 2.0, pero el autor remite a los ficheros LICENSE y NOTICE del repositorio principal; conviene revisar los avisos antes de uso comercial.
- Riesgo residual de alucinacion: un 0,50 % de tasa HHEM no es cero, y HHEM mide fidelidad a un documento fuente, no correccion factual frente a conocimiento abierto.
- No se documentan restricciones de uso adicionales ni requisitos de atribucion especificos en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful-GGUF
- Repositorio principal (bf16): https://huggingface.co/abacusai/Smaug-gemma-4-12B-it-faithful
- GGUF del modelo base sin modificar: https://huggingface.co/abacusai/gemma-4-12B-it-GGUF
- Modelo base: google/gemma-4-12B-it (referenciado en la model card, sin URL explicita)
- Abacus.AI: https://abacus.ai
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
