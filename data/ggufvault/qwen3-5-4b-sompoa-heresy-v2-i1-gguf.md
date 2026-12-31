# ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF

## Resumen

`ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF` es una redistribución cuantizada en formato GGUF del modelo `MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2`, que a su vez deriva del `Qwen/Qwen3.5-4B` de Alibaba. La cuantización la publica el usuario ggufvault y emplea el perfil IQ4_XS con calibración por imatrix (perfil `kaggle_27b_q8`, corpus de referencia `bartowski_v6`), orientada a ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El paquete tiene un tamaño de repositorio de 2,7 GB y ronda los 4.540 millones de parámetros según la model card (4.205.751.296 parámetros de pesos completos en los metadatos del Hub).

El modelo base pertenece a la familia Qwen3.5-4B con arquitectura `Qwen3_5ForConditionalGeneration` y está ajustado por el autor MuXodious para eliminar filtros de contenido (etiquetas "heretic", "uncensored", "decensored", "abliterated"). Esto lo sitúa en la categoría de variantes de censura reducida, un nicho al que recurren desarrolladores que necesitan evaluar modelos locales sin rechazos temáticos por defecto.

Es relevante ahora porque permite ejecutar un modelo multimodal de 4B con plantilla ChatML lista para razonamiento y tool calling en hardware de consumo, con cuantizaciones no lineales que reducen el espacio en disco manteniendo tensores críticos de salida y embedding en Q8_0. La licencia declarada es Apache 2.0, lo que facilita su uso comercial siempre que se respeten las condiciones de la licencia del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (familia Qwen3.5, transformador multimodal) |
| Parametros totales | 4.540 millones (model card); 4.205.751.296 en metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix); cuantizaciones estáticas K-Quants Q8_0, Q6_K, Q5_K_M y Q4_K_M publicadas en repositorio aparte |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla de chat Jinja2 incrustada) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration` de la familia Qwen3.5-4B, que la model card clasifica con la etiqueta adicional `image-text-to-text`. La plantilla de chat incrustada contempla explícitamente marcadores de visión (imagen y vídeo con `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`), lo que indica soporte para entrada de imagen y vídeo junto con texto, aunque la model card no detalla la arquitectura del codificador visual, el número de capas ni la dimensión de los estados ocultos.

Sobre el entrenamiento del modelo base no hay información en la documentación proporcionada: no se indican tokens de entrenamiento, composición del corpus, ni si hubo RLHF o DPO. Tampoco se describe el procedimiento exacto de ablación de censura aplicado por MuXodious. Lo que sí se detalla es la metodología de cuantización: GGUFVAULT v6 Hybrid, con corpus de calibración que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que da una mezcla estratificada de chat multirrunda, tool calling, razonamiento matemático y código. Se protegen los tensores de salida y embedding en Q8_0 y se usa un perfil imatrix etiquetado como `kaggle_27b_q8`. La plantilla ChatML viene copiada del modelo base (`7,756` caracteres) y es compatible con `--jinja` de llama.cpp.

## Capacidades

- Generación de texto conversacional multirrunda con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Razonamiento tipo modo "thinking" habilitado por la plantilla, con etiquetas think estándar de Qwen (la model card describe la plantilla como "Thinking-Ready").
- Tool calling / function calling: la plantilla incluye bloque `# Tools` con `<tools>{tools_json}</tools>` y formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>`.
- Capacidad multimodal: entrada de imagen y vídeo, según los marcadores de visión de la plantilla Jinja2.
- Generación de código, dado que el corpus de calibración incluye instrucciones de Python (Python Code Instructions 18k de Alpaca).
- Razonamiento matemático, reforzado en la calibración con GSM8K.
- Modo de censura reducida ("abliterated"), orientado a eliminar rechazos en temas sensibles.
- Uso con agentes multi-turno mediante el formato de herramienta y la plantilla de chat.
- Multilingüismo: la model card no declara idiomas soportados por lo que, aunque el modelo base Qwen3.5 suele ser multilingüe, esta cuantización no lo documenta.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona diálogos multirrunda con plantilla ChatML y puede llamar a herramientas (búsqueda de pedidos, consulta de estado) usando el bloque `<tool_call>` del prompt, lo que simplifica integrar acciones en un asistente local.
- Generación de código en producción: análisis de código y generación de funciones en Python o scripts de automatización con modelo local de 2,7 GB, lo que permite usar el modelo dentro de una máquina de desarrollo sin enviar código a servicios externos.
- Agente de razonamiento con herramientas: construcción de agentes multi-paso que alternan generación de pensamientos y llamadas a funciones, aprovechando el formato de tool calling ya integrado en la plantilla.
- Procesamiento de documentos con imagen: la plantilla trata marcadores de imagen y vídeo, de modo que la cuantización puede usar variantes Qwen-VL/Qwen3.5 con imágenes como entrada; es útil para extracción de información de capturas, tablas o facturas en un flujo local.
- Razonamiento matemático en entornos sin GPU de datacenter: gracias a la cuantización IQ4_XS, un solo equipo de gama alta con 8-16 GB de VRAM puede ejecutar el modelo para problemas de aritmética y problemas de palabra (la calibración incluyó GSM8K).
- Evaluación local de modelos sin filtros: investigadores que comparan comportamiento de modelos acensurados frente a variantes con censura pueden usar esta cuantización con llama.cpp u Ollama para análisis de sesgos y seguridad, sin coste de API y con control total de los pesos.
- Chat offline y asistentes personales en portátiles: al ser GGUF de 2,7 GB, el modelo puede correr en portátiles con 8-16 GB de RAM y en estaciones de trabajo sin GPU dedicada mediante llama.cpp o Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una imagen de resultados de la familia Qwen3.5 (`qwen3.5_small_size_score.png` alojada en Alibaba Cloud) que no incluye cifras en el texto, y no aporta métricas propias de la variante cuantizada ni del denominado SOMPOA-heresy-v2.

