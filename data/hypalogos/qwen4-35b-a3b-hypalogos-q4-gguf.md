# hypalogos/Qwen4-35B-A3B-Hypalogos-Q4-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La versión aquí descrita es una cuantización GGUF realizada por hypalogos, orientada a su propio motor de inferencia (Hypalogos Inference Engine) y también compatible con llama.cpp. El modelo base combina atención tradicional con capas de atención lineal y un mecanismo de hiperconexiones, lo que lo sitúa en la estirpe de arquitecturas híbridas que buscan reducir el coste computacional manteniendo calidad.

La cuantización Hypalogos Q4 aplica una estrategia mixta: los expertos enrutados (la mayor parte de los pesos) se almacenan a 4 bits, mientras que todo lo que se lee en cada token se mantiene a 8 bits. Según el autor, el resultado ocupa 32,6 GB y cabe en una única GPU de 32 GB, con una divergencia KL de 0,034 frente a BF16 a 2K de contexto y una coincidencia del 92,7% en el token más probable. El modelo incluye un cabezal de predicción multi-token (MTP) separado que actúa como drafter para decodificación especulativa.

La relevancia actual radica en la eficiencia: un modelo MoE de 55.500 millones de parámetros totales con un contexto declarado de hasta 1M de tokens, empaquetado para ejecutarse en hardware de gama profesional con un rendimiento reportado de unos 147 tokens por segundo en una Radeon AI PRO R9700 para chat de código. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal, hiperconexiones y predicción multi-token (MTP) |
| Parámetros totales | 55.518.065.792 (55,5B) |
| Parámetros activos | 8 de 256 expertos enrutados por token, más un experto compartido (no se indica el total activo exacto) |
| Longitud de contexto | 262K tokens por defecto; hasta 1M con la receta `qwen4-q4-1to4` desde dos GPU |
| Tipos de cuantización | Mixta: Q4_K, IQ4_NL, Q8_0, Q6_K, F32 y BF16 según familia de tensores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal de 32,6 GB + drafter de 0,94 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 40 capas, cada una con 256 expertos enrutados de los que se activan 8 por token, más un experto compartido. Incorpora capas de atención lineal (proyecciones `ssm_*`), mecanismos de hiperconexión (`hc_*`) y proyecciones de atención dispersa con indexador. También incluye proyecciones N-gram (`ple_key`, `ple_value`) y una tabla de embedding N-gram por capa. El cabezal MTP permite decodificación especulativa.

La cuantización de hypalogos, construida con `llama-quantize` a partir del GGUF BF16 de Unsloth y la importance matrix de ggml-org, asigna Q4_K a las proyecciones gate y up de los expertos enrutados, IQ4_NL a las proyecciones down y a la tabla de embedding N-gram, Q8_0 a atención, experto compartido, hiperconexiones, proyecciones N-gram y embeddings de token, Q6_K a la cabeza de salida, F32 a routers, gates de atención lineal, convoluciones y normas, y BF16 a las proyecciones del indexador. No se dispone de información sobre el volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación de código, incluido código de aproximadamente 2.000 tokens en conversaciones de chat de programación según las pruebas del autor.
- Modo de razonamiento (thinking) conmutable, tal como se menciona en las mediciones (thinking off).
- Predicción multi-token mediante cabezal MTP para acelerar la decodificación.
- Atención dispersa con indexador, orientada a contextos largos.
- Capacidad de visión en el modelo base, no incluida en este archivo GGUF (solo texto).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Chat de programación interactivo: el modelo responde a unos 147 tokens por segundo en una Radeon AI PRO R9700 con thinking desactivado y modo greedy, adecuado para asistencia de código en tiempo real en una sola GPU de 32 GB.
- Procesamiento de repositorios y documentación extensa: con 262K tokens de contexto por defecto y hasta 1M en configuraciones multi-GPU, permite analizar bases de código o corpus documentales completos en una sola pasada.
- Despliegue en estaciones de trabajo con GPU profesional única: al ocupar 20,6 GB en GPU más 12,1 GB en RAM del sistema, encaja en equipos con 32 GB de VRAM y 32 GB de RAM.
- Servicio de atención al cliente multi-turno: la ventana de contexto larga permite mantener historiales de conversación extensos sin truncamiento.
- Generación de código en pipelines internos: la licencia Apache 2.0 y el formato GGUF facilitan la integración en herramientas de desarrollo sin restricciones comerciales.
- Prototipado e investigación sobre MoE: la receta de cuantización publicada (`recipe/Hypalogos-Q4.txt`, `BUILD.md`) permite reproducir el proceso en unos 5 minutos con 16 hilos de CPU.
- Inferencia con decodificación especulativa: el drafter MTP incluido posibilita acelerar la generación en el motor Hypalogos.

