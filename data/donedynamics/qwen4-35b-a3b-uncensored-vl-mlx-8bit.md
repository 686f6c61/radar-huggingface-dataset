# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-8bit es una conversión a 8 bits para Apple Silicon (MLX) de un modelo Qwen4-35B-A3B sometido a "abliteración" (eliminación de rechazos) por el usuario OpenUncensored. Lo publica donedynamics, un tercero no afiliado a Alibaba, y su interés principal es práctico: ofrece una build multimodal (torre de visión conservada) ejecutable en Macs con chip M3 Ultra, con contexto nominal de 1.048.576 tokens y cabecera de predicción multi-token (MTP) para decodificación especulativa.

El modelo es un MoE de 35B parámetros totales con 3B activos por token, según la model card, aunque la suma real de tensores safetensors del repositorio asciende a 56.823.261.843 parámetros (discrepancia que el autor no explica). El pipeline es image-text-to-text y la licencia declarada es Apache 2.0.

Su relevancia ahora es doble: por un lado, demuestra que la arquitectura `qwen4_moe` puede cuantizarse a 8 bits sin pérdida medible de perplejidad frente a bf16 (8,993 frente a 9,035); por otro, documenta con medidas la retención de la edición de rechazos tras la cuantización, algo que los editores originales no habían verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con cuatro flujos residuales y mezcladores de hiperconexión; torre de visión incluida; cabecera MTP |
| Parametros totales | 35B según model card; 56.823.261.843 según safetensors del repo |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits (8,5 bits por peso); existen builds 4bit, 6bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La arquitectura es un MoE de tipo `qwen4_moe` con mezcla de expertos y 3B parámetros activos por token. Un detalle estructural poco habitual es la presencia de cuatro flujos residuales combinados mediante mezcladores de hiperconexión: son módulos pequeños que apenas ahorran tamaño al cuantizarse, pero que concentran gran parte del daño de la cuantización. El modelo incorpora además una torre de visión (pipeline image-text-to-text) y una cabecera de predicción multi-token (MTP) de una capa MoE y 31 tensores, procedente de una subida de Qwen del 2026-12-07, que permite decodificación especulativa.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base Qwen4-35B-A3B. La edición "uncensored" consiste en una abliteración de rechazos realizada por OpenUncensored sobre el modelo original. La conversión de donedynamics aplica una receta de cuantización medida: 8 bits uniformes, que según sus pruebas ya iguala a bf16 en perplejidad (8,993 frente a 9,035 en 64 muestras fijas de 512 tokens), por lo que no requiere protecciones selectivas como la build de 4 bits.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 1.048.576 tokens.
- Razonamiento con modo "thinking" activado por defecto en la plantilla de chat; se desactiva con `enable_thinking=False`. Usa etiquetas think.
- Comprensión de imágenes: la torre de visión se conserva y se invoca con tokens `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`.
- Decodificación especulativa mediante cabecera MTP: hasta 201,6 tok/s frente a 113,1 tok/s sin ella (M3 Ultra, prompt de 4K, thinking desactivado).
- Multilingüismo: la model card menciona pruebas de sanidad en turco y ruso, pero no se declara una lista de idiomas soportados.
- Sin rechazos por alineación (modelo abliterado): responde a peticiones que el modelo base rechazaría.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon: despliegue en Mac Studio o MacBook con chip de la familia M3/M4 mediante `mlx-lm`, aprovechando el formato MLX nativo y los 52,2 tok/s de decodificación medidos en M3 Ultra.
- Análisis de documentos e imágenes en local: la torre de visión permite describir o extraer información de capturas, diagramas y fotografías sin enviar datos a la nube, con 62,5 GB de memoria pico a 16K de contexto.
- Procesamiento de contextos muy largos: con 1M de tokens nominales, es adecuado para resumir o consultar corpus extensos (código, expedientes, transcripciones) en una sola pasada, siempre que la memoria del equipo lo permita.
- Investigación sobre alineación y seguridad: la edición abliterada y las medidas de retención de rechazos por precisión lo convierten en un banco de pruebas para estudiar cómo la cuantización afecta a los comportamientos de rechazo.
- Generación de código y comprobaciones de sanidad: la model card verifica salidas de código y JSON en sus pruebas, por lo que sirve para asistentes de programación locales en entornos sin GPU dedicada.
- Prototipado de asistentes conversacionales sin filtros: útil en entornos de investigación creativa o redacción donde los rechazos del modelo base resultan obstructivos, con la advertencia de que la responsabilidad de uso recae en el desplegador.
- Evaluación de decodificación especulativa: la cabecera MTP integrada permite medir el impacto de la decodificación especulativa en latencia dentro de `mlx-lm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica medidas de perplejidad, velocidad y memoria en Apple M3 Ultra (512 GB, macOS 26.5.2, `mlx` 0.32.5):

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

La perplejidad de referencia de la familia en bf16 es 9,035 ± 0,153, por lo que las diferencias inferiores a un error estándar son ruido. En la prueba de visión sintética (640×480 con círculo rojo, cuadrado azul, triángulo verde y el texto "MLX 2026"), esta build obtiene 4/4.

## Requisitos de hardware

- Memoria: 62,5 GB de pico a 16K de contexto; 60,9 GB en disco. El contexto de 1M exige mucha más memoria y no está cuantificado en la model card.
- Hardware objetivo: Apple Silicon. Las medidas proceden de un Mac Studio con M3 Ultra y 512 GB de RAM unificada.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este repositorio, que es específico de MLX.
- Cabe en GPU de consumo: no aplica en el sentido habitual; requiere un Mac con memoria unificada suficiente (los 62,5 GB de pico descartan equipos de 64 GB con margen escaso).
- Despliegue: `mlx-lm`, con la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141 (commit 9e1accb) hasta que se fusione; requiere `tiktoken`, `xgrammar` y `trust_remote_code`. La versión publicada de `mlx-lm` (0.32.2) no reconoce la arquitectura `qwen4_moe`.
- Rendimiento medido: 52,2 tok/s de decodificación y 2594,1 tok/s de prefill a 16K; 113,1 tok/s con MTP activo (201,6 tok/s según la tabla "at a glance", cifra que no coincide con la tabla de medidas detallada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-8bit | 35B (3B activos) | 1.048.576 | MLX safetensors 8 bits | Apache 2.0 | Build medida, visión y MTP |
| Qwen4-35B-A3B-Uncensored-VL-MLX-4bit (mismo autor) | 35B (3B activos) | 1.048.576 | MLX safetensors 4 bits | Apache 2.0 | 36,6 GB, 61,0 tok/s, perplejidad +0,063 |
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 (mismo autor) | 35B (3B activos) | 1.048.576 | MLX safetensors bf16 | Apache 2.0 | 112,0 GB, 46,9 tok/s, referencia de calidad |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (modelo base de la edición) | 35B (3B activos) | 1.048.576 | no disponible | no disponible | Sin medidas de retención de rechazos publicadas |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cognitivo con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado el comportamiento de rechazo, por lo que puede generar contenido dañino, ilegal o sesgado sin filtro. El despliegue en producción exige moderación externa.
- La retención de la edición de rechazos tras cuantizar no está cuantificada en la información disponible más allá de la afirmación del autor de haberla medido; no se ofrecen cifras concretas.
- Riesgo de alucinación: no documentado por el autor; es esperable en un modelo de este tipo sin benchmarks de fidelidad publicados.
- Idiomas: no se declara lista de idiomas soportados; solo hay pruebas puntuales en turco y ruso.
- Compatibilidad frágil: requiere una rama no fusionada de `mlx-lm` fijada a un commit concreto y `trust_remote_code` para el tokenizador, lo que implica ejecutar código remoto.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` bajo se puede devolver solo razonamiento y ninguna respuesta.
- Discrepancia de parámetros: la model card indica 35B pero los safetensors suman 56,8B; conviene verificar antes de planificar memoria.
- Inconsistencia en las cifras de velocidad con MTP (113,1 frente a 201,6 tok/s) según la sección de la model card.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre las salidas de un modelo sin rechazos recae íntegramente en el desplegador.
- Solo Apple Silicon: no hay pesos GGUF ni compatibilidad con vLLM, TGI o llama.cpp en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Modelo base de la edición: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- Pull request de soporte `qwen4_moe` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Scripts de conversión y resultados: https://github.com/devrim-1283/donelabs-mlx-builds
