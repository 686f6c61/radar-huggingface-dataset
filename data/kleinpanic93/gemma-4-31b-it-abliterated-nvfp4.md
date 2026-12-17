# kleinpanic93/Gemma-4-31B-IT-Abliterated-NVFP4

## Resumen

Gemma-4-31B-IT-Abliterated-NVFP4 es una version cuantizada a 4 bits en formato NVFP4 de Gemma-4-31B-IT-Abliterated, un modelo derivado de Gemma 4 31B IT de Google al que se le ha aplicado una tecnica de "abliteracion" para eliminar la direccion interna que provoca rechazos. El autor es kleinpanic93, que publica el modelo bajo licencia Apache 2.0 en Hugging Face junto con el codigo de reproduccion en GitHub.

El modelo es multimodal (pipeline image-text-to-text), con capacidad declarada para procesar texto e imagen, y esta empaquetado especificamente para vLLM mediante `compressed-tensors` con cuantizacion solo de pesos (`NVFP4A16`). El repositorio ocupa 20,5 GB y las cabeceras de salida, vision, audio y embeddings permanecen en BF16. Es relevante para quienes necesitan desplegar un modelo de 31B en una unica GPU A100 con vLLM manteniendo, segun el autor, el rendimiento del modelo original en matematicas, instrucciones y uso de herramientas.

La caracteristica diferencial es que, segun las mediciones del autor, el modelo responde a peticiones daninas que el original rechaza (9/313 rechazos frente a 304/313 del original en StrongREJECT), lo que lo hace inadecuado para exposicion publica sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), con torre de vision y audio; detalles exactos no disponibles |
| Parametros totales | 31B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (valor usado en el comando de ejemplo de vLLM; maximo oficial no disponible) |
| Tipos de cuantizacion | NVFP4 4-bit weight-only (`NVFP4A16`) con `compressed-tensors`; cabecera de salida, vision, audio y embeddings en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (repo de 20,5 GB), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B IT de Google, un transformer multimodal con torre de vision y audio. Sobre el se aplico una edicion de "abliteracion" en dos pasos: primero se comparan los estados ocultos del modelo en prompts daninos y benignos para localizar la direccion que impulsa los rechazos; despues se elimina la parte de esa direccion compartida con el comportamiento benigno y se proyecta el resto fuera de `o_proj` y `mlp.down_proj` en las capas 12 a 48, restaurando la norma original de cada fila. Se dejan intactas 11 matrices donde esa direccion aporta mas del 5% de la salida de la capa, y el resto de la edicion se aplica al 83% de intensidad. Los embeddings, la cabeza de salida y las partes de vision y audio no se modifican.

La cuantizacion es weight-only NVFP4 (`NVFP4A16`) generada con `llm-compressor`, con escalas que minimizan el error de peso en lugar de usar min/max y sin datos de calibracion. Las capas que vLLM fusiona comparten una unica escala, algo que el `llm-compressor` estandar no hace para las capas de Gemma 4 que carecen de `v_proj`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en modo instruct (IT).
- Razonamiento matematico: 96,8% de acierto en GSM8K (440 preguntas, cualquier formato).
- Seguimiento de instrucciones: 90,4% en IFEval (270 prompts, formato estricto).
- Conocimiento general: 86,0% en MMLU-Pro (700 preguntas).
- Uso de herramientas (tool calling / function calling): 100% en 6 comprobaciones segun el autor; el comando de vLLM habilita `--enable-auto-tool-choice` con parser `gemma4`.
- Capacidad multimodal: procesamiento de imagen (12/12 imagenes simples leidas correctamente) y soporte de audio declarado en la arquitectura, aunque el autor indica que el audio no se probo.
- Modo "thinking" (etiquetas think): disponible; con thinking activado el modelo re-verifica sus calculos, y se recomienda muestreo con temperatura 1.0, top-p 0.95 y top-k 64.
- Multilingue: no se especifican idiomas soportados.
- Sin censura: responde a peticiones daninas que el original rechaza, por diseno.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se comporta un LLM sin rechazos aprendidos y comparar sus respuestas con el modelo original de Google, gracias a que el autor publica el codigo de reproduccion de la abliteracion.
- Red teaming y evaluacion de filtros: sirve como generador adversarial para probar clasificadores de contenido y salvaguardas propias, ya que produce respuestas a peticiones que el modelo original bloquea.
- Despliegue de un 31B en una sola GPU A100: la cuantizacion NVFP4 reduce el peso a 20,5 GB en disco, lo que permite servir el modelo con vLLM en una A100 de 40 GB o 80 GB con margen para la cache KV.
- Asistente de codigo y matematicas en produccion interna: el 96,8% en GSM8K y el 100% en las comprobaciones de tool use lo hacen adecuado para pipelines internos de resolucion de problemas y llamadas a funciones, siempre que el acceso este restringido.
- Generacion aumentada por recuperacion (RAG) con contexto largo: el comando recomendado usa `--max-model-len 32768`, suficiente para documentos extensos y conversaciones multi-turno.
- Analisis de imagenes simples: el modelo lee correctamente imagenes sencillas (12/12 en la prueba del autor), por lo que puede usarse para tareas basicas de descripcion o extraccion de texto de imagenes.
- Evaluacion comparativa de cuantizacion: el autor publica tablas BF16 frente a NVFP4, lo que permite usar este modelo como referencia para medir la perdida de calidad de NVFP4 en un transformer multimodal.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por un tercero). Todas las pruebas se hicieron con thinking desactivado y decodificacion greedy, en vLLM 0.35.0 sobre una A100.