## Benchmarks y rendimiento

| Métrica | Hypalogos Q4 | Hypalogos Q8 |
|---|---|---|
| Divergencia KL, contexto 2K | 0,034 | 0,021 |
| Divergencia KL, contexto 16K | 0,035 | 0,024 |
| Mismo token superior, 2K | 92,7% | 94,4% |
| Mismo token superior, 16K | 94,7% | 95,9% |

Rendimiento de inferencia reportado: aproximadamente 147 tokens por segundo en una AMD Radeon AI PRO R9700, con thinking desactivado, decodificación greedy y unos 2.000 tokens de código en la conversación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 20,6 GB de pesos en GPU, más 12,1 GB (tabla N-gram y embedding de token) que el runtime puede mantener en RAM del sistema.
- GPU recomendadas: una GPU de 32 GB (por ejemplo, AMD Radeon AI PRO R9700 según las pruebas del autor); configuraciones de 2 a 4 GPU para contexto completo de 1M.
- RAM del sistema: 32 GB para la receta de una GPU; 128, 192 y 256 GB para 2, 3 y 4 GPU respectivamente.
- Cabe en GPU de consumo: no se confirma; el requisito de 32 GB de VRAM supera la mayoría de GPU consumer, aunque podría intentarse con modelos de 24 GB recurriendo a RAM del sistema, sin garantía del autor.
- Opciones de despliegue: Hypalogos Inference Engine (recetas `qwen4-q4-1gpu` y `qwen4-q4-1to4`) y llama.cpp con soporte para Qwen4-35B-A3B (añadido en diciembre de 2026).
- Latencia y throughput: ~147 tokens/s en Radeon AI PRO R9700 para chat de código; no se dispone de más mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Hypalogos Q4 (este) | 55,5B totales, 8 expertos activos | 262K–1M | Apache 2.0 | GGUF | Cuantización mixta 4/8 bits, drafter MTP incluido |
| Qwen4-35B-A3B Hypalogos Q8 | 55,5B totales | 262K–1M | Apache 2.0 | GGUF | Mayor fidelidad (KL 0,021), requiere 2 GPU o RAM del sistema |
| Qwen4-35B-A3B (BF16 original) | 55,5B totales | 1M | Apache 2.0 | safetensors | Referencia de calidad; requiere hardware muy superior |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El archivo GGUF es solo texto: no incluye la entrada de visión del modelo base.
- La cuantización introduce divergencia respecto a BF16 (KL 0,034 a 2K), por lo que no es idéntica al modelo original.
- El drafter MTP es necesario para el motor Hypalogos y debe descargarse en la misma carpeta; no forma parte del archivo del modelo.
- El contexto completo de 1M requiere configuraciones de 2 a 4 GPU; en una sola GPU el límite práctico es 262K tokens.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación.
- El soporte en llama.cpp requiere compilaciones con Qwen4-35B-A3B (diciembre de 2026 o posterior).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo `NOTICE` y la licencia original de Qwen para cumplir con los requisitos de atribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hypalogos/Qwen4-35B-A3B-Hypalogos-Q4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión Q8 de Hypalogos: https://huggingface.co/hypalogos/Qwen4-35B-A3B-Hypalogos-Q8-GGUF
- Motor Hypalogos: https://hypalogos.ai
- Benchmarks de Hypalogos: https://hypalogos.ai/benchmarks.html
- Guía de inicio: https://hypalogos.ai/getting-started.html
- Cuantización Hypalogos Q4 para Qwen3.8 Flash (referencia metodológica): https://huggingface.co/hypalogos/Qwen3.8-Flash-Next-Hypalogos-Q4-GGUF
