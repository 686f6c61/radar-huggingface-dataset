# ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF

## Resumen
Repositorio de cuantizaciones GGUF del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicado por ggufvault bajo la edición "i1-GGUF" (cuantización con matriz de importancia o iMatrix). Incluye los perfiles IQ4_NL, IQ4_XS e IQ3_M, generados con llama.cpp y listos para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin reentrenamiento adicional. Con 1,17 mil millones de parámetros y una ventana de contexto declarada de hasta 128.000 tokens, está orientado a despliegue local en hardware con recursos limitados ("edge") y a flujos conversacionales con soporte de tool calling.

La relevancia de esta publicación reside en que el modelo base rinde por encima de otros modelos de su mismo rango de tamaño en tareas de razonamiento e instrucción (por ejemplo, 44,35 en MMLU-Pro frente a 42,91 de Qwen3-1.7B), y estas cuantizaciones permiten ejecutarlo en entornos donde el formato float16 (unos 2,3 GB solo de pesos) resultaría excesivo. El autor protege tensores de salida y embedding con Q8_0 y emplea un corpus de calibración mixto y multilingüe para preservar la calidad tras la cuantización.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal decodificador, familia LFM2/Liquid) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | 128.000 tokens (125K en la descripción) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil iMatrix con protección Q8_0 en salida/embedding) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado) |

Otros metadatos: el repositorio pesa 2,0 GB, la plantilla de chat es ChatML (estilo Qwen, lista para modo "thinking" con Jinja2) y las etiquetas del Hub indican compatibilidad con endpoints y with ollama/lmstudio.

## Arquitectura y entrenamiento
El modelo base es LiquidAI/LFM2.5-1.2B-Instruct, derivado de LiquidAI/LFM2.5-1.2B-Base y clasificado en el Hub como Lfm2ForCausalLM. Se trata, por tanto, de un modelo de la familia LFM2 de LiquidAI, un transformer causal decodificador de 1,17B parámetros. No se aporta en la información disponible detalle sobre el número de capas, dimensiones internas, tipo de atención, ni la composición exacta del dataset de preentrenamiento o si hubo RLHF/DPO; tampoco se documenta ninguna innovación técnica específica de atención (como decodificación especulativa o atención lineal) para esta versión.

Respecto al entrenamiento, el dato relevante aquí es el correspondiente a la cuantización, no al modelo base: ggufvault genera los GGUF con una matriz de importancia calibrada sobre un corpus triple denominado `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo de esta mezcla es cubrir chat multi-turno, llamadas a funciones, razonamiento matemático (chain-of-thought) y código, de forma que la pérdida de calidad al comprimir a 3–4 bits afecte lo menos posible a esas capacidades.

## Capacidades
- Generación de texto conversacional e instrucciones multi-turno, con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Razonamiento de cadena de pensamiento ("thinking mode" en la plantilla: variable `preserve_thinking` / `keep_past_thinking`), lo cual sugiere capacidad para modo think aunque la información no describe la etiqueta exacta.
- Tool calling y function calling, con un formato de prompt `# Tools <tools>...</tools>` y respuestas `<tool_call>{...}</tool_call>` documentado en la model card.
- Razonamiento matemático (el corpus de calibración incluye GSM8K y hay evaluación en AIME25).
- Generación y comprensión de código (el corpus incluye `python_code_instructions_18k_alpaca`).
- Capacidad multilingüe: ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español).
- Ejecución local en runtimes GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Contexto largo de hasta 128.000 tokens para conversaciones o documentos extensos.

## Casos de uso
- Asistente conversacional local en escritorio o portátil: su rango de 1,17B y los perfiles IQ4 permiten ejecutarlo de forma privada en una CPU con suficiente RAM o en una GPU consumer, manteniendo el contexto de hasta 128.000 tokens para diálogos largos.
- Agente con herramientas en entornos de desarrollo: el formato documentado de `<tool_call>` y `<tools>` permite integrar el modelo como planificador de llamadas a APIs en pipelines internos donde no se pueda enviar datos a la nube.
- Resumen y Q&A sobre documentación extensa: aprovechar los 128K de contexto para procesar contratos, informes o bases de código en una sola pasada usando llama.cpp con `--jinja` y la plantilla embebida.
- Componente de atención al cliente en español y otros idiomas: la lista de ocho idiomas y la plantilla ChatML encajan con bots multi-idioma alojados en infraestructura propia con Ollama.
- Generación de código y explicaciones en herramientas de productividad (LM Studio, Jan, Open WebUI): el modelo está cuantizado con un corpus que contiene código y CoT, lo que ayuda a preservar la calidad en tareas de programación.
- Clasificación y generación de texto en dispositivos con recursos limitados ("edge"): al ser GGUF con perfil de 3 y 4 bits, resulta viable en dispositivos con CPU de gama media y pocos gigabytes de RAM.
- Prototipado offline de agentes de varios pasos: sus resultados en IFEval/Multi-IF del modelo base (86,23 y 60,98) lo hacen útil para experimentar con seguimiento de instrucciones complejo sin coste de API.

