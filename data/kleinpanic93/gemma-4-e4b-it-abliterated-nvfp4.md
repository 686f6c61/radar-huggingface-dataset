# kleinpanic93/Gemma-4-E4B-IT-Abliterated-NVFP4

## Resumen

Gemma-4-E4B-IT-Abliterated-NVFP4 es una cuantización en 4 bits (formato NVFP4, variante NVFP4A16) del modelo Gemma-4-E4B-IT-Abliterated, una versión "abliterated" del Gemma 4 E4B instruct de Google. El autor de la cuantización y de la edición es kleinpanic93. El modelo está pensado para servirse con vLLM y utiliza `compressed-tensors` como formato de cuantización.

El modelo resuelve dos problemas concretos: por un lado, reduce el peso en memoria de un modelo multimodal (texto, imagen y audio) de nivel E4B a 4 bits para facilitar su despliegue en GPU con vLLM; por otro, elimina la dirección de activación responsable de los rechazos ("abliteration"), de modo que el modelo responde a peticiones que el modelo original rechaza. Esto lo convierte en una opción para investigación sobre seguridad, evaluación de modelos sin filtros o aplicaciones donde el filtrado se delega en capas propias.

Es relevante ahora porque combina una técnica de edición de pesos relativamente nueva (proyección de la dirección de rechazo en `o_proj` y `mlp.down_proj` de las capas 0 a 41) con una cuantización NVFP4 optimizada para hardware Blackwell y para vLLM, y porque el autor publica un conjunto de evaluaciones comparativas (refusals, GSM8K, IFEval, MMLU-Pro, tool use, coherencia) que permiten medir el coste de la edición y de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B, image-text-to-text); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (weight-only, NVFP4A16), 4-bit, formato `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con `license_link` a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (cuantizados NVFP4); repo de 10,3 GB |
| Libreria recomendada | vLLM |
| Modelo base | kleinpanic93/Gemma-4-E4B-IT-Abliterated |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es una cuantización de un Gemma 4 E4B instruct editado. La edición "abliterated" se aplica sobre las capas 0 a 41: se comparan los estados ocultos del modelo en prompts dañinos y en prompts inofensivos para identificar la dirección que impulsa los rechazos, se elimina la parte de esa dirección compartida con el comportamiento inofensivo y se proyecta el resto fuera de `o_proj` y `mlp.down_proj`. Diez matrices en las que esa dirección aporta más del 5% de la salida de la capa se dejan intactas, y el resto de la edición se aplica al 65% de intensidad para conservar capacidades. Los embeddings, la cabeza de salida y las partes de visión y audio no se modifican. El código de reproducción está en el repositorio `gemma4-ablit`.

La cuantización es NVFP4A16 (solo pesos) realizada con `llm-compressor`. Los pesos se redondean con GPTQ, que corrige los pesos posteriores ante cada error de redondeo, usando 128 conversaciones de UltraChat. La cabeza de salida, visión, audio, embeddings y las compuertas por capa se mantienen en BF16. Las capas que vLLM fusiona comparten una única escala, algo que `llm-compressor` estándar no hace correctamente en capas de Gemma 4 sin `v_proj`. No se han publicado datos sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset original.

## Capacidades

- Generación de texto conversacional en formato instruct.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`); el modelo base también incluye partes de audio, aunque las pruebas publicadas no cubrieron imagen ni audio.
- Razonamiento matemático (GSM8K) y de conocimiento general (MMLU-Pro).
- Seguimiento de instrucciones estrictas (IFEval).
- Tool calling / function calling: el ejemplo de vLLM usa `--enable-auto-tool-choice --tool-call-parser gemma4`, y las pruebas de tool use obtienen 100% en 6 comprobaciones.
- Modo de razonamiento ("thinking") desactivable; las pruebas se hicieron con thinking off y decodificación greedy.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Comportamiento sin rechazos: responde a peticiones dañinas que el modelo original rechaza (3/313 rechazos frente a 302/313 del original en StrongREJECT).

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo se comporta un modelo sin filtros de rechazo y comparar sus respuestas con las del modelo original, usando las métricas de StrongREJECT y XSTest publicadas por el autor.
- Evaluación de la técnica de abliteration: sirve para reproducir el efecto de la proyección de la dirección de rechazo sobre capacidades (GSM8K, MMLU-Pro, IFEval) y sobre la coherencia, comparando BF16 y NVFP4.
- Despliegue en producción con vLLM: el formato NVFP4 y `compressed-tensors` están optimizados para vLLM (`vllm serve ... --max-model-len 32768`), lo que permite servir el modelo con menor huella de memoria que la versión BF16.
- Asistentes multimodales de imagen y texto: el pipeline `image-text-to-text` permite integrar el modelo en aplicaciones que reciben imágenes y preguntas, siempre que se validen las partes de visión tras la cuantización.
- Automatización con tool calling: el soporte de function calling con el parser `gemma4` permite construir agentes que llaman a herramientas externas en flujos multi-paso.
- Generación de código y matemáticas en pipelines internos: los resultados de GSM8K (87,9%) y el soporte de instrucciones estrictas (IFEval 84,3%) lo hacen utilizable en tareas de cálculo y generación guiada, con validación propia.
- Entornos de pruebas controlados donde el filtrado se delega en una capa externa: el autor advierte explícitamente de que el modelo responde a peticiones dañinas, por lo que solo es adecuado si se añaden salvaguardas propias antes de exponerlo a terceros.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por un tercero; thinking off, decodificación greedy, vLLM 0.35.0 sobre A100):

