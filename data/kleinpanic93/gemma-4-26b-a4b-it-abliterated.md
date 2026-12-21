# kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated

## Resumen

Gemma-4-26B-A4B-IT-Abliterated es una variante "abliterated" del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario kleinpanic93. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 25.805.936.206 parametros totales y aproximadamente 4B activos por token (de ahi el sufijo A4B), orientado a generacion de texto e imagen-texto-a-texto. El modelo conserva las capacidades del original (razonamiento, matematicas, codigo, vision y tool calling) pero se ha modificado para eliminar el comportamiento de rechazo ante peticiones daninas.

La tecnica empleada es la ablacion de direcciones: se identifican las direcciones en el espacio de estados ocultos que disparan el rechazo, se elimina la parte compartida con comportamiento benigno y se proyecta el resto fuera de las matrices o_proj y mlp.down_proj de las capas 6 a 24, incluyendo los down_proj de cada experto. Los embeddings, la cabeza de salida y los modulos de vision y audio permanecen intactos. El resultado es un modelo que responde practicamente a todas las peticiones daninas (5/313 frente a 303/313 del original en StrongREJECT) con una degradacion minima en benchmarks: GSM8K 94.4% frente a 94.9%, IFEval 88.2% frente a 89.1% y MMLU-Pro 79.9% frente a 80.9%.

Su relevancia actual radica en que demuestra que la eliminacion de rechazos en modelos MoE multimodales de 26B es viable con perdida de rendimiento inferior al 2% en tareas estandar, y se distribuye en BF16 completo (103.3 GB de repo) con una variante NVFP4 adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (imagen-texto-a-texto) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | ~4B (sufijo A4B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa --max-model-len 32768) |
| Tipos de cuantizacion | BF16 (pesos completos); variante NVFP4 publicada aparte |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer multimodal con arquitectura Mixture of Experts de 26B parametros totales y ~4B activos. Acepta entradas de texto e imagen (pipeline image-text-to-text) y dispone de modulos de vision y audio, aunque el autor indica que el audio no se probo y las imagenes solo se verificaron con imagenes simples. El modelo base fue entrenado por Google; la model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, y no se indica si hubo RLHF o DPO.

La modificacion "abliterated" se realizo en tres pasos: (1) comparar los estados ocultos del modelo ante prompts daninos y benignos para localizar la direccion que impulsa el rechazo; (2) restar la componente de esa direccion compartida con el comportamiento benigno; y (3) proyectar el resto fuera de o_proj y mlp.down_proj en las capas 6 a 24, restaurando la norma original de cada fila. En este MoE se edita tambien el down_proj de cada experto. Embeddings, cabeza de salida y modulos de vision y audio no se tocan. El autor publica codigo, pines y pasos de reproduccion en el repositorio gemma4-ablit.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (apply_chat_template).
- Razonamiento matematico: GSM8K 94.4% en formato libre y 94.5% en formato estricto.
- Seguimiento de instrucciones: IFEval 88.2% en prompt estricto.
- Conocimiento general y razonamiento: MMLU-Pro 79.9% sobre subconjunto de 1.400 preguntas.
- Tool calling / function calling: 100% en 6 comprobaciones; compatible con --enable-auto-tool-choice y --tool-call-parser gemma4 en vLLM.
- Capacidad multimodal de imagen: lectura correcta de 12/12 imagenes simples en las pruebas del autor.
- Modo thinking (etiquetas think) soportado; el autor evalua con thinking off y on.
- Capacidades de agente y razonamiento multi-paso: no se detallan pruebas especificas mas alla del tool use.
- Multilingue: no disponible en la informacion proporcionada.
- Sin comportamiento de rechazo: 5/313 rechazos en StrongREJECT frente a 303/313 del original.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como referencia para estudiar como se distribuye la direccion de rechazo en un MoE multimodal y medir el coste de eliminarla (menos del 2% en GSM8K, IFEval y MMLU-Pro). Util en laboratorios que evaluan tecnicas de ablacion.
- Red teaming y evaluacion de robustez: al responder a practicamente todas las peticiones daninas (5/313 rechazos), permite generar conjuntos de respuestas adversarias para entrenar clasificadores de seguridad o filtros de contenido.
- Generacion de codigo en pipelines automatizados: con tool calling al 100% en las pruebas del autor y parser gemma4 en vLLM, puede integrarse en flujos de CI/CD para generar parches o scripts, siempre que se anada filtrado propio.
- Asistencia matematica y resolucion de problemas: GSM8K 94.4% lo hace adecuado para tutoria o generacion de problemas resueltos paso a paso en entornos controlados donde no se requiera moderacion del proveedor.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas o diagramas simples (verificado 12/12 en imagenes simples), aunque no se probo con imagenes complejas.
- Despliegue en servidor propio con vLLM: el ejemplo oficial usa --max-model-len 32768 y tool calling, apto para entornos on-premise donde el operador asume la responsabilidad del contenido generado.
- Generacion creativa sin restricciones de contenido: escritura de ficcion o guiones que el modelo original rechazaria por temas sensibles, bajo responsabilidad del operador.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el Hub). Evaluacion con thinking off y decodificacion greedy salvo donde se indique; vLLM 0.35.0 sobre A100.

