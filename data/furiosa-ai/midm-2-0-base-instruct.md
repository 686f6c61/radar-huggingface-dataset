# furiosa-ai/Midm-2.0-Base-Instruct

## Resumen

Midm-2.0-Base-Instruct es un modelo de lenguaje de tipo texto a texto desarrollado por KT (Korea Telecom) a través de su unidad K-intelligence, y distribuido en este repositorio por FuriosaAI como un paquete listo para ejecutarse sobre su acelerador RNGD mediante la librería Furiosa-LLM. Se trata de un modelo denso de 11.545.677.824 parámetros (aproximadamente 11,5 mil millones) construido sobre la arquitectura Llama con atención de consultas agrupadas (GQA), y está diseñado explícitamente como un modelo "centrado en Corea" que incorpora valores, sentido común y normas socioculturales de la sociedad coreana.

El modelo parte de una base de escala 8B que se extiende mediante la técnica Depth-up Scaling (DuS) hasta alcanzar 48 capas, lo que explica el salto de parámetros hasta los 11,5B manteniendo la familia arquitectónica Llama (`LlamaForCausalLM`). Está afinado para instrucciones y conversación, con soporte de tool calling mediante un formato JSON delimitado por etiquetas tool_call compatible con el parser `hermes`. Los idiomas declarados son inglés y coreano.

La relevancia de este repositorio concreto es que FuriosaAI publica un Furiosa Executable Bundle (FXB) precompilado para su hardware RNGD, de modo que el modelo puede servirse con una API compatible con OpenAI sin necesidad de recurrir a GPUs convencionales. La licencia MIT facilita su uso comercial, y el modelo también puede ejecutarse en otros frameworks como vLLM, SGLang o Transformers usando el repositorio upstream de K-intelligence.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama densa (`LlamaForCausalLM`) con grouped-query attention y Depth-up Scaling (DuS) a 48 capas |
| Parametros totales | 11.545.677.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos y activaciones se mantienen en BF16; KV cache en 16 bits) |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 23,4 GB); despliegue mediante FXB para Furiosa RNGD |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Llama, con `LlamaForCausalLM` como clase de implementación y atención de consultas agrupadas (GQA). Su particularidad arquitectónica es el uso de Depth-up Scaling (DuS): en lugar de escalar en anchura, se parte de un modelo de escala 8B y se incrementa la profundidad hasta 48 capas, lo que da como resultado los 11,5B de parámetros. Esta técnica permite reutilizar el conocimiento de un modelo base menor y ampliar su capacidad de representación añadiendo capas adicionales.

El modelo es un ajuste fino de instrucciones sobre K-intelligence/Midm-2.0-Base-Instruct, que a su vez se presenta como un modelo "centrado en Corea" entrenado para reflejar el sentido común y las normas socioculturales coreanas. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones en inglés y coreano.
- Razonamiento y respuesta multi-turno dentro de la ventana de contexto del modelo (longitud no especificada).
- Tool calling / function calling: la plantilla de chat escribe cada llamada a herramienta como JSON entre etiquetas tool_call, en el formato del parser `hermes`.
- Integración con servidores compatibles con la API de OpenAI (endpoint `/v1/chat/completions`).
- Capacidades multilingües limitadas a inglés y coreano según la model card.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Atención al cliente en coreano e inglés: el modelo puede gestionar conversaciones multi-turno y responder con matices culturales adecuados al público coreano, gracias a su entrenamiento centrado en normas socioculturales de Corea.
- Asistentes con llamada a herramientas: al soportar tool calling en formato `hermes`, puede integrarse en agentes que consulten APIs externas, bases de datos o servicios internos y devuelvan resultados estructurados.
- Despliegue sobre aceleradores Furiosa RNGD: útil para organizaciones que ya operan hardware RNGD y quieren servir un modelo de 11,5B con API compatible con OpenAI sin depender de GPUs NVIDIA.
- Generación de contenido localizado para el mercado coreano: redacción de textos, resúmenes y respuestas adaptadas a convenciones y registro del coreano.
- Prototipado rápido de aplicaciones conversacionales: el servidor `furiosa-llm serve` expone un endpoint compatible con OpenAI, lo que permite reutilizar clientes y SDK existentes sin cambios.
- Investigación sobre escalado en profundidad: el modelo sirve como caso de estudio de Depth-up Scaling (DuS) para quienes investigan técnicas de escalado alternativas al aumento de anchura.
- Pipelines de automatización documental bilingüe inglés-coreano: clasificación, extracción y resumen de documentos en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: FuriosaAI RNGD, con estrategia de paralelismo de tensor de tamaño 8 PEs, que corresponde a una única tarjeta RNGD (8 PEs por tarjeta).
- Precisión: pesos y activaciones en BF16, KV cache en 16 bits; no se documentan cuantizaciones alternativas en este repositorio.
- VRAM estimada: no disponible para GPU convencional; el repositorio de pesos ocupa 23,4 GB en safetensors.
- GPU consumer: no se documenta soporte ni requisitos para GPUs de consumo en esta model card; el despliegue descrito es específico de RNGD mediante FXB.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`) con FXB; alternativamente vLLM, SGLang y Transformers usando el repositorio upstream de K-intelligence.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware de referencia | Notas |
|---|---|---|---|---|---|
| Midm-2.0-Base-Instruct (este repo) | 11,5B denso | no disponible | MIT | Furiosa RNGD (FXB) | Enfoque coreano, tool calling `hermes` |
| K-intelligence/Midm-2.0-Base-Instruct (upstream) | 11,5B denso | no disponible | MIT | GPU convencional (vLLM, SGLang, Transformers) | Mismo modelo, sin empaquetado FXB |
| Alternativas de escala ~11-13B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos: el modelo está diseñado explícitamente con un sesgo hacia valores y normas socioculturales coreanas, lo que puede producir respuestas menos neutras en contextos culturales distintos.
- Riesgo de alucinación: como todo modelo generativo, puede producir información incorrecta o inventada; no se documentan mecanismos específicos de mitigación.
- Cobertura idiomática limitada a inglés y coreano; el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no documentada en la información disponible, lo que dificulta planificar cargas con documentos largos.
- El despliegue descrito requiere hardware Furiosa RNGD y un FXB; fuera de ese entorno debe recurrirse al repositorio upstream y a otros frameworks.
- Licencia MIT: permite uso comercial, pero conviene revisar los términos del modelo upstream y de las dependencias (Furiosa-LLM) para producción.
- No se documentan datos de entrenamiento ni procesos de alineación (RLHF/DPO), lo que limita la evaluación de riesgos de seguridad y sesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Midm-2.0-Base-Instruct
- Modelo upstream: https://huggingface.co/K-intelligence/Midm-2.0-Base-Instruct
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Guía de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
- Referencia de `furiosa-llm serve`: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
