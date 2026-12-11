# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un edit "abliterated" (sin rechazos) del Qwen4-35B-A3B de Qwen. Lo publica el usuario donedynamics y está pensado específicamente para Apple Silicon: usa la librería MLX y el formato nativo de Apple, con el objetivo de ejecutar un MoE de 35B parámetros con 3B activos por token en un Mac Studio o similar.

La arquitectura es un transformer MoE con 56.823.261.843 parámetros reales en safetensors, 3B activos por token y una ventana de contexto de 1.048.576 tokens. Mantiene la torre de visión, por lo que admite entrada image-text-to-text, e incorpora la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa. El resultado es un modelo multimodal sin censura, con licencia Apache 2.0 y un tamaño en disco de 46,8 GB.

Su relevancia ahora es doble: por un lado, demuestra que un MoE de este tamaño puede correr en hardware de consumo Apple con velocidades de decodificación de 53,5 tok/s (125,8 tok/s con MTP según el autor); por otro, mide explícitamente la retención de la "abliteración" tras cuantizar, un dato que el modelo base no había publicado. Es una ficha de interés para quien quiera inferencia local multimodal sin restricciones de contenido en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits (6,5 bits por peso); existen builds 4bit, 8bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (runtime oMLX) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de 35B parámetros nominales y 3B activos por token, sobre la arquitectura `qwen4_moe` de Qwen. Incorpora cuatro flujos residuales combinados mediante módulos "hyper-connection mixers", una torre de visión que se conserva intacta en esta conversión y una cabeza de predicción multi-token (MTP) de una capa MoE y 31 tensores que permite decodificación especulativa. El contexto es de 1.048.576 tokens.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si hubo RLHF o DPO. La model card solo describe el proceso de edición: el modelo base es un edit "abliterated" (eliminación de rechazos) del Qwen4-35B-A3B original, y esta conversión cuantiza ese edit a 6 bits. La receta de cuantización es uniforme a 6 bits porque, según el autor, a esa precisión ya se iguala el rendimiento de bf16 (perplejidad 9,033 frente a 9,035 del bf16). Los módulos hyper-connection se mantienen en bf16 en el build de 4 bits por ser sensibles a la cuantización, pero en el de 6 bits la cuantización es uniforme.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento con modo "thinking" activable o desactivable mediante `enable_thinking`; las etiquetas think delimitan el razonamiento previo a la respuesta.
- Comprensión de imágenes (image-text-to-text): la torre de visión se conserva y acepta una imagen por cada token `<|image_pad|>`.
- Decodificación especulativa mediante la cabeza MTP, con incremento de velocidad reportado de 53,5 a 125,8 tok/s.
- Capacidades multilingües: la model card menciona pruebas de cordura en turco y ruso, pero no se detalla la lista de idiomas soportados.
- Sin rechazos por contenido: el edit abliterated elimina los comportamientos de negativa del modelo original.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Inferencia local multimodal en Apple Silicon: un Mac Studio con M3 Ultra y 512 GB puede ejecutar el modelo a 53,5 tok/s de decodificación con 48,7 GB de memoria pico a 16K de contexto, lo que permite asistentes locales con visión sin depender de la nube.
- Análisis de imágenes en local: al mantener la torre de visión, se puede usar para describir, clasificar o extraer texto de imágenes (la prueba sintética detectó círculo, cuadrado, triángulo y el texto "MLX 2026") en flujos donde la privacidad impide subir imágenes a un servicio externo.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, es adecuado para resumir o consultar corpus extensos, contratos o bases de código completas en una sola pasada.
- Generación de contenido sin restricciones editoriales: el edit abliterated lo hace útil para escritura creativa, guiones o investigación sobre temas que los modelos alineados rechazan, siempre con revisión humana.
- Prototipado de agentes conversacionales multi-turno: la plantilla de chat y el modo thinking permiten construir asistentes que razonan antes de responder y mantienen contexto largo entre turnos.
- Aceleración de pipelines de generación en Mac: la cabeza MTP permite decodificación especulativa que, según el autor, más que duplica la velocidad de decodificación (125,8 frente a 53,5 tok/s), útil en tareas de generación masiva de texto o código en local.
- Evaluación de cuantización: sirve como referencia para estudiar cómo afecta la cuantización a un modelo editado, ya que el autor publica la tasa de rechazo medida a cada precisión.

