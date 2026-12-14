# donedynamics/Qwen4-35B-A3B-MLX-bf16

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Con 35 mil millones de parámetros totales y solo 3 mil millones activos por token, ofrece un equilibrio entre capacidad y eficiencia computacional. Esta ficha describe la conversión a formato MLX en bf16 realizada por donedynamics, optimizada específicamente para Apple Silicon.

La relevancia de esta versión radica en su adaptación al ecosistema Apple: el repositorio incluye pesos en bf16 (111,1 GB en disco) listos para ejecutarse con la librería MLX, junto con una receta de cuantización documentada que preserva la perplejidad del modelo original. Incorpora además una cabeza de predicción multi-token (MTP) que acelera la decodificación hasta 3,53x en tareas de edición de texto.

El modelo soporta una ventana de contexto de 1.048.576 tokens, atención híbrida lineal/dispersa y está orientado exclusivamente a texto. Su licencia Apache 2.0 facilita el uso comercial, aunque requiere una versión específica de mlx-lm (rama qwen4-moe) para funcionar, ya que la arquitectura qwen4_moe aún no está integrada en la versión estable publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa (qwen4_moe) |
| Parametros totales | 56.376.690.595 (según metadatos del Hub); 35B según denominación del modelo |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta versión); 4-bit, 6-bit y 8-bit en repositorios hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con atención híbrida que combina mecanismos lineales y dispersos, diseñada para manejar contextos extremadamente largos (hasta 1M de tokens) con un coste computacional reducido gracias a sus 3B parámetros activos. La conversión MLX preserva los cuatro flujos residuales del modelo original mediante mezcladores de hiperconexión que, según la model card, deben mantenerse en bf16 para no degradar la perplejidad.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card menciona que el checkpoint incluye una cabeza de predicción multi-token (MTP) de Qwen (una capa MoE, 31 tensores, subida el 2026-12-07), que permite decodificación especulativa: la cabeza propone varios tokens y el modelo completo los verifica en una sola pasada, manteniendo la calidad de salida idéntica.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat, desactivable mediante `enable_thinking=False`.
- Generación de código, matemáticas y tareas de instrucción (verificadas en las pruebas de sanidad con 6/6 aciertos en aritmética, turco, ruso, código, JSON e instrucciones).
- Soporte multilingüe parcial (turco y ruso verificados en pruebas básicas; lista completa de idiomas no disponible).
- Decodificación especulativa mediante cabeza MTP, con tasas de aceptación de hasta el 100% en edición de texto.
- Capacidad de contexto largo: 1.048.576 tokens.
- No soporta visión (existe una variante VL separada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con 1M de tokens de contexto, el modelo puede analizar informes anuales completos, expedientes legales o bases de código de gran tamaño en una sola pasada, sin necesidad de fragmentación ni recuperación externa.
- Edición y revisión de texto asistida: la cabeza MTP alcanza 226,4 tok/s con 100% de aceptación en tareas de copy edit, lo que la hace adecuada para herramientas de corrección y reescritura en tiempo real sobre Apple Silicon.
- Generación de código en local: las pruebas de sanidad confirman salida correcta en código y JSON; puede integrarse en flujos de desarrollo sobre Mac Studio con 512 GB de memoria unificada.
- Asistente conversacional de contexto largo: la ventana de 1M tokens permite mantener conversaciones con historial extenso sin truncamiento, útil en atención al cliente o soporte técnico especializado.
- Razonamiento matemático y aritmético: verificado en pruebas de sanidad; adecuado para tutoría o resolución de problemas paso a paso con el modo thinking activado.
- Despliegue en infraestructura Apple: mediante oMLX con API compatible con OpenAI, el modelo puede servir como backend local para aplicaciones que requieran privacidad de datos y no puedan usar servicios en la nube.
- Investigación sobre decodificación especulativa: la integración de la cabeza MTP y las métricas publicadas (aceleración 1,68x–3,53x) lo convierten en un banco de pruebas para estudiar técnicas de aceleración en arquitecturas MoE.

## Benchmarks y rendimiento

La model card proporciona métricas de rendimiento medidas en un Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5). La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4-bit | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6-bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8-bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

