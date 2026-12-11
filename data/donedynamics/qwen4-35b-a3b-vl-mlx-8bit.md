# donedynamics/Qwen4-35B-A3B-VL-MLX-8bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Con 35 mil millones de parámetros totales y 3 mil millones activos por token, está diseñado para ofrecer un equilibrio entre capacidad y eficiencia computacional. Su ventana de contexto alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo.

La ficha que nos ocupa no es el modelo original, sino una conversión cuantizada a 8 bits en formato MLX realizada por el usuario donedynamics, optimizada específicamente para Apple Silicon. Esta conversión preserva la torre de visión y el cabezal de predicción multi-token (MTP) del modelo base, e incorpora una receta de cuantización no uniforme que evita la degradación de perplejidad típica de las conversiones estándar.

Su relevancia actual radica en que permite ejecutar un modelo MoE multimodal de 35B en hardware de Apple con 512 GB de memoria unificada, alcanzando velocidades de decodificación de 52,2 tok/s (108,5 tok/s con MTP según el autor) y una perplejidad de 8,92, prácticamente idéntica a la del modelo en bf16 (8,913). Requiere, sin embargo, una rama no fusionada de mlx-lm para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal/dispersa, torre de visión y cabezal MTP |
| Parametros totales | 56.823.261.843 (según safetensors; el autor lo denomina 35B-A3B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8 bits (8,5 bits por peso); existen builds 4-bit, 6-bit y bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 120,8 GB de repositorio; 59,9 GB en disco según el autor |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con atención híbrida que combina mecanismos lineales y dispersos, lo que permite sostener un contexto de más de un millón de tokens con un coste computacional contenido. Incluye una torre de visión para entrada image-text-to-text y un cabezal de predicción multi-token (MTP) compuesto por una capa MoE y 31 tensores, que permite el borrado especulativo de tokens: el cabezal propone varios tokens y el modelo completo los verifica en una sola pasada.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La conversión MLX sí documenta su receta de cuantización: los mezcladores de hiperconexión que combinan los cuatro flujos residuales se mantienen en bf16, los embeddings y el `lm_head` se sitúan en 8 bits, y el resto usa grupo de tamaño 32. La torre de visión se conserva en bf16 para evitar errores de interpretación de formas. Con esta receta, la perplejidad pasa de 11,945 (cuantización uniforme 4-bit estándar) a 8,926 en el build 4-bit, y el build 8-bit alcanza 8,92 frente a 8,913 del bf16.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento con modo thinking: la plantilla razona por defecto y la respuesta comienza tras cerrar las etiquetas think; se puede desactivar con `enable_thinking=False`.
- Comprensión de imágenes (image-text-to-text): la torre de visión se mantiene íntegra en este build.
- Procesamiento de contexto ultralargo de hasta 1.048.576 tokens.
- Generación de código y salida estructurada en JSON (verificado en las pruebas de sanidad del autor).
- Capacidades multilingües parciales: las pruebas de sanidad incluyen prompts en turco y ruso, superados correctamente.
- Decodificación especulativa mediante cabezal MTP para acelerar la generación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con un millón de tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación ni recuperación externa.
- Asistente multimodal en local para Apple Silicon: clasificación y descripción de imágenes, extracción de texto de capturas o diagramas, y respuesta conversacional sobre ellas, todo en el propio equipo.
- Generación de código en flujos de desarrollo: produce código y JSON estructurado verificado en las pruebas de sanidad, adecuado para tareas de autocompletado y transformación de datos en entornos con requisitos de privacidad.
- Procesamiento multilingüe: las pruebas con prompts en turco y ruso indican capacidad para tareas de traducción y atención al cliente en varios idiomas, aunque no hay listado oficial de idiomas.
- Razonamiento con modo thinking para problemas matemáticos y lógicos: útil en escenarios donde se prioriza la precisión sobre la latencia, activando el razonamiento interno antes de responder.
- Despliegue en estaciones de trabajo Mac Studio con memoria unificada grande: permite servir un MoE multimodal de 35B en hardware de sobremesa sin GPU dedicada, con 62,5 GB de memoria pico a 16K de contexto.
- Prototipado e investigación en eficiencia de cuantización: la receta documentada y los scripts publicados sirven como referencia para estudiar el impacto de la cuantización no uniforme en arquitecturas MoE.

## Benchmarks y rendimiento

El autor publica mediciones de inferencia y perplejidad en un Mac Studio con Apple M3 Ultra (512 GB), macOS 26.5.2 y mlx 0.32.5. La decodificación es generación greedy de 128 tokens; la perplejidad se calcula sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

La referencia bf16 de la familia es 8,913 ± 0,151, por lo que las diferencias inferiores a un error estándar se consideran ruido. El autor indica además 108,5 tok/s de decodificación y 190,7 tok/s con MTP en M3 Ultra con oMLX, prompt de 4K y thinking desactivado. En la prueba de visión sobre una imagen sintética de 640×480 con círculo rojo, cuadrado azul, triángulo verde y el texto «MLX 2026», este build obtuvo 4/4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 62,5 GB de pico a 16K de contexto para el build 8-bit; 39,2 GB para el 4-bit y 114,4 GB para bf16.
- Hardware recomendado: Apple Silicon con memoria unificada grande; las mediciones se realizaron en un Mac Studio M3 Ultra con 512 GB.
- GPU consumer: no aplica en el sentido habitual; al ser formato MLX, está pensado para chips Apple M-series. No hay datos de ejecución en GPU NVIDIA o AMD.
- Despliegue: `mlx-lm` con la rama `qwen4-moe-vision` del repositorio de jundot (PR ml-explore/mlx-lm#2141, aún abierto), instalada vía pip desde git con `tiktoken` y `xgrammar`; el tokenizador requiere `trust_remote_code`. Para MTP, el autor menciona oMLX instalado con Homebrew.
- Limitación crítica: la versión publicada de `mlx-lm` (0.32.2 en el momento de la publicación) no reconoce la arquitectura `qwen4_moe`; sin la rama indicada el modelo no carga.
- Rendimiento: 52,2 tok/s de decodificación y 2597,0 tok/s de prefill a 16K en M3 Ultra; con MTP, hasta 190,7 tok/s según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-8bit (este) | 56,8B | 3B | 1.048.576 | Apache 2.0 | MLX safetensors 8-bit | Visión y MTP; requiere rama de mlx-lm |
| Qwen4-35B-A3B-VL-MLX-4bit | 56,8B | 3B | 1.048.576 | Apache 2.0 | MLX safetensors 4-bit | Mayor velocidad (61,4 tok/s), menor memoria (39,2 GB), perplejidad 8,926 |
| Qwen4-35B-A3B-VL-MLX-bf16 | 56,8B | 3B | 1.048.576 | Apache 2.0 | MLX safetensors bf16 | Referencia de calidad (8,913), 112 GB en disco y 114,4 GB de pico |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | 3B | 1.048.576 | Apache 2.0 | safetensors originales | Modelo de referencia del que derivan las conversiones |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal con contexto de un millón de tokens) en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia de código no fusionado: el modelo no funciona con la versión estable de `mlx-lm`; requiere instalar una rama concreta de un repositorio de terceros fijada a un commit, lo que supone un riesgo de mantenimiento y de seguridad de la cadena de suministro.
- Solo Apple Silicon: el formato MLX no es portable a GPU NVIDIA, AMD ni a CPU convencional; limita su uso a equipos Mac con memoria unificada suficiente.
- Modo thinking activado por defecto: con `max_tokens` bajo puede devolver únicamente el razonamiento sin respuesta final; es necesario pasar `enable_thinking=False` para respuestas directas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgos en la información disponible.
- Idiomas: no hay listado oficial de idiomas soportados; las pruebas solo cubren turco y ruso de forma superficial.
- Benchmarks limitados: las mediciones provienen de una sola máquina y una sola ejecución por build, según advierte el propio autor; no constituyen una suite de benchmarks reproducible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la dependencia de una rama no fusionada y de código remoto del tokenizador añade riesgos operativos en producción.
- Visión: aunque la torre se conserva en bf16 y supera la prueba sintética 4/4, no hay evaluaciones de visión más amplias publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio de builds y scripts: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Resultados de las mediciones: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
