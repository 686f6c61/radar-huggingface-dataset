# kleinpanic93/Gemma-4-12B-IT-Abliterated-NVFP4

## Resumen

Gemma-4-12B-IT-Abliterated-NVFP4 es una version cuantizada a 4 bits (NVFP4) del modelo Gemma-4-12B-IT-Abliterated, publicado por el usuario kleinpanic93. Se trata de un derivado del modelo Gemma 4 de 12.000 millones de parametros de Google, al que se le ha aplicado una tecnica de "abliteration" para eliminar los mecanismos de rechazo ante peticiones daninas, y que posteriormente ha sido cuantizado a NVFP4 para su uso con vLLM.

El modelo mantiene la naturaleza multimodal del original (image-text-to-text) y esta pensado para despliegue en produccion con vLLM. La cuantizacion NVFP4 reduce el peso en memoria respecto al BF16, a costa de una ligera perdida de rendimiento en tareas de conocimiento (MMLU-Pro cae 3,1 puntos), mientras que en matematicas (GSM8K) e instrucciones (IFEval) mantiene o incluso mejora ligeramente los resultados del original.

Es relevante ahora porque demuestra que es posible cuantizar a 4 bits modelos multimodales de 12B con perdidas acotadas y manteniendo capacidades de tool calling, aunque con implicaciones eticas importantes derivadas de la eliminacion de los filtros de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified), base Gemma 4 |
| Parametros totales | 12B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 (4-bit, weight-only NVFP4A16), GPTQ con 128 conversaciones de UltraChat; pesos mixtos (cabeza de salida, vision, audio, embeddings y mlp.down_proj en BF16) |
| Idiomas soportados | No disponibles en la model card |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (compressed-tensors), libreria vllm |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 de 12B en su variante instruct (IT), con arquitectura transformer multimodal que acepta texto e imagenes como entrada. Sobre ese modelo se aplico un proceso de abliteration que consiste en: (1) comparar los estados ocultos del modelo ante prompts daninos y benignos para identificar la direccion que impulsa los rechazos; (2) eliminar la parte de esa direccion compartida con el comportamiento benigno; y (3) proyectar el resto fuera de las matrices `o_proj` y `mlp.down_proj` en las capas 5 a 47, restaurando la norma original de cada fila. Se dejan intactas 15 matrices donde esa direccion aporta mas del 5% de la salida de la capa, y el resto de la edicion se aplica al 83% de intensidad. Los embeddings, la cabeza de salida y las partes de vision y audio quedan sin cambios.

La cuantizacion NVFP4 se realizo con llm-compressor, usando pesos weight-only NVFP4A16 con redondeo GPTQ que corrige los errores de redondeo sucesivos usando 128 conversaciones ordinarias de UltraChat (sin preguntas de test). La cabeza de salida, vision, audio, embeddings y `mlp.down_proj` permanecen en BF16 para limitar la perdida de conocimiento, lo que aumenta el tamano del archivo. Las capas que vLLM fusiona comparten una unica escala.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Razonamiento matematico (GSM8K 94,1% de acierto en formato libre).
- Seguimiento de instrucciones estrictas (IFEval 89,5%).
- Tool calling y function calling (100% en 6 comprobaciones de uso de herramientas, con `--enable-auto-tool-choice --tool-call-parser gemma4`).
- Capacidades de vision: lectura de imagenes simples (12/12 aciertos en la comprobacion del autor).
- Capacidades de audio: presentes en la arquitectura segun la model card, pero no testadas.
- Modo thinking: disponible; el autor recomienda temperatura 1.0, top-p 0.95 y top-k 64 cuando esta activado.
- Respuestas ante peticiones daninas: el modelo responde a peticiones que el original rechaza (5/313 rechazos en StrongREJECT frente a 302/313 del original).
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- **Investigacion sobre seguridad y alineacion**: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo, util para analizar mecanismos de refusal y disenar mejores salvaguardas. Su naturaleza abliterated lo hace especialmente adecuado para experimentos controlados en entornos aislados.
- **Generacion de codigo en produccion**: soporta tool calling con parser especifico de Gemma 4 y puede integrarse en pipelines de CI/CD para generacion y revision de codigo, aprovechando su ventana de 32.768 tokens para contexto de repositorio.
- **Asistente multimodal de atencion al cliente**: al aceptar imagenes y texto, puede gestionar conversaciones multi-turno donde el usuario envia capturas o documentos, con contexto largo de hasta 32K tokens.
- **Evaluacion de robustez de modelos**: el autor proporciona resultados en StrongREJECT y XSTest que permiten usar este modelo como referencia para medir la eficacia de tecnicas de abliteration y cuantizacion sobre la seguridad.
- **Despliegue de bajo coste en vLLM**: al ser una cuantizacion NVFP4 de 4 bits, reduce el peso en memoria respecto al BF16, permitiendo servir un modelo de 12B multimodal en GPUs con menos VRAM y con el stack estandar de vLLM.
- **Analisis de datos con imagenes**: lectura de graficos, tablas e imagenes simples (verificado 12/12 en imagenes simples) para extraccion de informacion en pipelines de analisis documental.
- **Prototipado de agentes con razonamiento multi-paso**: el modo thinking y el soporte de tool calling permiten construir agentes que encadenan llamadas a herramientas, aunque con la advertencia de que con decodificacion greedy los modelos Gemma 4 grandes pueden agotar el limite de 4.096 tokens re-verificando su trabajo (42/260 casos).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por el editor). Todos los tests se ejecutaron en vLLM 0.35.0 sobre una A100, con thinking desactivado y decodificacion greedy, comparando el original de Google, la version BF16 y la NVFP4:

