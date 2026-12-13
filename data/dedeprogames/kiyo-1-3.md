# DedeProGames/Kiyo-1.3

## Resumen

Kiyo-1.3 es un modelo de lenguaje conversacional de 229,7 millones de parámetros desarrollado por DedeProGames, orientado a asistentes locales pequeños y agentes que necesitan seguir instrucciones, emitir llamadas a herramientas válidas y dar respuestas breves y limpias. Se obtiene exclusivamente mediante post-entrenamiento sobre el modelo base Kiyo-230M-Preview (81.500 pasos, 42,7B tokens de preentrenamiento casi íntegramente en inglés), e incorpora un pipeline de SFT, DPO y una etapa anti-repetición basada en unlikelihood. No hay destilación de un modelo profesor ni datos de benchmarks en el entrenamiento.

La arquitectura es un decoder estilo Llama de 32 capas, hidden size 768, 12 cabezas de atención con 4 KV heads (GQA), MLP SwiGLU de 1.920 y embeddings de entrada/salida atados. Soporta una ventana de contexto de 8.192 tokens, aunque las filas de post-entrenamiento se limitaron a 2.048 tokens. El tokenizador parte del vocabulario de SmolLM2 (49.152) y añade 6 tokens específicos para herramientas.

Su relevancia radica en el segmento de modelos sub-250M con soporte nativo de tool calling vía plantilla ChatML y JSON estilo Hermes, además de un comportamiento multilingüe (inglés, portugués, español, francés, italiano y alemán) y una licencia Apache-2.0 permisiva. Es un lanzamiento de investigación con solo 2 descargas y 0 likes en el momento de la consulta, lo que conviene tener en cuenta al evaluar su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 32 capas, hidden size 768, 12 cabezas de atención con 4 KV heads (GQA), head dim 64, MLP SwiGLU (1.920), RMSNorm, RoPE theta = 100.000 |
| Parametros totales | 229.694.208 (229,7M), embeddings de entrada/salida atados |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (filas de post-entrenamiento a 2.048 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos en bfloat16, con float16 y float32 funcionales |
| Idiomas soportados | Ingles (principal), portugues, espanol, frances, italiano, aleman (17% de los datos de post-entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Kiyo-1.3 es un transformer decoder denso de estilo Llama con atención por grupos de consultas (GQA): 12 cabezas de atención y solo 4 KV heads, lo que reduce el coste de memoria de la caché KV durante la inferencia. Emplea RMSNorm, activación SwiGLU en el MLP y RoPE con theta de 100.000. El checkpoint final se construye en tres fases: un SFT grande sobre 1,40M de conversaciones públicas, un entrenamiento de preferencias (DPO) sobre 20.000 pares públicos y una etapa corta anti-repetición basada en unlikelihood, generada a partir de las propias respuestas en bucle del modelo. Todo el entrenamiento usa datos públicos y datos generados por el propio autor, sin destilación de un modelo profesor.

El tokenizador parte del vocabulario de SmolLM2 (49.152 tokens) y añade seis tokens de herramientas (`<tools>`, `<tool_call>`, `<tool_response>` y sus cierres), hasta 49.160. La plantilla de chat es ChatML, con las herramientas declaradas como esquemas JSON en el turno de sistema y las llamadas emitidas como `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`. El modelo base se preentrenó con 42,7B tokens casi exclusivamente en inglés, lo que condiciona el conocimiento factual y la fluidez fuera del inglés.

## Capacidades

- Generación de texto y conversación multi-turno con formato ChatML.
- Seguimiento de instrucciones: IFEval 44,2 y LiveBench IF 43,2 según la model card.
- Llamada a herramientas (tool calling) estilo Hermes con JSON válido a través de la plantilla de chat estándar.
- Capacidad de declinar la llamada a una herramienta cuando ninguna encaja con la petición.
- Razonamiento de varios pasos orientado a agentes pequeños.
- Multilingüe: responde en el idioma del usuario el 98% de las veces en inglés, portugués, español, francés, italiano y alemán (calidad máxima en inglés).
- Estabilidad conversacional: 0% de respuestas en bucle y 90% de respuestas que terminan por sí solas sobre 300 prompts reales de WildChat no vistos en entrenamiento.
- No dispone de visión, audio ni modo de razonamiento extendido (etiquetas think) según la información disponible.

## Casos de uso

- Asistentes locales en dispositivos de gama baja: con 229,7M de parámetros y pesos en bfloat16 (aproximadamente 0,46 GB), el modelo cabe en CPU y en GPUs integradas, lo que permite desplegar un asistente conversacional sin conexión en portátiles o Raspberry Pi.
- Automatización de atención al cliente con herramientas: el soporte de tool calling vía ChatML permite conectar el modelo a APIs de consulta de pedidos o estado de cuenta, emitiendo JSON estructurado y declinando la llamada cuando la consulta no encaja.
- Agentes de automatización de tareas domésticas o de escritorio: su capacidad de multi-step reasoning y de emitir llamadas a funciones lo hace adecuado para orquestar acciones encadenadas (leer un archivo, consultar una API, responder) en pipelines ligeros.
- Clasificación y enrutamiento de intenciones en inglés y lenguas romances: el modelo responde en el idioma del usuario el 98% de las veces, lo que facilita usarlo como primer eslabón de un sistema de triaje multilingüe.
- Generación de respuestas cortas en chatbots de soporte: la etapa anti-repetición y la métrica de 0% de bucles en WildChat lo hacen apto para turnos conversacionales donde importa que la respuesta termine y no se repita.
- Prototipado e investigación en post-entrenamiento: al ser un lanzamiento de investigación con licencia Apache-2.0 y pipeline SFT → DPO → unlikelihood documentado, sirve como base reproducible para experimentar con alineación en modelos pequeños.
- Extracción de datos estructurados desde texto: el formato de llamada a herramientas con JSON permite usarlo para convertir texto libre en objetos JSON validables en flujos de ingesta.

## Benchmarks y rendimiento

Datos publicados en la model card (comparación con Kiyo-230M-Instruct y otros modelos pequeños):

| Benchmark | Kiyo-1.3 | Kiyo-230M-Instruct | SmolLM2-135M | BananaMind-2-Pro | Boris-2 | Supra2-100M |
|---|---|---|---|---|---|---|
| IFEval | 44,2 | 17,2 | inferior a Kiyo-1.3 | inferior a Kiyo-1.3 | inferior a Kiyo-1.3 | inferior a Kiyo-1.3 |
| LiveBench IF | 43,2 | 17,6 | inferior a Kiyo-1.3 | inferior a Kiyo-1.3 | inferior a Kiyo-1.3 | inferior a Kiyo-1.3 |
| BFCL (APIs sintéticas) | Mayor número de llamadas correctas de la comparación | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado cifras numéricas de los modelos comparados ni resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,46 GB en bfloat16 para los pesos; en float32, alrededor de 0,92 GB. La caché KV para 8.192 tokens con 4 KV heads y head dim 64 es reducida (del orden de decenas de MB por secuencia), aunque no se ha publicado una cifra exacta.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funciona en RTX 4090, A100 y H100 sin aprovechar su capacidad, y es más razonable en GPUs de gama de entrada o en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU y CPU.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (según los tags del repo) y endpoints compatibles. No se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tool calling | Disponibilidad |
|---|---|---|---|---|---|
| Kiyo-1.3 | 229,7M | 8.192 | Apache-2.0 | Si (Hermes/ChatML) | Hugging Face |
| Kiyo-230M-Instruct | 229,7M (aproximado) | No disponible | No disponible | No disponible | Hugging Face |
| SmolLM2-135M | 135M | No disponible en esta ficha | No disponible | No disponible | Hugging Face |
| BananaMind-2-Pro | No disponible | No disponible | No disponible | No disponible | No disponible |
| Boris-2 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Supra2-100M | 100M (aproximado) | No disponible | No disponible | No disponible | No disponible |

La model card sitúa a Kiyo-1.3 por delante de SmolLM2-135M, BananaMind-2-Pro, Boris-2 y Supra2-100M en IFEval y LiveBench IF, pero no aporta cifras numéricas de esos modelos ni detalles de contexto o licencia.

## Limitaciones y advertencias

- Base de preentrenamiento pequeña (42,7B tokens) y casi exclusivamente en inglés: el conocimiento factual y la fluidez fuera del inglés son limitados.
- Riesgo de alucinación elevado por el tamaño reducido del modelo y la ausencia de datos de entrenamiento verificados.
- Calidad multilingüe desigual: aunque responde en el idioma del usuario el 98% de las veces, la calidad es claramente superior en inglés.
- Ventana de contexto efectiva limitada: aunque soporta 8.192 tokens, el post-entrenamiento se hizo con filas de 2.048 tokens, por lo que el rendimiento en contextos largos puede degradarse.
- Es un lanzamiento de investigación con muy poca tracción (2 descargas, 0 likes en la consulta), sin validación externa ni comunidad establecida.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el comportamiento en el dominio de producción antes de desplegarlo.
- No se han publicado evaluaciones de sesgo ni de seguridad; no se recomienda su uso en aplicaciones sensibles sin filtros adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DedeProGames/Kiyo-1.3
- Modelo base: https://huggingface.co/DedeProGames/Kiyo-230M-Preview
- Versión anterior (Kiyo-230M-Instruct): https://huggingface.co/DedeProGames/Kiyo-230M-Instruct
- Perfil del autor: https://huggingface.co/DedeProGames
