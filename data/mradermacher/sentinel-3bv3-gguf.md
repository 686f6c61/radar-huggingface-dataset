# mradermacher/Sentinel-3Bv3-GGUF

## Resumen

Sentinel-3Bv3-GGUF es la version cuantizada en formato GGUF del modelo Sentinel-3Bv3, desarrollado por Sentovara y cuantizado por mradermacher. Se trata de un modelo de 3.075.098.624 parametros (aproximadamente 3,1 mil millones) especializado en function calling, tool use y conversaciones multi-turno, construido sobre la arquitectura SmolLM3.

El modelo esta disenado para escenarios donde un LLM debe invocar herramientas externas de forma fiable: agentes, automatizacion de flujos de trabajo y sistemas conversacionales que requieren llamadas a funciones estructuradas. Su relevancia actual radica en que ofrece capacidades de tool calling en un tamano compacto (3B), lo que permite desplegarlo en hardware modesto, incluidas GPU de consumo, manteniendo la licencia permisiva Apache 2.0.

La version GGUF facilita la inferencia local mediante llama.cpp, Ollama y otros motores compatibles, con cuantizaciones desde Q2_K (1,4 GB) hasta f16 (6,3 GB), lo que amplia el rango de dispositivos donde puede ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base SmolLM3, segun tags del modelo) |
| Parametros totales | 3.075.098.624 (~3,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base Sentinel-3Bv3 emplea una arquitectura transformer derivada de SmolLM3, segun las etiquetas de la model card. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, mecanismos de atencion (estandar o lineal) ni sobre innovaciones tecnicas especificas como decodificacion especulativa.

El entrenamiento se realizo sobre una mezcla de datasets orientados a function calling y tool use: Sentovara/tool-worlds-v1, Salesforce/xlam-function-calling-60k, Team-ACE/ToolACE, prem-research/Funcdex-MT-Function-Calling, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La especializacion en tool calling y multi-turno es el eje central del ajuste.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Function calling y tool use: invocacion estructurada de funciones externas, con soporte para multiples esquemas de herramientas.
- Razonamiento multi-paso orientado a agentes.
- Integracion en pipelines conversacionales con historial de herramientas.
- Capacidades multilingues: limitadas al ingles segun los metadatos disponibles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede decidir que herramienta invocar y construir los argumentos JSON correspondientes, integrándose en orquestadores de agentes para tareas como consulta de bases de datos o gestion de calendarios.
- Asistentes de atencion al cliente con acceso a APIs: gracias a su soporte multi-turno y tool calling, puede gestionar conversaciones donde consulta sistemas de pedidos, devoluciones o estado de tickets.
- Integracion en pipelines de CI/CD para generacion de codigo asistida: puede invocar funciones de compilacion, ejecucion de tests o consulta de repositorios mediante herramientas definidas.
- Automatizacion de flujos RPA con LLM: el modelo actua como capa de decision que selecciona acciones sobre sistemas externos (envio de correos, actualizacion de CRM) a partir de instrucciones en lenguaje natural.
- Chatbots de soporte tecnico con acceso a documentacion: puede combinar recuperacion de informacion (via tool calling a un buscador) con respuestas conversacionales.
- Prototipado rapido de agentes en local: al ser un modelo de 3B en GGUF, permite iterar sobre disenos de herramientas y prompts en portatiles o estaciones sin GPU dedicada de gama alta.
- Evaluacion de esquemas de function calling en investigacion: util como baseline ligero para comparar estrategias de tool use antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,5 GB (Q2_K) y ~6,5 GB (f16), incluyendo overhead de contexto; las cuantizaciones Q4_K_M (~2,0 GB) son las recomendadas por el cuantizador para un equilibrio calidad/velocidad.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles sobradamente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base tambien es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Sentinel-3Bv3-GGUF | ~3,1B | No disponible | Function calling / tool use | Apache 2.0 | GGUF |
| SmolLM3 (base) | ~3B | No disponible en esta ficha | Generacion general | Apache 2.0 | Safetensors / GGUF |
| Qwen2.5-3B-Instruct | ~3B | 32K (segun documentacion publica del modelo) | Generacion general + tool calling | Apache 2.0 | Safetensors / GGUF |
| Llama-3.2-3B-Instruct | ~3B | 128K (segun documentacion publica del modelo) | Generacion general | Llama 3.2 Community License | Safetensors / GGUF |

Nota: los datos de contexto de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; verificar antes de usar en produccion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datasets de function calling en ingles, puede presentar sesgos propios de esos corpus.
- Riesgo de alucinacion: presente como en cualquier LLM de 3B; en tool calling puede generar argumentos o nombres de funciones inexistentes si el esquema no esta bien acotado.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada, lo que supone un riesgo para planificacion en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; revisar obligaciones de la licencia del modelo base SmolLM3 si aplica.
- Caveats para produccion: las cuantizaciones Q2_K y Q3 pueden degradar notablemente la precision en la generacion de JSON y llamadas a funciones; se recomienda Q4_K_M o superior para tool calling fiable. No hay datos publicados de benchmarks que permitan estimar la tasa de exito en function calling.
- El repositorio GGUF no incluye cuantizaciones ponderadas/imatrix segun el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sentinel-3Bv3-GGUF
- Modelo base: https://huggingface.co/Sentovara/Sentinel-3Bv3
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Sentinel-3Bv3-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets de entrenamiento: https://huggingface.co/datasets/Sentovara/tool-worlds-v1, https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k, https://huggingface.co/datasets/Team-ACE/ToolACE, https://huggingface.co/datasets/prem-research/Funcdex-MT-Function-Calling, https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1, https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
