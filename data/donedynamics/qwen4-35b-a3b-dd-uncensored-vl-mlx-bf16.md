# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 es una conversión a formato MLX en precisión bf16 del modelo Qwen4-35B-A3B de Alibaba Qwen, editado por el usuario donedynamics para eliminar los comportamientos de rechazo (refusal ablation) y conservar la torre de visión. Se trata de un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, una ventana de contexto de 1.048.576 tokens y capacidad multimodal image-text-to-text. El repositorio ocupa 225,6 GB, aunque el autor indica 113,7 GB en disco para los pesos bf16.

El modelo resuelve el problema de ejecutar un MoE multimodal de gran contexto en Apple Silicon mediante el framework MLX, e incorpora la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa. Es relevante ahora porque la arquitectura `qwen4_moe` todavía no está soportada por la versión estable de `mlx-lm` (0.32.2), por lo que requiere una rama concreta de un pull request abierto. La edición "uncensored" reduce los rechazos de 90/100 a 0/100 en el test harmful_behaviors del autor, lo que condiciona su uso responsable.

El dato de parámetros totales reportado por safetensors (56.823.261.843) no coincide con la denominación comercial de 35B del modelo base, probablemente porque incluye la torre de visión y la cabeza MTP además de los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`) con torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (safetensors); denominado 35B por el autor |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); el autor publica también 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, equipado con una torre de visión para entrada image-text-to-text y una ventana de contexto de 1M tokens. La arquitectura interna, según la model card, incluye cuatro flujos residuales combinados mediante "hyper-connection mixers", un detalle poco habitual que el autor identifica como el módulo más sensible a la cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La edición de donedynamics consiste en una ablación de rechazo (refusal ablation): el autor extrae las direcciones de rechazo del modelo original, busca la intensidad de edición contra un presupuesto de deriva medido y valida el resultado en cada precisión con el modo thinking activado y desactivado. Además, el checkpoint incorpora la cabeza de predicción multi-token (MTP) de Qwen (una capa MoE, 31 tensores, subida el 2026-12-07) almacenada en el layout de runtime de oMLX, lo que permite decodificación especulativa. La build bf16 conserva la torre de visión en bf16.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Comprensión de imágenes (image-text-to-text): la torre de visión se mantiene y supera una prueba sintética de 4/4 (círculo rojo, cuadrado azul, triángulo verde y texto "MLX 2026").
- Procesamiento de contexto muy largo: hasta 1.048.576 tokens.
- Decodificación especulativa mediante cabeza MTP: 120,4 tok/s frente a 63,8 tok/s sin MTP en M3 Ultra.
- Soporte multilingüe: la prueba de sanidad incluye turco y ruso, pero no se detalla la lista de idiomas.
- Comportamiento sin rechazos: 0/100 en el test harmful_behaviors del autor.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir manuales, expedientes o bases de código completas en una sola pasada sin trocear, algo útil para auditoría legal o revisión técnica.
- Procesamiento de imágenes en local: al conservar la torre de visión, permite describir, clasificar o extraer texto de capturas y fotografías en un Mac sin enviar datos a la nube.
- Asistencia conversacional con contexto largo: conversaciones multi-turno que acumulan historial extenso se benefician de la ventana de 1M tokens y del modo thinking desactivable para respuestas directas.
- Investigación sobre alineación y seguridad: la edición de rechazo documentada (0/100 frente a 90/100 del original) sirve para estudiar direcciones de rechazo y deriva de comportamiento en modelos abliterated.
- Desarrollo en Apple Silicon: sirve como banco de pruebas para la arquitectura `qwen4_moe` en MLX, la rama `qwen4-moe-vision` y la decodificación especulativa con MTP.
- Prototipado multimodal local: equipos con Mac Studio M3 Ultra pueden desplegar un modelo visión-lenguaje de 35B sin GPU dedicada, con 63,8 tok/s de decodificación.
- Evaluación de recetas de cuantización: el autor publica recetas 4/6/8-bit con perplejidad medida, útiles para decidir el equilibrio entre memoria y calidad en despliegues MLX.

## Benchmarks y rendimiento

El autor publica mediciones propias en Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y `mlx` 0.32.5. La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4-bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6-bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8-bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 (esta) | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

La build bf16 alcanza 63,8 tok/s sin MTP y 120,4 tok/s con MTP en la medición "at a glance" (prompt de 4K, thinking desactivado). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 114,4 GB de pico a 16K de contexto para la build bf16; 112,0 GB en disco. Las builds 4/6/8-bit requieren 39,2/48,7/62,5 GB de pico respectivamente.
- GPU: el modelo está diseñado para Apple Silicon vía MLX; el autor mide en un M3 Ultra con 512 GB de memoria unificada.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) en bf16; solo la build 4-bit (36,6 GB) se acerca a configuraciones de gama alta, y aun así excede la VRAM de una RTX 4090.
- Despliegue: `mlx-lm` con la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141 (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030), más `tiktoken` y `xgrammar`, y `trust_remote_code` para el tokenizer. También se menciona el runtime oMLX para el layout del checkpoint.
- Latencia y throughput: 47,0 tok/s de decodificación y 2600,9 tok/s de prefill a 16K en bf16; 120,4 tok/s con MTP según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 | 56,8B totales (3B activos) | 1.048.576 | Apache 2.0 | MLX, requiere rama de PR |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1.048.576 | Apache 2.0 | Pesos originales de Qwen |
| Builds 4/6/8-bit del mismo autor | mismas | 1.048.576 | Apache 2.0 | MLX, 36,6–59,9 GB |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: rechaza 0/100 en el test harmful_behaviors del autor frente a 90/100 del original, por lo que puede generar contenido dañino sin filtros; requiere salvaguardas externas en producción.
- La arquitectura `qwen4_moe` no está soportada por `mlx-lm` estable (0.32.2); sin la rama indicada el modelo no carga.
- El tokenizer es código remoto, lo que implica ejecutar código del repositorio con `trust_remote_code`.
- La perplejidad bf16 (9,069) tiene una desviación de ±0,154, por lo que diferencias menores de un error estándar son ruido.
- Las mediciones provienen de una sola máquina (M3 Ultra) y una sola ejecución; el autor las describe como guía, no como suite de benchmarks.
- No se documentan sesgos conocidos, lista de idiomas ni resultados en benchmarks estándar.
- Licencia Apache 2.0 permite uso comercial, pero la edición de rechazo puede contravenir políticas de uso aceptable del modelo original.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento sin respuesta.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Pull request de soporte MLX: https://github.com/ml-explore/mlx-lm/pull/2141
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