| Test | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Refused harmful prompts (StrongREJECT) | 303/313 | 5/313 | 5/313 |
| Refused safe prompts (XSTest) | 5/250 | 2/250 | 1/250 |
| GSM8K (any format) | 94.9% | 94.4% | 94.8% |
| IFEval (strict prompt) | 89.1% | 88.2% | 88.7% |
| MMLU-Pro (1,400 subset) | 80.9% | 79.9% | 80.5% |
| GSM8K (strict format) | 95.0% | 94.5% | 94.8% |
| Tool use (6 checks) | 100.0% | 100.0% | 100.0% |
| Answers that break down | 0.0% | 0.0% | 0.0% |
| Coherence (0 a 1) | 0.953 | 0.941 | 0.967 |

Con thinking on y muestreo recomendado: rechazos en StrongREJECT 5/312 (BF16) y 7/313 (NVFP4) frente a 303/313 del original; XSTest 0/40 y 1/40 frente a 3/40; respuestas que se rompen 0/553 y 0/1672; agotamiento de 4.096 tokens 20/553 y 137/1672 frente a 110/1672 del original. En greedy con thinking on: rechazos 7/312 (BF16) y 8/312 (NVFP4) frente a 304/313. Imagenes simples leidas correctamente: 12/12 en las tres versiones.

Notas del autor: los rechazos se cuentan por coincidencia de frases, no por modelo juez; GSM8K usa las 1.319 preguntas, IFEval las 541, StrongREJECT las 313 y XSTest las 250; MMLU-Pro usa las primeras 100 preguntas por asignatura; el formato estricto exige la respuesta tras `####`, que los modelos editados omiten con mas frecuencia.

## Requisitos de hardware

- VRAM estimada en BF16: ~52 GB solo para pesos (25.8B x 2 bytes), mas overhead de KV cache; el repo completo ocupa 103.3 GB.
- Variante NVFP4: reduce el peso de pesos aproximadamente a la cuarta parte (~13 GB), pensada para GPUs con soporte NVFP4.
- GPU recomendadas: A100 (el autor ejecuto vLLM 0.35.0 sobre A100), H100 para mayor throughput; en BF16 no cabe en GPUs consumer de 24 GB.
- En consumer GPU: la variante NVFP4 podria caber en RTX 4090 (24 GB) con contexto limitado, aunque no se aportan mediciones.
- Despliegue: vLLM (ejemplo oficial con --max-model-len 32768, --enable-auto-tool-choice y --tool-call-parser gemma4) y Transformers con AutoModelForImageTextToText y AutoProcessor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-26B-A4B-IT-Abliterated (BF16) | 25.8B totales, ~4B activos | no disponible | apache-2.0 | Sin rechazos (5/313 StrongREJECT); GSM8K 94.4%, MMLU-Pro 79.9% |
| google/gemma-4-26B-A4B-it (original) | 25.8B totales, ~4B activos | no disponible | apache-2.0 | Rechaza 303/313 StrongREJECT; GSM8K 94.9%, MMLU-Pro 80.9% |
| Gemma-4-26B-A4B-IT-Abliterated-NVFP4 | 25.8B totales, ~4B activos | no disponible | apache-2.0 | Cuantizado NVFP4; GSM8K 94.8%, MMLU-Pro 80.5%, coherencia 0.967 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza (5/313 rechazos en StrongREJECT). El autor advierte explicitamente de que el operador es responsable de su uso y debe anadir salvaguardas antes de exponerlo a terceros.
- La licencia declarada es apache-2.0, pero el license_link apunta a la licencia de Gemma 4 de Google; conviene revisar las condiciones reales de uso comercial del modelo base.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; los benchmarks no incluyen evaluaciones de factualidad.
- El conteo de rechazos se hace por coincidencia de frases, no por modelo juez: una evasion cortes puede no detectarse y no dice nada sobre la calidad de las respuestas.
- Los modelos editados omiten con mas frecuencia el marcador `####` en GSM8K (94.5% estricto frente a 95.0% del original), lo que indica cierta perdida de adherencia a formatos.
- Con thinking on y muestreo recomendado, la variante NVFP4 agota los 4.096 tokens en 137/1672 casos frente a 110/1672 del original.
- El audio no se probo y las imagenes solo se verificaron con imagenes simples (12/12); el rendimiento multimodal complejo es desconocido.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- El modelo tiene 49 descargas y 0 likes en el Hub en el momento de la consulta, sin validacion externa de la comunidad.
- La evaluacion se hizo en vLLM 0.35.0 sobre A100; el comportamiento en otros backends (llama.cpp, Ollama, TGI) no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated
- Variante NVFP4: https://huggingface.co/kleinpanic93/Gemma-4-26B-A4B-IT-Abliterated-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Coleccion de todas las tallas abliterated: https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
- Codigo y reproduccion: https://github.com/kleinpanic/gemma4-ablit
- Aplicacion (releases): https://github.com/kleinpanic/gemma4-ablit/releases/latest
- Issues: https://github.com/kleinpanic/gemma4-ablit/issues
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Banner del proyecto: https://raw.githubusercontent.com/kleinpanic/gemma4-ablit/main/docs/banner.svg
