# johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-Basalt

## Resumen

ThinkingCap-Qwen4-35B-A3B-Heretic-Basalt es un paquete de pesos cuantizados para Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. Lo publica el usuario johnlockejrr y deriva del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un MoE de Qwen4 al que se le aplicó una ablación direccional bilingüe de estilo Heretic. El resultado es un único fichero autocontenido de 34,4 GB que incluye pesos, tokenizador, torre de visión, drafter MTP propio y el drafter DFlash 2 de RadixArk.

El modelo base ThinkingCap está pensado para razonamiento eficiente en tokens: mantiene la precisión agentica cerca de Qwen4 original reduciendo la salida en torno al 29% de media (19% a 47% según benchmark), con una precisión macro de 76,7% frente a 77,9% del base. El paso Heretic reduce los rechazos sobre los pesos BF16 de ThinkingCap. La arquitectura es un transformer MoE con 35B parámetros totales y 3B activos, capacidad de visión y vídeo, y una ventana de contexto configurable de hasta 1.048.576 tokens.

Es relevante ahora porque empaqueta en un solo fichero todo lo necesario para servir el modelo en una tarjeta Blackwell de 32 GB (o 16 GB con expertos en RAM del sistema), con decodificación especulativa verificada que no altera la salida greedy y soporte de hasta 64 peticiones concurrentes. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con torre de visión y drafter especulativo |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 calibrado en expertos, int8 en proyecciones densas y cabeza de salida, IQ4_NL para tabla n-gram, FP8 en filas hyper-connection, drafter cuantizado (Q8_0 en DFlash 2) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero único para el motor Basalt) |
| Tamano del fichero | 34,4 GB (32,0 GiB) |
| SHA-256 | `7c145f8a7cd4b125f11ac6c208458d12d76e99142051cea7bc1c8cd34acf36cd` |
| Motor de inferencia | Basalt 0.7.0 o superior |
| Protocolo de chat | qwen4 |
| Sampling por defecto | temperature 1.0, top-p 0.95, top-k 20, min_p 0.0 |
| Imagenes | Hasta 16.384 tokens fusionados |
| Video | 12.288 tokens por defecto (`--video-max-tokens` hasta 262.144) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 35B parámetros totales y 3B activos, al que se le añade una torre de visión para entrada image-text-to-text. ThinkingCap introduce un modo de razonamiento eficiente en tokens que reduce la longitud de salida manteniendo la precisión. Sobre los pesos BF16 de ThinkingCap se aplicó una ablación direccional bilingüe de estilo Heretic: ablación por columnas de rango 3 que preserva la norma, aplicada a las proyecciones de salida de atención y a los expertos enrutados, dejando el experto compartido a fuerza 0 en la receta por defecto de yanauto. El método, scripts y mediciones proceden del proyecto qwen4-heretic de yanauto.

El empaquetado para Basalt sigue una receta de cuatro pasos: recogida de estadísticas de entrada de expertos con `qwen4_expert_stats.py` sobre smoltalk, aya y sc2 mediante vLLM; conversión con `--expert-stats` y `--expert-device cuda` más `--ple-q iq4_nl`; cuantización densa a int8 y cabeza a int8 con FP8 en hyper-connection apuntando al drafter DFlash 2 de RadixArk; y consolidación en una sola copia. La decodificación especulativa usa un drafter DFlash 2 que propone bloques de 8 tokens (7 nuevos por pasada) a partir de las capas 19, 23, 27, 31 y 35, con verificación que garantiza salida greedy idéntica con o sin drafting.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento configurable mediante `reasoning_effort` (xhigh en las tablas publicadas).
- Comprensión de imágenes (image-text-to-text) con hasta 16.384 tokens fusionados por imagen.
- Comprensión de vídeo con hasta 12.288 tokens por defecto y configurable hasta 262.144.
- Razonamiento eficiente en tokens: reducción media de ~29% en tokens de salida frente al base.
- Capacidades agenticas y de uso de herramientas orientadas a tareas de terminal y de ingeniería de software (Terminal-Bench, SWE-bench).
- Decodificación especulativa verificada con drafter DFlash 2 y drafter MTP propio, con salida greedy bit a bit idéntica.
- Multilingüe limitado a inglés y chino.
- Servicio concurrente de hasta 64 peticiones simultáneas en el motor Basalt.
- API compatible con OpenAI y Anthropic para integración directa.

## Casos de uso

