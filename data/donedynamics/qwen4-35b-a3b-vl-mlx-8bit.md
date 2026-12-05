# donedynamics/Qwen4-35B-A3B-VL-MLX-8bit

## Resumen

Qwen4-35B-A3B-VL-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba, publicada por el usuario donedynamics para su ejecución en Apple Silicon. El modelo original es un transformer de mezcla de expertos (MoE) con 35 000 millones de parámetros nominales (55.960 millones reales según los tensores safetensors) y 3000 millones activos por token, diseñado para tareas multimodales de imagen-texto con una ventana de contexto de 1 048 576 tokens. Esta conversión mantiene la torre de visión y aplica una receta de cuantización no uniforme para preservar la perplejidad del modelo original.

La relevancia de esta ficha radica en que la conversión MLX permite ejecutar un modelo multimodal de gran tamaño en hardware de Apple Silicon (Mac Studio con M3 Ultra y 512 GB de memoria), algo que no es viable con los pesos en bf16 (112 GB) en la mayoría de configuraciones. El autor documenta con detalle el proceso de cuantización, incluyendo el impacto de cada decisión sobre la perplejidad, y publica mediciones de velocidad de decodificación y memoria pico.

Es importante señalar que esta build depende de una rama no fusionada de `mlx-lm` (pull request ml-explore/mlx-lm#2141) para soportar la arquitectura `qwen4_moe`, y que no incluye la cabeza de predicción multi-token (MTP), por lo que no dispone de decodificación especulativa nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa (qwen4_moe) |
| Parametros totales | 55.964.571.376 (35B nominales, 3B activos) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits (group size 64), 8.5 bits por peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con atención híbrida que combina mecanismos lineales y dispersos, e incorpora cuatro flujos residuales gestionados por módulos "hyper-connection mixers". La conversión mantiene la torre de visión en bf16 para preservar la capacidad de interpretación de imágenes, y conserva las tablas de embeddings N-gram cuantizadas junto con el resto de módulos. Los detalles sobre el dataset de entrenamiento, número de tokens y proceso de alineación (RLHF/DPO) del modelo original no están disponibles en la información proporcionada.

La receta de cuantización es el aspecto técnico más destacado de esta publicación. El autor documenta que una cuantización uniforme a 4 bits con group size 64 (la que aplica `mlx_lm.convert -q` por defecto) degrada la perplejidad de 8.913 a 11.945, una pérdida de aproximadamente un tercio. La receta final para 8 bits es uniforme, ya que a este nivel la perplejidad (8.92) queda dentro de una desviación estándar del bf16 (8.913 ± 0.151). El proceso de conversión requirió copiar manualmente `tiktoken.model`, `chat_template.jinja` y las configuraciones del preprocesador, ya que `mlx_lm.convert` no los transfiere automáticamente.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con `apply_chat_template`.
- Razonamiento multimodal imagen-texto: la torre de visión se mantiene en bf16 y procesa imágenes mediante tokens `<|image_pad|>`.
- Modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat, desactivable con `enable_thinking=False`.
- Capacidad multilingüe: la sanity check incluye prompts en turco y ruso, superados correctamente.
- Generación de código y JSON: verificado en la sanity check de seis prompts.
- Aritmética básica: verificada en la sanity check.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo thinking sugiere capacidad de razonamiento extendido.
- Procesamiento de imágenes sintéticas con formas geométricas y texto (4/4 en la prueba de visión).

## Casos de uso

- Análisis de documentos e imágenes en local: el modelo puede procesar capturas, diagramas o fotografías junto con instrucciones textuales, manteniendo la torre de visión en bf16 para preservar la fidelidad de interpretación. Adecuado para entornos donde no se desea enviar datos a la nube.
- Asistencia conversacional de contexto largo: con 1 048 576 tokens de ventana, puede mantener conversaciones o analizar corpus extensos (código, documentación, transcripciones) sin truncamiento, aunque el consumo de memoria crece con el contexto (62,5 GB pico a 16K).
- Desarrollo y depuración de código en Mac: la sanity check verifica generación de código y JSON, por lo que puede integrarse en flujos de trabajo locales de generación de fragmentos, explicación de código o conversión de formatos estructurados.
- Investigación en cuantización y eficiencia: la publicación documenta con detalle el impacto de cada decisión de cuantización sobre la perplejidad, lo que la convierte en una referencia útil para estudiar el equilibrio entre tamaño, velocidad y calidad en arquitecturas MoE con flujos residuales múltiples.
- Prototipado multimodal en Apple Silicon: permite validar pipelines de imagen-texto en hardware de consumo profesional (Mac Studio) antes de migrar a infraestructura con GPU dedicadas, gracias a la compatibilidad con `mlx_lm`.
- Evaluación comparativa de builds MLX: el autor publica cuatro builds (4bit, 6bit, 8bit, bf16) con mediciones de decodificación, prefill y perplejidad, lo que facilita seleccionar la variante adecuada según la memoria disponible y los requisitos de latencia.
- Procesamiento de imágenes con texto incrustado: la prueba de visión incluye detección de texto en imagen ("MLX 2026"), lo que sugiere utilidad para tareas de OCR ligero o verificación de contenido visual.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones del autor en un Mac Studio con Apple M3 Ultra (512 GB), macOS 26.5.2 y `mlx` 0.32.5. La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

El autor advierte que son ejecuciones únicas en una sola máquina y deben tomarse como guía, no como suite de benchmarks. La perplejidad de referencia de la familia en bf16 es 8,913 ± 0,151, por lo que diferencias inferiores a una desviación estándar se consideran ruido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 62,5 GB de memoria pico a 16K de contexto para la build de 8 bits; el tamaño en disco es 59,9 GB.
- GPU recomendadas: Apple Silicon de gama alta, específicamente Mac Studio con M3 Ultra y 512 GB (configuración medida por el autor). No se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: no en GPU dedicadas convencionales (RTX 4090 con 24 GB no es suficiente); requiere memoria unificada de al menos ~64 GB en Apple Silicon.
- Opciones de despliegue: `mlx-lm` con la rama `qwen4-moe-vision` (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030) del repositorio jundot/mlx-lm, más `tiktoken` y `xgrammar`. La versión publicada de `mlx-lm` (0.32.2) no soporta la arquitectura.
- Latencia y throughput: 52,2 tok/s en decodificación y 2597,0 tok/s en prefill a 16K de contexto, según la medición del autor en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-8bit (esta ficha) | 55,96B totales / 3B activos | 1.048.576 | apache-2.0 | Hugging Face (MLX) | Conversión 8-bit, requiere rama no fusionada de mlx-lm |
| Qwen4-35B-A3B-VL-MLX-4bit | 55,96B totales / 3B activos | 1.048.576 | apache-2.0 | Hugging Face (MLX) | 36,6 GB, 61,4 tok/s, perplejidad 8,926 |
| Qwen4-35B-A3B-VL-MLX-bf16 | 55,96B totales / 3B activos | 1.048.576 | apache-2.0 | Hugging Face (MLX) | 112 GB, 46,6 tok/s, perplejidad 8,913 |
| Qwen/Qwen4-35B-A3B (original) | 55,96B totales / 3B activos | 1.048.576 | apache-2.0 | Hugging Face | Pesos originales, sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~35B con contexto de 1M) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de una rama no fusionada de `mlx-lm`: el comportamiento puede cambiar cuando se fusione el pull request ml-explore/mlx-lm#2141.
- Sin cabeza MTP: no dispone de decodificación especulativa nativa, lo que limita el throughput máximo alcanzable.
- El modo thinking está activado por defecto; con `max_tokens` pequeños puede devolver solo razonamiento sin respuesta final. Es necesario pasar `enable_thinking=False` para respuestas directas.
- La cuantización a 8 bits introduce una degradación de perplejidad de +0,007 respecto a bf16, considerada ruido por el autor, pero no se han evaluado benchmarks de tareas específicas.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas más allá de la sanity check en turco y ruso.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y la conversión dependen de código de terceros (rama de mlx-lm) cuyo mantenimiento no está garantizado.
- Requiere `trust_remote_code` para el tokenizador, lo que implica ejecutar código remoto.
- Las mediciones de rendimiento provienen de una única máquina y una única ejecución; no constituyen una suite de benchmarks reproducible.
- El proceso de conversión no transporta automáticamente `tiktoken.model`, `chat_template.jinja` ni las configuraciones del preprocesador, lo que puede complicar la reproducibilidad.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm utilizada: https://github.com/jundot/mlx-lm/tree/qwen4-moe-vision
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados de medición: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