## Benchmarks y rendimiento
Los únicos datos publicados son los del modelo base antes de cuantizar, copiados del repositorio de LiquidAI; no se han publicado mediciones específicas de estas cuantizaciones IQ.

| Modelo | GPQA | MMLU-Pro | IFEval | IFBench | Multi-IF | AIME25 | BFCLv3 |
|---|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 9,33 | 46,30 |
| Granite 4.0-1B | 24,24 | 33,53 | 79,61 | 21,00 | 43,65 | 3,33 | 52,43 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 0,33 | 21,44 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 1,00 | 16,64 |

Estos valores corresponden al modelo sin cuantizar y no deben interpretarse como rendimiento de los GGUF IQ3_M/IQ4_XS/IQ4_NL.

## Requisitos de hardware
- VRAM estimada de inferencia: no se indica en la información; para referencia según el repo (2,0 GB en total para todos los archivos), los IQ4 pesan típicamente menos de 1 GB por archivo y IQ3_M aún menos, por lo que la inferencia cabe en menos de 2 GB de VRAM o RAM. Los pesos completos de 1,17B parámetros en float16 rondan los 2,3 GB.
- GPU recomendadas: no se enumera ninguna en la información; por tamaño, las cuantizaciones IQ deberían ejecutarse en GPU consumer con 4–8 GB de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090) y también en A100/H100 por compatibilidad, si bien el perfil apunta a hardware de bajo consumo.
- Caben en GPU consumer: sí, presumiblemente cualquier GPU con 4 GB o más de VRAM; el detalle exacto no está en la fuente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI son compatibles explícitamente; la plantilla Jinja2 embebida permite usar `--jinja`. No se menciona compatibilidad con vLLM ni TGI en la información disponible (el tag `endpoints_compatible` del Hub sugiere uso en endpoints gestionados, pero no hay detalle).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-1.2B-Instruct (estas cuantizaciones) | 1,17B | 128.000 tokens | other | GGUF en HF; base en LiquidAI/LFM2.5-1.2B-Instruct |
| Qwen3-1.7B (instruct) | 1,7B | no disponible en la fuente | no disponible | resultados citados como comparable de rendimiento |
| Granite 4.0-1B | 1B | no disponible en la fuente | no disponible | resultados citados como comparable |
| Llama 3.2 1B Instruct | 1B | no disponible en la fuente | no disponible | resultados citados como comparable |
| Gemma 3 1B IT | 1B | no disponible en la fuente | no disponible | resultados citados como comparable |

En rendimiento del modelo base, LFM2.5-1.2B-Instruct supera a los cuatro comparables en MMLU-Pro, GPQA, IFEval, IFBench, Multi-IF y AIME25, mientras que Granite 4.0-1B obtiene mejor puntuación en BFCLv3 (52,43 frente a 49,12) y Qwen3-1.7B le sigue de cerca. No se han publicado tablas comparativas específicas de los archivos cuantizados frente a otras cuantizaciones del mismo modelo.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos en la información; como modelo base multilingüe de 1,17B, es esperable un sesgo lingüístico hacia el inglés, pero la fuente no lo confirma.
- Riesgo de alucinación: no se cuantifica; en modelos pequeños de 1B el riesgo es alto en tareas de conocimiento factual (GPQA 38,89 y MMLU-Pro 44,35 no son puntuaciones altas en términos absolutos).
- Limitaciones de contexto o idioma: el contexto máximo de la arquitectura es 128.000 tokens, pero no se indica si la cuantización IQ mantiene la misma ventana efectiva; los ocho idiomas están declarados, aunque no se da ningún desglose de calidad por idioma.
- Restricciones de licencia para uso comercial: la licencia es "other" y no se ha incluido en la información el texto de esa licencia; es imprescindible revisar la licencia del modelo base LiquidAI/LFM2.5-1.2B-Instruct antes de usarlo comercialmente.
- Caveat de cuantización: el autor recomienda cuantizaciones estáticas estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en un repositorio separado; los IQ4_* e IQ3_M pueden degradar sensiblemente tareas de razonamiento y tool calling en comparación con el modelo original.
- Formato de tool calling: el prompt documentado requiere construir la sección `# Tools <tools>...</tools>` y parsear `<tool_call>`; el soporte puede variar entre runtimes (Ollama, LM Studio) si no aplican la plantilla Jinja correctamente.
- Advertencia técnica de la fuente: los "thinking mode" y etiquetas think dependen de la plantilla; no está documentado el comportamiento fuera de ChatML.
- En la model card el chip de contexto indica 125K y la tabla de overview 128.000; esta discrepancia conviene verificarla contra la longitud real configurada en el runtime.

## Enlaces
- Repositorio GGUF (este): https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF
- Autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Base base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Cuantizaciones K-quant estándar: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
