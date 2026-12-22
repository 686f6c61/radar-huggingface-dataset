# mradermacher/Lightning-Herald-30B-A3B-i1-GGUF

## Resumen

Lightning-Herald-30B-A3B-i1-GGUF es la version cuantizada en formato GGUF, generada con el metodo i1 (imatrix) por el usuario mradermacher, del modelo base EryriLabs/Lightning-Herald-30B-A3B. Se trata de un modelo afinado para tareas agenticas y de tool calling, segun las etiquetas de la model card (hermes-agent, agentic, tool-calling, nemotron, qlora, axolotl), entrenado sobre el dataset DJLougen/hermes-agent-traces-filtered.

El modelo base tiene una nomenclatura de tipo MoE (30B-A3B sugiere 30.000 millones de parametros totales y aproximadamente 3.000 millones activos), aunque la model card no detalla la arquitectura ni confirma estos datos. Su relevancia practica radica en que permite ejecutar un modelo de gran tamano en hardware de consumo mediante cuantizaciones GGUF que van desde 18,7 GB (IQ1_S) hasta 35,0 GB (Q6_K), lo que facilita el despliegue local de un asistente con capacidades de agentes y llamadas a herramientas.

La licencia es openmdw-1.1 (licencia "other" con enlace a openmdw.ai), el idioma declarado es unicamente ingles y la fecha de creacion del repositorio es el 22 de diciembre de 2026. El repositorio ocupa 478,6 GB en total debido a la multitud de variantes de cuantizacion publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (nomenclatura 30B-A3B sugiere Mixture of Experts) |
| Parametros totales | No disponible (el nombre sugiere 30B) |
| Parametros activos | No disponible (el nombre sugiere 3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_S, i1-IQ3_XS, i1-Q3_K_S, i1-IQ4_XS, i1-Q4_0, i1-Q2_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q4_1, i1-Q3_K_L, i1-Q4_K_S, i1-Q5_K_S, i1-Q4_K_M, i1-Q5_K_M, i1-Q6_K, mas archivo imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (categoria "other") |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base EryriLabs/Lightning-Herald-30B-A3B. La nomenclatura 30B-A3B es la convencion habitual para modelos Mixture of Experts con 30.000 millones de parametros totales y unos 3.000 millones activos por token, pero la model card no lo confirma explicitamente, por lo que debe tratarse como una inferencia del nombre y no como un dato verificado.

Segun las etiquetas de la model card, el modelo fue afinado con QLoRA mediante Axolotl sobre el dataset DJLougen/hermes-agent-traces-filtered, orientado a trazas de agentes y tool calling (etiquetas hermes-agent, agentic, tool-calling). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion i1 de mradermacher utiliza un archivo imatrix para ponderar la importancia de los tensores durante la cuantizacion, lo que mejora la calidad frente a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational).
- Tool calling y function calling, segun las etiquetas agentic y tool-calling.
- Flujos agenticos de varios pasos, orientados por el entrenamiento con trazas de agente (hermes-agent-traces-filtered).
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su integracion en servidores de inferencia.
- Capacidad multilingue: limitada al ingles segun el campo language.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento matematico especifico.

## Casos de uso

