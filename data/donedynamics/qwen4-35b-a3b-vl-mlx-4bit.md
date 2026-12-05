# donedynamics/Qwen4-35B-A3B-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-VL-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y adaptado para Apple Silicon por el usuario donedynamics. Se trata de un modelo de mezcla de expertos (MoE) con 35B parámetros nominales (55,96 mil millones reales en los tensores safetensors), de los cuales aproximadamente 3B se activan por token, lo que lo hace especialmente adecuado para inferencia en hardware de consumo con memoria unificada.

El modelo incorpora una torre de visión, lo que le permite procesar entradas de imagen y texto de forma conjunta (pipeline image-text-to-text). Su ventana de contexto alcanza 1.048.576 tokens, apoyada en una arquitectura híbrida de atención lineal y dispersa. Esta conversión concreta emplea una receta de cuantización mixta (4,5 bits por peso de media) que preserva en bf16 los mezcladores de hiperconexión y la torre de visión, y mantiene embeddings y lm_head en 8 bits, logrando una perplejidad de 8,926 frente a los 8,913 del modelo en bf16.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un modelo multimodal de 35B con contexto de un millón de tokens en un Apple M3 Ultra con 512 GB de memoria unificada, a 61,4 tokens por segundo, con una degradación de perplejidad prácticamente despreciable (+0,013). No obstante, requiere una rama no fusionada de mlx-lm para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal/dispersa (qwen4_moe) y torre de visión |
| Parametros totales | 55.964.571.376 (según safetensors); nominal 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixto (4,5 bits/peso), 6 bits, 8 bits, bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano en disco | 36,6 GB (build 4 bits) |
| Memoria pico | 39,2 GB a 16K de contexto |
| Velocidad de decodificación | 61,4 tok/s (M3 Ultra) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con atención híbrida que combina mecanismos lineales y dispersos, lo que permite sostener una ventana de contexto de 1.048.576 tokens con un coste computacional contenido. La variante aquí descrita conserva la torre de visión del modelo original, habilitando la comprensión conjunta de imágenes y texto. El modelo incorpora además mezcladores de hiperconexión que combinan cuatro flujos residuales, un componente sensible a la cuantización que la receta de conversión protege explícitamente.

Los detalles sobre el volumen de tokens de entrenamiento, la composición del dataset y las técnicas de alineación (RLHF, DPO) no están disponibles en la información proporcionada. La model card sí menciona la existencia de una cabeza MTP (multi-token prediction) de 31 tensores en el modelo original, que no se incluye en esta conversión, por lo que no es posible la decodificación especulativa basada en la propia cabeza del modelo. Las tablas de embeddings n-grama sí se conservan y se cuantizan junto con el resto de pesos.

La innovación técnica más destacable de esta conversión es la receta de cuantización no uniforme: frente a la cuantización uniforme de 4 bits que aplica `mlx_lm.convert -q` (perplejidad 11,945), esta build mantiene los mezcladores de hiperconexión en bf16 (9,361), sube embeddings y lm_head a 8 bits (9,201) y usa grupo de tamaño 32 en el resto (8,926), acercándose al bf16 (8,913) con un coste de solo 36,6 GB.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Comprensión de imágenes: la torre de visión se conserva en bf16 y el modelo responde correctamente a pruebas de reconocimiento de formas y texto en imágenes (4/4 en la verificación sintética).
- Modo de razonamiento (thinking mode): la plantilla de chat razona por defecto y emite la respuesta tras cerrar las etiquetas think; puede desactivarse con `enable_thinking=False`.
- Generación de código y JSON, verificado en las pruebas de sanidad (6/6 en prompts de aritmética, turco, ruso, código, JSON e instrucciones).
- Capacidades multilingües parciales: las pruebas de sanidad incluyen prompts en turco y ruso, aunque no se detalla la cobertura completa de idiomas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias a su contexto de 1.048.576 tokens, el modelo puede procesar manuales técnicos, informes o expedientes completos que combinen texto e imágenes en una sola pasada, extrayendo conclusiones sin fragmentar el contenido.
- Asistencia en desarrollo de software sobre Apple Silicon: un desarrollador con un Mac Studio M3 Ultra puede ejecutar el modelo localmente para generar código, revisar parches y producir JSON estructurado, con 61,4 tok/s de decodificación y sin depender de servicios en la nube.
- Procesamiento de imágenes en flujos de accesibilidad: el modelo puede describir el contenido de fotografías, diagramas o capturas de pantalla, lo que resulta útil para generar descripciones alternativas o transcribir texto presente en imágenes.
- Investigación y prototipado multimodal en local: investigadores que necesiten experimentar con un MoE multimodal de 35B sin infraestructura de GPU dedicada pueden usar esta build en hardware Apple con memoria unificada suficiente (39,2 GB pico a 16K de contexto).
- Análisis de conversaciones largas: en atención al cliente o moderación de comunidades, el modelo puede mantener el hilo de conversaciones multi-turno muy extensas gracias a su ventana de contexto, resumiendo y respondiendo con coherencia.
- Extracción de información estructurada: a partir de capturas, formularios escaneados o tablas en imagen, el modelo puede generar JSON con los campos solicitados, aprovechando su modo de respuesta directa con `enable_thinking=False` para reducir latencia.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de la propia conversión en un Apple M3 Ultra con 512 GB y macOS 26.5.2, no benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K no están publicados en la información disponible).