- Agentes de ingeniería de software: el modelo mantiene resultados cercanos al base en SWE-bench Pro (84,31% frente a 82,35%) con un 24,2% menos de tokens, lo que abarata pipelines de resolución automática de issues y parcheo de código en producción.
- Automatización de terminal y operaciones: en Terminal-Bench 2.1 conserva 84,55% de precisión con un 38,1% menos de tokens de salida, adecuado para agentes que ejecutan comandos y depuran entornos.
- Asistencia con imágenes: la torre de visión permite flujos de image-text-to-text como descripción de capturas, extracción de datos de documentos escaneados o QA visual, con hasta 16.384 tokens por imagen.
- Análisis de vídeo: con hasta 262.144 tokens de vídeo configurable, sirve para resumir grabaciones, detectar eventos o responder preguntas sobre secuencias.
- Razonamiento científico y QA de alto nivel: GPQA-Diamond al 84,22% con un 47,4% menos de tokens lo hace viable para asistentes de investigación que necesitan respuestas razonadas sin disparar el coste.
- Atención al cliente y agentes conversacionales multi-turno: la ventana de hasta 1.048.576 tokens y el soporte de 64 peticiones concurrentes permiten gestionar conversaciones largas con historial extenso en una sola tarjeta.
- Despliegue en hardware de gama media: en tarjetas Blackwell de 16 GB los expertos que no caben permanecen en RAM del sistema, lo que permite servir el modelo en estaciones de trabajo modestas.
- Evaluación de robustez y reducción de rechazos: el paso Heretic disminuye las negativas del modelo, útil en entornos donde los filtros excesivos rompen flujos automatizados.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card de BottleCap para ThinkingCap BF16, medidos con vLLM y `reasoning_effort=xhigh`, antes de la edición Heretic y no sobre este paquete Basalt. El contexto se limitó a 262.144 tokens en esas evaluaciones.

| Benchmark | Base (precisión) | ThinkingCap (precisión) | Base (tokens) | ThinkingCap (tokens) | Reducción |
|---|---:|---:|---:|---:|---:|
| GPQA-Diamond | 86,99% | 84,22% | 7.617 | 4.009 | 47,4% |
| RealWorldQA | 82,88% | 82,14% | 826 | 625 | 24,3% |
| ERQA | 67,19% | 67,05% | 3.798 | 2.780 | 26,8% |
| τ²-bench | 82,30% | 82,40% | 3.663 | 2.977 | 18,7% |
| Terminal-Bench 2.1 | 84,83% | 84,55% | 125.855 | 77.966 | 38,1% |
| SWE-bench Pro | 82,35% | 84,31% | 66.499 | 50.393 | 24,2% |
| DeepSWE | 59,07% | 52,21% | 138.568 | 107.377 | 22,5% |
| Media macro | 77,9 | 76,7 | 49.547 | 35.161 | 28,9% |

En conjunto, ThinkingCap a xhigh pierde aproximadamente 1,25 puntos porcentuales de precisión con un 29% menos de tokens de salida. No se han publicado mediciones de Basalt sobre este paquete concreto.

## Requisitos de hardware

- GPU: una tarjeta NVIDIA Blackwell (sm_120); en tarjetas de 32 GB caben todos los expertos.
- En tarjetas de 16 GB, los expertos que no caben se mantienen en RAM del sistema, con la penalización de latencia correspondiente.
- VRAM estimada: el fichero ocupa 32,0 GiB, por lo que se requiere al menos una tarjeta de 32 GB para mantener todos los expertos en VRAM; con 16 GB se produce offload parcial a RAM.
- Motor de despliegue: Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en el formato `.basalt`.
- Concurrencia: hasta 64 peticiones simultáneas por tarjeta.
- Caché KV: `--kv int8` reduce el tamaño de la caché de contexto.
- Decodificación especulativa: DFlash 2 por defecto en una tarjeta; el drafter MTP se usa en modos multi-tarjeta o con `--drafter mtp`; `--spec 0` la desactiva.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión macro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B (base) | 35B totales / 3B activos | Hasta 1.048.576 | 77,9 | Apache-2.0 | Hugging Face (bottlecapai) |
| ThinkingCap-Qwen4-35B-A3B-Heretic-Basalt | 35B totales / 3B activos | Hasta 1.048.576 | No disponible en este paquete; base 76,7 antes de Heretic | Apache-2.0 | Hugging Face (johnlockejrr) |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face (yanauto) |

La comparativa con modelos de otros fabricantes de tamaño y categoría similares no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La ablación Heretic reduce los rechazos, lo que puede aumentar la probabilidad de generar contenido que el modelo original evitaría; conviene revisar políticas de seguridad en producción.
- Los benchmarks publicados corresponden a ThinkingCap BF16 antes de la ablación y medidos con vLLM, no a este paquete Basalt; no hay mediciones del paquete final.
- El modelo solo declara soporte de inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de razonamiento, especialmente en dominios especializados y en tareas de código sin verificación.
- El formato `.basalt` requiere el motor Basalt y GPUs Blackwell; no es portable a otros runtimes ni a GPUs no Blackwell.
- En tarjetas de 16 GB el offload de expertos a RAM penaliza la latencia y el throughput.
- El contexto máximo de 1.048.576 tokens depende de la configuración y de la VRAM disponible; el valor por defecto es 8.192.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que su validación comunitaria es mínima.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-Basalt
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Blog de BottleCap sobre ThinkingCap: https://bottlecapai.com/post/thinkingcap-qwen4-35b-a3b/
- Web de BottleCap AI: https://www.bottlecapai.com/
- Motor Basalt: https://github.com/jesdga95/basalt
- Drafter DFlash 2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo Heretic de referencia: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Repositorio qwen4-heretic: https://github.com/yanauto/qwen4-heretic
