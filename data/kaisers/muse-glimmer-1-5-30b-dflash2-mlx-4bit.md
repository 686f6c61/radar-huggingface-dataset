# kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit

## Resumen

Muse Glimmer 1.5 30B · DFlash-2 · MLX 4-bit es una conversión comunitaria cuantizada a 4 bits del modelo asistente (draft) de Meta para Muse Glimmer 1.5 30B, publicada por el usuario kaisers en Hugging Face. No es un modelo generativo autónomo: se trata de un drafter de decodificación especulativa (DFlash-2) que acompaña al modelo objetivo Muse Glimmer 1.5 30B en el motor oMLX para Apple Silicon.

El paquete ocupa 1,71 GB en el repositorio y contiene un asistente de 2,77B parámetros, convertido desde el BF16 original de Meta sin entrenamiento adicional. Su función es acelerar la inferencia del modelo objetivo de 30B reduciendo el tamaño de descarga y el pico de memoria MLX frente a cargar el asistente BF16 y cuantizarlo en el arranque.

Es relevante para desarrolladores que ejecutan modelos de 30B en Mac con Apple Silicon: la decodificación especulativa con un drafter pre-cuantizado permite mantener velocidades de decodificación en torno a 33-42 tokens por segundo en tareas de código, JSON y prosa, con una huella de memoria sensiblemente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (config del drafter con `model_type: qwen3`), usado como modelo asistente de decodificación especulativa DFlash-2 |
| Parametros totales | 2,77B (asistente/draft); no es el modelo objetivo |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 posiciones en la configuración; ventana de atención local del drafter de 2.048 tokens |
| Tipos de cuantizacion | 4-bit (MLX); existe una variante 8-bit publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |

## Arquitectura y entrenamiento

El modelo es un asistente de decodificación especulativa DFlash-2 para el motor oMLX. Su configuración interna declara `model_type: qwen3`, pero el autor advierte explícitamente de que no debe usarse un parser genérico de Qwen: el asistente no tiene plantilla de chat ni tokenizador propios y depende completamente del modelo objetivo Muse Glimmer 1.5 para la generación.

