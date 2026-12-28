# mradermacher/Minerva-7b-GGUF

## Resumen

Minerva-7b-GGUF es la coleccion de cuantizaciones en formato GGUF publicada por mradermacher del modelo Triangle104/Minerva-7b, un modelo de 7.615.616.512 parametros (~7,6B) obtenido mediante fusion de modelos con mergekit. El modelo base es conversacional, esta etiquetado para ingles (`en`) y se distribuye bajo licencia Apache 2.0. La contribucion de este repositorio no es un entrenamiento nuevo, sino ofrecer los pesos del merge en 12 variantes de cuantizacion (desde Q2_K de 3,1 GB hasta f16 de 15,3 GB) para ejecucion local con llama.cpp y compatible con endpoints.

Es relevante para desarrolladores que necesitan desplegar un modelo conversacional de ~7,6B en hardware modesto sin depender de un proveedor de API: las cuantizaciones Q4_K_S y Q4_K_M, de 4,6 GB y 4,8 GB respectivamente, son las recomendadas por el autor por su equilibrio entre velocidad y calidad. El repositorio tiene un uso muy reducido (221 descargas, 1 like) y no incluye datos de arquitectura interna, contexto, entrenamiento ni benchmarks en la informacion disponible, por lo que su evaluacion debe hacerse contra el modelo base Triangle104/Minerva-7b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como merge via mergekit; no se detalla la arquitectura del transformer subyacente) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no aplica (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 (16 bits) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se publica con libreria transformers |
| Modelo base | Triangle104/Minerva-7b |
| Tarea / pipeline | conversacional (pipeline no disponible en metadatos) |
| Tamano del repo | 68,1 GB (incluye todas las cuantizaciones) |
| Fecha de creacion | 2025-01-19 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion (merge) de modelos realizada con mergekit, segun las etiquetas y metadatos de la model card (`mergekit`, `merge`). No se especifican en la informacion disponible el metodo de fusion empleado (por ejemplo, SLERP, model souping, TIES o Dare), los modelos fuente ni el numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO. Tampoco se detalla si la arquitectura subyacente es un transformer denso estandar de 7B o si incorpora alguna innovacion como MLP con activacion especifica o atencion lineal.

La cuantizacion se ha realizado con lo que el autor identifica como `quantize_version: 2` y `output_tensor_quantised: 1`, con conversion a formato Hugging Face y posterior generacion de ficheros GGUF estaticos. El autor indica ademas que existen cuantizaciones con imatrix (ponderadas) en un repositorio separado (Minerva-7b-i1-GGUF), lo que sugiere que las almacenadas en este repositorio se generaron sin importancia de pesos por tensor. No hay informacion sobre la composicion del dataset de entrenamiento ni sobre tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles (`conversational`), orientada a dialogos multi-turno.
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion; deben verificarse empiricamente sobre el modelo base.
- Tool calling / function calling: no disponible en los metadatos.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado (`language: en`).
- Capacidades especiales (vision, audio, modo de razonamiento con etiquetas think): no disponible.
- Integracion como endpoint: el repositorio esta etiquetado como `endpoints_compatible`, lo que indica que puede desplegarse en infraestructura de inferencia compatible.

## Casos de uso

- Chatbot en ingles en local para estaciones de trabajo con GPU consumer: el modelo en Q4_K_M ocupa 4,8 GB, por lo que puede ejecutarse con llama.cpp en una RTX 4060 Ti de 8 GB o una RTX 4090, sirviendo como asistente conversacional sin llamadas a API externas y sin coste por token.
- Prototipado de aplicaciones conversacionales en desarrollo: usar Q4_K_S (4,6 GB) para iterar rapidamente sobre prompts y flujos de dialogo antes de validar contra el modelo en f16, reduciendo el tiempo de carga y el consumo de VRAM.
- Inferencia en servidores sin GPU: las variantes Q2_K (3,1 GB) y Q3_K (3,6-4,2 GB) pueden ejecutarse en CPU con llama.cpp, adecuadas para entornos de pruebas o demos internas donde la latencia no es critica.
- Fine-tuning posterior o estudio de fusions: al estar disponible el modelo base en transformers, este repositorio sirve para evaluar el efecto de la fusion con y sin cuantizacion antes de decidir un ajuste especifico.
- Despliegue con presupuesto de VRAM ajustado en un servidor de inferencia: Q5_K_M (5,5 GB) o Q6_K (6,4 GB) permiten servir el modelo en GPUs de 12-16 GB junto con otros servicios, manteniendo calidad cercana a f16 segun la escala del autor.
- Comparativa de cuantizaciones para benchmarking interno: la disponibilidad de 12 variantes del mismo modelo (desde Q2_K a f16) permite medir perplejidad y throughput en el hardware objetivo y elegir la cuantizacion optima; el autor incluye una grafica comparativa de perplejidad de tipos de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, ni comparaciones con modelos similares. El unico dato de rendimiento indirecto es la grafica de perplejidad de cuantizaciones de ikawrakow enlazada en la model card, que compara tipos de cuantizacion de forma generica, no especifica para este modelo.

## Requisitos de hardware

- VRAM estimada de inferencia: los pesos en GGUF suman 3,1 GB (Q2_K), 4,6-4,8 GB (Q4_K_S/Q4_K_M), 5,5 GB (Q5_K_M), 6,4 GB (Q6_K), 8,2 GB (Q8_0) y 15,3 GB (f16). Hay que anadir la memoria de la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no disponible en la informacion. En funcion del tamano de pesos, Q4_K_M cabe en GPUs de 8 GB o superiores y f16 requiere aproximadamente 16 GB o mas.
- Caben en GPU consumer: las cuantizaciones Q2_K a Q6_K caben en tarjetas de 8-12 GB; Q8_0 y f16 requieren 12-16 GB respectivamente.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), endpoints compatibles segun la etiqueta `endpoints_compatible`; el modelo base se distribuye en transformers (no confirmado para vLLM, Ollama o TGI en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento del modelo para establecer una comparativa con alternativas de mismo tamano o categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento en otros idiomas.
- Al ser una fusion generada con mergekit sin documentacion del metodo ni de los modelos fuente, el comportamiento puede ser impredecible y no esta respaldado por una evaluacion publicada.
- Riesgo de alucinacion: no cuantificado; cualquier uso en produccion requiere evaluacion propia de calidad y fiabilidad.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3_K; el autor marca Q3_K_M como "lower quality". Se recomienda validar la cuantizacion elegida con perplejidad o tareas reales.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene conservar los avisos de licencia y atribuir los modelos fuente del merge, cuyos terminos no se detallan en este repositorio.
- No hay datos del modelo base (arquitectura, contexto, dataset) en la informacion disponible; cualquier auditoria tecnica requiere consultar Triangle104/Minerva-7b.
- Adopcion muy baja (221 descargas, 1 like): no hay comunidad que haya validado el modelo; usar con cautela en entornos productivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Minerva-7b-GGUF
- Modelo base: https://huggingface.co/Triangle104/Minerva-7b
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Minerva-7b-i1-GGUF
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#Minerva-7b-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Patrocinador: https://www.nethype.de/
- Perfil de @nicoboss: https://huggingface.co/nicoboss
