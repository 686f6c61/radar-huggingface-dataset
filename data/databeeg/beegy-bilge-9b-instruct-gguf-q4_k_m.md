# Databeeg/Beegy-Bilge-9B-Instruct-GGUF-Q4_K_M

## Resumen

Beegy-Bilge-9B-Instruct-GGUF-Q4_K_M es la version cuantizada en 4 bits (formato GGUF, nivel Q4_K_M) del modelo instructivo Beegy-Bilge-9B-Instruct-BF16, publicado por el usuario Databeeg y construido sobre Bilge-9B-base, el modelo de lenguaje turco desarrollado por TÜBİTAK BİLGEM. La ficha corresponde a un artefacto de distribucion para llama.cpp, no a un entrenamiento nuevo: reproduce el modelo BF16 en un unico fichero de pesos cuantizado de 5,5 GB.

El modelo esta orientado a generacion de texto conversacional en turco e ingles, con enfasis declarado en seguimiento de instrucciones, tool calling y function calling, y salida estructurada en JSON, lo que lo hace apto para agentes y pipelines de automatizacion. Su relevancia practica esta en que permite ejecutar un modelo de 9B especializado en turco en hardware de consumo, sin depender de infraestructura de GPU de datacenter.

La model card reporta una evaluacion propia en cuatro benchmarks turcos (ARC-Challenge-TR, GSM8K-TR, HellaSwag-TR y PIQA-TR) sobre 5.883 preguntas, con una media macro del 71,41 % en Q4_K_M frente al 59,29 % de la version base, lo que sugiere que el ajuste instructivo con QLoRA y SFT aporta una mejora sustancial en tareas de respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bilge-9B; la model card no detalla la arquitectura) |
| Parametros totales | no disponible (la model card advierte de que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits), formato GGUF; el modelo original se distribuye en BF16 |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other" con nombre propio) |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en BF16 |

Otros datos de la ficha de Hugging Face: pipeline de text-generation, libreria gguf, tamano del repositorio 5,5 GB, modelo base Databeeg/Beegy-Bilge-9B-Instruct-BF16 con relacion "quantized", y etiquetas que incluyen qlora, sft, synthetic-data, agent, json y llama-cpp.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (tipo de transformer, atencion, normalizacion ni diseño de atencion). Lo que si documenta es el proceso de ajuste: partiendo de Bilge-9B-base, se ha realizado un ajuste supervisado (SFT) tras una fase de QLoRA, con datos sinteticos, para obtener la variante Instruct. Esta version GGUF Q4_K_M es unicamente una conversion cuantizada de ese modelo BF16, sin entrenamiento adicional.

