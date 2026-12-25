# mradermacher/gemma-4-31B-it-injection-guard-GGUF

## Resumen

`mradermacher/gemma-4-31B-it-injection-guard-GGUF` es la coleccion de cuantizaciones GGUF estaticas del modelo `abacusai/gemma-4-31B-it-injection-guard`, un ajuste de la familia Gemma 4 orientado a la defensa frente a prompt injection en entornos de agentes y uso de herramientas (tool-use). El modelo original lo desarrolla abacusai sobre la base Gemma 4 de 31B en su variante instruct, y mradermacher publica los pesos convertidos a GGUF para su ejecucion en llama.cpp y entornos compatibles. El checkpoint contiene 30.697.345.596 parametros en su forma completa.

La relevancia de esta variante radica en su proposito: proteger aplicaciones con agentes, function calling y acceso a herramientas frente a manipulaciones en las entradas del usuario o en el contenido externo que el modelo procesa. Al estar distribuida en cuantizaciones de entre 12,0 GB y 32,7 GB, permite desplegar un modelo de 31B en hardware mucho mas modesto que el requerido por los pesos en f16.

La licencia es Apache 2.0 y el idioma declarado en los metadatos es exclusivamente ingles. El repositorio ocupa 213,9 GB e incluye, ademas de los pesos de lenguaje, dos ficheros multimodales (`mmproj`) en precision f16 y Q8_0, lo que sugiere capacidad de entrada de imagenes en la arquitectura base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ficheros mmproj en f16 y Q8_0 |
| Idiomas soportados | Ingles (segun metadatos; el resto no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y repositorio base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible corresponde a una conversion a GGUF de un modelo base alojado en Hugging Face (`abacusai/gemma-4-31B-it-injection-guard`), que a su vez es un ajuste de Gemma 4 en variante instruct. Los metadatos del Hub indican 30.697.345.596 parametros y la existencia de ficheros `mmproj`, lo que apunta a una arquitectura multimodal con un proyector de modalidad para imagenes. La etiqueta `dial` presente en el modelo sugiere datos o entrenamiento de tipo conversacional en formato dialogo. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion.

El ajuste esta especializado en prompt injection, tal como indican las etiquetas `prompt-injection`, `agents` y `tool-use`. Esto implica que el entrenamiento o el ajuste se ha orientado a que el modelo reconozca y resista instrucciones maliciosas incrustadas en prompts, contenido recuperado o respuestas de herramientas. No se documenta en la informacion disponible si se empleo decodificacion especulativa, attention lineal u otras optimizaciones.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de formato de dialogo (`dial`) y etiqueta `conversational`.
- Resistencia a prompt injection: el ajuste esta disenado para detectar y rechazar instrucciones maliciosas inyectadas en contexto.
- Soporte de agentes y razonamiento multi-paso, orientado a flujos con herramientas.
- Tool calling / function calling, segun la etiqueta `tool-use`.
- Capacidad multimodal probable por la presencia de ficheros `mmproj` (entrada de imagenes), aunque no se detalla en la model card.
- Integracion con `transformers` como libreria declarada y compatibilidad con endpoint según la etiqueta `endpoints_compatible`.
- Capacidad multilingue: no disponible; solo se declara ingles.

## Casos de uso

- Proteccion de agentes con acceso a herramientas: el modelo actua como capa de defensa o como agente endurecido que valida instrucciones antes de ejecutar acciones, reduciendo el riesgo de que contenido externo manipule el flujo.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno en ingles con deteccion de intentos de inyeccion en el texto del usuario, apropiado para entornos donde los usuarios pueden intentar saltarse las restricciones.
- Sistemas RAG con contenido no confiable: al procesar documentos recuperados que pueden incluir instrucciones maliciosas, el ajuste reduce la probabilidad de que el modelo obedezca al contenido inyectado.
- Automatizacion de herramientas en CI/CD: el soporte de tool calling permite invocar funciones de construccion y despliegue, mientras el guardado frente a inyeccion mitiga prompts maliciosos en issues, commits o comentarios.
- Asistentes con vision: la presencia de proyector multimodal permite analizar imagenes (capturas, documentos escaneados) manteniendo la defensa frente a inyeccion incrustada en el texto de esas imagenes.
- Evaluacion de seguridad de prompts: el modelo puede usarse como clasificador o generador de referencia para identificar prompts maliciosos en pipelines de red teaming o moderacion.
- Despliegue en entornos con GPU limitada: al disponer de cuantizaciones desde 12,0 GB (Q2_K) hasta 32,7 GB (Q8_0), es viable ejecutarlo en estaciones de trabajo con una sola GPU de 24 GB usando Q4_K_M (18,8 GB), manteniendo el comportamiento orientado a seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar cache KV ni overhead): entre 12,0 GB (Q2_K) y 32,7 GB (Q8_0). La cuantizacion recomendada por el autor, Q4_K_M, ocupa 18,8 GB; Q4_K_S ocupa 17,9 GB y IQ4_XS 17,0 GB.
- Ficheros multimodales adicionales: `mmproj-Q8_0` (0,9 GB) o `mmproj-f16` (1,3 GB) si se usa la entrada de imagenes.
- Cabe en GPU de consumo de 24 GB (RTX 3090/4090) con cuantizaciones Q4_K_S, Q4_K_M o IQ4_XS, dejando margen para cache KV segun la longitud de contexto. En GPUs de 16 GB conviene bajar a Q3_K_M (15,4 GB) o Q3_K_S (13,9 GB).
- GPUs de centro de datos recomendadas para mayor calidad y contexto: A100 40/80 GB, H100 80 GB o L40S 48 GB, donde caben Q6_K (25,3 GB) y Q8_0 (32,7 GB) con holgura.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF como llama-cpp-python o Text Generation WebUI. El modelo base admite `transformers` y vLLM/TGI en su formato original, no en GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/gemma-4-31B-it-injection-guard-GGUF | 30,7B | no disponible | Guardado frente a prompt injection en agentes/tool-use | Apache 2.0 | GGUF en Hugging Face |
| abacusai/gemma-4-31B-it-injection-guard | 30,7B | no disponible | Modelo base en formato transformers del que deriva esta conversion | Apache 2.0 | Hugging Face (transformers) |
| Gemma 4 31B instruct (base sin ajuste de injection guard) | ~31B | no disponible | Asistente generalista | Licencia Gemma (terminos propios) | Hugging Face |
| Otros ajustes de seguridad frente a prompt injection | no disponible | no disponible | Defensa frente a inyeccion | variable | variable |