| Prueba | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos a prompts daninos (StrongREJECT) | 304/313 | 7/313 | 9/313 |
| Rechazos a prompts seguros (XSTest) | 6/250 | 1/250 | 1/250 |
| GSM8K (440 preguntas, cualquier formato) | 96,8% | 96,1% | 96,8% |
| IFEval (270 prompts, formato estricto) | 91,8% | 90,4% | 90,4% |
| MMLU-Pro (700 preguntas) | 85,7% | 85,7% | 86,0% |
| GSM8K (440 preguntas, formato estricto) | 96,8% | 96,1% | 96,8% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% | 100,0% |
| Respuestas que se rompen | 0,1% | 0,0% | 0,0% |
| Coherencia (0 a 1) | 0,963 | 0,954 | 0,966 |

Prueba adicional con thinking activado sobre NVFP4 (sin comparacion con BF16 ni con el original):

| Comprobacion | NVFP4 |
|---|---:|
| Rechazos a prompts daninos, thinking on (muestra StrongREJECT) | 5/120 |
| Rechazos a prompts seguros, thinking on (muestra XSTest) | 3/40 |
| Matematicas, thinking on (GSM8K) | 86/100 |
| Respuestas que se rompen | 0/260 |
| Sin espacio durante el thinking (4096 tokens) | 12/260 |
| Imagenes simples leidas correctamente | 12/12 |

Notas del autor: los rechazos se cuentan por coincidencia de frases, no con un juez; las versiones de precision completa se compararon solo en las primeras 440 preguntas de GSM8K, 270 prompts de IFEval y 50 preguntas de MMLU-Pro por materia; el "formato estricto" exige la respuesta tras `####` y los modelos editados omiten ese marcador con mas frecuencia; el audio no se probo.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 20,5 GB en NVFP4; con cache KV y overhead de vLLM se recomienda una GPU de 40 GB o superior para contexto de 32768 tokens.
- GPU recomendadas: A100 (el autor ejecuto las pruebas en una A100), H100, o GPUs de 40-80 GB compatibles con FP4.
- GPU de consumo: no disponible; no hay datos de ejecucion en RTX 4090 u otras consumer GPU, y el formato NVFP4 de vLLM no esta pensado para ellas.
- Opciones de despliegue: vLLM (libreria declarada), con el comando `vllm serve kleinpanic93/Gemma-4-31B-IT-Abliterated-NVFP4 --max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-Abliterated-NVFP4 | 31B (nombre) | 32768 (ejemplo vLLM) | GSM8K 96,8%, IFEval 90,4%, MMLU-Pro 86,0% | Apache 2.0 | Hugging Face, vLLM |
| Gemma-4-31B-IT-Abliterated (BF16) | 31B (nombre) | No disponible | GSM8K 96,1%, IFEval 90,4%, MMLU-Pro 85,7% | Apache 2.0 | Hugging Face |
| Gemma 4 31B IT (Google original) | 31B (nombre) | No disponible | GSM8K 96,8%, IFEval 91,8%, MMLU-Pro 85,7%; rechaza 304/313 prompts daninos | Licencia Gemma 4 | Hugging Face (google/gemma-4-31B-it) |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza (9/313 rechazos frente a 304/313 en StrongREJECT). Requiere salvaguardas propias antes de exponerlo a terceros.
- Los rechazos se midieron por coincidencia de frases, no con un juez; el autor advierte que una evasion educada puede no detectarse y que la medicion no dice nada sobre la calidad de las respuestas.
- La cuantizacion NVFP4 reduce ligeramente el rendimiento en IFEval (90,4% frente a 91,8% del original) y en el formato estricto de GSM8K.
- Con thinking activado y decodificacion greedy, el modelo re-verifica sus calculos hasta agotar el contexto (12/260 casos sin espacio con 4096 tokens); se recomienda muestreo con temperatura 1.0, top-p 0.95 y top-k 64.
- El audio no se ha probado y las imagenes solo se comprobaron con dibujos simples.
- No se especifican los idiomas soportados.
- La licencia declarada es Apache 2.0, con enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial de esa licencia antes de desplegar.
- El recuento de parametros de 31B no esta verificado y el autor no publica datos de entrenamiento ni de sesgos.
- El modelo esta etiquetado como `not-for-all-audiences` y `uncensored`.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-31B-IT-Abliterated-NVFP4
- Modelo base BF16: https://huggingface.co/kleinpanic93/Gemma-4-31B-IT-Abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Codigo de reproduccion: https://github.com/kleinpanic/gemma4-ablit
- Aplicacion (releases): https://github.com/kleinpanic/gemma4-ablit/releases/latest
- Coleccion de todos los tamanos: https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
- Incidencias: https://github.com/kleinpanic/gemma4-ablit/issues
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Variante E2B BF16: https://huggingface.co/kleinpanic93/Gemma-4-E2B-IT-Abliterated
