# ggufvault/Qwen3.5-2B-Base-GGUF

## Resumen

Qwen3.5-2B-Base-GGUF es la version cuantizada en formato GGUF del modelo multimodal Qwen3.5-2B-Base de Qwen, publicada por el usuario ggufvault. Se trata de un modelo de 2.27 mil millones de parametros con arquitectura `Qwen3_5ForConditionalGeneration`, capaz de procesar entradas de texto e imagen (pipeline `image-text-to-text`) y pensado para despliegue local en entornos con recursos limitados.

El modelo resuelve el problema de ejecutar un modelo multimodal de ~2B en hardware de consumo mediante cuantizaciones estaticas K-Quant (`Q6_K`, `Q5_K_M`, `Q4_K_M`) generadas con llama.cpp. Es relevante porque permite usar capacidades de vision y conversacion multirronda en portatiles o GPUs de gama media, con licencia Apache 2.0 y compatibilidad directa con Ollama, LM Studio, Jan y Open WebUI.

La cuantizacion se ha calibrado con un corpus hibrido (`bartowski_v6`) que mezcla chat multiturno, tool calling, razonamiento matematico y codigo, lo que busca preservar el rendimiento en esos dominios tras la compresion de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + vision) |
| Parametros totales | 2.27B (1.942.653.248 segun metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para vision) |
| Modelo base | Qwen/Qwen3.5-2B-Base |
| Libreria | transformers / llama.cpp |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.755 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repositorio | 5.1 GB |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer multimodal que acepta texto e imagenes (y, segun la plantilla Jinja, tambien video) mediante tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`. El repositorio incluye proyector multimodal (`mmproj`) para el pipeline `image-text-to-text`. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mecanismo de atencion ni innovaciones de decodificacion del modelo base.

El proceso de cuantizacion emplea conversion estatica K-Quant con llama.cpp. La calibracion usa el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de mantener calidad en chat multiturno, function calling, matemáticas con cadena de pensamiento y codigo. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multiturno con plantilla ChatML.
- Comprension de imagenes (image-text-to-text) mediante proyector `mmproj`; la plantilla admite tambien entradas de video.
- Tool calling / function calling con formato `<tool_call>` y `<function=...>` documentado en la plantilla.
- Modo de razonamiento: la plantilla se etiqueta como "Thinking-Ready", con etiquetas think en el template.
- Razonamiento matematico y generacion de codigo (dominios presentes en el corpus de calibracion).
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub esta vacio).

## Casos de uso

- Asistente local multimodal en portatil: con cuantizacion Q4_K_M el modelo cabe en GPUs de consumo y permite responder preguntas sobre imagenes (capturas, fotos de documentos) sin enviar datos a la nube, gracias al pipeline image-text-to-text y al proyector `mmproj`.
- Atencion al cliente automatizada: la plantilla ChatML y el soporte de tool calling permiten gestionar conversaciones multiturno con invocacion de funciones (consultas a CRM, estado de pedidos) en despliegues con Ollama o vLLM.
- Agentes locales con function calling: el formato `<tool_call>` documentado facilita integrar el modelo en flujos de agentes que encadenan llamadas a herramientas en varios pasos.
- Generacion de codigo asistida en IDE: el modelo se ha calibrado con instrucciones de codigo Python (`python_code_instructions_18k_alpaca`) y puede usarse en completado o chat dentro de LM Studio o Jan para tareas de programacion sencillas.
- Resolucion de problemas matematicos paso a paso: el corpus de calibracion incluye GSM8K y la plantilla es compatible con etiquetas think, lo que lo hace adecuado para ejercicios escolares con razonamiento explicito.
- Clasificacion y extraccion de informacion desde imagenes: facturas, tickets o formularios escaneados pueden procesarse localmente con el pipeline image-text-to-text y devolver texto estructurado.
- Prototipado rapido de aplicaciones multimodales: al ser un modelo de 2.27B con licencia Apache 2.0, sirve para validar pipelines de vision-lenguaje en entornos de desarrollo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada segun el tamano de los ficheros GGUF; el repo completo ocupa 5.1 GB):
  - Q8_0: ~2.5-3 GB
  - Q6_K: ~2-2.5 GB
  - Q5_K_M: ~1.8-2 GB
  - Q4_K_M: ~1.5-1.8 GB
  - Sumar espacio adicional para el proyector `mmproj` en tareas de vision.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM usando Q4_K_M o Q5_K_M; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base-GGUF (este) | 2.27B | no disponible | Si (texto + imagen/video) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B-Base | 2.27B | no disponible | Si | Apache 2.0 | Pesos originales en Hugging Face |
| ggufvault/Qwen3.5-2B-Base-i1-GGUF | 2.27B | no disponible | Si | Apache 2.0 | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |
| Otros modelos ~2B de la familia Qwen (p. ej. Qwen2.5-1.5B/3B) | 1.5-3B | no disponible en esta informacion | No (solo texto) | Apache 2.0 | GGUF y safetensors |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es una variante "Base", no una version instruct ajustada; el comportamiento conversacional depende de la plantilla ChatML y del ajuste posterior, por lo que puede requerir prompting cuidadoso.
- La cuantizacion introduce perdida de precision; Q4_K_M y Q5_K_M pueden degradar tareas de razonamiento o vision frente a Q8_0 o a los pesos originales en BF16.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a modelos de 2B; no se han publicado benchmarks que permitan cuantificarlo.
- La longitud de contexto no esta documentada en la informacion disponible; debe consultarse la model card del modelo base antes de usarlo en produccion con contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-2B-Base.
- El soporte de video en la plantilla Jinja no garantiza que el proyector `mmproj` incluido lo procese correctamente; debe validarse.
- Repositorio con 0 likes y creado en 2026-12-21: es una cuantizacion de terceros, no oficial de Qwen, por lo que la trazabilidad de la calibracion depende del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio de iQuants: https://huggingface.co/ggufvault/Qwen3.5-2B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
