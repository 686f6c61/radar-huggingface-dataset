# ChristonA/ChatGPT-Astra-6

## Resumen

ChatGPT-Astra-6 es un modelo multimodal de tipo image-text-to-text publicado por el usuario ChristonA en Hugging Face. Segun los metadatos del Hub, los pesos completos suman 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y el repositorio ocupa 11,8 GB, lo que sugiere pesos en formato GGUF cuantizados. El modelo se presenta como una implementacion conversacional con soporte de vision, uso de herramientas y, segun la model card, generacion de video.

La model card lo describe como un "clone" de ChatGPT/OpenAI y menciona una "vision substrate" y un "video engine" propietarios, ademas de un componente denominado DEEPLOGIC CORE y un contrato de agentes y herramientas con servidores MCP. La ficha no aporta datos verificables de entrenamiento, benchmarks ni licencia, y declara explicitamente que "no hay licencia". Es relevante para evaluadores por su tamano (27,3 B de parametros), su supuesto soporte multimodal y de tool calling, y su disponibilidad en GGUF para ejecucion local, aunque con advertencias serias sobre procedencia y uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla la arquitectura; los tags indican text-generation, vision e image-text-to-text) |
| Parametros totales | 27.320.697.856 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en detalle; el repositorio pesa 11,8 GB y el tag es GGUF, lo que implica al menos una cuantizacion GGUF |
| Idiomas soportados | en, zh, ja, ko, ru, es, fr, de, pt, it |
| Licencia | No disponible; la model card declara "There is NO LICENSE, because none is given" |
| Formato de pesos | GGUF (tag del repositorio) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna: no se indica si es un transformer denso, un modelo MoE, un hibrido ni se detalla el mecanismo de atencion. Los metadatos del Hub indican un total de 27.320.697.856 parametros completos y un pipeline de image-text-to-text, lo que implica capacidad de procesar imagenes junto con texto. La model card menciona componentes propietarios denominados "vision substrate", "video engine", "DEEPLOGIC CORE" (logica de enrutamiento y disciplina de razonamiento) y "THE AGENT + TOOL CONTRACT", que segun el autor se incorporan mediante un `Modelfile` sobre los mismos pesos base.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas verificables como decodificacion especulativa o atencion lineal. La model card incluye una advertencia del propio autor indicando que se trata de tecnologia "nunca producida" y hace referencia a sistemas "Glasswing"; esta informacion no es verificable y debe tratarse con cautela.

## Capacidades

- Generacion de texto conversacional, segun los tags text-generation y conversational.
- Comprension de imagenes (image-text-to-text), con el tag vision.
- Uso de herramientas y function calling, segun el tag tool-use y la seccion de capacidades de la model card ("tools: Agent hands").
- Modo de razonamiento o "thinking" segun la model card, aunque no se especifica el mecanismo ni si utiliza etiquetas think.
- Generacion de video, segun la model card ("video: Video generation"), no verificable con los datos del Hub.
- Multilingue: en, zh, ja, ko, ru, es, fr, de, pt, it (10 idiomas).
- Flujos agenticos con servidores MCP mencionados en la model card (oroboros-cordis-harness, orca-bridge), no documentados fuera de dicho texto.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Investigacion personal y experimentacion local: el formato GGUF y la disponibilidad via Ollama (`ollama run diablomike20/ChatGPT-Astra-6`) permiten ejecutar el modelo en una maquina propia sin depender de APIs externas, que es el uso declarado por el autor.
- Analisis de imagenes en aplicaciones de escritorio: el modelo puede recibir imagen y texto (pipeline image-text-to-text) para tareas como descripcion o extraccion de informacion en prototipos locales con interfaz de chat.
- Prototipos de agentes con tool calling: el soporte declarado de tool-use y los contratos de herramientas permiten probar flujos de llamada a herramientas en un entorno controlado, siempre que se valide el comportamiento real antes de llevar nada a produccion.
- Pruebas de conversacion multilingue: los diez idiomas declarados permiten experimentar con respuestas y coherencia en en, zh, ja, ko, ru, es, fr, de, pt e it en tareas de chat.
- Comparativas de cuantizacion en local: con 27,3 B de parametros en GGUF (11,8 GB en el repositorio) el modelo es util para medir calidad frente a tamano de fichero y rendimiento en GPU de consumo.
- Evaluacion de seguridad y procedencia: dado que la model card no ofrece licencia ni datos de entrenamiento, puede usarse como caso de estudio para revisar como evaluar risk y trazabilidad de modelos en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 27,3 B de parametros y un repositorio GGUF de 11,8 GB, una cuantizacion de aproximadamente 4 bits implicaria del orden de 14-17 GB de VRAM para pesos mas memoria de contexto, y cuantizaciones de mayor calidad (8 bits o superiores) superarian los 25-30 GB. Son estimaciones derivadas del tamano, no datos confirmados.
- GPU recomendadas: no disponibles. Por tamano, encajaria en GPU de datacenter tipo A100 40/80 GB o H100; en GPU de consumo solo con cuantizacion agresiva y contexto reducido.
- Cabe en GPU de consumo: no confirmado. Podria arrancar en GPU con 24 GB (por ejemplo RTX 3090 o RTX 4090) con cuantizacion baja, pero no hay datos proporcionados que lo verifiquen.
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp y servidores compatibles con GGUF; tambien se indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables ni resultados que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChatGPT-Astra-6 | 27,3 B (metadatos Hub) | No disponible | No disponible | No disponible (sin licencia) | GGUF en Hugging Face desde 2026-12-24 |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Procedencia no verificable: la model card se presenta como un "clone" de ChatGPT/OpenAI y menciona tecnologia "nunca producida" y sistemas "Glasswing"; no hay documentacion tecnica ni datos de entrenamiento que respalden estas afirmaciones.
- Sin licencia explicita: la model card declara "There is NO LICENSE, because none is given". La ausencia de licencia impide asumir permisos de uso comercial, modificacion o redistribucion; legalmente, aplicar los terminos de uso del Hub sin licencia adicional es un riesgo para produccion.
- Riesgo elevado de alucinacion: sin benchmarks ni comunicacion tecnica, la fiabilidad de las respuestas y el cumplimiento de contratos de tool calling no estan garantizados.
- Capacidades declaradas no verificadas: las menciones a generacion de video, "vision substrate", "DEEPLOGIC CORE" y servidores MCP no se acompanan de pruebas, demos ni documentacion en los metadatos disponibles.
- Contexto desconocido: no se indica la ventana de contexto, lo que impide dimensionar casos de uso con historial largo o documentos extensos.
- Sesgos e idiomas: aunque se declaran diez idiomas, no hay evaluacion por idioma; el rendimiento fuera del ingles no puede asumirse.
- Uso recomendado por el propio autor: investigacion personal y uso local; no se recomienda como componente de produccion hasta obtener evaluacion independiente y una licencia clara.
- Datos del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin historial ni senales de comunidad que ayuden a validar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ChristonA/ChatGPT-Astra-6
- No se encontraron otras fuentes (papers, blogs, repositorios o demos) en la informacion disponible.