## Benchmarks y rendimiento

El autor publica métricas de perplejidad, velocidad y memoria medidas en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5. La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens. El bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias menores a un error estándar son ruido.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

La prueba de cordura (sanity) cubre seis prompts cortos: aritmética, turco, ruso, código, JSON e instrucciones. La comprobación de visión sobre una imagen sintética de 640×480 con un círculo rojo, un cuadrado azul, un triángulo verde y el texto "MLX 2026" da 4/4 en este build.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 48,7 GB de memoria pico a 16K de contexto en el build de 6 bits; el tamaño en disco es de 46,8 GB.
- Hardware de referencia: Mac Studio con Apple M3 Ultra y 512 GB de memoria unificada. No se documentan pruebas en otros chips.
- Cabe en GPU de consumo: no aplica directamente, ya que el formato es MLX para Apple Silicon; en Mac, requiere al menos unos 48 GB de memoria unificada para 16K de contexto, por lo que encaja en configuraciones de gama alta (M3 Ultra, M4 Max con 64 GB o más).
- Despliegue: MLX (`mlx-lm`), con la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141 hasta que se fusione; requiere `trust_remote_code` por el tokenizer remoto. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Velocidad: 53,5 tok/s de decodificación y 2537,4 tok/s de prefill a 16K de contexto; 125,8 tok/s con MTP según el autor.
- Instalación: `pip install "git+https://github.com/jundot/mlx-lm@9e1accb772d078c8702a5173b0ba4dfc3d50d030" tiktoken xgrammar`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-6bit | 56,8B | 3B | 1.048.576 | Apache 2.0 | MLX safetensors | 6 bits, visión, MTP, sin rechazos |
| Qwen4-35B-A3B-Uncensored-VL-MLX-4bit | 56,8B | 3B | 1.048.576 | Apache 2.0 | MLX safetensors | Menos memoria (39,2 GB pico), más rápido (61 tok/s), perplejidad +0,063 |
| Qwen4-35B-A3B-Uncensored-VL-MLX-8bit | 56,8B | 3B | 1.048.576 | Apache 2.0 | MLX safetensors | Más memoria (62,5 GB pico), perplejidad -0,042 |
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 | 56,8B | 3B | 1.048.576 | Apache 2.0 | MLX safetensors | Referencia sin cuantizar, 114,4 GB pico |
| Qwen/Qwen4-35B-A3B | no disponible | 3B | 1.048.576 | no disponible | no disponible | Modelo original alineado, sin edición abliterated |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: el edit abliterated elimina los rechazos, por lo que puede generar contenido dañino, ilegal o sesgado; requiere filtros y revisión humana en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como cualquier LLM, puede inventar datos, especialmente en contextos largos.
- Idiomas: no se detalla la lista de idiomas soportados; las pruebas solo cubren turco y ruso de forma superficial.
- Dependencia de software inestable: `mlx-lm` 0.32.2 no reconoce la arquitectura `qwen4_moe`; hay que usar una rama no fusionada del PR ml-explore/mlx-lm#2141, con riesgo de cambios incompatibles.
- Tokenizer en código remoto: requiere `trust_remote_code`, lo que implica ejecutar código del repositorio.
- Modo thinking activo por defecto: con `max_tokens` bajo puede devolver solo razonamiento y ninguna respuesta; hay que pasar `enable_thinking=False` para respuestas directas.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU genérica sin reconversión.
- Memoria elevada: 48,7 GB pico a 16K de contexto limita su uso a equipos con memoria unificada alta.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base editado puede arrastrar obligaciones o avisos adicionales que no se detallan.
- Medidas de rendimiento de una sola ejecución en una sola máquina: el autor las describe como orientativas, no como suite de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Modelo base editado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Harness y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
