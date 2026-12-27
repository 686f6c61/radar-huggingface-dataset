# mradermacher/Cyberdonia-24B-v13-GGUF

## Resumen

Cyberdonia-24B-v13-GGUF es la coleccion de cuantizaciones en formato GGUF publicada por mradermacher sobre el modelo base Cyberdonia-24B-v13, un modelo de tipo conversacional en ingles con aproximadamente 23.570 millones de parametros. La publicacion la ha realizado un tercero (mradermacher), no el autor original del modelo, con el objetivo de permitir la ejecucion del modelo en hardware de consumo y en entornos de inferencia locales mediante llama.cpp, Ollama y derivados.

El repositorio incluye 11 cuantizaciones estaticas que van desde Q2_K (9,0 GB) hasta Q8_0 (25,2 GB), con recomendaciones explicitas para Q4_K_S y Q4_K_M como opciones de equilibrio entre velocidad y calidad, y Q8_0 como mejor calidad. El modelo es de la familia de 24B de parametros, lo que lo sitúa en la franja de uso intensivo en GPU unica de gama alta o en configuraciones multi-GPU consumer.

La relevancia actual es operativa: la model card original del modelo base no esta incluida en la informacion disponible y el repositorio no proporciona licencia ni contexto declarado, por lo que el interes principal es disponer de pesos GGUF listos para inferencia para evaluacion tecnica y despliegue local, teniendo en cuenta que los datos de arquitectura, entrenamiento y rendimiento del modelo base estan sin documentar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 24B, familia no especificada en la model card) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (y variantes i1/imatrix en repositorio separado) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetsensors del modelo base original no incluidos en este repo) |

Datos del repositorio: tamano aproximado de 161,4 GB en total (incluye todas las cuantizaciones), 2568 descargas, 0 like, creado el 24 de diciembre de 2026, actualizado el mismo dia. Biblioteca declarada: transformers. El tipo de pipeline no esta disponible.

Tabla de cuantizaciones disponibles, con tamano y nota de la model card:

| Cuantizacion | Tamano (GB) | Nota |
|---|---:|---|
| Q2_K | 9,0 | Tamano minimo |
| Q3_K_S | 10,5 | |
| Q3_K_M | 11,6 | lower quality |
| Q3_K_L | 12,5 | |
| IQ4_XS | 13,0 | |
| Q4_K_S | 13,6 | fast, recommended |
| Q4_K_M | 14,4 | fast, recommended |
| Q5_K_S | 16,4 | |
| Q5_K_M | 16,9 | |
| Q6_K | 19,4 | very good quality |
| Q8_0 | 25,2 | fast, best quality |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base, por lo que no es posible identificar si se trata de un transformer denso, MoE, hibrido o SSM. El unico dato tecnico explicito son los 23.572.403.200 parametros registrados en los metadatos del Hub y la etiqueta "conversational" en las tags, ademas de que el modelo se ha cuantizado con el flujo de transformers declarado en la model card.

Tampoco se proporcionan datos de entrenamiento: no hay numero de tokens, composicion del dataset, ni referencia a RLHF, DPO u otras tecnicas de alineacion. La model card del cuantizador solo documenta el proceso de conversion a GGUF y los distintos ficheros producidos. Segun la model card, los cuantizados con imatrix o ponderados se publican en un repositorio separado (`mradermacher/Cyberdonia-24B-v13-i1-GGUF`), y se recomienda recurrir a la guia de TheBloke sobre uso de GGUF y concatenacion de ficheros multiparte.

## Capacidades

- Generacion de texto en ingles con uso declarado como conversacional (tag "conversational").
- Razonamiento en conversaciones multi-turno, asumiendo la naturaleza del modelo base, aunque sin datos de rendimiento ni de ventana de contexto disponibles.
- Compatibilidad con endpoints (`endpoints_compatible` en las tags del Hub).
- Uso en herramientas de inferencia local basadas en GGUF (llama.cpp, Ollama y derivados) gracias al formato de pesos.
- Capacidades de codigo, matematicas, vision, tool calling, function calling o agentes: no disponibles en la informacion proporcionada.
- Capacidad multilingue: limitada al ingles segun la model card (lenguaje declarado: `en`).

## Casos de uso

