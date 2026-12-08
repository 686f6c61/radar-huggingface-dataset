# donedynamics/Qwen4-35B-A3B-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B-VL-MLX-bf16 es una conversión a formato MLX en precisión bf16 del modelo Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba y publicado en Hugging Face por el usuario donedynamics. Se trata de una variante multimodal (visión y texto) de un modelo de mezcla de expertos (MoE) pensada específicamente para ejecutarse sobre Apple Silicon mediante el framework MLX. El modelo base resuelve tareas de generación de texto, razonamiento y comprensión de imágenes, y esta conversión facilita su despliegue en equipos Mac con memoria unificada.

La arquitectura es un transformer MoE con 35 mil millones de parámetros nominales y 3 mil millones activos por token, lo que permite un equilibrio entre capacidad y coste computacional. Incorpora una torre de visión y una ventana de contexto de 1.048.576 tokens, junto con una combinación de atención lineal y atención dispersa (sparse attention). El modelo pesa 112 GB en disco y su conversión a bf16 está pensada para preservar la calidad original sin pérdida de precisión.

Esta ficha es relevante ahora porque la ejecución local de modelos multimodales grandes en hardware de consumo profesional (Mac Studio con M3 Ultra) es un nicho en expansión, y esta conversión concreta incluye una receta de cuantización documentada y mediciones de rendimiento reproducibles. Además, la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (lineal + dispersa) y torre de visión |
| Parametros totales | 55.964.571.376 (según safetensors; el nombre comercial indica 35B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); existen builds 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla la lista; las pruebas de sanity incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Incorpora una torre de visión que se mantiene en bf16 en esta conversión, lo que permite tareas de image-text-to-text. La arquitectura combina atención lineal con atención dispersa, una innovación orientada a reducir el coste computacional en contextos muy largos (hasta 1M tokens). El autor de la conversión menciona "hyper-connection mixers" que mezclan cuatro flujos residuales, un componente que resulta especialmente sensible a la cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card de esta conversión se centra en los detalles de cuantización y rendimiento, no en el entrenamiento del modelo base. La receta de cuantización documentada indica que una cuantización uniforme a 4-bit degrada la perplejidad en un tercio, por lo que la build 4-bit mantiene los hyper-connection mixers en bf16, embeddings y lm_head a 8-bit, y group size 32 para el resto.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Comprensión de imágenes (image-text-to-text): la torre de visión se conserva en bf16 y se ha validado con una prueba sintética de formas y texto (4/4 aciertos).
- Modo de razonamiento (thinking mode): la plantilla de chat razona por defecto y la respuesta comienza tras cerrar las etiquetas think; se puede desactivar con `enable_thinking=False`.
- Soporte multilingüe parcial: las pruebas de sanity incluyen turco y ruso, aunque no se detalla la lista completa de idiomas.
- Generación de código y JSON: incluido en las pruebas de sanity (6/6 superadas).
- Aritmética básica: verificada en las pruebas de sanity.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Asistente multimodal en local para Mac: el modelo puede procesar imágenes y texto en un Mac Studio con M3 Ultra y 512 GB de memoria unificada, gracias a su formato MLX y a la torre de visión conservada. Es adecuado para prototipado y uso personal sin depender de la nube.
- Análisis de documentos con imágenes: con 1M tokens de contexto, se pueden introducir capturas, diagramas y texto extenso en una sola sesión para extraer información o resumir.
- Generación de código en entornos Apple: las pruebas de sanity incluyen código y JSON, por lo que puede usarse como asistente de programación local en flujos de trabajo sobre macOS.
- Investigación en cuantización: la model card documenta la receta de cuantización y las mediciones de perplejidad, lo que la convierte en una referencia para estudiar el impacto de la cuantización en arquitecturas MoE con atención híbrida.
- Evaluación de modelos multimodales: al estar disponible en varios niveles de precisión (4-bit, 6-bit, 8-bit, bf16) con métricas comparables, sirve para analizar el compromiso entre tamaño, velocidad y calidad.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con MLX, los datos no salen del equipo, lo que es útil para aplicaciones sensibles que requieran procesamiento de imágenes y texto sin conexión.
- Pruebas de robustez y refusal: la model card incluye pruebas con el dataset mlabonne/harmful_behaviors, lo que puede interesar a investigadores que evalúen el comportamiento de rechazo en modelos multimodales.

## Benchmarks y rendimiento