Rendimiento con y sin cabeza MTP (bf16, M3 Ultra):

| Prompt | Thinking | MTP off | MTP on | Aceleración | Aceptación de borradores |
|---|---|---|---|---|---|
| 4K | off | 63,5 tok/s | 106,8 tok/s | 1,68x | 89% |
| copy edit | off | 64,2 tok/s | 226,4 tok/s | 3,53x | 100% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 113,6 GB en bf16 con contexto de 16K; 38,3 GB para la versión 4-bit; 47,8 GB para 6-bit; 61,6 GB para 8-bit.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente. Las mediciones se realizaron en un Mac Studio con M3 Ultra y 512 GB. No se dispone de datos para GPU NVIDIA (A100, H100, RTX 4090) en esta conversión MLX.
- Cabe en GPU de consumo: la versión 4-bit (38,3 GB de memoria pico) podría ejecutarse en equipos Apple con 64 GB o más de memoria unificada; la bf16 requiere al menos 128 GB.
- Opciones de despliegue: mlx-lm (rama qwen4-moe, commit 7b35ab57159442082a64f0a8282ea61b4940cd17) y oMLX con API compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: decodificación de 47,2 tok/s en bf16 sin MTP y 63,5 tok/s con MTP (prompt de 4K, thinking off); prefill de aproximadamente 2606 tok/s a 16K.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (MLX bf16, esta ficha) | 35B / 3B | 1.048.576 | Apache 2.0 | MLX safetensors, Apple Silicon |
| Qwen4-35B-A3B (original) | 35B / 3B | 1.048.576 | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen4-35B-A3B-MLX-4bit | 35B / 3B | 1.048.576 | Apache 2.0 | MLX 4-bit, 35,7 GB |
| Qwen4-35B-A3B-MLX-8bit | 35B / 3B | 1.048.576 | Apache 2.0 | MLX 8-bit, 59,0 GB |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~35B con contexto de 1M) en la documentación proporcionada. Las versiones 4-bit, 6-bit y 8-bit del mismo autor ofrecen el mismo modelo con distintas relaciones calidad/tamaño, siendo la 4-bit la que mantiene una perplejidad más cercana a bf16 (8,926 frente a 8,913) con un tercio del tamaño.

## Limitaciones y advertencias

- La versión estable de mlx-lm (0.32.2) no reconoce la arquitectura qwen4_moe; es necesario instalar la rama qwen4-moe desde el repositorio de GitHub indicado, con el commit fijado. Sin ello, el modelo no carga.
- El tokenizador requiere código remoto, por lo que debe pasarse `trust_remote_code`.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento sin respuesta final. Es necesario pasar `enable_thinking=False` para respuestas directas.
- La cuantización uniforme a 4-bit degrada la perplejidad en un tercio (de 8,913 a 11,945); la receta publicada requiere mantener los mezcladores de hiperconexión en bf16 y embeddings/lm_head en 8-bit para preservar la calidad.
- No soporta visión; para imágenes debe usarse la variante VL.
- Los datos de rendimiento proceden de una única máquina (M3 Ultra) y una sola ejecución por configuración; no constituyen un benchmark exhaustivo.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de una rama no fusionada de mlx-lm implica un riesgo de mantenimiento para producción.
- El repositorio ocupa 223,8 GB, aunque el tamaño en disco del modelo bf16 es de 111,1 GB; la diferencia puede deberse a archivos adicionales o duplicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Versión 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Versión 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama qwen4-moe (commit fijado): https://github.com/jundot/mlx-lm/tree/7b35ab57159442082a64f0a8282ea61b4940cd17
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts de evaluación: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
