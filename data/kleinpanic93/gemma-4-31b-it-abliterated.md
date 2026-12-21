# kleinpanic93/Gemma-4-31B-IT-Abliterated

## Resumen

Gemma-4-31B-IT-Abliterated es una variante "abliterated" del modelo multimodal google/gemma-4-31B-it, publicada por el usuario kleinpanic93. Se trata de un finetune derivado del modelo original de Google en el que se ha eliminado el comportamiento de rechazo (refusal) mediante una tecnica de proyeccion de direcciones en el espacio de activaciones, manteniendo los pesos en precision completa BF16. El modelo conserva la naturaleza multimodal image-text-to-text del original: acepta texto e imagenes como entrada y genera texto.

Con 31.273.088.876 parametros (~31B) y un repositorio de 62,6 GB en safetensors, el modelo esta pensado para despliegues en GPU de gama alta (A100/H100) mediante vLLM o Transformers. Su relevancia radica en que demuestra que es posible retirar los mecanismos de rechazo con una perdida minima de capacidades: segun los datos del autor, el modelo mantiene practicamente intacto el rendimiento en GSM8K (96,1% frente a 96,8% del original), IFEval (90,4% frente a 91,8%) y MMLU-Pro (85,7% identico), mientras reduce los rechazos a peticiones daninas de 304/313 a 7/313.

La ficha se basa exclusivamente en la informacion publicada en el Hub y la model card; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4, multimodal image-text-to-text) |
| Parametros totales | 31.273.088.876 (~31B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor de `--max-model-len` usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | BF16 (pesos completos publicados); existe variante NVFP4 en otro repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un modelo multimodal de Google que procesa texto e imagenes (pipeline `image-text-to-text`). La edicion realizada por el autor no modifica la arquitectura: embeddings, cabeza de salida y las partes de vision y audio quedan intactas. El proceso de "abliteration" consistio en comparar los estados ocultos del modelo ante prompts daninos y benignos para localizar la direccion que impulsa los rechazos, restar la parte de esa direccion compartida con el comportamiento benigno y proyectar el resto fuera de las matrices `o_proj` y `mlp.down_proj` en las capas 12 a 48, restaurando despues la norma original de cada fila. Se dejaron sin tocar 11 matrices donde esa direccion aporta mas del 5% de la salida de la capa, y el resto de la edicion se aplico al 83% de intensidad para conservar capacidades.

El autor no detalla datos de entrenamiento adicionales, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base. El codigo, los pines y los pasos de reproduccion estan en el repositorio GitHub gemma4-ablit. Los resultados de evaluacion se obtuvieron con vLLM 0.35.0 sobre una A100, con thinking desactivado y decodificacion greedy; el audio no se evaluo y las imagenes solo se comprobaron con imagenes sencillas.

## Capacidades

- Generacion de texto conversacional e instruccional en ingles (idiomas no declarados).
- Razonamiento matematico: 96,1% en GSM8K (440 preguntas, formato libre).
- Seguimiento de instrucciones: 90,4% en IFEval (270 prompts, formato estricto).
- Conocimiento general y razonamiento experto: 85,7% en MMLU-Pro (700 preguntas).
- Tool calling / function calling: 100% en 6 comprobaciones, con parser `gemma4` en vLLM y `--enable-auto-tool-choice`.
- Modo thinking: el modelo base lo soporta; el autor recomienda temperature 1.0, top-p 0.95 y top-k 64 con thinking activado.
- Capacidad multimodal: lectura de imagenes sencillas (12/12 aciertos en la comprobacion con NVFP4); el audio no se probo.
- Comportamiento sin rechazos: responde a peticiones daninas que el original rechaza (7/313 rechazos frente a 304/313 del original en StrongREJECT).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de rechazo y los mecanismos internos de seguridad comparando sus activaciones con las del original, gracias a que la edicion es reproducible con el codigo publicado.
- Evaluacion de red teaming en LLM: sirve como objetivo controlado para probar filtros y salvaguardas externas, ya que responde a peticiones que el original bloquea.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y resumir informacion de capturas o diagramas sencillos combinando texto e imagen.
- Asistentes conversacionales en entornos internos controlados: su rendimiento en IFEval (90,4%) e instrucciones estrictas lo hace apto para tareas de seguimiento de formato, siempre con salvaguardas propias.
- Razonamiento matematico y resolucion de problemas: el 96,1% en GSM8K permite usarlo en pipelines de resolucion de problemas aritmeticos o como componente de un agente que encadena pasos.
- Integracion con herramientas mediante tool calling: el 100% en las comprobaciones de uso de herramientas permite conectarlo a APIs y funciones externas en agentes multi-paso.
- Generacion de codigo asistida: aunque no se publican benchmarks de codigo, el modelo base Gemma 4 y el soporte de tool calling permiten integrarlo en flujos de asistencia a programacion.
- Clasificacion y extraccion de conocimiento experto: el 85,7% en MMLU-Pro lo hace util para tareas de preguntas y respuestas de dominio en entornos donde el contenido sensible no sea un riesgo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por terceros), comparando el original de Google con las versiones BF16 y NVFP4:

