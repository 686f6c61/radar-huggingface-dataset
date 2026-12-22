# ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF

## Resumen

Foundation-Sec-8B-Reasoning-i1-GGUF es la version cuantizada en formato GGUF del modelo fdtn-ai/Foundation-Sec-8B-Reasoning, un modelo de lenguaje de 8.030 millones de parametros especializado en ciberseguridad y razonamiento, desarrollado por Foundation AI en Cisco bajo la familia Minerva (nombre interno "Metis"). La cuantizacion la realiza ggufvault mediante llama.cpp con el metodo iMatrix y cuantizacion no lineal IQ4_NL, con proteccion de tensores de salida y embedding en Q8_0.

El modelo base emplea la arquitectura LlamaForCausalLM con una ventana de contexto de 131.072 tokens y capacidades conversacionales orientadas a analisis de amenazas, inteligencia de ciberamenazas (CTI), seguridad en la nube y razonamiento estrategico. Su relevancia radica en que permite desplegar localmente un asistente especializado en seguridad con requisitos de hardware reducidos, gracias a la cuantizacion IQ4_NL que comprime el modelo a aproximadamente 5,1 GB.

Esta ficha documenta la version cuantizada GGUF distribuida por ggufvault, pensada para ejecucion en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con plantilla de chat Phi embebida en cada archivo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.425.152 (8,03B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL (iMatrix), con tensores de salida y embedding en Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF |
| Modelo base | fdtn-ai/Foundation-Sec-8B-Reasoning |
| Lineaje ascendente | fdtn-ai/Foundation-Sec-8B |
| Plantilla de chat | Phi (embebida en tokenizer.chat_template, 2.712 caracteres) |
| Tokens de parada | `<|end|>`, `<|endoftext|>` |
| Tamano del repo | 5,1 GB |
| Parametros de generacion por defecto | temperature=0.6, top_p=0.95, repetition_penalty=1.1 |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura LlamaForCausalLM, un transformer decoder-only denso de 8.030 millones de parametros con ventana de contexto de 131.072 tokens. La version cuantizada conserva la arquitectura original y aplica cuantizacion no lineal IQ4_NL generada con llama.cpp e iMatrix, protegiendo los tensores de embedding y de salida en Q8_0 para preservar la calidad de la representacion.

La model card de esta version cuantizada no documenta los detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). El modelo base esta especializado en ciberseguridad y razonamiento, con un system prompt por defecto que lo identifica como "Metis", un modelo de razonamiento de ciberseguridad de la familia Minerva desarrollado por Foundation AI en Cisco, publicado en noviembre de 2025. La plantilla de chat incluye etiquetas think para el modo de razonamiento, con la apertura de la etiqueta en el prompt de generacion y el procesado del contenido posterior al cierre en los turnos del asistente.

## Capacidades

- Generacion de texto conversacional con soporte multi-turno.
- Razonamiento especializado en ciberseguridad: analisis de amenazas, inteligencia de ciberamenazas (CTI), evaluacion de vulnerabilidades y razonamiento estrategico.
- Manejo preciso de identificadores de seguridad: CVE, CWE, TTPs y clasificaciones APT.
- Seguridad en la nube: verificacion y generacion de configuraciones en JSON, Terraform, XML y otros formatos.
- Modo de razonamiento con etiquetas think, con separacion del razonamiento interno y la respuesta final.
- Ventana de contexto larga de 131.072 tokens para analisis de documentos extensos.
- Capacidad de rechazo ante consultas dañinas (malware, ransomware) y fuera del dominio de ciberseguridad, segun el system prompt por defecto.
- Soporte de cuantizacion IQ4_NL para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o multimodalidad: no disponibles.

## Casos de uso