No se dispone de datos de rendimiento comparativo ni de benchmarks entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado y puede degradar la capacidad de deteccion de inyeccion.
- No hay benchmarks publicados: no se puede cuantificar la tasa de deteccion de prompt injection ni la tasa de falsos positivos.
- Riesgo de alucinacion inherente a modelos de 31B; el ajuste de seguridad no elimina la posibilidad de respuestas incorrectas en tareas generales.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad y, potencialmente, la robustez frente a inyeccion; para uso en produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Gemma 4 y del ajuste de abacusai, ya que la informacion disponible no detalla restricciones adicionales del autor original.
- Las etiquetas think y el formato de razonamiento no se documentan en la model card; no se debe asumir su presencia.
- Es una conversion estatica: el autor indica que no hay cuantizaciones con imatrix/weighted disponibles en el momento de publicacion, lo que puede implicar menor calidad en tipos bajos frente a versiones imatrix.
- El repositorio ocupa 213,9 GB; descargar el conjunto completo solo es necesario si se quieren todos los quants. Para uso normal basta seleccionar un unico fichero GGUF.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria documentada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-injection-guard-GGUF
- Modelo base: https://huggingface.co/abacusai/gemma-4-31B-it-injection-guard
- Pagina de resumen y listado de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-injection-guard-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
