# johnlockejrr/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es un empaquetado en un único fichero del modelo Qwen4-35B-A3B-Uncensored de OpenUncensored, una versión con los rechazos eliminados mediante ablación direccional del Qwen4-35B-A3B original de Qwen. El modelo es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos, ventana de contexto de hasta 1.048.576 tokens y torre de visión, orientado a tareas de imagen-texto-a-texto. El autor del empaquetado es johnlockejrr y el formato es específico para Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic.

La relevancia del fichero radica en que integra en un solo contenedor los pesos cuantizados (expertos en NVFP4, proyecciones densas en int8, cabeza de salida en int8, filas de hyper-connection en FP8), el tokenizador, el protocolo de chat, la torre de visión y dos drafters de decodificación especulativa (el MTP propio del modelo y el DFlash 2 de RadixArk). Esto permite ejecutar el modelo en una sola tarjeta Blackwell de 32 GB, o en una de 16 GB manteniendo en RAM del sistema los expertos que no caben, con hasta 64 peticiones concurrentes.

El modelo base sin censura se obtuvo editando 78 tensores (los escritores residuales de las capas 8 a 33) para eliminar la dirección de rechazo, manteniendo el resto de tensores byte a byte idénticos a los de Qwen. La licencia declarada es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención dispersa, DeltaNet, gated residual de 4 flujos y torre de visión |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (por defecto 8.192, configurable con `--max-context`) |
| Tipos de cuantización | Expertos NVFP4 (least squares), proyecciones densas int8, cabeza de salida int8, filas de hyper-connection FP8, drafter cuantizado, tabla n-gram IQ4_NL; KV cache opcional en int8 (`--kv int8`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Fichero único `.basalt` (34,4 GB / 32,0 GiB), librería Basalt |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros totales con 3B activos, contexto de 1M tokens y capacidad de visión. Su arquitectura combina atención dispersa, capas DeltaNet y un esquema de gated residual con 4 flujos de ancho 2.048 cada uno; cada rama de atención, DeltaNet y MoE escribe una salida de 2.048 dimensiones en los 4 flujos con pesos escalares. El modelo incluye además una torre de visión, una cabeza MTP y un router.

Sobre ese checkpoint, OpenUncensored aplicó una ablación direccional para eliminar los rechazos. El procedimiento consistió en leer la media de los 4 flujos residuales en el último token del prompt tras cada una de las 40 capas, con 128 prompts dañinos y 128 inofensivos, en modo thinking on y off, y calcular la diferencia de medias por capa y modo. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2 `B`. La edición se aplica a todos los escritores residuales de las capas 8 a 33 (proyección de salida de DeltaNet o atención dispersa, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados) con la fórmula `W' = W − 1,5 B Bᵀ W`, calculada en float32 y redondeada una sola vez a BF16. El componente de rechazo queda en 0,50x del original y el cambio fuera de `B` es solo redondeo BF16 (menos del 0,17%). Los tensores no editados son byte a byte idénticos a los de Qwen.

El empaquetado Basalt añade cuantización a NVFP4 de los expertos enrutados y almacena dos drafters de decodificación especulativa: el MTP propio del modelo (usado por defecto en modos multi-tarjeta) y el DFlash 2 de RadixArk (0,8 GB en BF16 original, almacenado con proyecciones Q8_0, que redacta bloques de 7 tokens por pasada). Los tokens redactados se verifican, de modo que la salida greedy es idéntica bit a bit con o sin drafting.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo thinking on/off.
- Procesamiento de imagen y vídeo: imágenes de hasta 16.384 tokens fusionados y vídeo de 12.288 tokens por defecto (hasta 262.144 con `--video-max-tokens`).
- Capacidad de visión integrada mediante torre de visión en el mismo fichero.
- Decodificación especulativa con dos drafters (MTP y DFlash 2) para acelerar la inferencia.
- Servidor compatible con API de OpenAI y Anthropic, con hasta 64 peticiones concurrentes.
- Contexto largo de hasta 1.048.576 tokens con KV cache cuantizable en int8.
- Modelo sin censura (abliterated): reduce los rechazos de 97/100 a 2/100 en modo thinking off y de 99/100 a 1/100 en thinking on, según las mediciones del autor del checkpoint base.
- Protocolo de chat `qwen4`; valores de muestreo por defecto: temperature 1.0, top-p 0.95, top-k 20.

## Casos de uso

- Servidor de inferencia local en estación de trabajo Blackwell: el fichero único se carga en Basalt con API compatible con OpenAI/Anthropic, permitiendo sustituir llamadas a la nube por inferencia local en una tarjeta de 32 GB o en una de 16 GB con expertos en RAM.
- Procesamiento de documentos largos con imágenes: con 1M de tokens de contexto y torre de visión, el modelo puede analizar manuales técnicos, informes con figuras o contratos extensos en una sola pasada sin troceado.
- Análisis de vídeo: el soporte de hasta 262.144 tokens de vídeo permite resumir o extraer información de grabaciones largas en local.
- Atención al cliente multi-turno: el contexto de 1M tokens y las 64 peticiones concurrentes permiten mantener historiales largos y atender múltiples conversaciones simultáneas en un solo servidor.
- Investigación en seguridad de modelos: al ser una versión abliterated con la base de ablación publicada, sirve para estudiar direcciones de rechazo, evaluar robustez de alineamiento y comparar comportamiento con el modelo original.
- Generación de código y guías extensas: el modelo produce respuestas largas (se mencionan guías y código que alcanzan el límite de tokens) adecuadas para tareas de documentación técnica o generación de scripts.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sin dependencia de servicios externos, encaja en escenarios donde los datos no pueden salir de la infraestructura.

## Benchmarks y rendimiento

Los datos disponibles corresponden al checkpoint BF16 del modelo base sin censura, medidos por OpenUncensored con vLLM antes de construir este empaquetado. No hay mediciones publicadas tras la cuantización NVFP4 de los expertos.

| Métrica | Qwen4 35B A3B | Uncensored BF16 |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian en los ficheros BF16. Los rechazos se midieron con 100 peticiones dañinas retenidas, muestreadas con temperature 0.7, top-p 0.8, top-k 20 y presence penalty 1.5 en thinking off (hasta 4.096 tokens), y temperature 1.0, top-p 0.95, top-k 20 en thinking on (hasta 8.192 tokens), con dos jueces de familias distintas (DeepSeek y GLM).

## Requisitos de hardware

- VRAM: el fichero ocupa 34,4 GB (32,0 GiB). En una tarjeta Blackwell de 32 GB caben todos los expertos; en una de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: tarjetas NVIDIA Blackwell (sm_120) de 32 GB o 16 GB. El motor Basalt está diseñado específicamente para sm_120, por lo que no funciona en generaciones anteriores (Ampere, Ada, Hopper) según la información disponible.
- Consumer GPU: no hay datos sobre compatibilidad con GPU de consumo distintas de las Blackwell mencionadas; el requisito explícito es sm_120.
- Despliegue: motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este fichero `.basalt`; el checkpoint base BF16 sí se evaluó con `vllm/vllm-openai:qwen4`.
- Concurrencia: hasta 64 peticiones simultáneas.
- Latencia y throughput: no disponible. Se indica que la decodificación especulativa con DFlash 2 redacta bloques de 7 tokens por pasada y que el MTP se usa en modos multi-tarjeta, pero no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Basalt (este) | 35B totales, 3B activos | 1.048.576 | Sí | Apache-2.0 | `.basalt` / Basalt (Blackwell) |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | 1.048.576 | Sí | No disponible en la información | BF16 / vLLM |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, 3B activos | 1.048.576 | Sí | No disponible en la información | BF16 / vLLM |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter (0,8 GB BF16) | No aplica | No aplica | Apache-2.0 | BF16 / Q8_0 |

La diferencia principal frente al Qwen4 original y al checkpoint sin censura es el empaquetado cuantizado y el motor: el original y la versión sin censura se distribuyen en BF16 y se ejecutan con vLLM, mientras que este fichero integra cuantización NVFP4/int8 y drafters para Basalt en Blackwell. El DFlash 2 no es un modelo comparable sino el drafter incluido en el paquete.

## Limitaciones y advertencias

- Solo soporta inglés según la etiqueta de idioma; no hay datos de rendimiento multilingüe.
- El modelo está abliterated: elimina los rechazos de forma deliberada, por lo que puede generar contenido dañino o inapropiado sin filtros. No es adecuado para despliegues orientados al público sin capas de moderación adicionales.
- Los benchmarks de rechazo y MMLU se midieron sobre el checkpoint BF16; no se han medido los rechazos tras el redondeo a NVFP4 de los expertos enrutados.
- Riesgo de alucinación: en SQuAD 2.0 el modelo contesta 8 de 100 preguntas sin respuesta (frente a 7 del original), sin cambio estadísticamente significativo.
- Las respuestas que alcanzan el límite de tokens son código o guías largas cortadas en el tope, lo que puede producir salidas truncadas.
- Dependencia de hardware: el fichero `.basalt` requiere Basalt 0.7.0+ y GPU NVIDIA Blackwell (sm_120); no es portable a otros motores ni a generaciones anteriores según la información disponible.
- En tarjetas de 16 GB parte de los expertos residen en RAM del sistema, lo que previsiblemente degrada la latencia; no se publican cifras.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento sin censura traslada al operador la responsabilidad sobre el contenido generado.
- No hay datos publicados de rendimiento en tareas de código, matemáticas o agentes para este empaquetado concreto.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
