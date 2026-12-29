# magnitudedev/Muse-Glimmer-1.5-30B-Magnitude

## Resumen
Muse-Glimmer-1.5-30B-Magnitude es la cuantizacion en formatos GGUF propietarios Pure-Elastic (EQ1-EQ8) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por magnitudedev (Magnitude). El modelo base es un transformer causal denso de 29,6B parametros con 52 capas, atencion con ventana deslizante a razon 3:1 respecto a atencion global, GQA con ratio 16:1, ventana de contexto de mas de 1M tokens y vision nativa. Esta version cuantizada reduce el peso desde los 59,20 GB en BF16 hasta 7,00-13,95 GB (2,01-4,00 bpw) segun variante, e incorpora el proyector visual ViT-G/14 de Meta y compatibilidad con el drafter especulativo DFlash-2.

Su relevancia practica es que permite ejecutar un modelo multimodal de casi 30B con 1M de contexto en equipos de consumo, a costa de requerir el runtime Magnitude (los tensores EQ1-EQ8 no son cargables por llama.cpp estandar). El repo incluye tres variantes (EQ4, EQ3, EQ2) con fidelidad medida frente al BF16 mediante KL forward, KL de asistente, Top-1 y EAR.

Es una cuantizacion recien publicada (creada el 28 de diciembre de 2026) con traccion todavia baja en el Hub (62 descargas, 0 likes), por lo que la validacion independiente es escasa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (52 capas, atencion con ventana deslizante/global 3:1, GQA 16:1) con vision nativa (proyector ViT-G/14) |
| Parametros totales | 27.858.420.258 (metadatos Hub); el modelo base se describe como 29,6B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | mas de 1M tokens |
| Tipos de cuantizacion | Pure-Elastic EQ1-EQ8 (formatos GGUF propietarios de Magnitude, IDs ggml_type 10101-10108); variantes publicadas: EQ2 (2,01 bpw), EQ3 (3,00 bpw), EQ4 (4,00 bpw); proyector visual en INT4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf; repo de 69,7 GB) |

## Arquitectura y entrenamiento
El modelo base es un transformer causal denso de 52 capas con atencion hibrida: ventana deslizante y global en proporcion 3:1, con atencion grouped-query en proporcion 16:1 (GQA convencional de 16 cabezas por grupo seria incorrecto interpretar; la card indica exactamente 16:1). Incorpora vision nativa mediante un proyector ViT-G/14 de Meta empaquetado como mmproj-Muse-Glimmer-1.5-30B-INT4.gguf, lo que habilita la pipeline image-text-to-text. La ventana de contexto supera 1M de tokens.

La cuantizacion Magnitude Pure-Elastic aplica una escala elástica continua desde 2,01 hasta 4,00 bpw sobre las 418 matrices de pesos del modelo (embeddings, atencion Q/K/V/gate/O, FFN y LM head), sin recurrir a bloques de respaldo Q8_0 ni Q4_K. Usa rotacion de entrada universal RHT256 y un formato Dual-Bank estrictamente anidado. El modelo se convierte desde BF16 nativo. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO del modelo base. La card menciona compatibilidad con el borrador especulativo DFlash-2 de Meta y un parametro reasoning_effort (low, medium, high, xhigh) en el runtime.

## Capacidades
- Generacion de texto y conversacion multi-turno con contexto de mas de 1M tokens.
- Razonamiento con niveles configurables de esfuerzo (reasoning_effort: low, medium, high, xhigh; por defecto xhigh).
- Comprension de imagenes (entrada image-text-to-text) mediante proyector ViT-G/14 en INT4.
- Tareas de codigo y agenticas recomendadas en niveles de esfuerzo high o xhigh por la card.
- Decodificacion especulativa opcional con el drafter DFlash-2 de Meta.
- API local compatible con OpenAI y con Anthropic (puerto 10100 del runtime Magnitude), lo que facilita integrar tool calling y agentes a traves de esas interfaces.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling nativo: no documentado de forma explicita en la card.

## Casos de uso
- Asistente de codigo en entorno local de desarrollo: el modelo se sirve en magnitudedev local con reasoning_effort=high o xhigh y se conecta a clientes tipo Cline, OpenCode o Codex mediante la API compatible con OpenAI; es adecuado por su tamano (30B) y su fidelidad bf16 cercana con EQ4.
- Analisis de repositorios y documentos largos: la ventana de mas de 1M tokens permite pegar grandes bases de codigo o expedientes sin trocear; la variante EQ3 (10,45 GB) mantiene practicamente el comportamiento BF16 con menor huella.
- Procesamiento multimodal local de capturas y diagramas tecnicos: los frames y figuras entran por el proyector ViT-G/14 y el modelo genera descripciones o extrae informacion en entornos sin nube, utiles por privacidad en sanidad o banca.
- Despliegue en estaciones de trabajo sin GPU de centro de datos: EQ2 (7,00 GB) permite inferencia en una GPU de consumo con margen para KV cache, utilizando el modelo para tareas generales de productividad que no requieren precision maxima.
- Agentes de automatizacion de escritorio: el runtime local expone APIs OpenAI y Anthropic, lo que permite conectarlo a navegadores o entornos de automatizacion (Pi, Hermes, OpenClaw) para razonamiento de varios pasos sobre pantallas y texto.
- Servidor headless de inferencia en SSH o contenedor: la CLI y el runtime Magnitude se instalan en Linux y ejecutan un modelo de 30B multimodal con endpoint local, idoneo para equipos de investigacion que necesitan un servidor interno gratuito y controlado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar (MMLU, HumanEval, GSM8K). La card publica exclusivamente metricas de fidelidad de la cuantizacion frente al modelo BF16, que si se detallan:

| Variante | Tamano | bpw | KL forward | KL asistente | Top-1 | EAR |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 59,20 GB | 16,00 | 0 | 0 | 100% | 100% |
| EQ4 | 13,95 GB | 4,00 | 0,0310 | 0,0319 | 95,07% | 95,40% |
| EQ3 | 10,45 GB | 3,00 | 0,0664 | 0,0614 | 92,15% | 92,48% |
| EQ2 | 7,00 GB | 2,01 | no disponible | no disponible | no disponible | no disponible |

La metrica EAR no se define en la card; se reproduce tal cual aparece.

## Requisitos de hardware
- VRAM aproximada para inferencia: los pesos ocupan 7,00 GB (EQ2), 10,45 GB (EQ3) y 13,95 GB (EQ4), a los que hay que sumar el proyector visual INT4 y la KV cache, que crece linealmente con la longitud de contexto usada (1M tokens es exigente).
- GPU recomendadas: no hay recomendaciones explicitas en la card. Por tamano, la serie RTX 4090 (24 GB) puede cargar cualquiera de las tres variantes; GPU con 16 GB suelen cubrir EQ2 y EQ3; para contexto de 1M completo y EQ4 se recomienda 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB para EQ2/EQ3 y en 24 GB para EQ4.
- Opciones de despliegue: runtime Magnitude (Desktop, CLI o servidor), con API local compatible con OpenAI (puerto 10100) y con Anthropic; instalacion via curl o PowerShell y Docker. No es compatible con llama.cpp estandar.
- Latencia y throughput: no disponible; el runtime muestra una estimacion de tok/s segun el hardware, pero no hay cifras publicadas. El drafter DFlash-2 puede reducir latencia por decodificacion especulativa.
- Se puede combinar con el comando magnitude models pull para descargar el modelo desde la CLI.

## Comparativa con modelos similares
No hay datos de benchmarks publicados para la variante cuantizada que permitan una comparacion de rendimiento, y el runtime Magnitude es propietario. La comparativa siguiente se limita a parametros y disponibilidad.

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Despliegue |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Magnitude (este) | 29,6B denso | mas de 1M | EQ2-EQ4 (Pure-Elastic) | apache-2.0 | Solo Magnitude |
| Modelo base Meta Muse-Glimmer-1.5-30B | 29,6B denso | mas de 1M | BF16 nativo | igual que el base (apache-2.0 en el repo derivado) | Multiples runtimes |
| Modelos GGUF similares en llama.cpp | no disponible | no disponible | Q4_K_M, etc. | no disponible | llama.cpp, Ollama, vLLM parcial |
| Otros modelos multimodales 30B | no disponible | no disponible | no disponibles | no disponible | no disponible |

## Limitaciones y advertencias
- Los tensores EQ1-EQ8 utilizan IDs ggml_type 10101-10108 y no los carga llama.cpp estandar: la portabilidad esta ligada al runtime Magnitude, con el coste de dependencia de la plataforma.
- La cuantizacion pierde fidelidad respecto a BF16: EQ4 conserva aproximadamente 95% de Top-1 y EQ3 cerca de 92%; EQ2 no publica metricas y la card advierte de una caida en problemas dificiles.
- La ventana de 1M tokens exige una KV cache considerable, lo que reduce los margenes de VRAM frente a lo que solo ocuparian los pesos.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a modelos de lenguaje; no se han publicado evaluaciones externas.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponibles, por lo que no se garantiza un comportamiento multilingue solido fuera de los idiomas predominantes del entrenamiento del modelo base.
- Tool calling y agentes: la compatibilidad OpenAI/Anthropic hace la integracion transparente, pero no hay documentacion sobre la calidad del function calling en la card.
- Licencia apache-2.0 del repo derivado; conviene verificar la licencia del modelo base en su ficha antes de usos comerciales.
- Adopcion todavia baja en el Hub (62 descargas), sin validacion independiente de la calidad de las variantes; el proveedor recomienda niveles de esfuerzo high o xhigh para codigo y agentes.
- Repro multiples settings: la card recomienda temperature=1.0, top_p=0.95, top_k=64; desviarse puede afectar la calidad, especialmente en modo razonamiento con xhigh.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/magnitudedev/Muse-Glimmer-1.5-30B-Magnitude
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Web de Magnitude: https://magnitude.dev
- Descargas de Magnitude: https://magnitude.dev/download
- Documentacion: https://docs.magnitude.dev
- Instalacion solo CLI: https://docs.magnitude.dev/installation/cli-only
- Instalacion Docker: https://docs.magnitude.dev/installation/docker
- Repositorio GitHub: https://github.com/magnitudedev/magnitude
- Discord: https://discord.gg/EHt48pPWdC
- X/Twitter: https://x.com/usemagnitude
