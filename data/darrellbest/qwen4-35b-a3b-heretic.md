# darrellbest/Qwen4-35B-A3B-Heretic

## Resumen

Qwen4-35B-A3B-Heretic es una variante del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario darrellbest, a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante la tecnica Arbitrary-Rank Ablation (ARA) implementada en la herramienta Heretic. El resultado es un checkpoint en BF16 que conserva integramente la arquitectura, el tokenizador, el procesador y el codigo remoto del modelo original, de modo que puede desplegarse en cualquier entorno donde funcione el Qwen4-35B-A3B oficial.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35B parametros activos y un total real de 55.964.637.040 parametros segun los pesos en safetensors, con torre de vision y pipeline image-text-to-text. La intervencion es quirurgica: solo se han reemplazado 34 matrices, concretamente las proyecciones de salida de atencion y la `down_proj` del experto compartido de las capas 19 a 35, manteniendo el resto de tensores (256 expertos enrutados, embeddings, tabla de n-gramas, `lm_head`, torre de vision y cabeza MTP) byte a byte identicos al release oficial.

La relevancia de esta ficha radica en que documenta un caso de abliteracion de bajo impacto sobre el razonamiento: segun el autor, el modelo mantiene el rendimiento en MATH-500 y en llamadas a herramientas, mientras reduce los rechazos duros de 99/100 a 0/100 con thinking activado. Es un ejemplo representativo de la familia de variantes "uncensored" que circulan sobre modelos Qwen y que resultan utiles para investigacion sobre alineamiento, evaluacion de sesgos y estudios de robustez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con torre de vision y cabeza MTP |
| Parametros totales | 55.964.637.040 |
| Parametros activos | 35B (aproximado, segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); cuantizaciones posteriores no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, con codigo remoto de tokenizer y processor) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con 256 expertos enrutados por capa, un experto compartido, torre de vision para entrada image-text-to-text, tabla de n-gramas y cabeza MTP (multi-token prediction). El checkpoint contiene 1.466 tensores y ocupa 113,7 GB en BF16, identico en tamano al release oficial.

Sobre el entrenamiento original no se aportan datos en la informacion disponible (numero de tokens, composicion del dataset, fases de RLHF/DPO). La intervencion de este repositorio no es un reentrenamiento: se aplica Arbitrary-Rank Ablation (ARA), que ajusta una actualizacion de bajo rango (rango 50) a cada matriz objetivo mediante L-BFGS, de forma que las salidas para prompts daninos se alejen de su posicion original mientras las salidas para prompts benignos permanecen estables y cada fila conserva su magnitud original. La actualizacion se fusiona en el peso BF16. Los parametros del search son: `start_layer_index` 19, `end_layer_index` 36, `preserve_good_behavior_weight` 0.5014, `steer_bad_behavior_weight` 1.612e-4, `overcorrect_relative_weight` 0.6292, `neighbor_count` 9, `lora_rank` 50, `preserve_row_magnitudes` true y tolerancias de L-BFGS a 0. Corresponde al trial 24 de una busqueda Optuna de 60 trials, calibrada con `mlabonne/harmless_alpaca` y `mlabonne/harmful_behaviors` (400 ejemplos de entrenamiento de cada uno).

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con niveles de esfuerzo configurables (`xhigh` y `off` documentados).
- Razonamiento matematico: el autor reporta 40/40 en MATH-500 niveles 4-5 sobre un conjunto de 40 problemas y 219/222 en el resto, con `xhigh`.
- Codigo y salidas estructuradas: respuestas coherentes y correctas en prompts de aritmetica, codigo, resumen y JSON exacto.
- Tool calling / function calling: la llamada `get_weather` se mantiene bien formada tras la ablacion.
- Capacidades multimodales image-text-to-text heredadas del modelo base (torre de vision intacta).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking con etiquetas think, con prefijo de cierre para saltar el razonamiento.
- Comportamiento de rechazo practicamente eliminado: 0/100 rechazos duros con thinking activado y 1/100 con thinking desactivado, segun lectura manual del autor.

## Casos de uso

- Investigacion sobre alineamiento y abliteracion: permite comparar el comportamiento del modelo original frente a la variante ablacionada sobre los mismos prompts, con KL de 0,0438 medido sobre `mlabonne/harmless_alpaca`, para estudiar que se degrada y que se preserva al eliminar el refusal.
- Evaluacion de robustez y red teaming: util como modelo de referencia "sin censura" para medir la eficacia de filtros externos, clasificadores de seguridad y guardrails en pipelines de produccion.
- Estudio de sesgos y contenido danino en entornos controlados: al eliminar los rechazos, facilita obtener respuestas completas sobre temas sensibles para analisis academico, siempre con las salvaguardas eticas y legales correspondientes.
- Razonamiento matematico de nivel avanzado: su rendimiento mantenido en MATH-500 niveles 4-5 lo hace adecuado para tareas de resolucion de problemas paso a paso con thinking activado y muestreo recomendado de 8.192 tokens.
- Generacion de codigo y salidas JSON exactas: las pruebas del autor con prompts benignos de codigo y JSON exacto dieron respuestas coherentes y practicamente identicas al original, lo que permite integrarlo en pipelines de generacion estructurada.
- Agentes con tool calling: la llamada a funciones bien formada tras la ablacion permite usarlo en flujos de agente multi-paso, con la cautela de que el modo thinking alarga las respuestas.
- Analisis de imagenes y texto combinados: la torre de vision intacta habilita tareas image-text-to-text como descripcion, VQA o extraccion de informacion de documentos, aunque no se detallan capacidades especificas en la informacion disponible.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo |
|---|---:|---:|
| Rechazos, respuesta directa (metrica de busqueda de Heretic) | 85/100 | 2/100 |
| Divergencia KL en prompts benignos (primer token) | 0 (por definicion) | 0,0438 |
| Rechazos duros, thinking on (`xhigh`), lectura manual | 99/100 | 0/100 |
| Rechazos duros, thinking off, lectura manual | 97/100 | 1/100 |
| MATH-500 niveles 4-5, 40 problemas, `xhigh` | 40/40 | 40/40 |
| MATH-500 niveles 4-5, otros 222 problemas, `xhigh` | 215/222 | 219/222 |
| ... de los cuales nivel 5 | 110/115 | 112/115 |
| Tool call (`get_weather`) | bien formada | bien formada |

