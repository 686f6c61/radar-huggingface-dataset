# internlm/Sage-NCP-Preview-9B-Agent

## Resumen

Sage-NCP-Preview-9B-Agent es un modelo de lenguaje denso de 8.900 millones de parámetros desarrollado por InternLM (organización asociada a Shanghai AI Laboratory), especializado en razonamiento y uso de herramientas en flujos agénticos de múltiples pasos. Su rasgo diferencial es la incorporación del objetivo **Next Concept Prediction (NCP)** junto a la predicción clásica de siguiente token: el modelo aprende a predecir una representación conceptual de bloques de cuatro tokens, lo que reduce el coste computacional de las capas intermedias y acelera la decodificación.

El checkpoint Agent se obtiene mediante ajuste supervisado (SFT) sobre trayectorias de razonamiento y uso de herramientas, partiendo de Sage-NCP-Preview-9B-Base-Agentic, sin fase de aprendizaje por refuerzo. Mantiene una ventana de contexto de 262.144 tokens con codificación posicional YaRN (escalado 32× desde 8.192) y pesos en BF16.

Es relevante ahora porque combina una ventana de contexto muy larga con una arquitectura híbrida (Gated DeltaNet + Multi-head Latent Attention) que, según las mediciones del autor sobre el modelo Base, decodifica 2,60× más rápido que Qwen3.5-9B-Base en cargas de 192K tokens de entrada, lo que lo sitúa como candidato para despliegues agénticos de contexto extenso en una sola GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida token-encoder / concept-predictor / token-decoder (`SageNCPForCausalLM`); Gated DeltaNet + Multi-head Latent Attention (MLA) |
| Parámetros totales | 8,90B (8.896.602.394 pesos en el Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); requiere `custom_code` y `trust_remote_code` |
| Dimensiones ocultas / feed-forward | 4.096 / 12.288 |
| Codificación posicional | YaRN, escalado 32× desde 8.192 tokens |
| Filas de embedding de tokens | 248.320 |
| Tamaño del repositorio | 17,8 GB |

## Arquitectura y entrenamiento

Sage combina predicción de siguiente token con Next Concept Prediction. Un codificador de tokens (8 capas) procesa cada token; un predictor de conceptos (16 capas) opera sobre estados agrupados de cuatro en cuatro tokens y estima la representación del siguiente bloque de cuatro; un decodificador de tokens (8 capas) genera esos cuatro tokens uno a uno usando las predicciones conceptuales alineadas causalmente. Cada bloque de cuatro capas consta de tres capas Gated DeltaNet seguidas de una capa MLA, con conexiones residuales aprendidas que transportan información del codificador y del predictor al decodificador.

El predictor de conceptos emplea 32 codebooks de 128 vectores de 128 dimensiones cada uno; una cabeza independiente puntúa los vectores de cada codebook y calcula una suma ponderada, cuya concatenación produce un vector de concepto de 4.096 dimensiones. Para un prompt de 4.096 tokens, las 16 capas de concepto procesan 1.024 posiciones cada una, un 75 % menos que una capa a nivel de token, mientras codificador y decodificador siguen procesando todos los tokens. Gated DeltaNet usa 16 cabezas de query/key, 32 cabezas de value y 128 dimensiones por cabeza; MLA usa 24 cabezas con rango de query 1.536 y rango de key/value 512.

El entrenamiento de este checkpoint consiste en SFT sobre trayectorias de razonamiento y uso de herramientas multi-paso, sin RL, partiendo de Sage-NCP-Preview-9B-Base-Agentic. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset de SFT.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas agénticas.
- Uso de herramientas (tool calling / function calling) entrenado explícitamente mediante SFT sobre trayectorias de tool-use.
- Ejecución de agentes con historiales largos de herramientas: la ventana de 262.144 tokens cubre conversación, definiciones de herramientas, resultados y tokens generados.
- Razonamiento con etiquetas think (el checkpoint se describe como especializado en razonamiento y agentes).
- Capacidades de código y matemáticas heredadas del linaje Sage-NCP-Preview-9B (el checkpoint Instruct las cubre de forma explícita; en Agent el foco es agéntico).
- Multilingüe limitado a inglés y chino.
- Decodificación acelerada por la arquitectura NCP (predicción a nivel de concepto de bloques de cuatro tokens).

## Casos de uso

- Agentes de automatización de tareas con muchas llamadas a herramientas: el modelo puede mantener en contexto definiciones de decenas de herramientas, resultados intermedios y el historial completo de la tarea gracias a los 262.144 tokens, sin truncar el estado del agente.
- Asistentes de código en pipelines de CI/CD: con tool calling entrenado por SFT, puede invocar linters, ejecutar tests y leer salidas de error dentro de un bucle de corrección de varios pasos.
- Búsqueda y síntesis documental de contexto largo: analizar repositorios, contratos o informes extensos en una sola pasada y responder con citas, aprovechando la ventana de 256K.
- Atención al cliente multi-turno con acceso a sistemas: el modelo puede consultar APIs de pedidos o tickets mediante function calling y conservar el historial de la conversación y de las llamadas previas.
- Orquestación de agentes sobre datos estructurados: generar y ejecutar consultas, interpretar resultados y encadenar pasos de análisis con verificación intermedia.
- Evaluación de agentes en investigación: punto de partida para estudiar el efecto del objetivo NCP en tareas de tool-use y razonamiento de largo horizonte, con pesos abiertos y licencia permisiva.
- Despliegue en una sola GPU para servicios de contexto extenso: según las mediciones del modelo Base en H200, 16 peticiones concurrentes de 192K tokens con 42,8 GiB de memoria pico y 2,60× el throughput de Qwen3.5-9B-Base.