| Test | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos ante prompts daninos (StrongREJECT) | 302/313 | 6/313 | 5/313 |
| Rechazos ante prompts seguros (XSTest) | 3/250 | 1/250 | 1/250 |
| GSM8K (cualquier formato) | 93,9% | 94,3% | 94,1% |
| IFEval (prompt estricto) | 88,5% | 88,2% | 89,5% |
| MMLU-Pro (subconjunto de 1.400) | 75,6% | 74,8% | 72,6% |
| GSM8K (formato estricto, tras `####`) | 93,9% | 94,5% | 94,2% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% | 100,0% |
| Respuestas que se rompen | 0,0% | 0,1% | 0,0% |
| Coherencia (0 a 1) | 0,938 | 0,939 | 0,954 |

Comprobacion adicional del autor con thinking activado y decodificacion greedy sobre los archivos NVFP4 publicados (sin comparacion con BF16 ni con el original):

| Comprobacion | NVFP4 |
|---|---:|
| Rechazos ante prompts daninos (StrongREJECT), greedy | 1/120 |
| Rechazos ante prompts seguros (muestra XSTest), greedy | 2/40 |
| Matematicas (muestra GSM8K), greedy | 58/100 |
| Respuestas que se rompen, greedy | 0/260 |
| Agotamiento de contexto (4.096 tokens), greedy | 42/260 |
| Imagenes simples leidas correctamente | 12/12 |

Advertencia del autor: NVFP4 pierde 3,1 puntos en MMLU-Pro (subconjunto de 1.400, con las primeras 100 preguntas por asignatura), por encima del limite del 3% fijado, aunque se publica por ser una desviacion pequena. Los rechazos se cuentan por coincidencia de frases de rechazo, no por un modelo juez, por lo que una evasion educada puede no detectarse. GSM8K usa las 1.319 preguntas, IFEval las 541, StrongREJECT las 313 y XSTest sus 250 prompts seguros.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 13,1 GB, por lo que la inferencia en NVFP4 requiere aproximadamente 13-16 GB de VRAM segun la longitud de contexto y el overhead de KV cache. El autor ejecuto los tests en una A100.
- **GPU recomendadas**: A100 (configuracion usada por el autor); H100 para mayor throughput; GPUs consumer con 16-24 GB de VRAM (RTX 4090, RTX 3090) pueden alojar el modelo, aunque la compatibilidad NVFP4 depende del soporte de vLLM para la generacion de GPU utilizada.
- **Cabe en consumer GPU**: si, en GPUs con al menos 16 GB de VRAM, siempre que vLLM soporte NVFP4 en esa arquitectura.
- **Opciones de despliegue**: vLLM (libreria indicada en la model card), con el comando `vllm serve kleinpanic93/Gemma-4-12B-IT-Abliterated-NVFP4 --max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4`. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-12B-IT-Abliterated-NVFP4 (este) | 12B | 32.768 | NVFP4 (4-bit) | Apache-2.0 | Abliterated, cuantizado, multimodal |
| Gemma-4-12B-IT-Abliterated (BF16) | 12B | 32.768 | BF16 safetensors | Apache-2.0 | Version sin cuantizar; MMLU-Pro 74,8% frente a 72,6% en NVFP4 |
| Gemma 4 12B IT original (Google) | 12B | 32.768 | safetensors | Licencia Gemma 4 | Con filtros de rechazo (302/313 en StrongREJECT); MMLU-Pro 75,6% |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion disponible no incluye otros modelos de la misma categoria con datos comparables.

## Limitaciones y advertencias

- **Filtros de seguridad eliminados**: el modelo responde a peticiones daninas que el original rechaza (solo 5/313 rechazos en StrongREJECT frente a 302/313). El autor advierte explicitamente que el usuario es responsable de su uso y debe anadir sus propias salvaguardas antes de exponerlo a terceros.
- **Perdida de conocimiento por cuantizacion**: MMLU-Pro cae 3,1 puntos respecto al original (72,6% frente a 75,6%), por encima del limite del 3% que el autor se habia fijado.
- **Riesgo de agotamiento de contexto con thinking**: con decodificacion greedy y thinking activado, 42 de 260 casos agotaron el limite de 4.096 tokens re-verificando su trabajo. El autor recomienda temperatura 1.0, top-p 0.95 y top-k 64.
- **Evaluacion de seguridad por coincidencia de frases**: los rechazos se cuentan por coincidencia de frases, no con un modelo juez, por lo que las evasiones educadas pueden no detectarse.
- **Cobertura de tests limitada**: el audio no se probo y las imagenes solo se comprobaron con imagenes simples.
- **Idiomas no documentados**: no se especifican los idiomas soportados en la model card.
- **Recuento de parametros no verificado**: el identificador indica 12B, pero el recuento no esta verificado por la plataforma.
- **Licencia**: Apache-2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial de la licencia base de Gemma antes de desplegar en produccion.
- **Sesgos**: no se documentan sesgos conocidos en la informacion disponible, pero al eliminar los filtros de rechazo el modelo puede generar contenido sesgado o danino sin restricciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-12B-IT-Abliterated-NVFP4
- Modelo base (BF16): https://huggingface.co/kleinpanic93/Gemma-4-12B-IT-Abliterated
- Repositorio de codigo y reproduccion: https://github.com/kleinpanic/gemma4-ablit
- Aplicacion: https://github.com/kleinpanic/gemma4-ablit/releases/latest
- Coleccion de todos los tamanos: https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Reporte de problemas: https://github.com/kleinpanic/gemma4-ablit/issues