- Analisis de inteligencia de ciberamenazas (CTI): el modelo puede correlacionar indicadores, identificar CVE, CWE y TTPs con precision y generar informes estructurados. Su entrenamiento especifico en CTI y su ventana de 128K permiten procesar informes extensos de amenazas en una sola pasada.
- Revision de configuraciones de seguridad en la nube: verificacion de ficheros Terraform, JSON o XML para detectar malas practicas, con citas a documentacion del proveedor, aprovechando la especializacion declarada del modelo en este dominio.
- Asistente de triaje SOC: gestion de conversaciones multi-turno para clasificar alertas, enriquecerlas con contexto de amenazas y proponer pasos de respuesta, desplegado localmente con Ollama o llama.cpp para evitar enviar datos sensibles a la nube.
- Generacion de reglas y firmas de deteccion: redaccion de reglas Sigma, YARA o consultas de deteccion a partir de descripciones de amenazas, con el modelo actuando como asistente de ingenieria de deteccion.
- Formacion y evaluacion de analistas: simulacion de escenarios de respuesta a incidentes con razonamiento paso a paso visible mediante etiquetas think, util para entrenar a personal de seguridad.
- Analisis de vulnerabilidades y priorizacion: evaluacion de informes de escaneo y priorizacion de parches segun criticidad, explotabilidad y contexto, con soporte para contextos largos de informes completos.
- Despliegue en entornos air-gapped: al ser un GGUF cuantizado de 5,1 GB ejecutable en llama.cpp, puede correr en estaciones de trabajo sin conexion, requisito habitual en equipos de seguridad.

## Benchmarks y rendimiento

Resultados del modelo base (pre-cuantizacion), copiados de la model card de fdtn-ai/Foundation-Sec-8B-Reasoning:

| Benchmark | Foundation-Sec-8B-Reasoning | Llama 3.1 8B | GPT-5-Nano |
|---|---|---|---|
| CTI-MCQA | 0.691 | 0.607 | 0.688 |
| CTI-RCM | 0.753 | 0.531 | 0.672 |
| CTI-VSP | 0.856 | 0.811 | 0.822 |
| CTI-Reasoning | 0.411 | 0.335 | 0.431 |

No se han publicado resultados de benchmarks especificos para la version cuantizada IQ4_NL en la informacion disponible. Los valores anteriores corresponden al modelo base sin cuantizar y sirven como referencia; la cuantizacion IQ4_NL con proteccion Q8_0 en embedding y salida busca minimizar la degradacion, pero no se aportan mediciones de la perdida real.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,1 GB para el archivo IQ4_NL, mas overhead de contexto KV; con contexto completo de 128K la memoria KV puede requerir varios GB adicionales segun la configuracion de llama.cpp.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para contexto moderado (RTX 3060 12GB, RTX 4070, RTX 4090); A100 y H100 para mayor throughput y contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM con cuantizacion IQ4_NL y contexto reducido; para contexto de 128K se recomienda 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Foundation-Sec-8B-Reasoning-i1-GGUF | 8,03B | 131.072 | Ciberseguridad y razonamiento | other | GGUF en Hugging Face |
| Llama 3.1 8B | 8B | 131.072 | Generalista | Llama 3.1 Community | Pesos originales y multiples cuantizaciones |
| GPT-5-Nano | No disponible | No disponible | Generalista propietario | Propietaria | API |

En los benchmarks CTI de la model card, Foundation-Sec-8B-Reasoning supera a Llama 3.1 8B en las cuatro metricas (CTI-MCQA 0.691 frente a 0.607; CTI-RCM 0.753 frente a 0.531; CTI-VSP 0.856 frente a 0.811; CTI-Reasoning 0.411 frente a 0.335) y se situa cerca de GPT-5-Nano, superandolo en CTI-RCM y CTI-VSP y quedando por debajo en CTI-MCQA y CTI-Reasoning.

## Limitaciones y advertencias

- El modelo esta entrenado y orientado exclusivamente al ingles; no se declara soporte de otros idiomas.
- La licencia es "other": no se especifican en la informacion disponible los terminos exactos de uso comercial, por lo que es imprescindible revisar la licencia del modelo base fdtn-ai/Foundation-Sec-8B-Reasoning antes de un despliegue en produccion.
- Riesgo de alucinacion en identificadores de seguridad (CVE, CWE, TTPs): el system prompt insiste en su verificacion, lo que indica que el modelo puede generar identificadores incorrectos; se recomienda validacion automatica contra fuentes oficiales.
- El system prompt por defecto restringe el modelo a ciberseguridad y le instruye a rechazar consultas fuera de dominio; para otros usos habria que sustituirlo.
- Al ser una cuantizacion IQ4_NL, puede existir una perdida de calidad respecto al modelo base en tareas de razonamiento complejo; no se han publicado mediciones de esta degradacion.
- La cuantizacion con contexto completo de 131.072 tokens exige memoria KV considerable, lo que puede limitar el despliegue en GPU de consumo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de soporte.
- El modelo base se publico en noviembre de 2025; la informacion sobre su entrenamiento y datos es limitada en la model card de la cuantizacion.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Foundation-Sec-8B-Reasoning-i1-GGUF
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning
- Lineaje ascendente: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
