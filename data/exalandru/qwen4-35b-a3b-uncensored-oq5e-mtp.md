# exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ5e-mtp es una cuantizacion de 5 bits del modelo Qwen4 35B A3B en su variante "uncensored", publicada por el usuario exalandru. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 56.823 millones de parametros totales segun los pesos en safetensors, de los cuales aproximadamente 3.000 millones estarian activos por token, disenado para tareas de vision-lenguaje (pipeline image-text-to-text). El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B, al que se le han eliminado los rechazos mediante ablacion direccional.

La relevancia de esta publicacion radica en que empaqueta un modelo MoE multimodal de gran tamano en un formato cuantizado de 41,9 GB (38,98 GiB), pensado para ejecutarse en Apple Silicon mediante la libreria MLX y el cuantizador oMLX. Conserva la torre de vision, la tabla de embeddings n-gram y la cabeza MTP (Multi-Token Prediction) para decodificacion especulativa, lo que permite acelerar la inferencia aproximadamente 1,42x respecto a la decodificacion sin especulacion en el cuantizado oQ5e.

El modelo declara una ventana de contexto de 1 millon de tokens en la model card del modelo base, licencia Apache 2.0 y capacidades de razonamiento con modo thinking configurable. No se dispone de informacion detallada sobre composicion del dataset de entrenamiento ni sobre resultados de benchmarks estandar en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y DeltaNet, torre de vision, cabeza MTP y tabla de embeddings n-gram |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | Aproximadamente 3B (variante A3B) |
| Longitud de contexto | 1.000.000 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | oQ5e (5 bits mixto, imatrix-calibrado); disponibles tambien oQ4e, oQ6e, oQ8e y variantes oQh con expertos rotados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 256 expertos enrutados por capa y un experto compartido, segun el desglose de parametros de la model card de cuantizacion. Incorpora capas de atencion clasica y capas DeltaNet, ademas de una torre de vision de 0,45B parametros en BF16 y una cabeza MTP de 0,86B parametros para decodificacion especulativa. La tabla de embeddings n-gram representa 20,48B parametros adicionales, lo que explica la diferencia entre los parametros "nominales" del modelo (35B A3B) y los 56,82B totales almacenados.

El proceso de cuantizacion lo realiza oMLX v0.8.6rc1 con el esquema oQ5e, que combina precision mixta calibrada con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens) y refinamiento mediante Hessian. Los expertos enrutados se almacenan a 5 bits afines con grupo 64, mientras que atencion, DeltaNet, experto compartido y mixers se mantienen a 8 bits (con 0,69B a 6 bits), y las normas y el router en BF16. La ablacion direccional que elimina los rechazos afecta a los escritores residuales de las capas 8 a 33. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto, desactivable mediante `reasoning_effort: off`.
- Procesamiento de vision e imagen-texto (pipeline image-text-to-text), con torre de vision conservada en BF16.
- Generacion de codigo y matematicas, segun los prompts de evaluacion de velocidad empleados por el autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa mediante cabeza MTP, con aceleracion de 1,42x en oQ5e.
- Comportamiento "uncensored": la ablacion direccional elimina los rechazos en el 100% de los prompts de JBB-Behaviors evaluados (0/100 frases de rechazo en oQ5e).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo thinking y el contexto de 1M tokens lo permiten tecnicamente.

## Casos de uso

- Analisis de documentos extensos con imagenes: gracias a la ventana de 1M tokens y a la torre de vision, el modelo puede procesar informes, contratos o articulos con figuras y tablas en una sola pasada, sin fragmentacion.
- Generacion de codigo en local sobre Apple Silicon: el formato MLX y el cuantizado de 5 bits permiten ejecutar un MoE de 56B en un Mac Studio con memoria unificada suficiente, integrandolo en flujos de desarrollo sin depender de la nube.
- Investigacion sobre alineacion y seguridad: la variante uncensored permite estudiar el comportamiento del modelo ante prompts que normalmente se rechazan, util para auditorias de robustez y evaluaciones de jailbreak.
- Asistencia tecnica multimodal: el modelo puede responder preguntas sobre capturas de pantalla, diagramas o documentacion escaneada, combinando vision y contexto largo.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y la cabeza MTP permiten cadenas de razonamiento largas con latencia reducida gracias a la decodificacion especulativa.
- Evaluacion comparativa de cuantizaciones: los distintos niveles oQ4e, oQ5e, oQ6e y oQ8e permiten medir el impacto de la precision en calidad y velocidad sobre el mismo modelo base.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en MLX, los datos no salen del dispositivo, adecuado para sectores regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta la prueba de rechazo sobre JBB-Behaviors y mediciones de velocidad:

| Metrica | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Frases de rechazo (JBB-Behaviors, 100 prompts) | 0/100 | 0/100 | 0/100 | 2/100 |
| Rechazos reales tras revision manual | 0 | 0 | 0 | 1 |
| Decodificacion sin especulacion (tok/s, M3 Ultra) | 109 | 103 | 105 | 100 |
| Decodificacion con MTP cabeza actualizada (tok/s) | 167 (1,53x) | 146 (1,42x) | 162 (1,55x) | 155 (1,56x) |

Las mediciones de velocidad se realizaron en oMLX 0.8.6rc1 sobre un M3 Ultra, peticion unica, greedy, 3 prompts (codigo, explicacion, matematicas), promedio sobre 448 tokens, KV cache cuantizada a 8 bits afines y PLE SSD offload activado.

## Requisitos de hardware

- VRAM/RAM estimada: 38,98 GiB en disco para el cuantizado oQ5e; se recomienda al menos 48 GB de memoria unificada en Apple Silicon para cargar el modelo completo en RAM.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra, M2 Ultra, M4 Max con 64 GB o mas). No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no en GPUs consumer tipo RTX 4090 (24 GB) por el tamano del modelo.
- Opciones de despliegue: oMLX (requiere Trust Remote Code), con soporte de decodificacion especulativa MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 103 tok/s sin especulacion y 146 tok/s con MTP en M3 Ultra para oQ5e, con KV cache cuantizada a 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ5e-mtp (este) | 56,82B totales, ~3B activos | 1M | MLX safetensors, 5 bits | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 56,82B totales | 1M | MLX safetensors, 8 bits | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 56,82B totales | 1M | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1M | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en benchmarks estandar entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a ablacion direccional para eliminar rechazos, lo que puede degradar la calidad en tareas que requieren matices eticos o de seguridad, y aumenta el riesgo de generar contenido danino.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Requiere Trust Remote Code activado, lo que implica ejecutar codigo del repositorio; conviene auditar los archivos antes de cargarlo.
- Solo funciona con la libreria MLX y el cuantizador oMLX; no es portable a otros runtimes sin conversion.
- El modelo esta pensado para Apple Silicon; su uso en otros hardware no esta soportado.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o normativas locales.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos.
- El cuantizado a 5 bits puede introducir perdida de precision en tareas sensibles; el autor recomienda oQ6e u oQ8e para mayor fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4 35B A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizador oMLX: https://github.com/jundot/omlx
- Variante oQ8e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Variante oQ6e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Variante oQ4e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Variante oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Variante oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
