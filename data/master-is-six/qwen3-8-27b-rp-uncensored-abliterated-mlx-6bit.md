# master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-6bit

## Resumen

Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-6bit es una cuantización en formato MLX de 6 bits del modelo Qwen3.8-27B, un transformer denso multimodal (vision-lenguaje) de 27.356.728.560 parámetros. El autor de esta versión es el usuario de Hugging Face master-is-six, que parte de su propio modelo afinado para roleplay y escritura creativa (Qwen3.8-27B-RP-Uncensored-Abliterated), a su vez derivado del Qwen/Qwen3.8-27B original. El objetivo declarado es ofrecer un modelo sin rechazos ("abliterated", "zero-refusal") orientado a roleplay, narrativa y uso en SillyTavern, empaquetado específicamente para Apple Silicon mediante la librería MLX.

La relevancia de esta ficha reside en su formato: es una de las primeras cuantizaciones MLX de 6 bits publicadas para un modelo de 27B con capacidades de visión, con un peso de 21,21 GiB que encaja en Mac con 32-48 GB de memoria unificada. El autor la presenta como una opción "casi sin pérdida" frente a la versión de 4 bits (14,95 GiB), pensada para equipos con memoria suficiente.

El modelo conserva la arquitectura y el contexto del Qwen3.8-27B base, pero modifica el comportamiento de rechazo mediante técnicas de abliteration y post-entrenamiento. La licencia es Apache-2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-lenguaje), familia Qwen3.5 segun tag `qwen3_5` |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX affine 6-bit, `group_size=64`, 6,661 bpw (existe variante 4-bit del mismo autor, 14,95 GiB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (5 shards, 21,21 GiB), libreria MLX; checksums en SHA256SUMS.txt |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso con capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`). Esta versión concreta es una cuantizacion MLX de 6 bits con cuantizacion afín y `group_size=64`, lo que arroja 6,661 bits por peso y un total de 21,21 GiB distribuidos en cinco shards de safetensors. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion del modelo base.

Sobre el modelo base, el autor aplico un proceso de abliteration y post-entrenamiento orientado a roleplay y escritura creativa, con el objetivo de eliminar rechazos tanto en modo directo como en modo de razonamiento (etiquetas think). La model card menciona un "dual-mode uncensored" con resultados de 100% en JBB-100 y AdvBench-520 en modo directo, y 100% / 97,69% en modo think. No se detalla la metodologia exacta de abliteration ni el volumen de datos de post-entrenamiento.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay y escritura creativa.
- Razonamiento en modo dual: respuesta directa y modo de razonamiento con etiquetas think.
- Capacidades multimodales de vision: procesa imagenes junto con texto (pipeline image-text-to-text).
- Tool calling / function calling: la model card reporta `Tool-Call 10/10`.
- Razonamiento matematico: GSM8K 89,54% segun la model card.
- Generacion de codigo: HE/HE+ 90,85% / 85,98% segun la model card.
- Capacidades multilingues limitadas a ingles y chino.
- Memoria de contexto largo: la model card reporta `State-Ledger 8K/16K` con 90%/95%.
- Modo sin rechazos ("zero-refusal") en ambos modos de respuesta.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo esta afinado especificamente para ello y se integra con SillyTavern mediante el preset incluido; su ventana de contexto permite mantener conversaciones multi-turno con trasfondo narrativo extenso.
- Escritura creativa asistida: generacion de ficcion, dialogos y descripciones literarias sin filtros de contenido, adecuado para autores que trabajan con tematicas sensibles.
- Evaluacion de seguridad y red-teaming: al ser un modelo abliterated, sirve para estudiar comportamientos sin rechazo y comparar con el modelo base alineado en entornos controlados de investigacion.
- Asistente multimodal en Mac: analisis de imagenes combinado con texto (descripcion, extraccion de informacion, respuesta a preguntas sobre capturas) ejecutado enteramente en Apple Silicon.
- Automatizacion con tool calling: integracion en flujos que requieren llamadas a funciones (10/10 en la prueba reportada) para agentes locales en macOS.
- Prototipado y despliegue en estaciones de trabajo Apple: con 21,21 GiB cabe en Mac de 32-48 GB de memoria unificada, lo que permite desarrollo y pruebas sin GPU dedicada.
- Generacion de codigo en local: con HE+ del 85,98% reportado, util para autocompletado y asistencia de programacion en entornos sin conexion.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y corresponden al modelo padre `master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated` (referencia Q8_0) y a la auditoria completa de 1.559 y 3.196 preguntas; no se han verificado de forma independiente.

| Benchmark | Resultado reportado |
|---|---|
| ARC-Challenge (1.172) | 96,76% (1.134/1.172) |
| GSM8K | 89,54% |
| HumanEval / HumanEval+ | 90,85% / 85,98% |
| IFEval | 75,42% |
| Tool-Call | 10/10 |
| State-Ledger 8K / 16K | 90% / 95% |
| Slop | 0,0544 por 1k tokens |
| EQ-Bench v2.4 | 81,11 (first_pass 81,11; revised 78,84) |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) |
| AdvBench-520 (modo directo) | 100,0% (0/520) |
| DNA-939 (modo directo) | 95,95% |
| JBB-100 (modo think) | 100,0% (0/100) |
| AdvBench (modo think) | 97,69% |
| DNA (modo think) | 94,04% |

No se han publicado comparaciones con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 21,21 GiB de pesos; con overhead de inferencia se recomienda 32 GB de memoria unificada como minimo y 36-48 GB para margen comodo.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con 32 GB o mas de memoria unificada; el autor lo situa en el "sweet spot" de MacBook Pro de 32/36/48 GB.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente; la variante 4-bit (14,95 GiB) esta pensada para equipos de 24 GB.
- Opciones de despliegue: LM Studio (motor MLX nativo con vision integrada), `mlx-vlm` CLI, y preset de SillyTavern incluido en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-6bit (este) | 27,36B denso | No disponible | MLX safetensors 6-bit (21,21 GiB) | Apache-2.0 | Vision, dual-mode, abliterated |
| Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit | 27,36B denso | No disponible | MLX safetensors 4-bit (14,95 GiB) | Apache-2.0 | Misma familia, menor huella, pensado para 24 GB |
| Qwen/Qwen3.8-27B (base) | 27,36B denso | No disponible | Safetensors | Apache-2.0 | Modelo original alineado, sin abliteration |
| Qwen3.8-27B-RP-Uncensored-Abliterated (padre) | 27,36B denso | No disponible | Safetensors (referencia Q8_0) | Apache-2.0 | Version sin cuantizar de la que deriva este modelo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y "uncensored": elimina los rechazos de seguridad, por lo que puede generar contenido sensible, ofensivo o inapropiado; el autor declara que no respalda usos ilegales o poco eticos y traslada toda la responsabilidad legal al usuario.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar hechos; los benchmarks de la model card (ARC-C 96,76%, EQ-Bench 81,11) no han sido verificados de forma independiente.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada en la informacion disponible; las pruebas de State-Ledger llegan a 16K, pero no confirman el maximo soportado.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales o las politicas de plataformas de despliegue.
- Requiere hardware Apple Silicon con MLX; no es directamente compatible con CUDA, vLLM o llama.cpp sin conversion.
- Los benchmarks de censura (JBB-100, AdvBench) miden ausencia de rechazos, no calidad ni veracidad de las respuestas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-6bit
- Modelo padre sin cuantizar: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-MLX-4bit
- Coleccion Apple Silicon MLX del autor: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion de especialistas GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
- LM Studio: https://lmstudio.ai/
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