## Requisitos de hardware

- VRAM estimada: el archivo IQ4_XS ocupa aproximadamente 2,7 GB en disco; la inferencia requiere alrededor de 3 a 6 GB de VRAM dependiendo de la longitud de contexto y del margen para KV cache. Con `IQ4_XS` de ~4,5 bits por peso y 4.540 millones de parámetros, el cómputo puro del peso es cercano a 2,5 GB.
- GPU recomendadas: no hay cifras publicadas por el autor. Por el tamaño y la cuantización, es razonable apuntar a RTX 3060 8 GB, RTX 4060 Ti 16 GB, RTX 4090, L4, L40S o A10G, con margen para contexto largo en GPUs de 8 GB o más.
- GPU de consumo: sí cabe en tarjetas consumer de 8-16 GB con cuantización IQ4_XS. En GPUs de 6 GB requeriría reducir contexto o usar cuantizaciones más agresivas (no publicadas en este repositorio).
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, todos explícitamente mencionados como compatibles. No se indica soporte oficial para vLLM ni TGI en la documentación proporcionada; la librería declarada en el Hub es `transformers`, y existe el formato GGUF para esos runtimes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF` | 4.540 M (4.205 M en metadatos) | no disponible | GGUF IQ4_XS | Apache 2.0 | Hugging Face |
| `MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2` | 4.540 M | no disponible | safetensors (presumiblemente) | Apache 2.0 (según este repo) | Hugging Face |
| `Qwen/Qwen3.5-4B` | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face |
| `ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF` | no disponible | no disponible | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia jerarquía de modelos (base, ajuste sin censura y cuantizaciones del mismo ajuste) porque la información proporcionada no incluye modelos alternativos de la misma categoría. No se dispone de datos de rendimiento comparados.

## Limitaciones y advertencias

- El ajuste "heretic / uncensored / abliterated" reduce el rechazo de contenido sensible, lo que implica que el modelo puede producir material inseguro o inapropiado sin fricciones; en producción, conviene añadir filtros y salvaguardas extremo a extremo.
- Riesgo de alucinación: como cualquier modelo de 4B, puede inventar hechos, citas y referencias con seguridad; no se proporcionan datos que cuantifiquen la tasa de alucinación.
- Sesgos: la ablación de censura puede alterar el equilibrio de sesgos del modelo original y no se documenta ninguna evaluación de sesgo.
- Limitaciones de contexto e idiomas: la model card no especifica longitud de contexto ni idiomas soportados; la variante `Qwen3.5-4B` probablemente sea multilingüe, pero esta cuantización no documenta un listado verificado.
- La cuantización IQ4_XS introduce pérdida de precisión respecto a los pesos completos; aunque la calibración imatrix mitiga el efecto, no se publican benchmarks del modelo cuantizado.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo base Qwen puede arrastrar restricciones de uso particulares; conviene revisar la licencia del modelo origen y del ajuste intermedio antes de uso comercial.
- El modelo no documenta ninguna evaluación de seguridad, ni de tool calling sobre el modelo cuantizado, ni cifras de throughput.
- El repositorio únicamente contiene los pesos cuantizados; no incluye scripts, tokenizador independiente ni documentación sobre cómo reproducir la cuantización (solo referencias a las herramientas).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF
- Modelo base del ajuste: https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio con K-Quants estáticos: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks citada en la model card: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
- Dataset de calibración referenciado: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` (no se facilitan URLs en la model card).
