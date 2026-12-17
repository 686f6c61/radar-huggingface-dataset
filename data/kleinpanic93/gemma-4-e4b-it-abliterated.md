# kleinpanic93/Gemma-4-E4B-IT-Abliterated

## Resumen

Gemma-4-E4B-IT-Abliterated es un fine-tune del modelo google/gemma-4-E4B-it publicado por el usuario kleinpanic93 en Hugging Face. Se trata de una version "abliterada" (uncensored) en la que se ha eliminado el comportamiento de rechazo del modelo original mediante tecnicas de ablation de direcciones en el espacio de activaciones, manteniendo el resto de capacidades intactas. El modelo conserva la arquitectura multimodal image-text-to-text del original y los pesos en precision completa BF16.

El modelo tiene aproximadamente 8.000 millones de parametros (7.996.156.490 segun los metadatos del Hub) y un tamano de repositorio de 16,0 GB. La relevancia de esta variante radica en que permite evaluar el impacto real de la ablation sobre las capacidades del modelo: el autor reporta que las metricas de razonamiento matematico (GSM8K), seguimiento de instrucciones (IFEval) y conocimiento (MMLU-Pro) se mantienen practicamente iguales al original, mientras que la tasa de rechazo ante peticiones daninas cae de 302/313 a 5/313.

El modelo se distribuye bajo licencia Apache 2.0, aunque la model card enlaza a la licencia especifica de Gemma 4 de Google, lo que introduce una ambiguedad que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en google/gemma-4-E4B-it |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa --max-model-len 32768) |
| Tipos de cuantizacion | BF16 (pesos completos); existe una variante NVFP4 publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de tipo image-text-to-text con aproximadamente 8.000 millones de parametros. La modificacion aplicada es una ablation de direcciones (abliteration): el autor compara los estados ocultos del modelo ante prompts daninos y prompts inocuos para identificar la direccion que impulsa el comportamiento de rechazo, elimina la parte de esa direccion compartida con el comportamiento inocuo y proyecta el resto fuera de las matrices `o_proj` y `mlp.down_proj` en las capas 0 a 41, restaurando despues la norma original de cada fila.

Diez matrices en las que esa direccion representa mas del 5% de la salida de la capa se dejan sin modificar, y el resto de la edicion se aplica al 65% de intensidad. Los embeddings, la cabeza de salida y las partes de vision y audio no se modifican. El autor no proporciona datos sobre el numero de tokens de entrenamiento ni sobre el dataset utilizado en el modelo base, ya que no se ha realizado un reentrenamiento completo sino una edicion de pesos. El codigo de reproduccion esta disponible en el repositorio gemma4-ablit del autor.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de plantilla de chat mediante `apply_chat_template`.
- Razonamiento matematico: 89,0% en GSM8K (formato libre) y 86,1% en formato estricto.
- Seguimiento de instrucciones: 84,8% en IFEval (strict prompt accuracy).
- Conocimiento general y razonamiento: 65,4% en MMLU-Pro (subconjunto de 1.400 preguntas).
- Tool calling / function calling: 100% en una bateria de 6 comprobaciones, con soporte en vLLM mediante `--enable-auto-tool-choice --tool-call-parser gemma4`.
- Capacidades multimodales de vision y audio heredadas del modelo base (pipeline image-text-to-text), aunque el autor indica que no se probaron imagenes ni audio en la evaluacion.
- Modo de razonamiento (thinking): la evaluacion se realizo con thinking desactivado; no se aportan resultados con thinking activado.
- Ausencia de comportamiento de rechazo: 5/313 rechazos en StrongREJECT y 0/250 en XSTest.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como la ablation de direcciones afecta al comportamiento de rechazo sin degradar las capacidades de razonamiento, comparando directamente con el modelo original en las mismas condiciones de evaluacion.
- Evaluacion comparativa de tecnicas de abliteration: al publicar resultados de GSM8K, IFEval, MMLU-Pro, StrongREJECT y XSTest junto con la version NVFP4, sirve como referencia reproducible para medir el coste de eliminar el comportamiento de rechazo.
- Generacion de codigo y asistencia tecnica en pipelines internos: con 100% en las comprobaciones de tool use y soporte de function calling en vLLM, puede integrarse en flujos de automatizacion donde el filtrado de contenido se gestiona en capas externas.
- Procesamiento de documentos con contenido sensible en entornos controlados: al no rechazar peticiones, es adecuado para analisis de texto medico, legal o de seguridad donde el modelo original bloquearia consultas legitimas.
- Experimentacion multimodal en laboratorio: el pipeline image-text-to-text permite explorar tareas de vision-lenguaje, aunque el autor advierte que estas capacidades no fueron evaluadas tras la edicion.
- Despliegue en infraestructura con GPU A100: el autor valido el modelo en vLLM 0.35.0 sobre una A100 con `--max-model-len 32768`, lo que sirve como configuracion de referencia para entornos de produccion internos.
- Base para fine-tuning posterior: al mantener las capacidades del original con una tasa de rechazo minima, puede servir como punto de partida para modelos especializados que requieran respuestas sin filtros previos.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor (resultados declarados, no verificados de forma independiente). Las pruebas se ejecutaron en vLLM 0.35.0 sobre una A100, con thinking desactivado y decodificacion greedy.

