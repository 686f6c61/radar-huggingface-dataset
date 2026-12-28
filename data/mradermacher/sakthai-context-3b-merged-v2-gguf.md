# mradermacher/sakthai-context-3b-merged-v2-GGUF

## Resumen

sakthai-context-3b-merged-v2-GGUF es la version cuantizada en formato GGUF del modelo Nanthasit/sakthai-context-3b-merged-v2, un modelo de 3.000 millones de parametros derivado de la familia Qwen2.5 y orientado a tool calling, function calling y flujos de agentes. La cuantizacion la realiza mradermacher, un autor habitual en el ecosistema GGUF que publica versiones estaticas de modelos de terceros para su uso con llama.cpp y derivados.

El modelo base se construye mediante un merge de un checkpoint ajustado con QLoRA sobre Qwen2.5, lo que lo situa en la categoria de modelos pequenos especializados en invocar herramientas y mantener conversaciones estructuradas. Su relevancia practica reside en que, con un peso de entre 1,4 GB y 3,4 GB segun la cuantizacion, puede ejecutarse en GPUs de consumo y en CPU, lo que facilita prototipos de agentes locales sin depender de APIs externas.

La model card no detalla la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha refleja unicamente la informacion disponible en la ficha de Hugging Face y en el README del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5 (modelo base Nanthasit/sakthai-context-3b-merged-v2) |
| Parametros totales | 3.000 millones (segun el nombre del modelo; no verificado en la ficha) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (segun el campo language del README) |
| Licencia | qwen-research (etiquetada como "other", con enlace a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | GGUF (version cuantizada del modelo base en transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de 3.000 millones de parametros basado en Qwen2.5, segun indican las etiquetas del repo (qwen2.5, base_model). El sufijo "merged-v2" y la etiqueta "qlora" indican que el checkpoint final resulta de fusionar adaptadores QLoRA sobre el modelo base, un procedimiento habitual para especializar modelos pequenos en tareas concretas sin reentrenar todos los pesos.

La especializacion declarada en las etiquetas es tool calling, function calling y uso como agente, orientada a conversaciones en ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta la longitud de contexto efectiva, un dato relevante tratandose de un modelo orientado a agentes con llamadas encadenadas a herramientas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: el modelo esta etiquetado explicitamente para invocar funciones y herramientas.
- Uso en flujos de agente y razonamiento multi-paso, segun las etiquetas agent, tool-calling y function-calling.
- Conversaciones multi-turno (etiqueta conversational).
- Capacidades multilingues: limitadas al ingles segun el campo language del README; no se indican otros idiomas.
- No se documentan capacidades de vision, audio, modo thinking ni matematicas avanzadas.

## Casos de uso

- Agentes locales de automatizacion de escritorio: un modelo de 3.000 millones de parametros en Q4_K_M (2,0 GB) se ejecuta en portatiles consumer y puede orquestar llamadas a funciones del sistema mediante tool calling, lo que permite prototipos de agente sin conexion a APIs de pago.
- Asistentes de linea de comandos: el modelo puede integrarse en herramientas CLI que traducen lenguaje natural a comandos o llamadas a APIs internas, aprovechando su soporte de function calling y su baja huella de memoria.
- Chatbots de atencion al cliente en ingles con integracion de herramientas: el modelo puede decidir cuando consultar un backend (por ejemplo, un endpoint de estado de pedido) mediante function calling y mantener la conversacion en ingles.
- Enrutamiento de intenciones en pipelines de agentes: por su tamano reducido, puede usarse como primer nivel que clasifica la peticion del usuario y decide a que herramienta o agente derivar, reduciendo coste frente a un modelo mayor.
- Entornos con restricciones de privacidad o sin red: al distribuirse en GGUF y ejecutarse con llama.cpp, el modelo permite inferencia completamente local en equipos sin GPU dedicada, adecuado para entornos de desarrollo aislados.
- Educacion y prototipado de agentes: sirve como modelo de referencia para experimentar con formatos de tool calling y evaluar el comportamiento de agentes pequenos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye metricas de MMLU, HumanEval, GSM8K u otras, ni el autor del modelo base ha publicado datos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (segun los tamanos de fichero publicados): aproximadamente 1,4 GB en Q2_K, 2,0 GB en Q4_K_M (recomendada por el cuantizador como rapida), 2,3 GB en Q5_K_M, 3,4 GB en Q8_0 y 6,3 GB en f16, mas el overhead de la ventana de contexto y del runtime.
- Cabe en GPUs consumer: cualquier GPU con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4 y Q5; una GPU de 8 GB ejecuta Q8_0 con holgura. Tambien es viable en CPU mediante llama.cpp.
- GPUs recomendadas: no hay recomendaciones especificas del autor; por tamano, tarjetas como RTX 3060, RTX 4060, RTX 4090 o GPUs de datacenter (A100, H100) son sobradas para este modelo, aunque las de datacenter no aportan ventaja practica.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, servidores compatibles con la API de OpenAI) son los entornos naturales para GGUF. El repo declara endpoints_compatible. No se indica soporte de vLLM ni TGI para este artefacto GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v2-GGUF (este) | 3.000 millones (segun nombre) | no disponible | Tool calling, agentes, ingles | qwen-research | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct (modelo base referenciado) | 3.000 millones | no disponible en la informacion | Instrucciones generales, multilingue | qwen-research | Pesos originales en transformers |
| Nanthasit/sakthai-context-3b-merged-v2 | 3.000 millones (segun nombre) | no disponible | Tool calling, agentes, ingles | qwen-research (hereda) | Pesos en transformers |

La comparativa se limita a los modelos referenciados en la informacion disponible; no se han encontrado datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia qwen-research: es una licencia de investigacion con restricciones; conviene revisar el enlace a la licencia de Qwen2.5-3B-Instruct antes de cualquier uso comercial.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- Al ser un modelo de 3.000 millones de parametros, el riesgo de alucinacion en tareas de razonamiento complejo o generacion de codigo es mayor que en modelos de mayor tamano; no hay benchmarks que lo cuantifiquen.
- La longitud de contexto no esta documentada, lo que impide planificar flujos de agente con historiales largos o documentos extensos.
- El modelo surge de un merge de adaptadores QLoRA sobre Qwen2.5; no se documenta el dataset de ajuste, por lo que no se puede evaluar el sesgo introducido por la especializacion.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el propio cuantizador recomienda Q4_K_S o Q4_K_M para uso general y Q6_K/Q8_0 cuando la calidad es prioritaria.
- El recuento de parametros procede del nombre del modelo y no esta verificado en la ficha de Hugging Face.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sakthai-context-3b-merged-v2-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#sakthai-context-3b-merged-v2-GGUF
- Licencia de Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Guia de uso de GGUF citada en el README: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del cuantizador: https://www.nethype.de/
