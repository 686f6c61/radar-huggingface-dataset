# modeling247/Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD

## Resumen

Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD es una cuantización del potenciador de prompts (prompt enhancer) de texto a imagen derivado de Qwen-Image 2.1, publicado por el usuario modeling247. Su función es recibir una instrucción breve del usuario (por ejemplo, "un faro en una costa tormentosa") y reescribirla en el caption largo y estructurado con el que se entrenó el generador Qwen-Image 2.1. No genera imágenes: produce el texto que alimenta al modelo de difusión.

El modelo parte de pottokao/Qwen-Image-2.1-PE-T2I-Heretic, una variante "uncensored" del potenciador oficial Qwen/Qwen-Image-2.1-PE-T2I, y se ha convertido desde checkpoints de transformers a un contenedor `.rad` propietario del motor radiance en cuantización IQ4R (w8a8_fwht128, GPTQ). El resultado ocupa 7,03 GiB frente a los 16,60 GiB en bf16, lo que permite servirlo junto al generador en una única GPU de 32 GiB mediante intercambio automático entre modelos.

Es relevante porque aborda un problema práctico de despliegue: los potenciadores de prompts suelen ser modelos de varios miles de millones de parámetros que no caben simultáneamente con el generador en tarjetas de consumo profesional. Esta cuantización reduce la huella a 6,86 GiB en VRAM y documenta latencias y costes de intercambio medidos en una AMD R9700.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con torre de visión (arch. `qwen35` en radiance); no se detalla el número de capas ni dimensiones |
| Parametros totales | No disponible (el nombre del fichero de receta sugiere ~9B, sin confirmación oficial) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | `max-model-len` recomendado de 12288 tokens (system prompt ~2,4k + reescritura); el modelo base no declara contexto oficial |
| Tipos de cuantizacion | IQ4R (`w8a8_fwht128`, GPTQ); cabecera de salida en bf16, embeddings en i8, torre de visión en bf16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` — Qwen Research License (heredada del upstream) |
| Formato de pesos | Contenedor `.rad` (radiance); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que es un modelo de chat con razonamiento y torre de visión, servido por el motor radiance bajo la arquitectura `qwen35`. El potenciador upstream se entrenó específicamente para producir un "contrato de respuesta": un objeto JSON con la clave `rewritten_prompt` como última parte de la respuesta, precedido de tokens de razonamiento (etiquetas think). El autor advierte que el contrato de respuesta forma parte del entrenamiento y que el modelo es inútil sin el `system_prompt.txt` que se distribuye en el repositorio.

El proceso de cuantización es de dos pasadas: conversión del contenedor bf16, calibración del motor con un corpus de 79 documentos y Hessianos reales, y conversión GPTQ con la receta incluida de 145 reglas. Se cuantizaron 144 pesos sin fallos de calibración, con un error de pesos del orden de 1e-1. No todo se reduce a 4 bits: la cabecera de salida se mantiene en bf16 (1,89 GiB), los embeddings en i8 (0,95 GiB) y la torre de visión en bf16 (0,85 GiB), lo que explica que el contenedor sea el 42 % del tamaño bf16 en lugar del 25 % teórico. No se documentan detalles sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reescritura de prompts de texto a imagen: transforma instrucciones breves en captions largos y estructurados.
- Razonamiento intermedio con etiquetas think antes de emitir la respuesta final (600–900 tokens de pensamiento medidos).
- Salida estructurada en JSON con la clave `rewritten_prompt`, extraíble con `raw_decode`.
- Procesamiento de imágenes gracias a la torre de visión conservada en bf16 (relevante para el modelo hermano de edición I2I).
- Conversación multi-turno mediante API compatible con `/v1/chat/completions`.
- Modo "uncensored" heredado del checkpoint base, con menor rechazo de contenidos.
- No soporta tool calling ni function calling según la información disponible.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Pipeline de generación de imágenes por texto: el modelo reescribe la instrucción del usuario y el resultado se envía a `/v1/images/generations` del generador Qwen-Image; reduce la brecha entre prompts cortos y el formato de entrenamiento del difusor.
- Despliegue en una sola GPU de 32 GiB: gracias a sus 6,86 GiB en VRAM y al grupo exclusivo de radiance, puede convivir por intercambio con el generador IQ8R (28,78 GiB) en una AMD R9700.
- Servicio de mejora de prompts como API interna: se expone como endpoint de chat y se integra en aplicaciones de diseño o marketing que reciben briefs de una línea.
- Automatización de flujos creativos por lotes: la latencia de reescritura de 13–21 s por prompt permite procesar colas de briefs en segundo plano mientras el generador atiende peticiones.
- Investigación sobre prompting y calidad de imagen: permite comparar captions generados por el modelo frente a prompts manuales para estudiar su efecto en la fidelidad del resultado.
- Prototipado de asistentes de edición de imagen: combinado con el hermano I2I Heretic (mismo formato IQ4R), cubre tanto la creación como la edición dentro de la misma flota radiance.
- Entornos con restricciones de censura: la variante Heretic resulta adecuada para casos creativos que el potenciador oficial rechazaría, asumiendo los riesgos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento medidos por el autor son de latencia y huella:

| Metrica | Valor medido |
|---|---|
| Huella en VRAM (residente) | 6,86 GiB |
| Tamano del fichero `.rad` | 7,03 GiB (desde 16,60 GiB bf16) |
| Tiempo de carga | ~11 s |
| Latencia de reescritura T2I | 13–21 s (600–900 tokens de pensamiento; salida de 2,7–5,4k caracteres) |
| Turno completo enhance→generate (1024×1024) | 45–52 s |
| Generación sola con generador residente | ~4 s |
| Coste de park / restore del potenciador | ~0,1 s / ~11 s |

## Requisitos de hardware

- VRAM estimada: 6,86 GiB en residencia con IQ4R; el fichero en disco es de 7,03 GiB.
- GPU recomendadas: AMD R9700 (31,9 GiB, medida por el autor); se requiere una GPU con al menos ~8 GiB libres para servirlo en solitario.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GiB o más de VRAM libre, siempre que el motor radiance soporte la arquitectura `qwen35`.
- Despliegue: exclusivamente mediante el motor radiance (`docker.io/stilldeadcode/radiance:2.9.0` o superior); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI al no distribuirse safetensors ni GGUF.
- Configuración sugerida: `max-num-seqs: 1`, `max-model-len: 12288`, `kv-cache-dtype: i8`, `park: ram`, `ttl: 10m`.
- Throughput: no disponible; la latencia por petición de reescritura es de 13–21 s con `max-num-seqs: 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Huella / notas |
|---|---|---|---|---|---|
| Este modelo (IQ4R) | No disponible (~9B según nombre de receta) | 12288 recomendado | `.rad` (radiance) | Qwen Research | 6,86 GiB VRAM, 13–21 s por reescritura |
| pottokao/Qwen-Image-2.1-PE-T2I-Heretic (bf16) | No disponible | No disponible | transformers | Qwen Research | 16,60 GiB; requiere más VRAM, sin cuantizar |
| Qwen/Qwen-Image-2.1-PE-T2I (oficial) | No disponible | No disponible | transformers | Qwen Research | Potenciador original, sin variante "uncensored" |
| modeling247/Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD | No disponible | 24576 recomendado | `.rad` (radiance) | Qwen Research | Hermano para edición de imagen; no intercambiable con este |

