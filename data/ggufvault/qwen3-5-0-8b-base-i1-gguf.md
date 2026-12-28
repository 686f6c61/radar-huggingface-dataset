# ggufvault/Qwen3.5-0.8B-Base-i1-GGUF

## Resumen

`ggufvault/Qwen3.5-0.8B-Base-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo base `Qwen/Qwen3.5-0.8B-Base`, publicado por el usuario ggufvault el 15 de diciembre de 2026. No es un modelo entrenado desde cero, sino una redistribución en formatos compactos no lineales (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) generada con llama.cpp y calibrada con un corpus iMatrix híbrido, pensada para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente pertenece a la familia Qwen3.5, con arquitectura `Qwen3_5ForConditionalGeneration`, 772.845.888 parámetros según los metadatos del Hub (la model card declara 873M) y licencia Apache 2.0. La plantilla de chat es ChatML etiquetada como "thinking-ready", con soporte de tool calling mediante etiquetas `tool_call`, y la propia plantilla Jinja incluye marcadores para imagen y vídeo (`vision_start`, `image_pad`, `video_pad`), lo que indica que el modelo base es multimodal de tipo image-text-to-text.

Su relevancia práctica es que permite ejecutar un modelo de menos de mil millones de parámetros con cuantización de 3 a 4 bits en hardware modesto, con un perfil de protección de tensores (`sota_protect`, referencia `bartowski_v6`) que mantiene en `Q8_0` las capas de salida y de embeddings. El tamaño total del repositorio es de 1,8 GB, que abarca todas las variantes cuantizadas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen3.5) |
| Parametros totales | 772.845.888 según metadatos del Hub; 873M según la model card |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, con protección Q8_0 en salida y embeddings) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp); la librería declarada es transformers |
| Modelo base | Qwen/Qwen3.5-0.8B-Base |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 7.755 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamaño del repositorio | 1,8 GB |
| Descargas / likes | 3.617 descargas, 0 likes |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: aplica cuantización GGUF sobre los pesos de `Qwen/Qwen3.5-0.8B-Base` usando llama.cpp. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un transformer de la familia Qwen3.5 con aproximadamente 0,77 a 0,87 mil millones de parámetros. No se detalla en la información disponible el número de capas, la dimensión oculta, el mecanismo de atención ni la longitud de contexto nativa.

La cuantización emplea el método iMatrix de ggufvault (perfil `sota_protect`) con cuantizaciones no lineales `IQ4_NL`, `IQ4_XS` e `IQ3_M`, manteniendo en `Q8_0` los tensores de salida y de embeddings. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático paso a paso y código. No se indica en la información disponible la composición del entrenamiento del modelo base (número de tokens, uso de RLHF o DPO) ni innovaciones técnicas como decodificación especulativa. Las variantes con cuantización estática K-Quants (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en un repositorio separado.

## Capacidades

- Generación de texto conversacional con plantilla ChatML, compatible con system prompt, turnos de usuario y respuestas del asistente.
- Tool calling / function calling explícito: la plantilla incluye la sección `# Tools` con JSON y las etiquetas `tool_call`, `function` y `parameter`.
- Plantilla etiquetada como "thinking-ready", con soporte de marcado de razonamiento en el formato de chat.
- Capacidad multimodal heredada del formato de la plantilla: marcadores para imagen y vídeo (`vision_start`, `image_pad`, `video_pad`), con etiqueta de pipeline image-text-to-text en el modelo base. No se especifica si los pesos GGUF conservan el proyector de visión.
- Compatible con motores de razonamiento y chat que interpretan la plantilla Jinja embebida (`--jinja`).
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo se puede cargar en Ollama o LM Studio con la plantilla ChatML embebida y responder en un portátil con GPU integrada o CPU, gracias a que las cuantizaciones IQ4_XS e IQ3_M ocupan del orden de 0,5 a 0,8 GB.
- Automatización de tool calling en pipelines ligeros: la plantilla soporta el bloque `<tool_call>` con parámetros nombrados, lo que permite conectar el modelo a funciones locales (consultas a bases de datos, ejecución controlada de scripts) sin un servidor de inferencia pesado.
- Generación asistida de código en editores locales: la calibración incluye instrucciones de código Python (`python_code_instructions_18k_alpaca`), lo que hace que las cuantizaciones IQ conserven mejor la sintaxis; útil para autocompletado y generación de fragmentos en entornos sin conexión.
- Clasificación y etiquetado de texto en lotes: con un modelo de menos de mil millones de parámetros y cuantización de 4 bits, el throughput en CPU es suficiente para procesar grandes volúmenes de mensajes con prompts de clasificación fijos mediante `text-generation`.
- Aprendizaje e investigación de cuantización: el repositorio permite comparar directamente `IQ3_M`, `IQ4_XS` e `IQ4_NL` sobre el mismo modelo y corpus de calibración, útil para estudiar la degradación por bits en modelos pequeños.
- Punto de partida para fine-tuning o evaluación: al existir la referencia al modelo base original, se puede usar este GGUF para validación rápida de prompts o como comparativa de línea base frente a un fine-tune propio cuantizado de la misma forma.
- Evaluación de chat multi-turno con memoria corta: al no estar documentada la ventana de contexto, es adecuado para tareas de turnos cortos (atención al cliente simplificada, resúmenes de conversaciones breves) más que para contextos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe el corpus de calibración (`bartowski_v6`, con `OpenHermes-2.5`, `gsm8k` y `python_code_instructions_18k_alpaca`) sin reportar métricas (MMLU, HumanEval, GSM8K, perplejidad) del modelo base ni de las variantes cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: en IQ4_XS e IQ4_NL el peso ronda 0,4 a 0,5 GB para 772M parámetros; en IQ3_M baja a aproximadamente 0,35 a 0,45 GB. Con el KV cache de una ventana moderada y el contexto de la plantilla, la huella total se mantiene por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM, incluidas GTX 1050 Ti, GTX 1650, RTX 3050, y tarjetas integradas con memoria compartida; en entornos de servidor no se necesita A100 ni H100, ya que el modelo es de gama baja.
- Cabe en GPU de consumidor: sí, en la mayoría de tarjetas de 2 GB o más, y también en Apple Silicon y en dispositivos con 4 GB de RAM total.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, tal y como indica la model card; también es utilizable vía el cargador GGUF de transformers en la versión reciente que soporte Qwen3.5.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-0.8B-Base-i1-GGUF (este) | 772M (metadatos) / 873M (card) | No disponible | IQ4_NL, IQ4_XS, IQ3_M (iMatrix) | Apache 2.0 | Hub de Hugging Face, 3.617 descargas |
| ggufvault/Qwen3.5-0.8B-Base-GGUF | Igual | No disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos) | Apache 2.0 | Hub de Hugging Face (repositorio hermano) |
| Qwen/Qwen3.5-0.8B-Base | 772M | No disponible | Pesos originales (safetensors probablemente) | Apache 2.0 | Hub de Hugging Face |
| Modelos de la familia Qwen3 o Qwen2.5 en tamaños 0.5B a 1.5B | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La información disponible solo permite comparar dentro del mismo modelo (versión iMatrix frente a versión K-Quants) y frente al modelo base original. No se han proporcionado datos de rendimiento ni especificaciones de otras familias de modelos comparables.

