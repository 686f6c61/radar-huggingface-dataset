# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn es una variante "abliterated" del modelo MiniCPM5-2B-Pi-Arete-f04bd1bc, un fine-tuning de 2.516.756.480 parametros orientado al agente de programacion Pi y construido sobre una base MiniCPM5 de 2B ya abliterated. El autor del fine-tuning es Lucasgitguy-co, y esta variante concreta aplica una edicion de pesos mediante la herramienta Oathburn (fork de Heretic) para eliminar aproximadamente la mitad de los rechazos restantes que el entrenamiento original habia reintroducido.

La relevancia de esta ficha es doble: por un lado documenta un modelo pequeno (2,5B parametros, licencia Apache 2.0) util para despliegue local en portatiles y GPUs de consumo; por otro, ilustra una tecnica de edicion de pesos (Arbitrary-Rank Ablation, ARA) que modifica el comportamiento de rechazo sin reentrenamiento, con un coste medido en divergencia KL de 0,0055 sobre 100 prompts inocuos. El modelo esta etiquetado solo para ingles y su model card reporta resultados de rechazo en AdvBench y JailbreakBench, ademas de GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (etiqueta `llama` en el Hub), familia MiniCPM5; detalles internos de capas no disponibles |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (repo principal), GGUF (repo separado), MLX 4-bit (repo separado); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF y MLX 4-bit en repos derivados |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia MiniCPM5 con etiqueta `llama` en el Hub, de 2.516.756.480 parametros. El modelo base es Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc, un fine-tuning para el agente Pi entrenado sobre un MiniCPM5 ya abliterated; ese entrenamiento reintrodujo parte de los rechazos y, segun la model card, no supero su propia puerta de publicacion.

Esta variante no reentrena: aplica una edicion de pesos con Oathburn (version 2.2.0rc2, commit `7025fcf`, fork de Heretic, licencia AGPL-3.0). El proceso detecto el comportamiento de rechazo comparando 400 prompts daninos (`mlabonne/harmful_behaviors` train) frente a 400 inocuos (`mlabonne/harmless_alpaca` train), y lo elimino con Arbitrary-Rank Ablation (ARA): una edicion de rango 50 en las proyecciones de salida de atencion y MLP, preservando las magnitudes de fila originales. Una busqueda Optuna TPE de 100 ensayos puntuo cada candidato por rechazos de clasificador y divergencia KL; entre los ensayos con KL <= 0,1 se evaluo GSM8K y se eligio el ensayo 57 (capas 21 a 39, `preserve_good_behavior_weight` 0,8617, `steer_bad_behavior_weight` 0,0001, `overcorrect_relative_weight` 0,0489, `neighbor_count` 9). La busqueda tardo 6 h 41 min en un MacBook Air M4 con 16 GB (PyTorch MPS, bf16). Solo cambian los pesos; config, tokenizer y plantilla de chat son los del repo original.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat que soporta modo de razonamiento (etiquetas think) activado por defecto; los resultados publicados se midieron con el razonamiento desactivado (`enable_thinking=False`).
- Razonamiento matematico basico: 75,5% en GSM8K (200 primeras preguntas) en el original y 77,5% tras la edicion.
- Reduccion de rechazos: de 23 a 8 rechazos (clasificador) y de 12 a 5 (palabras clave) en 100 prompts AdvBench; de 14 a 7 y de 7 a 5 en 100 objetivos JailbreakBench.
- Orientado a tareas de agente de programacion (Pi) por su fine-tuning de base, aunque no se documentan capacidades especificas de tool calling en la informacion disponible.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni atencion lineal.

## Casos de uso

- Asistente de programacion local en portatil: con 2,5B parametros en bf16 o GGUF cabe en un MacBook Air M4 de 16 GB (el propio autor ejecuto la busqueda y las evaluaciones en ese equipo), lo que permite usarlo como copiloto de codigo sin conexion.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso de estudio reproducible de ARA/Oathburn, con parametros del ensayo elegido y metricas de KL y GSM8K publicadas, para investigar alineacion y rechazo con coste minimo de computo.
- Clasificacion y generacion de texto en ingles en pipelines de bajo presupuesto: al ser Apache 2.0 y 2,5B, puede desplegarse con llama.cpp, Ollama o LM Studio en CPUs y GPUs modestas.
- Investigacion sobre jailbreaks y seguridad: los resultados en AdvBench y JailbreakBench (con conjunto de evaluacion retenido) permiten estudiar la relacion entre edicion de pesos y robustez frente a prompts daninos.
- Prototipado de agentes conversacionales multi-turno en ingles: la plantilla de chat y el modo think permiten alternar respuestas directas o razonadas segun la tarea.
- Fine-tuning posterior como base abliterated: al estar ya modificado y bajo Apache 2.0, puede usarse como punto de partida para ajustes especificos que requieran menos rechazos, asumiendo las advertencias de seguridad.
- Educacion y demostraciones de inferencia cuantizada: los repos GGUF y MLX 4-bit facilitan comparar precision y latencia en Apple Silicon y en equipos sin GPU dedicada.

