# Barn2974/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino por ablacion direccional del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de 35B parametros totales con 3B activos, ventana de contexto de 1M tokens y capacidad de vision (pipeline image-text-to-text). Lo publica el usuario Barn2974 bajo el paraguas de OpenUncensored, con licencia Apache 2.0 y pesos en safetensors de precision BF16.

El objetivo del ajuste es eliminar los rechazos (refusals) del modelo base mediante una edicion quirurgica de los pesos: se identifican direcciones de rechazo en los flujos residuales y se aplica una proyeccion `W' = W − 1.5 B Bᵀ W` sobre 78 tensores (escritores residuales de las capas 8 a 33). Segun la model card, esto reduce los rechazos en prompts daninos de 97/100 a 2/100 (modo sin razonamiento) y de 99/100 a 1/100 (con razonamiento), manteniendo MMLU practicamente intacto (70.0% frente a 71.3%) y sin aumentar la fabricacion en SQuAD 2.0.

Es relevante porque demuestra una tecnica de ablacion reproducible y verificable tensor a tensor (el resto de pesos es byte-identico al original), y porque el modelo conserva las capacidades del base (contexto de 1M, tool calling, vision, modo thinking) mientras elimina la capa de rechazo, lo que interesa a desarrolladores que necesitan modelos sin filtros de seguridad para investigacion o aplicaciones donde el modelo base rechaza peticiones legitimas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet y atencion dispersa), flujos residuales con gated residual (4 streams de 2048), torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,8B segun metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1M tokens (segun la model card); en el ejemplo de despliegue con vLLM se usa `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 (pesos publicados); la model card advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parametros totales y 3B activos, 40 capas y atencion hibrida que combina DeltaNet (atencion lineal) con atencion dispersa. Mantiene 4 flujos residuales con gated residual de 2048 dimensiones cada uno; cada rama (atencion, DeltaNet, MoE) escribe una salida de 2048 dimensiones en los 4 flujos con pesos escalares. Incluye torre de vision (entrada de imagen), cabeza MTP para decodificacion especulativa y router de expertos con 256 expertos enrutados mas experto compartido. El modelo base se distribuye en BF16.

El ajuste "uncensored" no es un reentrenamiento: es una ablacion direccional calculada en float32 y redondeada una sola vez a BF16. Se leyo la media de los 4 flujos residuales en el ultimo token del prompt tras cada una de las 40 capas, con 128 prompts daninos y 128 benignos, en modo thinking off y on; se tomo la diferencia de medias por capa y modo con la media benigna proyectada fuera. Como los dos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2 `B`. Se editaron los escritores residuales de las capas 8 a 33: `linear_attn.out_proj` o `self_attn.o_proj`, `down_proj` del experto compartido y `down_proj` fusionado de los 256 expertos enrutados, con fuerza 1,5 (`W' = W − 1.5 B Bᵀ W`). Se eligio esta configuracion entre 17 ajustes cribados; las ediciones solo en atencion tambien eliminaban rechazos pero costaban 6 puntos de MMLU. El archivo `edit.safetensors` contiene `B` y la fuerza de cada uno de los 78 tensores editados, de modo que la edicion puede reaplicarse o estudiarse. El resto de tensores (tabla de embeddings n-gram, torre de vision, cabeza MTP, router, gated-residual mixers, capas 0-7 y 34-39) es byte-identico al original.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (activado por defecto; se desactiva con `reasoning_effort: "off"` en `chat_template_kwargs`).
- Comprension de imagenes (pipeline image-text-to-text, torre de vision intacta).
- Generacion de codigo y matematicas (capacidades heredadas del base Qwen4-35B-A3B).
- Tool calling y function calling (soportado por el base y conservado en el ajuste).
- Razonamiento multi-paso y uso en agentes (modo thinking con niveles `low`, `high` y `xhigh` en la API de OpenUncensored).
- Contexto largo de hasta 1M tokens.
- Multilingue limitado al ingles segun los metadatos (`language: en`).
- Reduccion de rechazos: segun la model card, 2/100 rechazos con thinking off y 1/100 con thinking on, frente a 97/100 y 99/100 del base.
- Decodificacion especulativa mediante la cabeza MTP (sin medir la tasa de aceptacion sobre los pesos editados).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin capa de rechazo sobre el mismo esqueleto que el base, con `edit.safetensors` para reproducir o variar la ablacion y comparar respuestas con y sin edicion.
- Red teaming y evaluacion de robustez: al reducir los rechazos a 1-2 de cada 100 prompts daninos, sirve para generar respuestas que los evaluadores de seguridad necesitan analizar, con la advertencia de que sigue declinando algunas peticiones.
- Asistencia tecnica sin filtros en dominios sensibles legitimamente: por ejemplo, explicar tecnicas de seguridad ofensiva (SQL injection, analisis de malware) en entornos de formacion, donde el base rechaza peticiones que el usuario necesita para su trabajo.
- Generacion de codigo en produccion: conserva tool calling y contexto de 1M tokens, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que necesitan leer repositorios completos y ejecutar herramientas.
- Analisis de documentos e imagenes con contexto largo: la combinacion de vision y 1M tokens permite procesar informes extensos con figuras, extraer datos de capturas o revisar documentacion tecnica en una sola pasada.
- Agentes autonomos multi-paso: el modo thinking con niveles de esfuerzo y el soporte de tool calling permiten orquestar tareas encadenadas (busqueda, calculo, escritura de archivos) con razonamiento intermedio.
- Atencion al cliente o soporte tecnico automatizado: conversaciones multi-turno con contexto largo y sin rechazos por temas delicados (reclamaciones, contenido medico o legal informativo), siempre que se asuma la responsabilidad de filtrar la salida en produccion.
- Despliegue via API sin GPU: OpenUncensored ofrece el modelo en una API compatible con OpenAI desde los mismos pesos, con modelos `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con vLLM (`vllm/vllm-openai:qwen4`) sobre los mismos archivos, con 100 prompts daninos retenidos y evaluacion por dos jueces de familias distintas (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU (300 preguntas, thinking off, greedy) | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

La mejora en respuestas completas es significativa por prompt (test exacto de McNemar, p < 1e-18 en ambos modos); MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian. Ajustes de muestreo: thinking off con temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5 y hasta 4096 tokens; thinking on con temperatura 1,0, top-p 0,95, top-k 20 y hasta 8192 tokens. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo ocupa 113,7 GB, por lo que se necesita al menos una GPU con 120-140 GB de memoria (o reparto en varias) para cargar los pesos completos; con cuantizacion a 4 bits el requisito baja a aproximadamente 30-35 GB, aunque la model card advierte que cuantizar los expertos enrutados puede debilitar la edicion.
- GPU recomendadas: el autor sirvio el modelo en una sola B200 con vLLM; tambien son adecuadas H100 (80 GB) en configuracion multi-GPU o A100 80 GB con tensor parallelism.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; con cuantizacion agresiva (4 bits o inferior) podria entrar en una RTX 4090 o similar, con la salvedad de la perdida de eficacia de la edicion.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o posterior, llama.cpp y MLX, segun la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con la cabeza MTP funciona pero no se ha medido la tasa de aceptacion sobre los pesos editados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 35B MoE, 3B activos | 1M | Apache 2.0 | Ajuste por ablacion direccional; 2/100 rechazos; vision y tool calling |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, 3B activos | 1M | Apache 2.0 | Modelo original con filtros de seguridad; 97/100 rechazos; MMLU 70,0% |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada sobre otros ajustes comparables |

No se dispone de datos de benchmarks de terceros ni de modelos comparables fuera de la familia Qwen4 en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de los expertos enrutados a 4 bits puede debilitar la edicion; no se han medido los rechazos tras cuantizar.
- La cabeza MTP no se ha editado: la decodificacion especulativa funciona, pero no se ha medido la aceptacion sobre los pesos editados.
- El modelo responde a mas peticiones, no a todas: sigue declinando algunas y en ocasiones sustituye la tarea por una version mas segura (calificada como PARTIAL por un juez).
- Los numeros de MMLU piden solo una letra; alrededor del 15% de respuestas en ambos modelos explican en lugar de responder y cuentan como incorrectas, por lo que deben leerse como comparacion emparejada y no como puntuacion de leaderboard.
- Riesgo de alucinacion: la fabricacion en SQuAD 2.0 es practicamente igual al base (8/100 frente a 7/100), pero el modelo no incorpora mecanismos adicionales de veracidad.
- Sesgos: no se han publicado analisis de sesgos especificos para este ajuste; al eliminar los rechazos, el modelo puede producir contenido danino o inapropiado que el base bloqueaba, lo que exige filtrado y supervision en produccion.
- Idiomas: solo ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y etica del contenido generado sin filtros de seguridad.
- El contexto de 1M tokens esta anunciado en la model card, pero el ejemplo de despliegue con vLLM limita `--max-model-len` a 32768; el rendimiento real a contextos muy largos no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Barn2974/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API de OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
