# ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF

## Resumen

`ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF` es un repositorio de pesos cuantizados en formato GGUF (variante `IQ4_XS` con calibración iMatrix) del modelo `heretic-org/Qwen3-4B-Thinking-2507-heretic`, una variante "abliterated" o decensurada del `Qwen/Qwen3-4B-Thinking-2507` de Alibaba Qwen. El modelo original es un transformer causal de 4.022 millones de parámetros (Qwen3ForCausalLM) con modo de razonamiento explícito y una ventana de contexto de 262.144 tokens.

La relevancia de esta ficha reside en que combina tres cosas: un modelo pequeño (4B) con capacidades de razonamiento de nivel alto para su tamaño, una ventana de contexto muy grande (256K) y un proceso de cuantización orientado a despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El autor del repo (ggufvault) no entrena el modelo, solo lo cuantiza; el linaje completo es Qwen3-4B-Thinking-2507 → versión heretic (abliterated) → cuantización IQ4_XS.

El uso de "abliterated" implica que se han eliminado o atenuado direcciones de rechazo en el modelo, lo que cambia el perfil de seguridad respecto al modelo original. Esto debe tenerse en cuenta en cualquier evaluación de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso) |
| Parámetros totales | 4.022.468.096 (4,02B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | IQ4_XS (iMatrix / i1-GGUF); el repo hermano ofrece Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con chat template Jinja2 embebido |
| Modelo base | heretic-org/Qwen3-4B-Thinking-2507-heretic |
| Linaje upstream | Qwen/Qwen3-4B-Thinking-2507 |
| Tamaño del repo | 2,4 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 4.049 caracteres |
| Sampling por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Corpus de calibración | bartowski_v6 (chat + tool + code + CoT) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Thinking-2507: un transformer causal denso de 4,02B parámetros con modo "thinking" (razonamiento extendido antes de la respuesta final, usando etiquetas think) y una ventana de contexto de 262.144 tokens. La versión "2507" corresponde a la actualización de julio de 2025 del modelo Qwen3-4B-Thinking, que según la tabla de benchmarks del propio repo mejora notablemente sobre la versión original de Qwen3-4B Thinking en razonamiento matemático (AIME25 pasa de 65,6 a 81,3) y en tareas de agente (TAU2-Airline de 28,0 a 58,0).

El repo que nos ocupa no entrena el modelo: aplica cuantización IQ4_XS con iMatrix (importancia de pesos por tensor) usando llama.cpp. El perfil de calibración es `kaggle_27b_q8` con corpus de referencia `bartowski_v6`, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, tool calling, matemáticas con chain-of-thought y código. La cuantización protege los tensores de salida y de embedding en Q8_0, lo que suele reducir la degradación en modelos pequeños.

Antes de esta cuantización, el modelo pasó por un proceso de "abliteration" (eliminación de direcciones de rechazo) por parte de heretic-org, que es lo que justifica las etiquetas `heretic`, `uncensored`, `decensored` y `abliterated` del repo.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento explícito (thinking mode) con etiquetas think antes de la respuesta final.
- Razonamiento matemático y resolución de problemas (el modelo base reporta AIME25 81,3 y HMMT25 55,5).
- Generación y comprensión de código (LiveCodeBench v6 55,2 en el modelo base).
- Soporte de tool calling / function calling mediante etiquetas `tool_call` y bloque XML `<tools>` en el prompt.
- Capacidades de agente y razonamiento multi-paso (BFCL-v3 71,2 en el modelo base).
- Ventana de contexto larga (262.144 tokens), útil para documentos extensos y conversaciones con mucho historial.
- Multilingüe: no disponible (no se declara lista de idiomas).
- Visión y audio: no disponibles.
- Al ser una variante "abliterated", el modelo tiende a rechazar menos peticiones que el Qwen3 original; esto es una capacidad técnica del repo, no una garantía de calidad.

## Casos de uso

- Asistente local de programación: el modelo puede integrarse en editores o CLIs mediante llama.cpp u Ollama y aprovechar el contexto de 256K para cargar repositorios o ficheros largos, además de emitir llamadas a herramientas (por ejemplo, ejecutar tests o consultar documentación) con el formato `tool_call` que ya viene en el chat template.
- Atención al cliente automatizada en local: con 4B parámetros y cuantización IQ4_XS cabe en hardware modesto, y su ventana de 256K permite mantener conversaciones multi-turno con historial extenso y contexto de producto sin reentrenar.
- Agente de automatización de tareas con herramientas: el modelo base obtiene 71,2 en BFCL-v3 y 58,0 en TAU2-Airline, por lo que es razonable usarlo como planificador en pipelines donde deba elegir funciones y encadenar varios pasos.
- Análisis de documentos largos en local: resumen, extracción de entidades y preguntas sobre contratos, informes o código fuente que no caben en ventanas de 8K-32K, aprovechando los 262.144 tokens de contexto.
- Generación de código en producción con control de costes: al ser Apache 2.0 y ejecutable en CPU/GPU consumer, se puede desplegar en un servicio interno sin depender de APIs externas, usando IQ4_XS para reducir VRAM y latencia.
- Investigación sobre alineación y seguridad: la variante heretic es útil para estudiar el efecto de la abliteración en la tasa de rechazo, la calidad de respuesta y la aparición de contenido no filtrado, comparándola con el Qwen3-4B-Thinking-2507 original.
- Prototipado de razonamiento matemático y CoT: el modo thinking y los resultados del modelo base en AIME25/HMMT25 lo hacen adecuado para experimentos de chain-of-thought en entornos sin acceso a modelos mayores.
- Despliegue en entornos air-gapped: al ser GGUF y ejecutable con llama.cpp, Ollama o LM Studio, se puede usar en máquinas sin conexión a internet, algo relevante en entornos industriales o sanitarios.

## Benchmarks y rendimiento

Los datos de la model card corresponden al modelo base Qwen3-4B-Thinking-2507 antes de la cuantización y de la abliteración; no hay benchmarks publicados del modelo cuantizado IQ4_XS ni de la variante heretic.

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05) | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

