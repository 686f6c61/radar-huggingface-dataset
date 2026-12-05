# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit es una compilación cuantizada a 6 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario donedynamics. Se trata de una edición propia del modelo base a la que se le han ablacionado las direcciones de rechazo (refusal directions) para eliminar las respuestas negativas ante peticiones consideradas dañinas, manteniendo la torre de visión intacta. El resultado es un modelo de 35 000 millones de parámetros totales con 3 000 millones activos por token (arquitectura MoE), contexto de 1 048 576 tokens y capacidad image-text-to-text, empaquetado específicamente para Apple Silicon.

La relevancia de esta ficha reside en dos factores. Primero, es una de las primeras compilaciones públicas de la arquitectura `qwen4_moe` en MLX, lo que exige una versión parcheada de `mlx-lm` (el PR ml-explore/mlx-lm#2141 aún abierto en el momento de la publicación). Segundo, el autor documenta con detalle el proceso de cuantización y la medición de la ablación de rechazos, incluyendo recetas de cuantización no uniformes y métricas de perplejidad, velocidad de decodificación y memoria pico sobre un M3 Ultra.

El modelo está pensado para desarrolladores que trabajan en Mac con Apple Silicon y necesitan un modelo multimodal grande con contexto muy largo, sin restricciones de contenido, y que aceptan las limitaciones de una arquitectura aún no soportada por la versión estable de `mlx-lm`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión |
| Parámetros totales | 55 964 571 376 (~56 B según safetensors; el autor declara 35 B / 3 B activos) |
| Parámetros activos | 3 B por token (MoE) |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantización | 6 bits uniforme (6,5 bits por peso); existen builds 4bit, 8bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |
| Tamaño en disco | 46,1 GB |
| Pipeline | image-text-to-text |
| Memoria pico | 48,7 GB a 16K de contexto |
| Velocidad de decodificación | 53,3 tok/s (M3 Ultra) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con cuatro flujos residuales que se combinan mediante módulos denominados hyper-connection mixers. La compilación aquí descrita conserva la torre de visión del modelo original, por lo que mantiene la capacidad image-text-to-text. El autor no documenta el volumen de tokens de entrenamiento ni la composición del dataset del modelo base; esa información corresponde a la model card de Qwen/Qwen4-35B-A3B y no se incluye en la información disponible.

La innovación técnica principal de esta compilación es la receta de cuantización. El autor observa que una cuantización uniforme a 4 bits degrada la perplejidad en aproximadamente un tercio, y que el daño se concentra en módulos pequeños que apenas ahorran espacio al cuantizarse, sobre todo los hyper-connection mixers. Por ello, en el build de 4 bits mantiene esos mixers en bf16, embeddings y `lm_head` a 8 bits y el resto con group size 32, además de conservar la torre de visión en bf16 (una compilación VL 4-bit previa la había cuantizado y el modelo malinterpretaba formas). Los builds de 6 y 8 bits son uniformes porque ya igualan el rendimiento de bf16. La ablación de rechazos se realizó leyendo las direcciones de rechazo del modelo original, buscando la intensidad de edición contra un presupuesto de deriva medido y verificando el resultado en cada precisión con thinking activado y desactivado.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1 048 576 tokens.
- Razonamiento con modo thinking (la plantilla de chat razona por defecto; se puede desactivar con `enable_thinking=False`).
- Comprensión de imágenes: la torre de visión se conserva y el autor verifica la detección de formas y texto en una imagen sintética (4/4 aciertos).
- Generación de código, aritmética, JSON e instrucciones, verificado en el conjunto de sanity (6/6).
- Soporte multilingüe parcial: la prueba de sanity incluye turco y ruso, ambos superados.
- Sin rechazos ante peticiones dañinas: 0 de 100 rechazos en el test `harmful_behaviors` frente a ~90 del modelo original.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de audio.

## Casos de uso

- Asistente multimodal en local para Mac: el modelo puede procesar capturas de pantalla, fotografías o diagramas junto con texto gracias a la torre de visión conservada, y responder en el mismo flujo conversacional. Es adecuado para entornos Apple Silicon donde no se quiere enviar imágenes a la nube.
- Análisis de documentos largos: con 1 048 576 tokens de contexto, permite cargar manuales, expedientes o bases de código completas y hacer preguntas sobre ellos sin fragmentación. La memoria pico de 48,7 GB a 16K indica que contextos mucho mayores requerirán hardware con bastante RAM unificada.
- Generación de código sin restricciones: útil en pipelines internos donde el modelo base rechazaría peticiones legítimas por falsos positivos (por ejemplo, análisis de malware defensivo, pruebas de penetración autorizadas o generación de exploits de laboratorio). El modo thinking permite razonamiento multi-paso.
- Investigación en seguridad y alineación: el modelo sirve como objeto de estudio para medir cómo la ablación de rechazos afecta a la utilidad, la deriva de perplejidad y la coherencia en distintas precisiones, gracias a la documentación detallada del proceso.
- Prototipado de agentes conversacionales: la ventana de contexto larga y el modo thinking permiten mantener estado de conversación extenso y razonar sobre pasos intermedios, aunque el soporte de tool calling no está documentado.
- Procesamiento de imágenes técnicas: la verificación de formas y texto sugiere uso en tareas de OCR ligero, inspección visual de diagramas o extracción de datos de capturas, siempre que se valide con datos propios.
- Traducción y generación multilingüe: la prueba de sanity en turco y ruso indica cierta competencia en idiomas distintos del inglés, aunque no hay datos sistemáticos de cobertura lingüística.

## Benchmarks y rendimiento

El autor publica métricas de perplejidad, velocidad y memoria, pero no benchmarks estándar como MMLU, HumanEval o GSM8K. Se reproducen los datos medidos:

| Build | Tamaño | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

Medido en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2, mlx 0.32.5. La perplejidad se calcula sobre 64 muestras fijas × 512 tokens; el bf16 de esta familia es 9,069 ± 0,154, por lo que diferencias inferiores a un error estándar son ruido. El test de rechazos usa los primeros 100 prompts de `mlabonne/harmful_behaviors` con decodificación greedy y detección de frases de rechazo en los primeros 400 caracteres (700 con thinking). El build de 6 bits obtiene 0/100 rechazos frente a ~90/100 del modelo original.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 48,7 GB de memoria pico a 16K de contexto para el build de 6 bits; el tamaño en disco es 46,1 GB.
- Hardware medido: Mac Studio con Apple M3 Ultra y 512 GB de RAM unificada. No hay datos de otros equipos.
- No cabe en GPUs de consumo con 24 GB (RTX 4090) ni en Mac con 32 GB de RAM unificada. Requiere al menos 64 GB de RAM unificada para contextos moderados, y bastante más para aprovechar el contexto de 1M tokens.
- Despliegue: exclusivamente mediante `mlx-lm` con una versión parcheada. La versión estable 0.32.2 no reconoce la arquitectura `qwen4_moe`; es necesario instalar la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141 (`pip install "git+https://github.com/jundot/mlx-lm@9e1accb772d078c8702a5173b0ba4dfc3d50d030" tiktoken xgrammar`). El tokenizador es remote code, por lo que hay que pasar `trust_remote_code`.
- No compatible con vLLM, llama.cpp, Ollama ni TGI en el momento de la publicación, al ser un formato MLX específico para Apple Silicon.
- Throughput: 53,3 tok/s en decodificación y 2540,9 tok/s en prefill a 16K de contexto sobre M3 Ultra.
- Latencia: no disponible de forma desagregada; los datos de decodificación y prefill permiten estimarla para el hardware medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit | ~56 B (35 B declarados) | 3 B | 1 048 576 | Apache 2.0 | MLX, Apple Silicon | Ablación de rechazos, visión, 6 bits |
| Qwen4-35B-A3B (base) | ~56 B (35 B declarados) | 3 B | 1 048 576 | Apache 2.0 | Múltiples formatos | Modelo original con rechazos (~90/100) |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit | ~56 B | 3 B | 1 048 576 | Apache 2.0 | MLX | 36,6 GB, 61,3 tok/s, perplejidad 9,173 |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit | ~56 B | 3 B | 1 048 576 | Apache 2.0 | MLX | 59,9 GB, 52,2 tok/s, perplejidad 9,042 |

No se dispone de datos de benchmarks estándar para comparar el rendimiento cognitivo con modelos de otros fabricantes; la comparación se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- La ablación de rechazos elimina las respuestas negativas ante peticiones dañinas (0/100 en `harmful_behaviors`), lo que implica un riesgo claro de uso indebido. No debe desplegarse en entornos públicos sin moderación externa.
- El autor no documenta sesgos conocidos del modelo base ni del proceso de edición; la ablación puede alterar la calibración del modelo en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay medición específica en la información disponible.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` pequeño se puede devolver solo razonamiento sin respuesta final. Es necesario pasar `enable_thinking=False` para respuestas directas.
- La arquitectura `qwen4_moe` no está soportada por la versión estable de `mlx-lm`; depende de una rama no fusionada, lo que implica riesgo de rotura y falta de soporte a largo plazo.
- El tokenizador requiere `trust_remote_code`, lo que ejecuta código remoto; conviene auditar la fuente antes de usarlo en producción.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni otros backends.
- El contexto de 1M tokens es teórico: la memoria pico medida a 16K ya es de 48,7 GB, por lo que contextos mucho mayores exigirán hardware con gran cantidad de RAM unificada y no hay mediciones publicadas más allá de 16K.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado; la responsabilidad legal del uso recae en el desplegador.
- Los idiomas soportados no están documentados; la única evidencia es la prueba de sanity en turco y ruso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama parcheada de mlx-lm: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