## Limitaciones y advertencias

- Contexto no documentado: la model card no indica la longitud máxima de contexto del modelo base; usarlo con prompts largos puede provocar degradación o truncado sin aviso.
- Idiomas no disponibles: no se especifican los idiomas soportados, por lo que el comportamiento multilingüe no está garantizado.
- Base sin ajuste instructivo: se trata del modelo *Base*, no de la variante instruct/chat, así que la calidad en tareas de instrucción depende de la plantilla ChatML y puede ser inferior a la de un modelo alineado; no hay datos de RLHF ni DPO.
- Cuantización de baja precisión: las variantes IQ3_M e IQ4_XS introducen pérdida de calidad adicional respecto al modelo original; para tareas sensibles (código, matemáticas) conviene validar la degradación antes de producción.
- Posible visión inactiva en GGUF: aunque la plantilla Jinja incluye marcadores de imagen y vídeo, los GGUF cuantizados de llama.cpp no siempre conservan el proyector de visión; no se confirma su funcionamiento.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, siempre que se conserven los avisos de licencia y atribución; los cuantizadores no añaden restricciones adicionales según la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad (MMLU, GSM8K, etc.) ni de tasas de alucinación; con 0,77 a 0,87 mil millones de parámetros, la fiabilidad factual es limitada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Parámetros contradictorios: los metadatos del Hub indican 772.845.888 parámetros y la model card declara 873M; conviene comprobar las dimensiones reales de los tensores antes de dimensionar infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio hermano con K-Quants estáticos: https://huggingface.co/ggufvault/Qwen3.5-0.8B-Base-GGUF
- Perfil del autor (ggufvault): https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Datasets de calibración citados: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca`