La model card proporciona mediciones de rendimiento en un Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4-bit | 36.6 GB | 61.4 tok/s | 55.1 tok/s | 2604.9 tok/s | 39.2 GB | 8.926 (+0.013) | 6/6 |
| 6-bit | 46.1 GB | 53.3 tok/s | 48.2 tok/s | 2537.0 tok/s | 48.7 GB | 8.923 (+0.010) | 6/6 |
| 8-bit | 59.9 GB | 52.2 tok/s | 47.4 tok/s | 2597.0 tok/s | 62.5 GB | 8.92 (+0.007) | 6/6 |
| bf16 | 112.0 GB | 46.6 tok/s | 42.7 tok/s | 2606.6 tok/s | 114.4 GB | 8.913 (+0.000) | 6/6 |

La perplejidad de referencia bf16 es 8.913 ± 0.151 (64 muestras fijas × 512 tokens). Las diferencias inferiores a un error estándar se consideran ruido. La prueba de visión sintética (640×480 con círculo rojo, cuadrado azul, triángulo verde y texto "MLX 2026") obtuvo 4/4 en esta build.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 114.4 GB de memoria pico a 16K de contexto para la build bf16; el tamaño en disco es de 112.0 GB.
- GPU recomendadas: Apple Silicon de gama alta, específicamente un Mac Studio con M3 Ultra y 512 GB de memoria unificada (la configuración medida). No se dispone de datos para otras GPU.
- ¿Cabe en GPU de consumo? No para la build bf16; las builds 4-bit (36.6 GB) y 6-bit (46.1 GB) podrían caber en equipos con memoria unificada de 64 GB o más, aunque no se confirma en la información disponible.
- Opciones de despliegue: MLX mediante mlx-lm. Es necesario instalar una versión específica desde un pull request abierto (ml-explore/mlx-lm#2141) o desde la rama `qwen4-moe-vision` del repositorio de jundot, junto con tiktoken y xgrammar. El tokenizador requiere `trust_remote_code`.
- Latencia y throughput: 46.6 tok/s en decode (128 tokens greedy) y 2606.6 tok/s en prefill a 16K de contexto, medidos en un M3 Ultra con 512 GB.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras alternativas de la misma categoría. Se puede indicar que existen otras builds del mismo modelo (4-bit, 6-bit, 8-bit) del mismo autor, pero no se comparan con modelos externos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-bf16 | 55.96B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (MLX) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La build bf16 requiere 114.4 GB de memoria pico a 16K de contexto, lo que la limita a equipos Apple Silicon de gama muy alta (M3 Ultra con 512 GB).
- El soporte de `qwen4_moe` en mlx-lm no está en la versión estable (0.32.2); es necesario instalar desde un pull request o rama específica, lo que implica un riesgo de mantenimiento y compatibilidad.
- El tokenizador requiere `trust_remote_code`, lo que introduce una dependencia de código remoto.
- La cuantización uniforme a 4-bit degrada la perplejidad en un tercio; la receta documentada corrige esto parcialmente, pero la build bf16 es la única sin pérdida de calidad.
- El modo de razonamiento está activado por defecto; con `max_tokens` pequeño se puede devolver solo razonamiento y ninguna respuesta final. Es necesario desactivarlo con `enable_thinking=False` para respuestas directas.
- No se detalla la lista completa de idiomas soportados; las pruebas solo cubren turco y ruso además del inglés.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8G) en la información disponible, por lo que no se puede evaluar su rendimiento en tareas académicas.
- La model card incluye pruebas de refusal con el dataset mlabonne/harmful_behaviors, pero no se detallan los resultados completos en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la información disponible.

## Enlaces

- [Hugging Face: donedynamics/Qwen4-35B-A3B-VL-MLX-bf16](https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Pull request ml-explore/mlx-lm#2141](https://github.com/ml-explore/mlx-lm/pull/2141)
- [Rama qwen4-moe-vision (jundot/mlx-lm)](https://github.com/jundot/mlx-lm/tree/9e1accb772d078c8702a5173b0ba4dfc3d50d030)
- [Script de conversión convert_qwen4.py](https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py)
- [Resultados y harness de medición](https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts)
- [Build 4-bit](https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit)
- [Build 6-bit](https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit)
- [Build 8-bit](https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit)
- [Dataset mlabonne/harmful_behaviors](https://huggingface.co/datasets/mlabonne/harmful_behaviors)
