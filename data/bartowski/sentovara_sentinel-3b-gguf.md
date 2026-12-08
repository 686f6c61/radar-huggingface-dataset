# bartowski/Sentovara_Sentinel-3B-GGUF

## Resumen

Sentovara Sentinel-3B es un modelo de chat de 3.075 millones de parámetros (3B) afinado específicamente para function calling y uso de herramientas. Lo desarrolla Sentovara a partir de SmolLM3-3B, y esta ficha cubre la versión cuantizada publicada por bartowski en formato GGUF con llama.cpp. El objetivo declarado del modelo es llamar a una herramienta cuando encaja con la petición y abstenerse cuando ninguna lo hace, un comportamiento crítico en pipelines de agentes donde una llamada espuria rompe el flujo.

La relevancia práctica está en su tamaño: con 3B de parámetros y cuantizaciones que van desde 1,87 GB (Q4_K_S) hasta 6,16 GB (bf16), se puede desplegar en GPU de consumo e incluso en CPU con llama.cpp. Para equipos que necesitan un router de herramientas o un agente ligero, esto evita depender de APIs externas y reduce costes de inferencia.

La model card reporta un 82,1 % de accuracy en el benchmark BFCL v4 non-live (repetición de la ejecución), aunque con una caída notable en la variante live (62,84 %) y en multi-turno (4,75 %). Estos datos son autodeclarados por el autor y no verificados de forma independiente, algo que conviene tener presente al evaluar su idoneidad en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM3-3B) |
| Parámetros totales | 3.075.098.624 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_1, IQ4_NL, Q4_K_S |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decoder-only de 3B parámetros, y se afina para function calling. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí lista las fuentes: Salesforce/xlam-function-calling-60k, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2, todos ellos datasets públicos orientados a tool use y function calling. No se especifica si hubo RLHF o DPO.

El prompt format incluye metadatos de fecha de corte de conocimiento (junio de 2025) y un modo de razonamiento activable mediante la directiva `/think`. Las herramientas se declaran dentro de etiquetas XML `tools` y las llamadas se emiten en un objeto JSON dentro de etiquetas `tool_call`. La cuantización de bartowski usa llama.cpp release b13019 e incorpora una matriz imatrix (importancia) para preservar los pesos más sensibles durante la compresión. No utiliza decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Function calling y tool use: emite llamadas en JSON estructurado dentro de etiquetas `tool_call`, con soporte para múltiples funciones declaradas en el prompt.
- Abstención selectiva: el modelo está entrenado para no llamar a ninguna herramienta cuando ninguna encaja con la petición, un comportamiento diferencial frente a fine-tunes que fuerzan siempre una llamada.
- Modo de razonamiento activable mediante la directiva `/think` (etiquetas think).
- Integración con endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según la model card.
- No soporta visión, audio ni otras modalidades; la entrada es solo texto.

## Casos de uso

- Router de herramientas en agentes: el modelo decide qué función invocar (o ninguna) a partir de la petición del usuario y un catálogo de herramientas declarado en el system prompt. Su entrenamiento específico en abstención lo hace adecuado como primera capa de enrutamiento antes de un modelo mayor.
- Asistente de atención al cliente con backend de APIs: gestiona conversaciones multi-turno y traduce la intención del usuario en llamadas a funciones como consulta de pedidos o gestión de tickets, con la ventaja de correr en local sin coste por token.
- Automatización de tareas en CLI o escritorio: al ser un GGUF de ~2 GB en Q4_K_M, se puede embeber en herramientas de línea de comandos o aplicaciones de escritorio que necesiten invocar funciones del sistema operativo.
- Extracción estructurada de datos: usar el modelo para convertir texto libre en objetos JSON con un esquema declarado como herramienta, útil en pipelines de ingesta donde se requiere salida estructurada.
- Prototipado rápido de agentes en local: desarrolladores que quieran iterar sobre lógica de tool calling sin depender de APIs de pago pueden desplegarlo con Ollama o llama.cpp en un portátil.
- Enrutamiento en sistemas multi-agente: como clasificador ligero que decide a qué agente especializado derivar una consulta, aprovechando su bajo coste de inferencia y su capacidad de abstención.
- Evaluación de pipelines de function calling: sirve como baseline pequeño para comparar el rendimiento de modelos mayores en tareas de tool use dentro de un mismo framework de evaluación (BFCL).

## Benchmarks y rendimiento

Resultados autodeclarados por el autor (no verificados de forma independiente) sobre BFCL v4 con bfcl-eval 2026.3.23:

| Benchmark | Métrica | Valor |
|---|---|---|
| BFCL v4 (non-live) | Accuracy overall (repetición de ejecución) | 82,1 % |
| BFCL v4 (live) | Accuracy overall | 62,84 % |
| BFCL v4 (multi-turn) | Accuracy overall (repetición de ejecución) | 4,75 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2 GB en Q4_K_M (2,00 GB de fichero), ~3,3 GB en Q8_0, ~6,2 GB en bf16. El contexto adicional consume VRAM extra según la longitud de la ventana.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 y H100 lo ejecutan sin problema. También viable en CPU.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones, incluidas tarjetas de gama baja con 4-6 GB.
- Opciones de despliegue: llama.cpp (versión usada para cuantizar: b13019), Ollama, LM Studio y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Function calling | Licencia | Formato |
|---|---|---|---|---|---|
| Sentovara Sentinel-3B (esta ficha) | 3B | no disponible | Especializado (BFCL non-live 82,1 %) | Apache 2.0 | GGUF, safetensors |
| SmolLM3-3B (base) | 3B | no disponible | Genérico, no especializado | Apache 2.0 | safetensors, GGUF |
| Modelos 3B de propósito general | ~3B | variable | Requiere prompting, sin fine-tune específico | variable | variable |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada. El principal diferencial frente a su base SmolLM3-3B es el afinado específico para tool use y abstención, con el coste de un rendimiento multi-turno muy bajo según los datos autodeclarados.

## Limitaciones y advertencias

- El rendimiento multi-turno es muy bajo (4,75 % en BFCL v4 multi-turn), lo que limita su uso en conversaciones con varias rondas de llamadas a herramientas encadenadas.
- La diferencia entre non-live (82,1 %) y live (62,84 %) sugiere cierta sensibilidad a la distribución de las peticiones; conviene validar con datos propios antes de producción.
- Los benchmarks son autodeclarados y no verificados de forma independiente (`verified: false`).
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo de alucinación inherente a modelos de 3B: puede inventar nombres de funciones o argumentos no declarados en el catálogo de herramientas.
- La longitud de contexto no está especificada en la model card; no se debe asumir una ventana grande para prompts con muchas definiciones de herramientas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de SmolLM3-3B conviene revisar las condiciones del modelo base.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es nula.
- No dispone de decodificación especulativa, lo que limita el throughput en comparación con configuraciones que sí la usan.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Sentovara_Sentinel-3B-GGUF
- Modelo base: https://huggingface.co/Sentovara/Sentinel-3B
- llama.cpp (release b13019): https://github.com/ggml-org/llama.cpp/releases/tag/b13019
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Berkeley Function-Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
- Dataset Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