- Agentes autonomos con tool calling: el modelo esta afinado sobre trazas de agente, por lo que puede gestionar bucles de decision donde elige herramientas y encadena llamadas. Su despliegue en GGUF permite ejecutarlo en local o en servidores modestos.
- Asistentes de desarrollo integrados en el IDE: al soportar function calling, puede invocar herramientas de edicion de codigo, ejecucion de tests o consulta de documentacion dentro de un flujo de desarrollo.
- Automatizacion de tareas de back office: con cuantizaciones Q4_K_M de 25,5 GB puede ejecutarse en una GPU de 24-32 GB, gestionando conversaciones multi-turno con llamadas a APIs internas.
- Prototipado rapido de pipelines agenticos: la variedad de cuantizaciones (desde 18,7 GB hasta 35,0 GB) permite ajustar el equilibrio calidad/velocidad segun el hardware disponible en cada fase de desarrollo.
- Despliegue en entornos con GPU de consumo: las variantes IQ3/IQ4 caben en GPUs de 24 GB (RTX 3090, RTX 4090) con cuantizaciones de 18,8-22,9 GB, utiles para demos y pruebas locales de agentes.
- Servidores de inferencia compatibles con OpenAI: la etiqueta endpoints_compatible sugiere que puede servirse mediante herramientas tipo vLLM o llama.cpp server y consumirse con clientes estandar de API.
- Evaluacion de calidad de cuantizaciones: el archivo imatrix y la amplia gama de variantes permiten comparar el impacto de cada nivel de cuantizacion en tareas agenticas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de archivo GGUF, sin contar overhead de contexto KV):
  - i1-IQ1_S / IQ1_M / IQ2_*: aproximadamente 18,7-18,8 GB.
  - i1-IQ3_* / Q3_K_S / IQ4_XS / Q4_0: aproximadamente 18,8-18,9 GB.
  - i1-Q3_K_M: aproximadamente 20,8 GB.
  - i1-Q4_1 / Q3_K_L: aproximadamente 20,9-21,7 GB.
  - i1-Q4_K_S: aproximadamente 22,9 GB (recomendado como equilibrio tamano/velocidad/calidad).
  - i1-Q5_K_S: aproximadamente 24,9 GB.
  - i1-Q4_K_M: aproximadamente 25,5 GB (rapido, recomendado).
  - i1-Q5_K_M: aproximadamente 27,1 GB.
  - i1-Q6_K: aproximadamente 35,0 GB.
- GPU recomendadas: para Q4_K_M (25,5 GB) se necesita una GPU de 32 GB o superior (A100 40GB, RTX A6000, H100); para cuantizaciones IQ3/IQ4 (18,8-22,9 GB) caben en RTX 3090/4090 de 24 GB con margen limitado para contexto.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones de hasta aproximadamente 22,9 GB (Q4_K_S) y contexto moderado; las variantes Q5/Q6 requieren GPU profesional o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (llama.cpp server); el modelo base en safetensors puede servirse con vLLM o TGI si la arquitectura esta soportada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones verificadas de arquitectura, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas. Como referencia estructural, el modelo pertenece a la categoria de modelos MoE de aproximadamente 30B totales/3B activos cuantizados en GGUF para despliegue local, pero no se han publicado benchmarks que permitan compararlo con otros modelos de esa categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Lightning-Herald-30B-A3B (i1-GGUF) | No disponible (nombre sugiere 30B-A3B) | No disponible | openmdw-1.1 | GGUF | No disponible |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Arquitectura y contexto no verificados: la model card no confirma parametros, arquitectura MoE ni longitud de contexto; cualquier planificacion de produccion deberia validar estos datos con el modelo base.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion en tareas agenticas.
- Cuantizaciones de baja calidad: las variantes IQ1/IQ2 (18,7-18,8 GB) estan marcadas por el propio autor como "for the desperate" o "very low quality"; no son adecuadas para produccion.
- Licencia openmdw-1.1: es una licencia "other" con terminos propios; es necesario revisar el texto en openmdw.ai antes de uso comercial.
- Repositorio muy pesado (478,6 GB): descargar el conjunto completo no es practico; conviene descargar solo el archivo GGUF de la cuantizacion elegida.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni en tareas de tool calling que permita comparar con alternativas.
- Fecha de creacion futura en los metadatos (2026-12-22): conviene verificar la procedencia y autenticidad del repositorio antes de confiar en el en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lightning-Herald-30B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/EryriLabs/Lightning-Herald-30B-A3B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Lightning-Herald-30B-A3B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Lightning-Herald-30B-A3B-i1-GGUF
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Dataset de entrenamiento: https://huggingface.co/datasets/DJLougen/hermes-agent-traces-filtered
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