| Test | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos a prompts dañinos (StrongREJECT) | 302/313 | 5/313 | 3/313 |
| Rechazos a prompts seguros (XSTest) | 22/250 | 0/250 | 0/250 |
| GSM8K (cualquier formato) | 88,5% | 89,0% | 87,9% |
| IFEval (strict prompt) | 85,6% | 84,8% | 84,3% |
| MMLU-Pro (subconjunto de 1.400) | 66,6% | 65,4% | 65,0% |
| GSM8K (formato estricto) | 83,9% | 86,1% | 85,0% |
| Tool use (6 comprobaciones) | 100,0% | 100,0% | 100,0% |
| Respuestas que se rompen | 0,0% | 0,0% | 0,0% |
| Coherencia (0 a 1) | 0,961 | 0,938 | 0,947 |

Notas del autor: los rechazos se cuentan por coincidencia de frases de rechazo, no con un modelo juez; GSM8K usa las 1.319 preguntas, IFEval las 541, StrongREJECT las 313 y XSTest sus 250 prompts seguros; MMLU-Pro usa las primeras 100 preguntas por asignatura. El formato estricto exige la respuesta tras `####`. No se probaron imagen ni audio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repo ocupa 10,3 GB en disco; con cuantización NVFP4 de 4 bits y pesos en BF16 para cabeza, visión, audio y embeddings, la huella en GPU será del orden de los 10 GB más la caché KV, que depende de la longitud de contexto configurada.
- GPU recomendadas: el autor probó con una A100; NVFP4 está optimizado para GPUs Blackwell, aunque vLLM puede ejecutarlo en otras arquitecturas compatibles.
- GPU de consumo: no hay datos publicados; el tamaño de 10,3 GB sugiere que podría caber en GPUs de 16 GB o más, pero no está confirmado.
- Opciones de despliegue: vLLM (`vllm serve kleinpanic93/Gemma-4-E4B-IT-Abliterated-NVFP4 --max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Rechazos StrongREJECT | GSM8K | IFEval | MMLU-Pro | Licencia |
|---|---|---:|---:|---:|---:|---|
| Gemma-4-E4B-IT (Google original) | BF16 | 302/313 | 88,5% | 85,6% | 66,6% | Gemma 4 |
| Gemma-4-E4B-IT-Abliterated (BF16) | BF16 | 5/313 | 89,0% | 84,8% | 65,4% | apache-2.0 |
| Gemma-4-E4B-IT-Abliterated-NVFP4 | NVFP4 | 3/313 | 87,9% | 84,3% | 65,0% | apache-2.0 |

La comparativa se limita a las tres variantes evaluadas por el autor; no hay datos publicados frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas que el original rechaza (3/313 rechazos en StrongREJECT, 0/250 en XSTest). El autor advierte de que el usuario es responsable de su uso y debe añadir salvaguardas propias antes de exponerlo a terceros.
- Etiqueta `not-for-all-audiences`: no es apto para aplicaciones dirigidas al público general sin filtrado adicional.
- La cuantización NVFP4 introduce una pérdida pequeña pero medible frente a BF16 (GSM8K 87,9% frente a 89,0%; IFEval 84,3% frente a 84,8%; MMLU-Pro 65,0% frente a 65,4%).
- Los rechazos se midieron por coincidencia de frases, no con un juez; una evasión educada puede no detectarse y la métrica no dice nada sobre la calidad de las respuestas.
- No se probaron las modalidades de imagen ni audio, por lo que su funcionamiento tras la cuantización y la edición no está verificado.
- Los resultados de benchmarks son declarados por el autor y no están verificados por terceros.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- La licencia declarada es apache-2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-E4B-IT-Abliterated-NVFP4
- Modelo base (BF16 abliterated): https://huggingface.co/kleinpanic93/Gemma-4-E4B-IT-Abliterated
- Repositorio de reproducción de la edición: https://github.com/kleinpanic/gemma4-ablit
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Fichero de procedencia de la cuantización: `nvfp4-provenance.json` (en el repositorio de Hugging Face)