## Limitaciones y advertencias

- El modelo es inútil sin el `system_prompt.txt` del repositorio: el contrato de respuesta forma parte del entrenamiento y debe enviarse literalmente.
- No es intercambiable con el potenciador de edición I2I: usar el prompt equivocado produce escenas inventadas o filtra lenguaje de edición en prompts normales.
- Solo soporta inglés; no hay evidencia de calidad en castellano u otros idiomas.
- La variante "uncensored" reduce los filtros de contenido, con el riesgo asociado de generar descripciones inapropiadas o no alineadas.
- Riesgo de alucinación en la reescritura: puede añadir elementos no presentes en el brief original.
- La licencia Qwen Research impone restricciones de uso comercial; conviene revisar el enlace de licencia del repositorio base antes de producción.
- Dependencia de un motor propietario (radiance) y de un formato `.rad`: no hay portabilidad a ecosistemas estándar como vLLM o llama.cpp.
- El repositorio registra 0 descargas y 0 likes, sin validación comunitaria de la cuantización.
- El rendimiento medido corresponde a una única GPU (AMD R9700); no hay datos en otras plataformas.
- El intercambio entre modelos añade 11 s (potenciador) o 23–36 s (generador) a los turnos que alternan modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modeling247/Qwen-Image-2.1-PE-T2I-Heretic-IQ4R-RAD
- Modelo base cuantizado: https://huggingface.co/pottokao/Qwen-Image-2.1-PE-T2I-Heretic
- Potenciador upstream oficial: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-T2I
- Generador Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo hermano de edición (I2I): https://huggingface.co/modeling247/Qwen-Image-2.1-PE-I2I-Heretic-IQ4R-RAD
- Licencia: https://huggingface.co/pottokao/Qwen-Image-2.1-PE-T2I-Heretic/blob/main/LICENSE