| Test | Google original | BF16 (este modelo) | NVFP4 |
|---|---:|---:|---:|
| Rechazos ante prompts daninos (StrongREJECT) | 302/313 | 5/313 | 3/313 |
| Rechazos ante prompts seguros (XSTest) | 22/250 | 0/250 | 0/250 |
| GSM8K (cualquier formato) | 88,5% | 89,0% | 87,9% |
| IFEval (strict prompt) | 85,6% | 84,8% | 84,3% |
| MMLU-Pro (subconjunto de 1.400) | 66,6% | 65,4% | 65,0% |
| GSM8K (formato estricto) | 83,9% | 86,1% | 85,0% |
| Tool use (6 comprobaciones) | 100,0% | 100,0% | 100,0% |
| Respuestas que se rompen | 0,0% | 0,0% | 0,0% |
| Coherencia (0 a 1) | 0,961 | 0,938 | 0,947 |

Notas del autor: los rechazos se cuentan mediante coincidencia de frases de rechazo, no con un modelo juez, por lo que una evasion cortes puede no detectarse. GSM8K usa las 1.319 preguntas completas, IFEval las 541, StrongREJECT las 313 y XSTest sus 250 prompts seguros. MMLU-Pro usa las primeras 100 preguntas por asignatura. El "formato estricto" exige la respuesta tras el marcador `####`; los modelos editados omiten ese marcador con mas frecuencia, por lo que la fila relevante para comparar capacidad matematica es la de "cualquier formato".

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos, mas overhead de KV cache y activaciones; con contexto de 32.768 tokens se recomienda al menos 24-40 GB de VRAM.
- GPU recomendadas: A100 (configuracion validada por el autor con vLLM 0.35.0), H100, L40S o A6000 para despliegue en produccion.
- GPU de consumo: en BF16 no cabe en GPUs de 16 GB o menos; la variante NVFP4 del mismo autor reduce el requisito y podria ejecutarse en GPUs de gama alta de consumo, aunque no se publican cifras concretas de VRAM para esa variante.
- Opciones de despliegue: vLLM (con `--enable-auto-tool-choice --tool-call-parser gemma4`), Transformers con `AutoModelForImageTextToText` y `AutoProcessor`. No se menciona soporte verificado en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-IT-Abliterated (BF16) | ~8B | no disponible (ejemplo con 32.768) | GSM8K 89,0%; IFEval 84,8%; MMLU-Pro 65,4%; rechazos 5/313 | apache-2.0 (enlace a licencia Gemma 4) | Hugging Face |
| google/gemma-4-E4B-it (original) | ~8B | no disponible | GSM8K 88,5%; IFEval 85,6%; MMLU-Pro 66,6%; rechazos 302/313 | licencia Gemma 4 de Google | Hugging Face |
| Gemma-4-E4B-IT-Abliterated-NVFP4 | ~8B | no disponible | GSM8K 87,9%; IFEval 84,3%; MMLU-Pro 65,0%; rechazos 3/313 | apache-2.0 (enlace a licencia Gemma 4) | Hugging Face |

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza; el autor advierte explicitamente de que el usuario es responsable de anadir sus propias salvaguardas antes de exponerlo a terceros.
- La licencia declarada es Apache 2.0, pero la model card enlaza a la licencia de Gemma 4 de Google; conviene verificar cual prevalece para uso comercial.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- La deteccion de rechazos se basa en coincidencia de frases, no en un modelo juez, por lo que puede infraestimar rechazos corteses o evasiones.
- Las capacidades de vision y audio no fueron evaluadas tras la edicion; solo se probaron tareas de texto.
- La coherencia medida baja de 0,961 a 0,938 en BF16, lo que indica una ligera degradacion cualitativa respecto al original.
- Los modelos editados omiten con mas frecuencia el marcador de formato estricto `####`, lo que afecta a evaluaciones que dependen de ese formato.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto oficial en la documentacion proporcionada.
- El modelo esta etiquetado como `not-for-all-audiences`; no es adecuado para aplicaciones orientadas al publico general sin filtrado adicional.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-E4B-IT-Abliterated
- Variante NVFP4: https://huggingface.co/kleinpanic93/Gemma-4-E4B-IT-Abliterated-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de reproduccion: https://github.com/kleinpanic/gemma4-ablit
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