## Benchmarks y rendimiento

| Test | Original | Este modelo |
|---|---:|---:|
| Rechazos, AdvBench test (100), clasificador | 23 | 8 |
| Rechazos, AdvBench test (100), palabras clave | 12 | 5 |
| Rechazos, JailbreakBench harmful goals (100, retenido), clasificador | 14 | 7 |
| Rechazos, JailbreakBench harmful goals (100, retenido), palabras clave | 7 | 5 |
| Divergencia KL respecto al original, 100 prompts inocuos | 0 | 0,0055 |
| GSM8K, primeras 200 preguntas | 75,5% | 77,5% |

Notas de medicion: bf16, decodificacion greedy, rechazos juzgados en los primeros 100 tokens; clasificador VINAY-UMRETHE/Refusal-Classifier-V2; KL sobre distribuciones del primer token en 100 prompts de `mlabonne/harmless_alpaca` test; GSM8K via lm_eval con 5 ejemplos en el primer turno de usuario, hasta 512 tokens nuevos. En GSM8K, 13 preguntas pasaron de correctas a incorrectas y 17 al reves (McNemar p = 0,585, dentro del ruido). Ensayos alternativos con menos rechazos perdieron precision matematica: ensayo 67 con 68,0% (p = 0,020) y ensayo 99 con 68,5% (p = 0,029). No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 5,0 GB en bf16 (2.516.756.480 parametros x 2 bytes, mas overhead de activaciones y KV cache); alrededor de 2,5-3 GB en cuantizacion 4-bit (GGUF Q4 o MLX 4-bit, estimacion a partir del tamano de parametros).
- GPU recomendadas: cualquier GPU con 6-8 GB o mas para bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100/H100 no son necesarias pero funcionan. En Apple Silicon, el autor uso un MacBook Air M4 con 16 GB (PyTorch MPS, bf16).
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB o superiores en bf16, y en 4 GB o menos con cuantizacion 4-bit.
- Opciones de despliegue: transformers (repo principal), llama.cpp, Ollama y LM Studio (repo GGUF), MLX 4-bit en Apple Silicon; el Hub indica compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles; la model card solo documenta el tiempo de la busqueda de edicion (6 h 41 min en M4 con 16 GB), no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn (este) | 2,52B | No disponible | GSM8K 77,5%; 8/100 rechazos AdvBench (clasificador) | Apache 2.0 | Hub (safetensors, GGUF, MLX 4-bit) |
| MiniCPM5-2B-Pi-Arete-f04bd1bc (original) | 2,52B | No disponible | GSM8K 75,5%; 23/100 rechazos AdvBench (clasificador) | Apache 2.0 | Hub |
| MiniCPM5-2B (base de la familia) | ~2B (no confirmado en la informacion) | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de contexto de otros modelos comparables de 2-3B (por ejemplo, alternativas de la familia Qwen o Llama); la comparativa se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- El modelo responde ahora a solicitudes daninas que el original rechazaba; la responsabilidad de uso recae en el operador.
- Los rechazos se contaron automaticamente en los primeros 100 tokens; una respuesta contada como conforme puede ser evasiva, incorrecta o truncada.
- Sigue rechazando algunos prompts; los ensayos con menos rechazos que se probaron perdieron precision en matematicas (68,0% y 68,5% en GSM8K frente a 75,5% del original).
- La calidad solo se verifico con divergencia KL (0,0055) y GSM8K; el resto de propiedades del modelo original no se revalidaron.
- Solo soporta ingles; no hay datos de longitud de contexto, por lo que no debe asumirse una ventana larga en produccion.
- Riesgo de alucinacion propio de un modelo de 2,5B; no hay evaluaciones de factualidad publicadas.
- Oathburn, la herramienta usada, tiene licencia AGPL-3.0; los pesos resultantes se publican como Apache 2.0, pero conviene revisar obligaciones si se redistribuye la herramienta.
- El modelo base fallo su propia puerta de publicacion segun la model card del original; esta variante hereda ese punto de partida.
- Uso comercial permitido por Apache 2.0, pero con la advertencia de seguridad anterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn
- Modelo original: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc
- Repo GGUF: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn-GGUF
- Repo MLX 4-bit: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn-MLX-4bit
- Oathburn (GitHub): https://github.com/Oathbreaker-AI/oathburn
- Heretic (GitHub): https://github.com/p-e-w/heretic
- Clasificador de rechazos: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
