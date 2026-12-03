# mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF

## Resumen

Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF es la distribucion en formato GGUF de los pesos del modelo Tenet-26B-A4B-Gemma4-Unslop-v2, publicado por el cuantizador mradermacher a partir del modelo original de mr-andrey-isachenko. Se trata de un modelo de lenguaje de tipo mezcla de expertos (MoE) con 25.233.142.046 parametros totales y una designacion de 4B de parametros activos, construido sobre una base de la familia Gemma 4 y afinado mediante tecnicas de RL (GRPO), abliteration y "unslop" para uso agentico, tool-use y generacion de codigo. La licencia es Apache 2.0.

El interes practico de esta publicacion es que ofrece los mismos pesos en una bateria de cuantizaciones estaticas K-quant e IQ-quant (desde Q2_K hasta Q8_0), ademas de los ficheros mmproj para componentes multimodales, lo que permite desplegar el modelo en hardware de consumo y en entornos de inferencia local con llama.cpp u Ollama sin necesidad de GPU de datacenter. El repositorio ocupa 184,9 GB y acumula 4553 descargas desde su creacion el 25 de noviembre de 2026.

La ficha se centra en la version GGUF; los detalles de entrenamiento, dataset y evaluacion corresponden al modelo base original, ya que la model card de esta publicacion es fundamentalmente la plantilla estandar de mradermacher para cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre base Gemma 4; designacion A4B (4B activos) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | 4B (segun designacion A4B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh, ru (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 25,2 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad de un modelo de mayor tamano. La base es de la familia Gemma 4, sobre la que se ha aplicado un proceso de ajuste que, segun las etiquetas del repositorio, incluye GRPO (optimizacion de politica con recompensa grupal), abliteration (eliminacion de direcciones de rechazo) y "unslop" (correccion de estilo/formato). Los datasets declarados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento orientado a contraste de respuestas, evaluacion de estilo y generacion SQL sobre escenarios de incidentes.

La model card de esta publicacion no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni la configuracion de RLHF/DPO del modelo base. Tampoco se documenta ninguna innovacion de decodificacion especulativa ni atencion lineal. La etiqueta fp8 y la mencion a vLLM y OpenRouter indican que el modelo base esta pensado para despliegue en servidores de inferencia de alto rendimiento.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento agentico y multi-step reasoning (etiqueta agentic).
- Tool calling / function calling (etiqueta tool-use).
- Generacion de codigo (etiqueta coding).
- Generacion y razonamiento sobre SQL, segun el dataset Tenet-Incident-SQL-RLVR.
- Capacidades multimodales: el repositorio incluye ficheros mmproj, lo que indica soporte de entrada de imagenes en el modelo base.
- Multilinguee en ingles, chino y ruso.
- Modo sin censura / abliterated: el modelo ha sido modificado para reducir rechazos.
- Compatible con endpoints (etiqueta endpoints_compatible) y con vLLM.

## Casos de uso

- Agentes autonomos con tool calling: el modelo puede encadenar llamadas a funciones y APIs en flujos multi-paso, aprovechando su entrenamiento agentico y su soporte de function calling para orquestar tareas de automatizacion.
- Asistente de codigo en IDE o CI/CD: con la etiqueta coding y su ventana de contexto (no documentada), puede integrarse en pipelines para revision de parches, generacion de tests y explicacion de errores de compilacion.
- Generacion y depuracion de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL sobre incidentes, util para asistentes de analitica o de operaciones de bases de datos.
- Atencion al cliente automatizada: modelo conversacional multilinguee (en, zh, ru) apto para gestionar dialogos multi-turno en centros de soporte con moderacion previa, dado su caracter abliterated.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede emplearse en extraccion de informacion de capturas, formularios o diagramas en flujos de digitalizacion.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (16,9 GB) y Q5_K_M (19,2 GB) permiten ejecutar el modelo en una GPU de consumo de 24 GB, util para prototipado sin conexion.
- Investigacion sobre alineacion y censura: al ser un modelo abliterated, sirve como caso de estudio para medir el efecto de la eliminacion de direcciones de rechazo en la utilidad y la seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10,7 GB (Q2_K) y 27,0 GB (Q8_0) solo para pesos; anadir overhead de contexto KV cache (no documentado).
- Cuantizaciones recomendadas por el autor: Q4_K_S (15,6 GB) y Q4_K_M (16,9 GB) como "fast, recommended"; Q6_K (22,7 GB) como "very good quality"; Q8_0 (27,0 GB) como "fast, best quality".
- GPU consumer: Q4_K_M cabe en RTX 4090 (24 GB) y en GPUs de 16 GB con Q3_K_M (13,4 GB) o IQ4_XS (14,2 GB); Q8_0 requiere 32 GB o mas.
- GPU de datacenter: A100 40/80 GB, H100, L40S para las cuantizaciones mayores y para el modelo base en fp8/safetensors.
- Opciones de despliegue: llama.cpp, Ollama, y vLLM para el modelo base en safetensors/fp8. El repositorio incluye ficheros mmproj para inferencia multimodal en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-26B-A4B-Gemma4-Unslop-v2 (esta ficha) | 25,2B | 4B | no disponible | Apache 2.0 | GGUF, safetensors |
| Modelo base Tenet-26B-A4B-Gemma4-Unslop-v2 | 25,2B | 4B | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: se ha reducido deliberadamente la tendencia a rechazar peticiones, lo que aumenta el riesgo de generar contenido inapropiado o danino; requiere moderacion externa en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de calibracion; el ajuste "unslop" puede alterar el estilo pero no garantiza veracidad.
- Idiomas: la model card declara en, zh y ru; el castellano no figura como idioma soportado, por lo que el rendimiento en espanol no esta garantizado.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible; no debe asumirse una ventana larga sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero el caracter abliterated puede incumplir politicas de plataformas o requisitos regulatorios en determinados sectores.
- Origen de los pesos: esta publicacion es una cuantizacion de terceros; la calidad depende del proceso de mradermacher y del modelo base, no del autor original del modelo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en esta publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Tenet-26B-A4B-Gemma4-Unslop-v2-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-26B-A4B-Gemma4-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