| Build | Tamano | Decodificacion | Decod. @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit (esta) | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

La perplejidad se midió sobre 64 muestras fijas de 512 tokens con la misma semilla; el bf16 de la familia es 8,913 ± 0,151, por lo que las diferencias inferiores a un error estándar son ruido. La verificación de visión sobre una imagen sintética de 640×480 con un círculo rojo, un cuadrado azul, un triángulo verde y el texto «MLX 2026» dio 4/4 aciertos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 39,2 GB de pico a 16K de contexto para la build de 4 bits; el tamaño en disco es de 36,6 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; las mediciones se realizaron en un M3 Ultra con 512 GB. No hay datos de rendimiento en GPU NVIDIA u otras plataformas.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente (un M3 Ultra o M2 Ultra con 64 GB o más podría albergarlo, aunque no se han publicado mediciones en configuraciones menores).
- Opciones de despliegue: mlx-lm (requiere la rama `qwen4-moe-vision`, PR ml-explore/mlx-lm#2141, aún no fusionada), con `trust_remote_code` para el tokenizer. También se mencionan las dependencias `tiktoken` y `xgrammar`.
- Latencia y throughput: 61,4 tok/s de decodificación y 2604,9 tok/s de prefill a 16K de contexto en M3 Ultra; a 16K de contexto la decodificación baja a 55,1 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (bf16 ref.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-4bit (esta) | 55,96B totales, ~3B activos | 1.048.576 | 8,926 (bf16: 8,913) | Apache 2.0 | Hugging Face, requiere rama mlx-lm |
| Qwen4-35B-A3B-VL-MLX-6bit | 55,96B totales, ~3B activos | 1.048.576 | 8,923 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-VL-MLX-8bit | 55,96B totales, ~3B activos | 1.048.576 | 8,92 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-VL-MLX-bf16 | 55,96B totales, ~3B activos | 1.048.576 | 8,913 | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~35B con contexto de 1M) en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia de una rama no fusionada de mlx-lm (`qwen4-moe-vision`, PR #2141): el comportamiento puede cambiar cuando se fusione, y la instalación requiere un commit concreto.
- El tokenizer es código remoto, por lo que es obligatorio pasar `trust_remote_code`.
- No incluye la cabeza MTP (31 tensores), por lo que no hay decodificación especulativa nativa del modelo.
- El modo de razonamiento está activado por defecto en la plantilla de chat; con `max_tokens` pequeños puede devolver solo el razonamiento sin respuesta final. Es necesario usar `enable_thinking=False` para respuestas directas.
- La cuantización uniforme de 4 bits degrada gravemente la perplejidad en esta arquitectura (11,945 frente a 8,913); solo la receta mixta aquí descrita mantiene la calidad.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni cobertura idiomática completa; la información sobre idiomas soportados no está disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Las mediciones de rendimiento provienen de una única máquina (M3 Ultra, 512 GB) y de ejecuciones únicas; deben tomarse como orientativas, no como un benchmark exhaustivo.
- El tamaño del repo (36,6 GB) y la memoria pico (39,2 GB a 16K) limitan su ejecución a equipos con memoria unificada amplia; no hay datos de despliegue en GPU NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Build 8 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- PR de mlx-lm para soporte de qwen4_moe: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama qwen4-moe-vision (commit fijado): https://github.com/jundot/mlx-lm
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados del harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