El autor indica que las pruebas se realizaron abriendo los pesos GGUF y comparandolos con BF16 en el mismo servidor, y advierte de que los resultados pueden variar ligeramente al ejecutar con llama.cpp. No se publican en la informacion disponible datos como numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas de inferencia (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles.
- Seguimiento de instrucciones (instruction following) y respuesta a formato.
- Tool calling y function calling, segun las etiquetas de la ficha.
- Salida estructurada en JSON, util para integracion con APIs y agentes.
- Soporte de flujos de agente y razonamiento de varios pasos, segun la etiqueta "agent".
- Razonamiento de sentido comun y conocimiento practico cotidiano (evaluado en PIQA-TR y HellaSwag-TR).
- Resolucion de problemas matematicos de tipo escolar (evaluado en GSM8K-TR).
- Conocimiento de ciencias en formato de opcion multiple (evaluado en ARC-Challenge-TR).
- Compatibilidad con endpoints y despliegue en llama.cpp.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni contexto multimodal.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno y respuestas con formato fijo; la ventana de contexto exacta no esta disponible, por lo que habria que validarla antes de desplegar.
- Asistentes de agente con herramientas: las etiquetas de tool calling, function calling y salida JSON indican que puede emitir llamadas estructuradas para integrarse en orquestadores de agentes.
- Generacion de JSON para integracion de sistemas: util para extraer campos de texto libre en turcos (por ejemplo, formularios, incidencias o pedidos) antes de enviarlos a un backend.
- Automatizacion de tareas escolares y tutorizacion basica: con un 65,96 % en GSM8K-TR y un 72,70 % en ARC-Challenge-TR en Q4_K_M, es adecuado para asistentes de deberes con revision humana.
- Clasificacion y respuesta de opcion multiple en turcos: el resultado del 74,70 % en PIQA-TR indica un rendimiento razonable en tareas de eleccion entre alternativas.
- Despliegue en local o en estaciones de trabajo sin GPU de datacenter: el fichero GGUF de 5,5 GB permite inferencia con llama.cpp en CPU o GPU de consumo, adecuado para prototipos y entornos con requisitos de privacidad de datos.
- Traduccion y generacion bilingue turcos-ingles: el modelo cubre ambos idiomas, aunque no se publican metricas especificas de traduccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (5.883 preguntas en total; temperatura 0, sin ejemplos, cada pregunta como mensaje de usuario independiente; 19 respuestas con formato invalido contadas como incorrectas):

| Benchmark | Preguntas | GGUF Q4_K_M | BF16 | Bilge-9B-base |
|---|---|---|---|---|
| ARC-Challenge-TR (ciencias) | 1.172 | 72,70 % | 72,87 % | 54,35 % |
| GSM8K-TR (matematicas, solucion corta) | 1.319 | 65,96 % | 67,10 % | 51,48 % |
| HellaSwag-TR (continuacion de texto) | 1.554 | 72,27 % | 72,27 % | 58,40 % |
| PIQA-TR (conocimiento practico) | 1.838 | 74,70 % | 75,41 % | 72,91 % |
| Media macro | 5.883 | 71,41 % | 71,91 % | 59,29 % |

Notas del autor: la media macro es el promedio con pesos iguales de las cuatro pruebas; los resultados de la version base proceden de la model card de BILGEM-AI/Bilge-9B-base y sus metodos de medicion pueden diferir. No hay en la informacion disponible datos de MMLU, HumanEval, MT-Bench ni comparaciones con otros modelos de terceros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 5,5 GB, un orden de magnitud coherente con un modelo de ~9B en 4 bits, pero el autor no publica requisitos verificados.
- GPU recomendadas: no disponible (la model card no especifica GPU).
- GPU de consumo: no confirmado por el autor; el formato GGUF con llama.cpp permite, en general, ejecucion en GPU de consumo y en CPU, pero debe validarse con el hardware concreto.
- Opciones de despliegue: llama.cpp (libreria declarada), y en general el ecosistema GGUF; no se documentan vLLM, TGI, Ollama ni TensorRT-LLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beegy-Bilge-9B-Instruct-GGUF-Q4_K_M | no disponible (base Bilge-9B, recuento no verificado) | no disponible | Media macro 71,41 % (4 benchmarks turcos) | bilge-community-1.0 | GGUF en Hugging Face |
| Databeeg/Beegy-Bilge-9B-Instruct-BF16 | no disponible | no disponible | Media macro 71,91 % (mismos tests) | bilge-community-1.0 | BF16 en Hugging Face |
| BILGEM-AI/Bilge-9B-base | no disponible (denominacion 9B) | no disponible | Media macro 59,29 % (metodo distinto) | no disponible en esta informacion | Hugging Face |
| Otros modelos turcos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite construir una comparativa con modelos de terceros (Llama, Qwen, Gemma o modelos turcos alternativos) porque no se ofrecen resultados comparativos.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado por la plataforma y la model card no lo detalla; la denominacion "9B" no debe tomarse como medicion confirmada.
- No se documenta la longitud de contexto: no es posible garantizar ventanas largas sin validacion propia.
- Cobertura linguistica limitada a turco e ingles; no hay datos de rendimiento en castellano.
- Riesgo de alucinacion no cuantificado: no se publican tasas de fidelidad, calibracion ni pruebas de verdad factual.
- Sesgos no evaluados: no hay informacion sobre sesgos demograficos, politicos o culturales en el modelo.
- La cuantizacion pierde entre 0,5 y 1,14 puntos en las pruebas reportadas (71,41 % frente a 71,91 % en BF16); en GSM8K-TR la perdida es de 1,14 puntos, relevante en tareas aritmeticas.
- Las pruebas del modelo se hicieron abriendo pesos GGUF en un servidor propio; la model card advierte de que los resultados con llama.cpp pueden variar.
- Licencia bilge-community-1.0 (categoria "other"): las condiciones de uso comercial, redistribucion y atribucion no estan recogidas en la informacion disponible y deben consultarse en el fichero LICENSE enlazado.
- Las etiquetas "agent", "tool-calling" y "structured-output" proceden del autor; no se publican tasas de exito de llamadas a herramientas ni de validez JSON.
- La ficha registra 0 descargas y 0 likes en el momento de la consulta, por lo que existe poca validacion externa.
- Para entornos de produccion conviene validar el comportamiento en el idioma y dominio objetivo antes de sustituir un modelo ya probado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Databeeg/Beegy-Bilge-9B-Instruct-GGUF-Q4_K_M
- Modelo base BF16: https://huggingface.co/Databeeg/Beegy-Bilge-9B-Instruct-BF16
- Licencia Bilge: https://bilge.gov.tr/license
- Model card de Bilge-9B-base (referencia de los resultados base): https://huggingface.co/BILGEM-AI/Bilge-9B-base#benchmark-results
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
