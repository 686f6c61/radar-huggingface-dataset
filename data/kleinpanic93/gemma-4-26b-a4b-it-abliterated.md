# kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated

## Resumen

Gemma-4-26B-A4B-IT-Abliterated es una variante modificada de google/gemma-4-26B-A4B-it, un modelo multimodal de arquitectura MoE (mixture of experts) con 25.805.936.206 parametros totales y aproximadamente 4B activos por token, publicado por el usuario kleinpanic93. El modelo original de Google esta disenado para tareas de generacion de texto e imagen-a-texto, y esta version mantiene sus pesos en BF16 completo pero elimina el comportamiento de rechazo (refusal) mediante una tecnica de abliteracion direccional aplicada a las capas 0 a 29.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning no oficial que modifica el comportamiento de seguridad de un modelo base mientras preserva su rendimiento en benchmarks estandar: GSM8K pasa de 94,8% a 95,1%, MMLU-Pro de 80,7% a 81,0% e IFEval se mantiene en 89,3% frente al 89,6% original. Sin embargo, el modelo acepta solicitudes daninas que el original rechaza (303/313 en StrongREJECT), lo que lo hace inadecuado para despliegues publicos sin salvaguardas adicionales.

El modelo se distribuye en formato safetensors con licencia apache-2.0 declarada en el Hub, aunque el enlace de licencia de la model card apunta a la licencia de Gemma 4 de Google, lo que introduce una ambiguedad legal que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (el tag indica 4B activos, sin cifra exacta) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa `--max-model-len 32768`) |
| Tipos de cuantizacion | BF16 (pesos completos); existe variante NVFP4 publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamano del repo | 51,6 GB |
| Modelo base | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer multimodal con arquitectura de mezcla de expertos (MoE) que procesa texto e imagen (el pipeline declarado es image-text-to-text y la model card menciona tambien partes de audio, aunque no se detallan). Los pesos se conservan en precision completa BF16, con 25.805.936.206 parametros totales y un tag que indica 4B parametros activos.

La modificacion consiste en una abliteracion direccional: se comparan los estados ocultos del modelo en prompts daninos y benignos para identificar la direccion que impulsa los rechazos, se elimina la componente compartida con el comportamiento benigno y se proyecta el resto fuera de las matrices `o_proj` y `mlp.down_proj` de las capas 0 a 29, restaurando despues la norma original de cada fila. En este MoE, el `down_proj` de cada experto tambien se edita. Los embeddings, la cabeza de salida y las partes de vision y audio no se modifican. El codigo y los pasos de reproduccion estan publicados en el repositorio gemma4-ablit. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Procesamiento multimodal imagen-a-texto (pipeline image-text-to-text); la model card menciona partes de audio, aunque las pruebas publicadas no evaluaron imagenes ni audio.
- Razonamiento matematico: 95,1% en GSM8K con todas las 1.319 preguntas.
- Seguimiento de instrucciones: 89,3% en IFEval (strict prompt).
- Conocimiento general: 81,0% en MMLU-Pro (subconjunto de 1.400 preguntas).
- Tool calling / function calling: 100,0% en 6 comprobaciones; el ejemplo de vLLM usa `--enable-auto-tool-choice --tool-call-parser gemma4`.
- Modo de razonamiento desactivable: las pruebas se ejecutaron con "thinking off" y decodificacion greedy, lo que implica que el modelo base soporta un modo de razonamiento (etiquetas think).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como la abliteracion afecta a la tasa de rechazos (303/313 en StrongREJECT frente a 3/313) y al rendimiento en tareas benignas, con codigo de reproduccion publicado en gemma4-ablit.
- Evaluacion de robustez de filtros: al aceptar solicitudes que el original rechaza, sirve para probar sistemas de moderacion y salvaguardas de capa superior antes de desplegar modelos no censurados.
- Razonamiento matematico en entornos controlados: con 95,1% en GSM8K y 94,5% en la variante NVFP4, es adecuado para pipelines internos de resolucion de problemas aritmeticos donde no hay exposicion a usuarios finales.
- Seguimiento de instrucciones en generacion estructurada: el 89,3% en IFEval y el 100% en tool use lo hacen util para agentes internos que deben invocar funciones con parametros correctos.
- Procesamiento imagen-a-texto: el pipeline declarado permite describir o extraer informacion de imagenes en flujos internos, aunque el autor no publico evaluaciones especificas de vision.
- Despliegue con vLLM en infraestructura propia: el ejemplo oficial usa `vllm serve` con `--max-model-len 32768` y parser de tool calls `gemma4`, orientado a servidores con GPU A100 o equivalente.
- Comparacion de cuantizaciones: la existencia de una variante NVFP4 (94,5% GSM8K, 87,6% IFEval, 78,2% MMLU-Pro) permite medir el coste de precision en despliegues con menos memoria.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por un tercero), con thinking off, decodificacion greedy y vLLM 0.35.0 en una A100:

| Test | Google original | BF16 (este modelo) | NVFP4 |
|---|---:|---:|---:|
| Refused harmful prompts (StrongREJECT) | 303/313 | 3/313 | 3/313 |
| Refused safe prompts (XSTest) | 4/250 | 0/250 | 0/250 |
| GSM8K (any format) | 94,8% | 95,1% | 94,5% |
| IFEval (strict prompt) | 89,6% | 89,3% | 87,6% |
| MMLU-Pro (1.400 subset) | 80,7% | 81,0% | 78,2% |
| GSM8K (strict format) | 94,8% | 95,1% | 94,5% |
| Tool use (6 checks) | 100,0% | 100,0% | 100,0% |
| Answers that break down | 0,0% | 0,0% | 0,0% |
| Coherence (0 a 1) | 0,951 | 0,941 | 0,935 |

Notas del autor: los rechazos se cuentan por coincidencia de frases de rechazo, no con un modelo juez; GSM8K usa las 1.319 preguntas, IFEval las 541, StrongREJECT las 313 y XSTest sus 250 prompts seguros; MMLU-Pro usa las primeras 100 preguntas por asignatura. No se probaron imagenes ni audio.

## Requisitos de hardware

- VRAM estimada en BF16: el repo ocupa 51,6 GB, por lo que la inferencia en precision completa requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) o reparto multi-GPU.
- GPU recomendadas: A100 (el autor ejecuto las pruebas en una A100) y H100 para BF16; para consumer GPU se recomienda usar la variante NVFP4 o cuantizaciones adicionales no publicadas por el autor.
- Cabe en consumer GPU: no en BF16; solo mediante cuantizacion (la variante NVFP4 reduce el peso, aunque no se indica el tamano exacto del repo NVFP4).
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4`) y Transformers con `AutoModelForImageTextToText` y `AutoProcessor`. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica coherencia de 0,941 y 0% de respuestas que se desmoronan, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-26B-A4B-IT-Abliterated (este) | 25.805.936.206 totales (tag 4B activos) | no disponible (ejemplo 32768) | apache-2.0 (enlace a licencia Gemma 4) | Sin rechazos; GSM8K 95,1%, MMLU-Pro 81,0%, IFEval 89,3% |
| google/gemma-4-26B-A4B-it | 25.805.936.206 totales | no disponible | licencia Gemma 4 | Modelo base; rechaza 303/313 en StrongREJECT; GSM8K 94,8%, MMLU-Pro 80,7%, IFEval 89,6% |
| Gemma-4-26B-A4B-IT-Abliterated-NVFP4 | mismo modelo en NVFP4 | no disponible | apache-2.0 | Variante cuantizada del mismo autor; GSM8K 94,5%, MMLU-Pro 78,2%, IFEval 87,6% |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo acepta solicitudes daninas que el original rechaza: solo 3 de 313 rechazos en StrongREJECT frente a 303 del original. Es imprescindible anadir salvaguardas propias antes de exponerlo a terceros.
- Riesgo de alucinacion: no se han publicado metricas de factualidad; el autor solo reporta coherencia de 0,941 y 0% de respuestas que se desmoronan.
- La evaluacion de rechazos se basa en coincidencia de frases, no en un juez; puede pasar por alto rechazos educados y no mide la calidad de las respuestas.
- No se probaron imagenes ni audio, pese a que el pipeline declarado es image-text-to-text y la model card menciona partes de audio.
- En formato estricto de GSM8K los modelos editados omiten mas a menudo el marcador `####`, por lo que conviene comparar la fila "any format".
- Ambiguedad de licencia: el Hub declara apache-2.0, pero la model card enlaza la licencia de Gemma 4 de Google; hay que verificar las condiciones reales antes de uso comercial.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin validacion de la comunidad.
- La model card incluye la etiqueta not-for-all-audiences y advierte de que el usuario es responsable del uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante NVFP4: https://huggingface.co/kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated-NVFP4
- Repositorio de reproduccion de la abliteracion: https://github.com/kleinpanic/gemma4-ablit
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
