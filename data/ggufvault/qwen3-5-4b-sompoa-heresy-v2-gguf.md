# ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF

## Resumen

Qwen3.5-4B-SOMPOA-heresy-v2-GGUF es un repositorio de cuantizaciones GGUF del modelo multimodal MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2, una variante "abliterated/decensored" del Qwen/Qwen3.5-4B de Alibaba. Lo publica el usuario ggufvault y esta pensado para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio incluye los archivos de pesos cuantizados (Q6_K, Q5_K_M y Q4_K_M) y el proyector multimodal (`mmproj`) necesario para tareas image-text-to-text.

El modelo resuelve el problema de desplegar un VLM de ~4B parametros con contexto conversacional y capacidad de vision en hardware de consumo, ofreciendo variantes que sacrifican precision de pesos a cambio de reducir huella de memoria. Su relevancia actual reside en que permite inferencia multimodal local con un chat template compatible con tool calling y modo de razonamiento, dentro de la familia Qwen3.5, con licencia Apache 2.0 y un repositorio de 10,1 GB que cubre varios niveles de cuantizacion.

Al tratarse de una cuantizacion de un fine-tune derivado de Qwen3.5-4B, los detalles arquitectonicos finos (longitud de contexto exacta, composicion del entrenamiento, datos de RLHF) no estan documentados en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 4,54B segun la model card (4.205.751.296 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para vision; el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 de Alibaba y, segun la model card, emplea la arquitectura `Qwen3_5ForConditionalGeneration`, que combina un backbone de lenguaje con un modulo de vision para entrada image-text-to-text. El repositorio de ggufvault es una conversion de cuantizacion estatica K-Quant ejecutada con llama.cpp, no un entrenamiento nuevo: los pesos provienen de MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2, un fine-tune configurado como "heretic/abliterated" que reduce los rechazos del modelo original.

El proceso de cuantizacion usa el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es preservar calidad en conversacion multi-turno, tool calling, razonamiento matematico y codigo. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo RLHF/DPO en el modelo base o en el fine-tune. La plantilla de chat integrada en el GGUF es ChatML de Qwen con soporte de razonamiento y tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, lo que confirma el soporte de imagen y video como entradas multimodales.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con modo de razonamiento habilitado mediante la plantilla de chat (etiquetas think).
- Vision por imagen: pipeline image-text-to-text con soporte de marcadores de imagen y video en el contenido de los mensajes.
- Tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Razonamiento multi-paso y cadenas de pensamiento, promovido en la calibracion (CoT).
- Generacion y explicacion de codigo (Python, entre otros, por el corpus de calibracion).
- Resolucion de problemas matematicos de tipo GSM8K.
- Comportamiento "abliterated/decensored": reduce la tasa de rechazos del modelo original ante peticiones sensibles.
- Integracion directa con runtimes GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente multimodal local en escritorio: el modelo recibe capturas de pantalla o imagenes y responde en ChatML; al ser un GGUF de 4,5B con cuantizacion Q4_K_M cabe en una GPU de consumo como una RTX 3060 o 4060, lo que permite un asistente de vision offline sin depender de APIs.
- Atencion al cliente con soporte de tool calling: la plantilla integra bloques `<tool_call>` en JSON, por lo que se puede conectar a funciones (consulta de pedidos, verificacion de saldos) desde Ollama o llama.cpp server y gestionar conversaciones multi-turno.
- Automatizacion de lectura de documentos: procesar facturas, tickets o capturas y extraer campos estructurados mediante prompts de vision en un pipeline local de extraccion de informacion.
- Generacion y revision de codigo en el editor: el corpus de calibracion incluye instrucciones de codigo Python y el modelo admite plantilla con tool calling, lo que lo hace adecuado para autocompletado o explicacion de snippets desde LM Studio o como backend de extensiones locales.
- Razonamiento matematico asistido: el modelo se calibro con GSM8K y admite modo de razonamiento, por lo que puede usarse para resolver problemas paso a paso y mostrar la cadena de pensamiento.
- Prototipado de agentes multi-paso en laboratorio: al estar decensored, permite estudiar el comportamiento de agentes ante prompts adversarios sin las capas de refusal del modelo original, dentro de entornos controlados.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye Q6_K, Q5_K_M y Q4_K_M, ademas de la variante i1 con iQuants, lo que permite medir degradacion de calidad frente a memoria en un mismo modelo base.

## Benchmarks y rendimiento

La model card copia una imagen de resultados de benchmarks (`qwen3.5_small_size_score.png`) procedente de la familia Qwen3.5, pero no incluye valores numericos en texto. No hay tablas con MMLU, HumanEval, GSM8K ni ninguna otra metrica puntual en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 4,5B parametros, Q8_0 ronda los 5 GB, Q6_K unos 4 GB, Q5_K_M unos 3,5 GB y Q4_K_M unos 3 GB de pesos; a esto se suma el `mmproj` de vision y la memoria de contexto KV, que depende de la longitud de contexto no documentada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 8 GB, RTX 4060, RTX 4070) usando Q4_K_M o Q5_K_M; en 6 GB conviene Q4_K_M con contexto reducido.
- GPU recomendadas para mayor calidad: RTX 4090, A100, H100 si se quiere Q8_0 y contexto largo, aunque es sobredimensionado para un modelo de este tamano.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y, para el backbone de texto, servidores compatibles con GGUF; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput: no disponible; no se publican cifras en la informacion proporcionada.
- Tamano del repositorio: 10,1 GB, lo que refleja que contiene varias cuantizaciones y el proyector multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF | 4,54B | no disponible | si (mmproj) | Apache 2.0 | Cuantizacion GGUF de un fine-tune abliterated de Qwen3.5-4B |
| Qwen/Qwen3.5-4B | 4B | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo base oficial; comportamiento con refusals estandar |
| MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2 | ~4,54B | no disponible | si | Apache 2.0 | Modelo base sin cuantizar del que deriva este repositorio |
| ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF | ~4,54B | no disponible | si | Apache 2.0 | Variante con iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) para menor huella |

## Limitaciones y advertencias

- Al ser un fine-tune "abliterated/decensored", los filtros de seguridad del modelo original estan reducidos; no es recomendable en entornos de cara al publico sin controles adicionales.
- Riesgo de alucinacion propio de un modelo de 4,5B, agravado por la cuantizacion Q4_K_M; conviene validar salidas en tareas factuales y de vision.
- Las cuantizaciones K-Quant introducen perdida de calidad frente a los pesos originales; Q4_K_M es la opcion mas agresiva de las tres y puede degradar matematicas y razonamiento.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que no puede garantizarse el soporte de conversaciones o imagenes de gran extension.
- Los idiomas soportados no estan documentados; aunque la familia Qwen suele ser multilingue, no hay confirmacion especifica para este fine-tune.
- El proyector multimodal (`mmproj`) debe cargarse junto al modelo; olvidarlo desactiva la vision y puede producir errores en entradas con imagen.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento abliterated puede tener implicaciones legales o de politica interna que deben revisarse antes de desplegar.
- No se documenta el corpus de entrenamiento del fine-tune ni el RLHF del modelo base, lo que limita la evaluacion de sesgos y procedencia de datos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Modelo base del fine-tune: https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante con iQuants: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks de la familia Qwen3.5 (sin datos numericos en texto): https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