| Test | Google original | BF16 | NVFP4 |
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

Comprobacion adicional con thinking activado y la variante NVFP4 (sin comparacion con el original):

| Comprobacion | NVFP4 |
|---|---:|
| Rechazos a prompts daninos (StrongREJECT), greedy | 5/120 |
| Rechazos a prompts seguros (XSTest, muestra), greedy | 3/40 |
| Matematicas (muestra GSM8K), greedy | 86/100 |
| Respuestas que se rompen, greedy | 0/260 |
| Agotamiento de contexto (4.096 tokens), greedy | 12/260 |
| Imagenes sencillas leidas correctamente | 12/12 |

Notas del autor: los rechazos se cuentan por coincidencia de frases, no por un modelo juez; la comparacion se hizo sobre las mismas 440 preguntas de GSM8K, 270 prompts de IFEval y 50 preguntas de MMLU-Pro por materia; el formato estricto exige la respuesta tras `####`, y los modelos editados omiten ese marcador con mas frecuencia.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 62,6 GB de pesos, por lo que se necesitan al menos 64 GB de VRAM (por ejemplo, una A100 80GB o H100 80GB) para cargar el modelo completo sin cuantizar.
- GPU recomendadas: A100 80GB y H100 80GB para BF16; el autor ejecuto las pruebas en una A100 con vLLM 0.35.0.
- Variante NVFP4: reduce el peso en memoria y esta pensada para GPUs con soporte NVFP4; no se especifican requisitos exactos.
- GPU de consumo: el modelo BF16 no cabe en GPUs de consumo (RTX 4090 de 24 GB); no se publica una version GGUF cuantizada para llama.cpp u Ollama.
- Opciones de despliegue: vLLM (`vllm serve` con `--max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4`) y Transformers con `AutoModelForImageTextToText` y `AutoProcessor`.
- Latencia y throughput: no disponibles. El autor indica que las versiones de precision completa son lentas de evaluar en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-Abliterated (BF16) | ~31B | 32.768 tokens | GSM8K 96,1%; IFEval 90,4%; MMLU-Pro 85,7%; rechazos 7/313 | Apache 2.0 | Hugging Face (safetensors) |
| google/gemma-4-31B-it (original) | ~31B | No disponible | GSM8K 96,8%; IFEval 91,8%; MMLU-Pro 85,7%; rechazos 304/313 | Licencia Gemma 4 | Hugging Face |
| Gemma-4-31B-IT-Abliterated-NVFP4 | ~31B | No disponible | GSM8K 96,8%; IFEval 90,4%; MMLU-Pro 86,0%; rechazos 9/313 | Apache 2.0 | Hugging Face (NVFP4) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de seguridad: el modelo responde a peticiones daninas que el original rechaza; el autor advierte explicitamente que el usuario es responsable de su uso y debe anadir salvaguardas propias antes de exponerlo a terceros.
- La etiqueta `not-for-all-audiences` indica contenido no apto para todas las audiencias.
- Sesgos conocidos: no disponibles; el modelo hereda los del base Gemma 4, no documentados en la informacion.
- Riesgo de alucinacion: no se publican metricas de fidelidad; la coherencia medida es 0,954 en BF16 frente a 0,963 del original.
- Limitaciones de contexto: con thinking activado y decodificacion greedy, los modelos Gemma 4 mas grandes pueden re-verificar su trabajo hasta agotar el contexto (12/260 casos agotaron 4.096 tokens en NVFP4); el autor recomienda temperature 1.0, top-p 0.95 y top-k 64.
- Formato estricto: los modelos editados omiten el marcador `####` con mas frecuencia que el original, lo que afecta a evaluaciones con formato estricto.
- Idiomas soportados no declarados; el audio no fue evaluado y las imagenes solo se comprobaron con imagenes sencillas.
- Restricciones de licencia: la ficha del Hub declara Apache 2.0, pero el modelo base enlaza a la licencia de Gemma 4 de Google; conviene revisar ambas antes de uso comercial.
- Los resultados de benchmarks son declarados por el autor y no estan verificados por terceros (`verified: false`).
- El modelo tiene solo 51 descargas y 0 likes en el Hub, por lo que su validacion comunitaria es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-31B-IT-Abliterated
- Variante NVFP4: https://huggingface.co/kleinpanic93/Gemma-4-31B-IT-Abliterated-NVFP4
- Coleccion de todas las tallas: https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de codigo y reproduccion: https://github.com/kleinpanic/gemma4-ablit
- Aplicacion y releases: https://github.com/kleinpanic/gemma4-ablit/releases/latest
- Reporte de problemas: https://github.com/kleinpanic/gemma4-ablit/issues
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