No se han publicado resultados de benchmarks del modelo cuantizado IQ4_XS en la información disponible. La cuantización IQ4_XS suele introducir una degradación moderada (típicamente 1-3 puntos en tareas de razonamiento) respecto al modelo en bf16/fp16, pero no hay mediciones publicadas en este repo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,4 GB; con IQ4_XS y los tensores de salida/embedding en Q8_0, el peso en memoria ronda los 2,4-2,8 GB. Añadiendo KV cache para contexto largo, la VRAM crece de forma proporcional: para 8K-16K tokens de contexto se puede operar en torno a 3-4 GB; para contextos de 128K-256K se necesita bastante más (estimación no publicada, depende de la implementación y del tipo de KV cache).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM es suficiente para contextos moderados (RTX 3060, RTX 4060, RTX 2070). Para contextos muy largos (más de 64K) conviene una GPU con 16-24 GB (RTX 4090, RTX 3090, A5000, A6000). En entornos de servidor, A100 o H100 no son necesarias para un 4B, pero permiten contextos muy largos y mayor throughput.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 6 GB o más (RTX 3060 6GB, RTX 4060 8GB, RTX 4070, RTX 4090). También es viable en CPU con llama.cpp, aunque la latencia será mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con la API de llama.cpp. El repo incluye el chat template Jinja2 embebido y soporte `--jinja`. No se menciona vLLM ni TGI en la model card (vLLM puede cargar GGUF, pero no es el foco del repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF (este repo) | 4,02B | 262.144 | Apache 2.0 | Cuantización IQ4_XS con iMatrix; variante abliterated; orientado a llama.cpp/Ollama/LM Studio |
| Qwen/Qwen3-4B-Thinking-2507 | 4,02B | 262.144 | Apache 2.0 | Modelo original de Alibaba; sin abliterar; referencia de benchmarks de la tabla anterior |
| heretic-org/Qwen3-4B-Thinking-2507-heretic | 4,02B | 262.144 (heredado) | Apache 2.0 | Variante abliterated en formato original (no GGUF) |
| ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF | 4,02B | 262.144 | Apache 2.0 | Mismo modelo base pero con cuantizaciones estándar Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen/Qwen3-4B-Thinking (versión anterior) | 4,02B | 32.768 (versión original) | Apache 2.0 | Versión previa; peor en AIME25 (65,6 vs 81,3) y en tareas de agente |

No se han encontrado en la información proporcionada comparativas con modelos de otros fabricantes (Llama 3.2 3B, Gemma 3 4B, Phi-4-mini) en este repo.

## Limitaciones y advertencias

- La variante "heretic" / "abliterated" reduce los mecanismos de rechazo del modelo original. Esto implica mayor probabilidad de generar contenido no filtrado, potencialmente dañino, y de incumplir políticas de uso si se despliega sin moderación adicional.
- No hay benchmarks publicados del modelo cuantizado ni de la variante heretic; los números de la tabla corresponden al Qwen3-4B-Thinking-2507 original y pueden no reflejar el rendimiento real tras la abliteración y la cuantización IQ4_XS.
- La cuantización IQ4_XS introduce pérdida de precisión; en tareas sensibles (matemáticas finas, código con sintaxis compleja) puede degradar la calidad respecto a Q8_0 o al modelo en bf16.
- La lista de idiomas soportados no está declarada; el modelo base Qwen3 es multilingüe, pero el rendimiento fuera de inglés y chino no está documentado en este repo.
- La ventana de 262.144 tokens es teórica; el rendimiento real en contextos muy largos depende de la implementación (RoPE scaling, KV cache) y no está medido en este repo.
- El modelo puede alucinar, especialmente en modo thinking con cadenas largas; conviene validar salidas en producción.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de estabilidad.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir las condiciones de la licencia (atribución, aviso de cambios) y asumir la responsabilidad sobre el contenido generado por la variante abliterated.
- No se menciona soporte de visión ni audio; es un modelo solo de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF
- Modelo base (heretic): https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Modelo upstream (Qwen3-4B-Thinking-2507): https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repo hermano con cuantizaciones estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración bartowski: no disponible como enlace directo en la información proporcionada (se referencia `Bartowski calibration_datav5.txt`)
- Dataset `teknium/OpenHermes-2.5`: no disponible como enlace directo en la información proporcionada
- Dataset `openai/gsm8k`: no disponible como enlace directo en la información proporcionada
- Dataset `iamtarun/python_code_instructions_18k_alpaca`: no disponible como enlace directo en la información proporcionada