- Chat conversacional local en ingles: el modelo base esta etiquetado como conversacional, y las cuantizaciones Q4_K_S y Q4_K_M, con 13,6 y 14,4 GB respectivamente, permiten desplegarlo en un equipo con GPU consumer de gama alta sin depender de servicios externos.
- Evaluacion y seleccion de cuantizaciones: el repositorio facilita 11 variantes de distinto tamano para medir experimentalmente el impacto en perplejidad y calidad de respuesta frente a coste de memoria, usando la guia de TheBloke y el grafico de ikawrakow referenciado.
- Inferencia en entornos sin GPU y con memoria unificada: los cuantizados Q3_K_S (10,5 GB) y Q2_K (9,0 GB) permiten ejecutar el modelo en estaciones de trabajo con 16-24 GB de RAM en CPU, utilidad practica para prototipos y pruebas de concepto.
- Integracion en pipelines de automatizacion de texto generativo mediante llama.cpp, con la ventaja de que los GGUF permiten cambios de contexto y offload parcial a GPU sin re-convertir pesos.
- Despliegue en contenedores o servicios compatibles con OpenAI a traves de servidores que consumen GGUF, gracias a la marca `endpoints_compatible`, para tests de API conversacional en ingles.
- Trabajo experimental con fines de investigacion sobre modelos open source de aproximadamente 24B de parametros, comparando calidad entre cuantizaciones IQ4_XS, Q4_K_M, Q6_K y Q8_0 bajo un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica referencia de rendimiento de calidad es el grafico de ikawrakow sobre perplejidad de tipos de cuantizacion (enlace en la model card), que no aporta numeros concretos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia, segun cuantizacion: entre aproximadamente 9 GB (Q2_K) y 25,2 GB (Q8_0) solo de pesos; hay que anadir KV cache, que depende de la longitud de contexto no disponible.
- Para Q4_K_M (14,4 GB) o Q4_K_S (13,6 GB), recomendados por el autor, cabe con holgura en una GPU de 24 GB (RTX 4090, RTX 3090, A10G) y en GPUs de 16 GB solo con contexto reducido.
- Para Q8_0 (25,2 GB) se recomienda una GPU de 32-48 GB (A6000, L40S, A100 40 GB) o una configuracion multi-GPU.
- Para CPU/RAM: Q2_K y Q3_K_S caben en 12-16 GB de RAM; Q4_K_M exige al menos 16-24 GB de RAM libre.
- Opciones de despliegue compatibles con GGUF: llama.cpp, Ollama, LM Studio, y servidores que consuman GGUF. vLLM y TGI trabajan mejor con safetensors, no incluidos en este repositorio.
- Throughput y latencia estimados: no disponibles.

## Comparativa con modelos similares

La informacion disponible no describe el modelo base ni modelos comparables publicados por el mismo autor. Se puede comparar unicamente entre cuantizaciones del propio repositorio.

| Modelo / cuantizacion | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Cyberdonia-24B-v13 Q4_K_M | 23,57B | no disponible | no disponible | no disponible | 14,4 GB en repo |
| Cyberdonia-24B-v13 Q8_0 | 23,57B | no disponible | no disponible | no disponible | 25,2 GB en repo |
| Cyberdonia-24B-v13 Q2_K | 23,57B | no disponible | no disponible | no disponible | 9,0 GB en repo |
| Otros modelos de ~24B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada en la informacion disponible: no se puede asumir uso comercial sin consultar la pagina del modelo base `24B-Suite/Cyberdonia-24B-v13` y el repositorio original.
- El repositorio es una cuantizacion de terceros y la model card del modelo base no se incluye; muchos datos criticos (contexto, arquitectura, entrenamiento, evaluaciones) no estan disponibles y no deben inferirse.
- Idioma limitado al ingles, segun la model card; no hay garantias de comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion y sesgos: desconocidos al no haber benchmark ni evaluacion publicada en la informacion disponible.
- Las cuantizaciones Q2_K y Q3_K_M se marcan como minimas o de menor calidad en la model card; no se recomiendan para produccion si la precision es critica.
- El modelo base es de una familia no documentada en esta ficha; antes de integrarlo en produccion es obligatorio verificar la licencia y la ficha del modelo original.
- Varianza entre cuantizaciones: las etiquetas IQ no son equivalentes a las K-series; el aviso del repositorio indica que IQ suele ser preferible frente a cuantizaciones no IQ de tamano similar, pero esto no se ha validado en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyberdonia-24B-v13-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v13
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Cyberdonia-24B-v13-i1-GGUF
- Pagina de vision general de descargas: https://hf.tst.eu/model#Cyberdonia-24B-v13-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