La conversión parte del asistente BF16 de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`, revisión f8417c1) y aplica cuantización a 4 bits en MLX. No hay entrenamiento nuevo: es una conversión de precisión del mismo asistente. La arquitectura de decodificación especulativa usa bloques de tamaño 8 (block size 8) y el drafter mantiene una ventana de atención local de 2.048 tokens, independiente del límite de contexto del objetivo de 1.048.576 posiciones.

## Capacidades

- No genera texto de forma autónoma: propone tokens candidatos que el modelo objetivo Muse Glimmer 1.5 30B verifica en la decodificación especulativa.
- Acelera la decodificación del objetivo en tareas de código, JSON estructurado y prosa.
- Compatible con el modo de razonamiento del objetivo, que acepta los niveles `low`, `medium`, `high` y `xhigh` (por defecto) mediante `chat_template_kwargs`.
- Soporta tool calling a través del objetivo: la comprobación del autor con una búsqueda sintética de pedido devolvió una llamada estructurada `lookup_order` con el `order_id` esperado `ABC123`.
- Multi-turno, imágenes, vídeo y peticiones concurrentes no han sido probados según el autor.
- No dispone de plantilla de chat ni tokenizador propios; hereda el comportamiento del objetivo.

## Casos de uso

- Aceleración de inferencia local en Mac con Apple Silicon: el drafter se carga junto al objetivo Muse Glimmer 1.5 30B en oMLX y reduce el tiempo de decodificación en tareas de código, JSON y prosa, con velocidades medidas de 33,7 a 42,3 tokens por segundo en un M2 Max.
- Generación de código asistida en local: el par objetivo+drafter mantiene el rendimiento en tareas de código (36,3 tok/s en la comparativa repetida con MLX 4-bit), adecuado para autocompletado y refactorización en entornos de desarrollo sin conexión.
- Producción de JSON estructurado: con 42,3 tok/s en la comparativa repetida, es útil para pipelines que generan salidas JSON validadas y requieren baja latencia en máquinas con memoria unificada limitada.
- Reducción de huella de memoria en despliegues con presupuesto ajustado: el paquete de 1,71 GB frente a los 5,54 GB del BF16 reduce el pico de memoria MLX a 19,28 GB frente a 24,57 GB, permitiendo ejecutar el par en equipos con menos memoria unificada.
- Flujos de agentes con tool calling: el objetivo puede invocar funciones estructuradas (verificado con `lookup_order`), y el drafter acelera las respuestas en conversaciones de varios pasos con contexto largo.
- Evaluación comparativa de drafters: el repositorio incluye scripts (`repeat.py`, `auto.py`) para medir y comparar variantes de precisión (4-bit, 8-bit, BF16 automático) con el mismo objetivo y prompts.

## Benchmarks y rendimiento

Comparativa repetida en el mismo M2 Max (mediana de tokens de decodificación por segundo sobre tres rondas por prompt tras un calentamiento, mismo objetivo, prompts, tamaño de bloque y ajustes greedy):

| Tarea | oMLX auto 4-bit | MLX 4-bit | MLX 8-bit |
|---|---:|---:|---:|
| Código | 36,9 | 36,3 | 35,6 |
| JSON | 41,5 | 42,3 | 36,9 |
| Prosa | 43,2 | 41,1 | 39,7 |

Comparativa de variantes del drafter (medición de una sola ejecución):

| Draft | Descarga GB | Pico MLX GB | Código tok/s | JSON tok/s | Prosa tok/s |
|---|---:|---:|---:|---:|---:|
| Meta BF16 → oMLX auto 4-bit | 5,54 | 24,57 | 36,6 | 42,2 | 43,1 |
| Pre-cuantizado 4-bit | 1,71 | 19,28 | 33,7 | 41,6 | 41,1 |
| Pre-cuantizado 8-bit | 3,04 | 20,61 | 36,1 | 37,9 | 39,2 |

El pico de memoria incluye carga y conversión, por lo que la diferencia no mide el ahorro en régimen estable. El autor advierte de que la ruta automática fue la más rápida en la ejecución inicial única y que las tres pruebas solo miden variación para esos prompts concretos.

## Requisitos de hardware

- Pico de memoria MLX medido: 19,28 GB para el drafter 4-bit (frente a 24,57 GB del BF16 con cuantización automática), incluyendo carga y conversión.
- Descarga del drafter: 1,71 GB; el objetivo de 30B es una descarga separada en todos los casos.
- Hardware de referencia: Apple Silicon (mediciones en un M2 Max con memoria unificada).
- Despliegue: motor oMLX (versión 0.8.7 documentada para la integración DFlash MLX), con DFlash habilitado, block size 8 y cuantización del draft desactivada.
- No compatible con GPUs NVIDIA en su formato actual: los pesos son MLX y el motor es oMLX.
- Latencia y throughput: 33,7-42,3 tok/s en decodificación según tarea y variante; el tiempo excluye el primer chunk en streaming.
- El ejemplo de configuración no asigna caché de un millón de tokens; la capacidad práctica depende de los ajustes del servidor y de la memoria KV disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit (este) | 2,77B (drafter) | 1.048.576 (objetivo); ventana local 2.048 | 33,7-42,3 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit | 2,77B (drafter) | igual | 36,1-39,2 | Apache 2.0 | Hugging Face, MLX |
| Meta Muse-Glimmer-1.5-30B-assistant (BF16) | 2,77B (drafter) | igual | 36,6-43,1 (auto 4-bit en oMLX) | no disponible | Hugging Face, BF16 |

No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo Muse Glimmer 1.5 30B no puede generar texto.
- No tiene plantilla de chat ni tokenizador propios; usar un parser genérico de Qwen es inadecuado pese a `model_type: qwen3`.
- El autor indica que oMLX 0.8.7 puede recurrir a decodificación ordinaria en peticiones concurrentes de Glimmer; conviene comprobar en los logs la presencia de `accept=` para confirmar ciclos reales.
- La ventana completa de 1.048.576 tokens no ha sido probada; la comprobación de esfuerzo solo verificó ejecución más allá de la ventana local de 2.048 tokens, no precisión de recuperación.
- Multi-turno con herramientas, imágenes, vídeo y peticiones concurrentes no están probados.
- El muestreo es estocástico; las mediciones de tres rondas solo cubren los prompts concretos evaluados.
- El pico de memoria incluye carga y conversión, por lo que no refleja el ahorro en régimen estable.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende del objetivo y de sus propios términos.
- Sesgos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
- Modelo base (asistente BF16 de Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- Variante 8-bit: https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit
- Objetivo probado: https://huggingface.co/Shiftedx/Muse-Glimmer-1.5-30B-QAD-INT4-Vision-MLX/tree/4f1c891648233ddc07519403951a3f97a0742d1e
- Repositorio de conversión y benchmarks: https://github.com/Yxonyx/glimmer-dflash-mlx
- Documentación de ajustes de Glimmer 1.5: https://dev.meta.ai/docs/muse-glimmer/settings
- Integración DFlash MLX en oMLX 0.8.7: https://github.com/jundot/omlx/blob/v0.8.7/docs/experimental/dflash_mlx_integration.md