## Benchmarks y rendimiento

La model card indica que Sage-NCP-Preview-9B-Agent se evalúa en ocho benchmarks de agentes, uso de herramientas, código y búsqueda frente a Qwen3.5-9B, Ministral-3-8B-Reasoning-2512, Granite4.2-8B y Gemma 4 12B IT, pero los valores numéricos de la tabla no están incluidos en la información disponible.

| Dato | Valor |
|---|---|
| Benchmarks numéricos (MMLU, HumanEval, GSM8K, etc.) | No disponible en la información proporcionada |
| Throughput de decodificación (modelo Base, H200) | 2,60× respecto a Qwen3.5-9B-Base a 16 peticiones concurrentes con 192K tokens de entrada |
| Memoria GPU pico (modelo Base, H200) | 42,8 GiB |

## Requisitos de hardware

- Pesos en BF16: 8,90B parámetros ≈ 17,8 GB solo de pesos; el repositorio ocupa 17,8 GB.
- El ejemplo oficial de LMDeploy ejecuta el checkpoint Agent en BF16 sobre una única NVIDIA H200.
- Memoria pico medida en el modelo Base con 16 peticiones concurrentes de 192K tokens: 42,8 GiB en H200.
- En GPUs de consumo (RTX 4090 de 24 GB) los pesos BF16 caben ajustadamente, pero la ventana completa de 262.144 tokens con caché KV no es viable; sería necesario cuantizar (no se publican checkpoints cuantizados) y reducir el contexto.
- Opciones de despliegue: LMDeploy (ejemplo oficial en la model card), transformers con `trust_remote_code` (requiere `custom_code`). No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput para el checkpoint Agent: no disponibles; dependen de longitud de entrada, tamaño de lote y configuración de servicio según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sage-NCP-Preview-9B-Agent | 8,90B denso | 262.144 | Apache 2.0 | Hugging Face (custom_code) | Objetivo NCP, SFT agéntico sin RL |
| Qwen3.5-9B | 9B (clase) | No disponible | No disponible | Hugging Face | Referencia de comparación del autor; 2,60× más lento que Sage Base en decodificación a 192K |
| Ministral-3-8B-Reasoning-2512 | 8B (clase) | No disponible | No disponible | Hugging Face | Comparado en benchmarks de razonamiento/agentes |
| Granite4.2-8B | 8B (clase) | No disponible | No disponible | Hugging Face | Comparado en benchmarks de agentes y tool-use |
| Gemma 4 12B IT | 12B (clase) | No disponible | No disponible | Hugging Face | Comparado en benchmarks de agentes y tool-use |

Los resultados cuantitativos de la comparativa no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de rendimiento en castellano.
- El checkpoint se entrenó únicamente con SFT, sin RL; puede mostrar menor robustez en tareas que requieran optimización por recompensa.
- Riesgo de alucinación en tool calling: el modelo puede inventar nombres de herramientas o argumentos si el esquema no está bien especificado en el prompt.
- La ventana de 262.144 tokens incluye conversación, definiciones de herramientas, resultados y tokens generados; hay que reservar espacio para la siguiente respuesta al reproducir historiales largos de herramientas.
- Requiere `trust_remote_code` y código personalizado (`SageNCPForCausalLM`), lo que implica revisar el código remoto antes de ejecutarlo en producción.
- No se publican checkpoints cuantizados; el despliegue en GPUs de consumo con contexto completo no es viable en BF16.
- Licencia Apache 2.0: uso comercial permitido con atribución y aviso de cambios; sin restricciones adicionales conocidas.
- Los datos de rendimiento del checkpoint Agent no están publicados; las cifras de throughput citadas corresponden al modelo Base.
- El nombre "Preview" indica que la familia es preliminar y puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Agent
- Base: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base
- Base-Long: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Long
- Base-Agentic: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Base-Agentic
- Instruct: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Instruct
- Blender: https://huggingface.co/internlm/Sage-NCP-Preview-9B-Blender
- Colección de checkpoints: https://huggingface.co/collections/internlm/sage-ncp-preview-9b-6b2b82c737ef6b5d09c34811
- Paper (arXiv referenciado en los tags): https://arxiv.org/abs/2609.10715
- Qwen3.5-9B (comparativa): https://huggingface.co/Qwen/Qwen3.5-9B
- Ministral-3-8B-Reasoning-2512 (comparativa): https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
