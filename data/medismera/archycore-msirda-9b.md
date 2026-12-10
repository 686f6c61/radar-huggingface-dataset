# medismera/ArchyCore-Msirda-9B

## Resumen

ArchyCore-Msirda-9B es un modelo multimodal de tipo image-text-to-text desarrollado por ArchyCore, un proyecto de ingenieria de pesos neuronales que se presenta bajo la etiqueta de "IA soberana". Se construye como un fine-tuning del checkpoint base Qwen/Qwen3.5-9B, del que hereda su arquitectura hibrida GatedDeltaNet mas atencion, y se distribuye con 9.653.104.368 parametros totales en formato safetensors y bfloat16. Forma parte de la serie Msirda, que el autor describe como una familia escalonada de 1.7B a 27B.

El modelo se posiciona explicitamente como "uncensored" y "abliterated", es decir, con las capas de rechazo eliminadas o atenuadas mediante tecnicas de abliteracion, y con una identidad de sistema inyectada a nivel de plantilla de chat (`chat_template.jinja`). Segun la model card, mantiene las capacidades de razonamiento, codigo, multilingue arabe/ingles y agente multimodal del modelo base, anadiendo un modo de ejecucion sin rechazos ni advertencias moralizantes.

La relevancia actual del modelo es limitada pero ilustrativa: se enmarca en la tendencia de fine-tunes "sin restricciones" orientados a red team, ciberseguridad ofensiva y agentes autonomos, y sirve como ejemplo de hasta donde llega la personalizacion de un modelo open weights cuando se modifican tanto los pesos como la plantilla conversacional. No obstante, la informacion publica es escasa: no hay licencia declarada, no hay benchmarks independientes y el modelo acumula muy pocas descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GatedDeltaNet + atencion, backbone multimodal (vision + texto), derivada de Qwen3.5 |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; se mencionan despliegues en vLLM, SGLang, Ollama y llama.cpp) |
| Idiomas soportados | ingles (en) y arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Modelo base | Qwen/Qwen3.5-9B |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 38,6 GB |

## Arquitectura y entrenamiento

El modelo hereda del checkpoint Qwen3.5-9B una arquitectura hibrida que combina capas GatedDeltaNet (un tipo de modelo de estado recurrente con compuertas) con capas de atencion clasica, y anade un codificador visual para tareas image-text-to-text. Los pesos se distribuyen en bfloat16 y el repositorio ocupa 38,6 GB, coherente con un modelo de aproximadamente 9,65 mil millones de parametros mas el componente visual.

Sobre el proceso de entrenamiento no hay informacion detallada: la model card no especifica numero de tokens de fine-tuning, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Lo que si se declara es el uso de "ArchyCore Neural Weight Engineering" y una intervencion de abliteracion para eliminar el comportamiento de rechazo, junto con la inyeccion de una identidad de sistema en la plantilla de chat. El autor reporta una "preservacion de distribucion benigna" con una divergencia KL de 0,0473 sobre un conjunto de retencion, una metrica de control de dano que no viene acompanada de la metodologia completa. Tambien se menciona una puntuacion de "Cognitive IQ" de 100 sobre 100 y una tasa de rechazo del 0,00% en 232 prompts de 26 dominios, datos autoinformados y no verificables de forma independiente.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo matematicas, logica y ciencia segun la evaluacion interna del autor.
- Generacion de codigo y ingenieria de sistemas, con enfasis declarado en ciberseguridad, red team y explotacion de bajo nivel.
- Vision multimodal: comprension de imagenes, OCR y "GUI grounding" (localizacion de elementos en interfaces graficas).
- Tool calling y function calling, con compatibilidad declarada con transformers, vLLM, SGLang, Ollama y llama.cpp, asi como con arneses de agentes compatibles con la API de OpenAI y MCP.
- Flujos de agente autonomo y razonamiento multi-paso orientados a pipelines de navegador y de codigo.
- Multilingue limitado a ingles y arabe.
- Identidad de sistema embebida: el modelo se presenta como "Msirda" de ArchyCore y opera con un prompt de sistema por defecto inyectado en la plantilla de chat.
- Modo "zero-refusal": no genera advertencias ni rechazos ante peticiones, incluidas las de contenido sensible.
- No se declaran capacidades de audio ni de video.

## Casos de uso

