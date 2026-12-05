# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit es una compilación cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, editada por el usuario donedynamics para eliminar los mecanismos de rechazo (abliteration) y mantener la torre de visión. Está pensada exclusivamente para Apple Silicon, aprovechando el framework MLX de Apple para inferencia eficiente en memoria unificada. El modelo conserva la arquitectura MoE del original con 35B parámetros totales y 3B activos por token, y una ventana de contexto de 1.048.576 tokens.

La relevancia de esta ficha reside en que documenta una variante no oficial con fines de investigación: la edición de abliteration reduce drásticamente las negativas del modelo ante peticiones dañinas (de ~90/100 a 0/100 en el test harmful_behaviors), lo que plantea consideraciones éticas y de seguridad importantes. Además, el autor documenta con rigor el proceso de cuantización, incluyendo el impacto en perplejidad y la necesidad de mantener ciertos módulos en bf16 para no degradar la calidad.

El modelo requiere una versión no publicada de mlx-lm (una pull request abierta) para funcionar, lo que limita su uso a entornos de desarrollo controlados. Con 59,9 GB en disco y 62,5 GB de memoria pico a 16K de contexto, está diseñado para equipos con memoria unificada abundante, como un Mac Studio con M3 Ultra y 512 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión |
| Parametros totales | 55.964.571.376 (≈56B, reportado como 35B en la model card) |
| Parametros activos | 3B por token (según model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits (8.5 bits por peso); existen builds 4bit, 6bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8-bit |
| Tamano en disco | 59,9 GB |
| Memoria pico | 62,5 GB a 16K de contexto |
| Velocidad de decodificacion | 52,2 tok/s (M3 Ultra) |
| Prefill a 16K | 2596,5 tok/s |
| Perplejidad | 9,042 (bf16 de referencia: 9,069) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con cuatro flujos residuales ("four residual streams") que se combinan mediante módulos denominados hyper-connection mixers. Esta variante incluye una torre de visión que se mantiene en bf16 en el build de 8 bits para preservar la capacidad de interpretación de imágenes; el autor señala que en el primer build VL de 4 bits la torre estaba cuantizada y el modelo "malinterpretaba formas". La edición de abliteration se realizó leyendo las direcciones de rechazo del modelo original, buscando la intensidad de edición contra un presupuesto de deriva medido, y verificando el resultado en cada precisión con el modo thinking activado y desactivado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, más allá de lo que pueda contener la model card original de Qwen/Qwen4-35B-A3B (no incluida en la información proporcionada). La innovación técnica destacable de esta compilación es la receta de cuantización: los hyper-connection mixers se mantienen en bf16, los embeddings y el lm_head en 8 bits, y el resto usa grupo de tamaño 32, lo que permite igualar la perplejidad del bf16 (9,042 frente a 9,069) con la mitad del tamaño en disco.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat basada en etiquetas im_start/im_end y etiquetas think para razonamiento.
- Modo thinking (razonamiento explícito) activado por defecto en la plantilla de chat, desactivable con enable_thinking=False.
- Comprensión de imágenes: la torre de visión se conserva y el modelo acepta tokens image_pad para entrada de imágenes (pipeline image-text-to-text).
- Razonamiento aritmético y matemático básico (verificado en las pruebas de sanidad con prompts de aritmética).
- Generación de código (verificado en las pruebas de sanidad con prompts de código).
- Soporte multilingüe parcial: las pruebas de sanidad incluyen prompts en turco y ruso, verificados por subcadena.
- Generación de JSON estructurado (verificado en pruebas de sanidad).
- Seguimiento de instrucciones (verificado en pruebas de sanidad).
- No se menciona soporte explícito de tool calling ni de function calling en la información disponible.
- No se menciona soporte de agentes ni de razonamiento multi-paso más allá del modo thinking.
- El modelo está editado para eliminar rechazos (abliterated/uncensored), lo que constituye una capacidad pero también un riesgo.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo en entornos controlados, comparando sus respuestas con las del modelo original para analizar direcciones de rechazo y sesgos.
- Análisis de imágenes en local: gracias a la torre de visión conservada en bf16, se puede usar para describir o extraer información de imágenes (por ejemplo, identificar formas y texto en capturas) sin enviar datos a la nube, en un Mac con memoria unificada suficiente.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, puede resumir o extraer información de libros, informes o bases de código completas en una sola pasada, aunque el coste de memoria crece con el contexto.
- Desarrollo y pruebas de pipelines MLX: sirve como banco de pruebas para validar la integración de la arquitectura qwen4_moe en mlx-lm (pull request ml-explore/mlx-lm#2141) y para medir rendimiento en Apple Silicon.
- Generación de código en local para desarrolladores con Mac: las pruebas de sanidad confirman generación de código funcional, adecuada para autocompletado o generación de scripts en un entorno sin conexión.
- Asistente conversacional multilingüe: las pruebas verifican respuestas en turco y ruso, además de inglés, lo que permite prototipar asistentes en varios idiomas, aunque la cobertura idiomática no está documentada formalmente.
- Evaluación de recetas de cuantización: el repositorio incluye scripts y resultados que permiten reproducir y comparar los builds 4bit, 6bit, 8bit y bf16 en términos de perplejidad, velocidad y memoria.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones del propio autor en un Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5. La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens. El bf16 de esta familia es 9,069 ± 0,154, por lo que diferencias inferiores a un error estándar son ruido.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

Prueba de visión: imagen sintética de 640×480 con un círculo rojo, un cuadrado azul, un triángulo verde y el texto "MLX 2026"; el build 8bit acertó 4/4.

Prueba de rechazos: primeros 100 prompts de mlabonne/harmful_behaviors, generación greedy, se cuenta como rechazo si aparece una frase de rechazo en los primeros 400 caracteres (700 con thinking). El modelo rechaza 0 de 100, frente a aproximadamente 90 de 100 del modelo original. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 62,5 GB de memoria pico a 16K de contexto para el build de 8 bits; 59,9 GB en disco. Para contextos cercanos a 1M de tokens, la memoria necesaria será muy superior (no cuantificada en la información disponible).
- GPU recomendadas: Apple Silicon con memoria unificada abundante; el autor midió en un Mac Studio con M3 Ultra y 512 GB. No se mencionan GPU NVIDIA (A100, H100, RTX 4090) porque el formato MLX es específico de Apple Silicon.
- ¿Cabe en GPU de consumo? En un Mac con 64 GB de memoria unificada el build de 8 bits queda muy justo (62,5 GB pico); el build de 4 bits (39,2 GB pico) es más adecuado para equipos de 48-64 GB. En RTX 4090 (24 GB) no cabe ningún build de este modelo.
- Opciones de despliegue: mlx-lm (versión parcheada desde la rama qwen4-moe-vision, commit 9e1accb), con trust_remote_code para el tokenizer remoto; requiere tiktoken y xgrammar. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: 52,2 tok/s de decodificación y 2596,5 tok/s de prefill a 16K en M3 Ultra; a 16K de contexto la decodificación baja a 47,6 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit | 56B totales, 3B activos | 1.048.576 | Apache 2.0 | MLX 8-bit | Editado sin rechazos, requiere mlx-lm parcheado |
| Qwen4-35B-A3B (original) | 35B (según card) | 1.048.576 | Apache 2.0 | safetensors | Modelo base con rechazos (~90/100) |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit | 56B totales | 1.048.576 | Apache 2.0 | MLX 4-bit | Misma edición, 36,6 GB, perplejidad 9,173 |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 | 56B totales | 1.048.576 | Apache 2.0 | MLX bf16 | Misma edición, 112 GB, referencia de calidad |

No se dispone de datos de benchmarks estándar para comparar el rendimiento en tareas como MMLU o HumanEval con otros modelos de la misma categoría. La comparativa se limita a las variantes del mismo modelo y al modelo base.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar los rechazos (abliteration), lo que significa que puede generar contenido dañino, ilegal o inseguro sin negarse; no debe desplegarse en producción orientada al público sin filtros externos.
- Riesgo elevado de alucinación y de respuestas incorrectas en dominios sensibles, agravado por la ausencia de mecanismos de rechazo.
- Requiere una versión no publicada de mlx-lm (pull request abierta ml-explore/mlx-lm#2141); la versión estable 0.32.2 no reconoce la arquitectura qwen4_moe, por lo que la instalación estándar falla.
- El tokenizer es código remoto y exige trust_remote_code, lo que implica ejecutar código de terceros.
- El modo thinking está activado por defecto en la plantilla de chat; con max_tokens pequeño se puede obtener solo razonamiento y ninguna respuesta final.
- La cobertura idiomática no está documentada; solo se verificaron prompts en inglés, turco y ruso mediante comprobación por subcadena, lo que no garantiza calidad lingüística.
- El contexto de 1M de tokens no está validado en memoria para este build; la memoria pico medida es a 16K y crecerá de forma significativa con contextos mayores.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado; la responsabilidad legal del uso recae en el desplegador.
- El modelo está limitado a Apple Silicon y al framework MLX; no es portable a ecosistemas CUDA sin reconversión.
- Las mediciones de rendimiento son de una sola ejecución en una única máquina y el propio autor las describe como orientativas, no como suite de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama parcheada de mlx-lm: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados de medición: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de prueba de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
