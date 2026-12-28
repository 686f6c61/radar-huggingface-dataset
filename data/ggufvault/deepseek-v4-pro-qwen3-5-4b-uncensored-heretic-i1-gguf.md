# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF

## Resumen

`DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF` es un repositorio de cuantizaciones GGUF publicadas por ggufvault a partir del modelo `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic`, un modelo de 4,54B parámetros derivado de la línea `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B` con ajuste adicional (*heretic*, sin censura) realizado por el autor upstream. La arquitectura declarada es `Qwen3_5ForConditionalGeneration` con plantilla ChatML y soporte de modo razonamiento («thinking-ready»), por lo que el repositorio debe entenderse como una distribución ejecutable localmente de un modelo de conversación y razonamiento de tamaño compacto, no como un modelo original.

El valor práctico del repo es la disponibilidad de cuantizaciones no lineales `IQ4_NL`, `IQ4_XS` e `IQ3_M` generadas con llama.cpp e *imatrix* sobre el corpus de calibración `bartowski_v6` (mezcla de chat multi-turno, llamadas a funciones, código y razonamiento matemático), con protección de tensores de salida y embeddings a `Q8_0` y perfil de protección de tensores `sota_protect`. El resultado son ficheros que caben cómodamente en tarjetas gráficas de consumo y se integran directamente en Ollama, LM Studio, Jan o Open WebUI mediante la plantilla Jinja embebida compatible con `--jinja`.

Resulta relevante porque la distribución está pensada para despliegue *edge* y experimentación con modelos de 4B orientados a razonamiento y matemáticas en seis idiomas (inglés, chino, coreano, japonés, español y ruso), bajo licencia Apache-2.0 y con metadatos que declaran compatibilidad con endpoints. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de decodificación, `Qwen3_5ForConditionalGeneration` (familia Qwen3.5) |
| Parámetros totales | 4,54B (4.326.350.848 según metadatos del Hub; 4,54B según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (edición i1-GGUF con iMatrix); los K-quants estándar `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` se distribuyen en un repositorio aparte |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con plantilla de chat Jinja2 embebida en `tokenizer.chat_template`) |

Datos adicionales del repositorio: tamaño del repo 8,1 GB, 4.766 descargas, 0 likes, creado el 15 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. Etiquetas relevantes: `gguf`, `quantized`, `llama.cpp`, `ollama`, `lmstudio`, `imatrix`, `unsloth`, `qwen3_5`, `reasoning`, `distillation`, `deepseek`, `sft`, `mtp`, `math`, `conversational`, `endpoints_compatible`.

## Arquitectura y entrenamiento

