# mradermacher/BLACKBOX-Tool-2B-GGUF

## Resumen

BLACKBOX-Tool-2B es un modelo de lenguaje de 2.000 millones de parametros (1.942.653.248 segun los metadatos del Hub) especializado en uso de herramientas y function calling, desarrollado por blackboxai-org. La ficha corresponde a la version cuantizada a GGUF publicada por mradermacher, que facilita su despliegue en entornos locales y con llama.cpp. El modelo se construye sobre la arquitectura qwen3_5, segun las etiquetas de la model card, y se entrena con el dataset Team-ACE/ToolACE, orientado a llamadas a funciones, con un proceso de entrenamiento denominado blackbox-autorl.

Su relevancia actual radica en que ocupa un nicho muy concreto: modelos pequenos capaces de emitir llamadas a herramientas de forma fiable, evaluados con el benchmark BFCL (Berkeley Function Calling Leaderboard). Al tener solo 2B de parametros y licencia Apache 2.0, puede ejecutarse en GPUs de consumo y en CPU, lo que lo hace atractivo para agentes ligeros, automatizacion de pipelines y prototipado rapido sin depender de APIs externas.

La informacion disponible es limitada: la model card del repositorio GGUF es una ficha de cuantizacion generada automaticamente por mradermacher y no incluye detalles de arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. Los datos que no aparecen se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun etiquetas de la model card); detalles internos no disponibles |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj-f16 y mmproj-Q8_0 (suplemento multimodal) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (esta ficha); el modelo base blackboxai-org/BLACKBOX-Tool-2B usa formato transformers/safetensors presumiblemente, no confirmado |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como qwen3_5, lo que sugiere que deriva de la familia Qwen 3.5 de Alibaba, aunque no se proporcionan detalles sobre numero de capas, dimensiones de atencion, tipo de atencion o si emplea tecnicas como atencion lineal o decodificacion especulativa. El modelo base es blackboxai-org/BLACKBOX-Tool-2B, y esta ficha es una cuantizacion estatica generada por mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf).

En cuanto al entrenamiento, la model card indica el uso del dataset Team-ACE/ToolACE, orientado a tool use y function calling, y menciona la etiqueta blackbox-autorl, que apunta a un proceso de entrenamiento por refuerzo automatizado propio de blackboxai-org. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF, DPO o SFT adicionales. Tampoco se documentan innovaciones tecnicas concretas mas alla del enfoque en llamadas a herramientas y la evaluacion con BFCL.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational" y "en").
- Function calling y tool use: capacidad principal del modelo, entrenado especificamente con ToolACE y orientado a BFCL.
- Razonamiento multi-paso orientado a agentes que invocan herramientas.
- Soporte multimodal: la presencia de ficheros mmproj (f16 y Q8_0) en el repositorio GGUF indica capacidad de vision, aunque no se detalla el tipo de entrada visual.
- Integracion con endpoints compatibles (etiqueta "endpoints_compatible").
- No se documentan capacidades de codigo, matematicas avanzadas, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede decidir que funcion invocar y emitir los argumentos en formato estructurado, lo que permite construir agentes ligeros que consultan APIs, bases de datos o servicios internos sin depender de modelos grandes.
- Asistentes de atencion al cliente con acceso a herramientas: integrado en un backend que expone funciones de consulta de pedidos, estado de cuentas o tickets, el modelo genera las llamadas necesarias y redacta la respuesta al usuario en ingles.
- Pipelines de CI/CD con acciones automatizadas: puede interpretar instrucciones en lenguaje natural y traducirlas en llamadas a funciones de despliegue, consulta de logs o gestion de incidencias, gracias a su tamano reducido que permite ejecutarlo en runners con GPU modesta o CPU.
- Prototipado rapido de aplicaciones con function calling: al ser un GGUF de ~1,4 GB en Q4_K_M, se puede cargar en un portatil para iterar sobre esquemas de herramientas y prompts antes de escalar a modelos mayores.
- Enrutamiento de consultas en sistemas RAG: el modelo puede clasificar la intencion del usuario y seleccionar la herramienta o fuente de conocimiento adecuada, actuando como router ligero dentro de una arquitectura multi-agente.
- Extraccion estructurada de informacion: usando function calling con un esquema JSON, el modelo puede convertir texto libre en campos estructurados (fechas, entidades, importes) para alimentar bases de datos o formularios.
- Despliegue en entornos con privacidad estricta: al ejecutarse localmente con llama.cpp u Ollama, permite procesar conversaciones con llamadas a herramientas sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta bfcl (Berkeley Function Calling Leaderboard) como referencia de evaluacion, pero no incluye puntuaciones numericas ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): ~1,1 GB en Q2_K/Q3_K_S, ~1,3-1,4 GB en Q4_K_S/Q4_K_M, ~1,6-1,7 GB en Q5_K_M/Q6_K, ~2,2 GB en Q8_0 y ~4,0 GB en f16. El suplemento multimodal mmproj anade ~0,5 GB (Q8_0) o ~0,8 GB (f16).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para las cuantizaciones Q4-Q8; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Para f16 se recomienda al menos 6 GB de VRAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas, y tambien en CPU via llama.cpp con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base (formato transformers) puede servirse con vLLM o TGI, aunque no se confirma compatibilidad explicita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLACKBOX-Tool-2B (GGUF) | ~2B | no disponible | Tool use / function calling | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (segun documentacion publica de Qwen) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | ~1,2B | 128K (segun documentacion publica de Meta) | Instrucciones generales | Llama 3.2 Community License | Hugging Face |
| Hermes-2-Pro-Mistral-7B | ~7B | 32K (segun documentacion publica) | Function calling | Apache 2.0 | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa. BLACKBOX-Tool-2B destaca por estar especializado en tool use con solo 2B de parametros, frente a alternativas generalistas del mismo tamano o especializadas de mayor tamano como Hermes-2-Pro.

## Limitaciones y advertencias

- Idioma: la model card solo declara ingles ("en"); el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que impide planificar conversaciones largas o documentos extensos con garantias.
- Riesgo de alucinacion en llamadas a herramientas: los modelos pequenos especializados en function calling pueden inventar nombres de funciones o argumentos si el esquema no esta bien definido; se recomienda validacion estricta en produccion.
- Sesgos: no hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento (ToolACE) mas alla de su orientacion a tool use.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero conviene revisar las condiciones del modelo base blackboxai-org/BLACKBOX-Tool-2B y del dataset Team-ACE/ToolACE.
- Cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la fiabilidad de las llamadas a herramientas; se recomienda Q4_K_M o superior para uso en produccion.
- La model card de este repositorio es una ficha de cuantizacion automatica; no sustituye a la documentacion del modelo base, que no se ha podido consultar en esta busqueda.
- No se documentan medidas de seguridad, filtros de contenido ni comportamiento ante prompts adversariales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/BLACKBOX-Tool-2B-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/BLACKBOX-Tool-2B
- Pagina de descargas y vision general de cuantizaciones: https://hf.tst.eu/model#BLACKBOX-Tool-2B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Team-ACE/ToolACE
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