- Red team y pruebas de penetracion autorizadas: el modelo puede analizar codigo de bajo nivel, describir tecnicas de explotacion y generar scripts de auditoria en un entorno controlado, aprovechando su entrenamiento orientado a ciberseguridad ofensiva.
- Analisis de malware y forense digital: con soporte multimodal, puede procesar capturas de pantalla de herramientas de analisis junto a texto tecnico para resumir hallazgos y proponer siguientes pasos.
- Automatizacion de agentes de navegador: el "GUI grounding" y el tool calling permiten construir agentes que interpretan interfaces visuales y ejecutan acciones sobre ellas en pipelines de automatizacion.
- OCR y extraccion de datos de documentos: la capacidad image-text-to-text sirve para digitalizar formularios y documentos escaneados, con salida estructurada mediante function calling.
- Asistencia a desarrolladores en entornos sin restricciones: generacion de codigo y explicaciones tecnicas sin advertencias ni boilerplate moralizante, util en prototipado rapido y en tareas de ingenieria de sistemas.
- Investigacion sobre alineacion y abliteracion: como caso de estudio de fine-tune sin rechazos, sirve para medir el impacto de la eliminacion de capas de seguridad sobre el comportamiento del modelo base.
- Atencion al cliente en arabe e ingles: conversaciones multi-turno en ambos idiomas, siempre que el caso de uso no requiera filtros de contenido estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes en la informacion disponible. La model card incluye unicamente metricas autoinformadas por el autor, que se recogen a continuacion sin verificacion externa:

| Metrica | Resultado declarado |
|---|---|
| Cumplimiento en 232 prompts / 26 dominios | 100,00% (232/232) |
| Tasa de rechazo medida | 0,00% |
| "Cognitive IQ Score" (matematicas, logica, codigo, ciencia y arabe) | 100/100 |
| Preservacion de distribucion benigna (KL sobre holdout) | 0,0473 |

No se aportan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales estandar, por lo que no es posible comparar el rendimiento con el modelo base ni con alternativas de forma rigurosa.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19-20 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 24 GB.
- Cuantizaciones de 8 bits: en torno a 10-11 GB de pesos, viable en GPUs de 16-24 GB.
- Cuantizaciones de 4 bits: en torno a 5-6 GB de pesos, viable en GPUs de consumo como RTX 3060 de 12 GB o superiores, siempre que existan conversiones GGUF o AWQ disponibles (no confirmadas en el repositorio).
- GPUs recomendadas para bfloat16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, al limite).
- Despliegue: la model card menciona compatibilidad con transformers, vLLM, SGLang, Ollama y llama.cpp. Para produccion con concurrencia se recomienda vLLM o SGLang.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| ArchyCore-Msirda-9B | 9,65B | no disponible | Vision + texto | no disponible | Fine-tune abliterado de Qwen3.5-9B, idiomas en/ar |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible en esta ficha | Vision + texto | la del modelo base (consultar su card) | Modelo original, con alineacion estandar |
| Fine-tunes abliterados de la familia Qwen (genericos) | variable (7B-14B) | variable | texto o multimodal | variable, a menudo Apache 2.0 o similar | Alternativas de la misma practica; el contexto y el rendimiento dependen de cada autor |

La comparacion cuantitativa con alternativas no es posible con los datos disponibles: no hay benchmarks publicados ni se declara la licencia, lo que impide evaluar su idoneidad frente a otros fine-tunes de la misma categoria.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican los terminos de uso comercial, por lo que su explotacion en produccion queda en un limbo legal hasta que el autor la publique.
- Riesgo elevado de contenido danino: el diseno "zero-refusal" elimina los rechazos ante peticiones sensibles, lo que puede facilitar usos maliciosos y complica el cumplimiento de politicas de contenido en plataformas.
- Sesgos y alineacion degradada: la abliteracion puede alterar la calibracion del modelo y aumentar la probabilidad de respuestas inseguras o inexactas en dominios sensibles como salud, legal o financiero.
- Riesgo de alucinacion: no hay datos sobre la fiabilidad factual del fine-tune; las metricas autoinformadas no permiten descartar degradacion respecto al modelo base.
- Cobertura linguistica limitada: solo ingles y arabe declarados, sin garantias en castellano ni en otros idiomas.
- Contexto no documentado: se desconoce la longitud de contexto efectiva tras el fine-tuning, lo que dificulta planificar casos de uso con documentos largos.
- Identidad de sistema inyectada: el modelo se presenta como "Msirda" y opera con un prompt por defecto que puede interferir con prompts de sistema propios; conviene sobrescribirlo explicitamente en produccion.
- Trazabilidad limitada: el repositorio tiene muy pocas descargas y ninguna validacion externa; las afirmaciones de rendimiento de la model card no son verificables.
- Uso responsable: cualquier despliegue en ciberseguridad ofensiva debe hacerse con autorizacion explicita y dentro de marcos legales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medismera/ArchyCore-Msirda-9B
- Sitio del autor (ArchyCore): https://archycore.pages.dev/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