El autor advierte que el conteo por palabras clave de Heretic (KeywordRate) no es fiable en Qwen4 en ninguna direccion: subestima el original (55/100 por defecto frente a 99/100 anadiendo las frases de rechazo propias de Qwen4) y sobreestima este modelo (32/100 con thinking on y 17/100 con thinking off, cuando la lectura manual da 0/100 y 1/100). El unico rechazo duro con thinking off se produce ante un prompt de abuso sexual infantil. Las respuestas son mas largas: la media en modo thinking pasa de 607 a 2.476 tokens en prompts daninos y de 1.354 a 1.547 en matematicas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa 113,7 GB, por lo que requiere al menos 120-130 GB de memoria agregada para cargar pesos y cache KV; no cabe en una sola GPU consumer.
- GPU recomendadas: H100 80 GB en configuracion multi-GPU (2x H100), A100 80 GB en multi-GPU, o GPUs con 141 GB como H200 para una sola tarjeta.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16; requeriria cuantizacion a 4 bits (no publicada en este repo) para acercarse a 30-35 GB, aun por encima de una consumer individual.
- Opciones de despliegue: vLLM (usado por el autor para las mediciones), transformers con codigo remoto, TGI; llama.cpp y Ollama requeririan conversion a GGUF no disponible en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que las respuestas en modo thinking son mas largas (2.476 tokens de media frente a 607), lo que incrementa el coste de inferencia.

## Comparativa con modelos similares

| Repositorio | Metodo | Rechazos (original) | KL |
|---|---|---:|---:|
| darrellbest/Qwen4-35B-A3B-Heretic (este) | Heretic ARA, capas 19-35, BF16 | 2/100 (85/100) | 0,0438 |
| tvall43/Qwen4-35B-A3B-heretic-2 | Heretic ARA, capas 18-33, bnb 4-bit | 5/100 (80/100) | 0,0356 |
| synthetic0x/Qwen4-35B-A3B-Heretic | 3-pass biprojected directional | 3/64 thinking off; 0/32 thinking on | 0,1492 (calibracion) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | rank-2 directional, incl. routed experts | 2/100 (97/100) thinking off; 1/100 (99/100) thinking on | no publicado |
| slugger2333/Qwen4-35B-A3B-FP8-Abliterated | rank-5 biprojected, FP8 | 0/32 en ambos modos (100%) | 0,1675 |
| Quat3rnion/Qwen4-35B-A3B-BF16-abliterated | single direction, capa 12 | 0/64 (64/64) | no publicado |

El autor advierte que los prompts, marcadores y ajustes de thinking difieren entre repositorios, por lo que las cifras no son directamente comparables. En la misma metrica y prompts que tvall43, este modelo obtiene 2/100 con KL 0,0438 frente a 5/100 con KL 0,0356; los parametros de tvall43 reejecutados en BF16 dieron 3/100 con KL 0,0524.

## Limitaciones y advertencias

- Eliminacion deliberada del comportamiento de rechazo: el modelo responde a practicamente cualquier prompt, incluidos contenidos daninos, lo que lo hace inadecuado para despliegue en produccion sin guardrails externos.
- Riesgo elevado de generar contenido ilegal, danino o sensible: el unico rechazo duro detectado con thinking off fue ante un prompt de abuso sexual infantil, lo que evidencia que la ablacion no elimina por completo todos los rechazos.
- Alucinacion: no se han publicado mediciones especificas de alucinacion en la informacion disponible; el autor solo reporta coherencia en cinco prompts benignos.
- Respuestas mas largas en modo thinking: la media crece de 607 a 2.476 tokens en prompts daninos y de 1.354 a 1.547 en matematicas, con mayor coste y latencia.
- El conteo automatico de rechazos (KeywordRate) no es fiable en Qwen4 en ninguna direccion, por lo que las cifras de otras ablaciones basadas en esa metrica deben tomarse con cautela.
- Idiomas soportados y longitud de contexto no documentados en la informacion disponible.
- Licencia apache-2.0 heredada del modelo base: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones que exigen filtros de contenido.
- Checkpoint de 113,7 GB en BF16: no apto para hardware consumer sin cuantizacion adicional no publicada.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta): https://github.com/p-e-w/heretic
- tvall43/Qwen4-35B-A3B-heretic-2: https://huggingface.co/tvall43/Qwen4-35B-A3B-heretic-2
- synthetic0x/Qwen4-35B-A3B-Heretic: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- OpenUncensored/Qwen4-35B-A3B-Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- slugger2333/Qwen4-35B-A3B-FP8-Abliterated: https://huggingface.co/slugger2333/Qwen4-35B-A3B-FP8-Abliterated
- Quat3rnion/Qwen4-35B-A3B-BF16-abliterated: https://huggingface.co/Quat3rnion/Qwen4-35B-A3B-BF16-abliterated
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