La arquitectura subyacente es `Qwen3_5ForConditionalGeneration`, es decir, un transformer de decodificación de la familia Qwen3.5 con cabeza de generación condicional, plantilla ChatML y una plantilla Jinja que contempla *placeholders* de visión y vídeo (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque la model card no describe explícitamente un *encoder* visual ni confirma que el modelo final tenga capacidades multimodales. El repo cuantizado no aporta pesos originales, sino ficheros GGUF generados con llama.cpp; no se detallan número de capas, dimensión oculta, número de cabezas, ni el mecanismo de atención concreto.

Sobre el entrenamiento, los metadatos y las etiquetas indican una cadena de destilación, SFT y posible *multi-token prediction* (etiqueta `mtp`) partiendo de la línea `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B`, seguida de un ajuste posterior sin censura («heretic») en `xtools-at`. No se proporcionan cifras de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o RL con verificación. El único dato reproducible de entrenamiento es el de la calibración de las cuantizaciones: corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + código + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, ejecutado con `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibración.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Modo razonamiento declarado en la plantilla («Thinking-Ready»); la model card menciona etiquetas think, sin detallar el formato exacto de activación.
- Razonamiento matemático, reforzado en la calibración con `openai/gsm8k`.
- Generación de código, con calibración que incluye instrucciones de Python.
- Soporte de *tool calling* / *function calling* mediante bloque `<tool_call>` con nombre y argumentos JSON dentro de la plantilla de chat.
- Compatibilidad con flujos agénticos y de varios pasos, en la medida en que la plantilla permite alternar mensajes de sistema, usuario y asistente con llamadas a herramientas.
- Multilingüismo en seis idiomas: inglés, chino, coreano, japonés, español y ruso.
- Modo «sin censura» (UNCENSORED-heretic): el ajuste elimina parte de los rechazos del modelo base; no se documenta qué comportamientos concretos se han alterado.
- Compatibilidad declarada con endpoints (`endpoints_compatible`), llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- **Asistente conversacional local en estación de trabajo**: con 4,54B parámetros y cuantizaciones IQ4, el modelo se ejecuta en GPU de consumo; la plantilla ChatML y el soporte de Ollama permiten desplegarlo como servicio local sin dependencia de API externa, útil para prototipado de producto o entornos con requisitos de privacidad.
- **Agente con llamadas a funciones en pipelines internos**: la plantilla incluye el formato `<tool_call>` con `{name, arguments}`, lo que facilita conectar el modelo a herramientas como consulta de bases de datos o ejecutores de código en un bucle agéntico controlado por el orquestador.
- **Tutor de matemáticas de nivel escolar**: la calibración con GSM8K y la etiqueta `math` sugieren un ajuste orientado a resolución de problemas paso a paso; el modo razonamiento permite exponer la cadena de pensamiento al usuario final en un chat educativo.
- **Autocompletado y explicación de código en el IDE**: el modelo puede recibir fragmentos de Python y devolver explicaciones o parches; su tamaño permite ejecutarlo junto al IDE en una RTX 4090 o incluso en GPUs con 8-12 GB en IQ3_M.
- **Atención al cliente multilingüe para mercados asiáticos y europeos**: cubre inglés, chino, coreano, japonés, español y ruso, lo que permite una única instancia para varios mercados sin cambiar de modelo, siempre que la longitud de contexto (no publicada) sea suficiente para el histórico de conversación.
- **Generación de datos sintéticos y aumento de datasets**: al ser un modelo pequeño y con licencia Apache-2.0, puede usarse como generador masivo de respuestas de bajo coste para destilación o etiquetado, ejecutando varias instancias en paralelo en un solo servidor.
- **Investigación sobre alineación y seguridad**: la variante «uncensored/heretic» sirve como objeto de estudio para medir cómo cambia la tasa de rechazo y el comportamiento ante peticiones sensibles respecto al modelo base, siempre dentro de marcos de evaluación controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta los parámetros de calibración de las cuantizaciones (`bartowski_v6`, `--chunks 40`, `--chunk 512`, ~20.480 tokens), sin métricas de MMLU, HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 4,54B parámetros, IQ3_M ocupa aproximadamente 2,2-2,6 GB de pesos; IQ4_XS e IQ4_NL, en torno a 2,6-3,0 GB. Sumando caché KV y *overhead* de llama.cpp, el consumo realista se sitúa entre 3 GB (IQ3_M, contexto corto) y 6-8 GB (IQ4 con contexto largo). El repositorio completo ocupa 8,1 GB en disco.
- **GPU recomendadas**: RTX 4060 Ti 8 GB, RTX 4070, RTX 4080, RTX 4090 y GPUs de datacenter como A10, L4, A100 o H100; estas últimas son innecesarias salvo para servir muchas instancias concurrentes.
- **Compatibilidad con GPU de consumo**: sí, en todas las tarjetas modernas con al menos 6-8 GB de VRAM para cuantizaciones IQ4, y con 4-6 GB para IQ3_M. También es viable en inferencia híbrida CPU+GPU o completamente en CPU con llama.cpp, aunque con latencia notablemente mayor.
- **Opciones de despliegue**: llama.cpp (formato nativo), Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI mediante el servidor de llama.cpp; la plantilla Jinja embebida requiere `--jinja` en llama.cpp para el modo conversacional completo.
- **Latencia y throughput estimados**: no se han publicado mediciones. Como referencia orientativa de orden de magnitud para un modelo denso de ~4,5B en IQ4, cabría esperar decenas de tokens por segundo en una RTX 4090 y un dígito alto en una RTX 4060, pero estos valores son estimaciones generales de la categoría y no datos del repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF` (este) | 4,54B | No disponible | Apache-2.0 | GGUF en HF, 4.766 descargas | Cuantizaciones IQ con iMatrix, plantilla ChatML, ajuste sin censura |
| `ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF` | 4,54B | No disponible | Apache-2.0 | GGUF en HF | Mismo modelo base con K-quants estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) |
| `xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic` | 4,54B | No disponible | Apache-2.0 | Pesos originales en HF | Modelo base del que se derivan estas cuantizaciones |
| `Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B` | ~4B | No disponible | No disponible | Pesos en HF | Origen de la línea antes del ajuste «heretic» |

No se dispone de datos de benchmarks ni de longitud de contexto que permitan comparar rendimiento con otras familias de 4B (por ejemplo, Qwen3-4B o Llama-3.2-3B); cualquier comparación de calidad sería especulativa.

## Limitaciones y advertencias

- **Ausencia de benchmarks verificables**: no hay MMLU, GSM8K, HumanEval ni perplejidad publicados, por lo que la calidad real del modelo y el efecto de las cuantizaciones IQ3_M/IQ4_XS frente a Q8_0 no están medidos.
- **Riesgo de alucinación**: modelo de 4,5B con ajuste conversacional, sin datos de evaluación; en tareas factuales o de código largo es esperable una tasa de error significativa.
- **Restricciones de licencia**: la licencia declarada es Apache-2.0, lo que permite uso comercial, pero el ajuste «uncensored/heretic» implica que el uso en producción exige revisión propia de cumplimiento y políticas de contenido, ya que el modelo puede producir contenido que los modelos alineados rechazarían.
- **Sesgos**: no se documenta evaluación de sesgos; el dataset de calibración (`OpenHermes-2.5`, GSM8K, código Python de Alpaca) introduce sesgos hacia inglés y hacia contenido técnico occidentalizado.
- **Idiomas**: los seis idiomas declarados no tienen niveles de calidad publicados; en español y ruso es probable un rendimiento inferior al de inglés salvo validación propia.
- **Contexto**: la longitud de contexto no está disponible; la plantilla admite imágenes y vídeo, pero no se confirma soporte multimodal real, y la cuantización puede degradar la calidad en contextos muy largos.
- **Caveats de cuantización**: las cuantizaciones IQ de 3-4 bits están optimizadas con iMatrix sobre ~20.480 tokens de calibración; con un corpus tan pequeño, el impacto de cuantizar frente al modelo original debe validarse por dominio.
- **Plantilla de chat no estándar completa**: la plantilla embebida ocupa 9.058 caracteres e incluye lógica de visión y vídeo; algunos runtimes sin soporte completo de Jinja (`--jinja`) pueden renderizar prompts incorrectamente.
- **Metadatos inconsistentes**: el número de parámetros figure como 4.54B en la model card y 4.326.350.848 en los metadatos del Hub; conviene verificar en la ejecución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Línea upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- K-quants estándar del mismo modelo: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración mencionado: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibración mencionado: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibración mencionado: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
