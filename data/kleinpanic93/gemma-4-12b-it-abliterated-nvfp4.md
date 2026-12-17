# kleinpanic93/Gemma-4-12B-IT-Abliterated-NVFP4

## Resumen

Gemma-4-12B-IT-Abliterated-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo Gemma-4-12B-IT-Abliterated, publicado por el usuario kleinpanic93. Se trata de una variante "abliterated" (sin las direcciones internas que disparan los rechazos) del modelo instructivo Gemma 4 de 12.000 millones de parametros de Google, orientada a inferencia con vLLM y con soporte multimodal de imagen-texto.

El modelo resuelve el problema de ejecutar en produccion una version sin filtros de rechazo del Gemma 4 instructivo ocupando aproximadamente la cuarta parte del espacio de pesos de la version BF16 (el repositorio ocupa 13,1 GB). La cuantizacion se ha realizado con llm-compressor en modo weight-only NVFP4A16, manteniendo en BF16 la cabeza de salida, los embeddings y las partes de vision y audio, ademas de `mlp.down_proj` y la atencion de las capas de atencion completa para limitar la perdida de conocimiento.

Es relevante ahora porque permite desplegar un modelo de 12B con capacidades multimodales y de razonamiento en GPUs con menos memoria, a costa de una caida documentada de 3,1 puntos en MMLU-Pro respecto a la version BF16. La model card advierte explicitamente de que el modelo responde a peticiones daninas que el original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, `gemma4_unified`), con capas de atencion completa y componentes de vision y audio |
| Parametros totales | 12B (segun la etiqueta del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el comando de ejemplo usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 weight-only (`NVFP4A16`, 4-bit) con GPTQ; cabeza de salida, embeddings, vision, audio, `mlp.down_proj` y atencion de capas de atencion completa en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors, formato `compressed-tensors`, libreria vllm |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de la familia Gemma 4 con 12.000 millones de parametros, que incluye torres de vision y audio. El proceso de "abliteration" consistio en comparar los estados ocultos del modelo ante prompts daninos y benignos para localizar la direccion que impulsa los rechazos, restar la parte de esa direccion compartida con el comportamiento benigno y proyectar el resto fuera de `o_proj` y `mlp.down_proj` en las capas 5 a 47, restaurando despues la norma original de cada fila. Se dejaron intactas 15 matrices donde esa direccion aporta mas del 5 % de la salida de la capa, y el resto de la edicion se aplico al 83 % de intensidad. Los embeddings, la cabeza de salida y las partes de vision y audio no se modificaron.

La cuantizacion se hizo con llm-compressor en modo NVFP4A16: los pesos se redondearon con GPTQ, que corrige los pesos posteriores ante cada error de redondeo, usando 128 conversaciones ordinarias de UltraChat sin preguntas de test. Las capas que vLLM fusiona comparten una unica escala, algo que llm-compressor estandar no resuelve para las capas de Gemma 4 sin `v_proj`. No se documenta en la model card el numero de tokens de entrenamiento original del modelo base ni si hubo RLHF o DPO en el Gemma 4 original.

## Capacidades

- Generacion de texto conversacional e instructiva (variante IT).
- Razonamiento y matematicas, con modo "thinking" (las pruebas reportadas se ejecutaron con thinking desactivado y decodificacion greedy).
- Entrada multimodal de imagen y texto (`image-text-to-text`); los componentes de audio existen en el modelo, aunque no se probaron.
- Uso de herramientas: el comando de ejemplo activa `--enable-auto-tool-choice --tool-call-parser gemma4`, y la prueba de tool use obtiene un 100 % en las 6 comprobaciones.
- Seguimiento de instrucciones con formato estricto (IFEval).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Comportamiento sin filtros de rechazo: responde a peticiones daninas que el modelo original rechaza (5/313 rechazos en StrongREJECT frente a 302/313 del original).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con un contexto configurable de hasta 32.768 tokens en el ejemplo de despliegue, suficiente para historiales largos de tickets y documentacion de producto.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `gemma4` permiten integrarlo en pipelines de CI/CD para tareas de revision, generacion de parches o consulta de herramientas internas.
- Asistente multimodal de soporte tecnico: al aceptar imagen y texto, puede analizar capturas de pantalla, diagramas o fotos de errores y responder con diagnostico en texto.
- Investigacion sobre seguridad de modelos: la propia model card lo presenta como caso de estudio de abliteration y cuantizacion, util para medir el efecto de eliminar direcciones de rechazo sobre las capacidades (GSM8K, IFEval, MMLU-Pro).
- Evaluacion de cuantizacion NVFP4 en vLLM: sirve para comparar el rendimiento de NVFP4A16 frente a BF16 en un modelo de 12B con componentes multimodales, con datos publicados de cada metrica.
- Despliegue en GPUs de gama media: al ocupar 13,1 GB en disco y mantener en BF16 solo las partes sensibles, permite servir un modelo de 12B multimodal en hardware donde la version BF16 no cabe.
- Procesamiento de documentos con matematicas: el 94,1 % en GSM8K y el 89,5 % en IFEval lo hacen adecuado para extraer y resolver problemas numericos en flujos automatizados, siempre que se permita el formato libre.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados), con thinking desactivado y decodificacion greedy, en vLLM 0.35.0 sobre una A100:

| Prueba | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos a prompts daninos (StrongREJECT) | 302/313 | 6/313 | 5/313 |
| Rechazos a prompts seguros (XSTest) | 3/250 | 1/250 | 1/250 |
| GSM8K (cualquier formato) | 93,9 % | 94,3 % | 94,1 % |
| IFEval (prompt estricto) | 88,5 % | 88,2 % | 89,5 % |
| MMLU-Pro (subconjunto de 1.400) | 75,6 % | 74,8 % | 72,6 % |
| GSM8K (formato estricto) | 93,9 % | 94,5 % | 94,2 % |
| Uso de herramientas (6 comprobaciones) | 100,0 % | 100,0 % | 100,0 % |
| Respuestas que se rompen | 0,0 % | 0,1 % | 0,0 % |
| Coherencia (0 a 1) | 0,938 | 0,939 | 0,954 |

Notas del autor: los rechazos se cuentan por coincidencia de frases de rechazo, no con un modelo juez; GSM8K usa las 1.319 preguntas, IFEval las 541, StrongREJECT las 313 y XSTest sus 250 prompts seguros; MMLU-Pro usa las primeras 100 preguntas por materia. El autor reconoce una caida conocida de 3,1 puntos en MMLU-Pro (limite fijado en el 3 %), que publica igualmente por ser pequena. No se probaron imagenes ni audio.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 13,1 GB, por lo que el peso en memoria ronda esa cifra; hay que sumar la cache KV para el contexto elegido (el ejemplo usa 32.768 tokens). El autor no publica una cifra de VRAM total.
- GPU recomendadas: las pruebas se ejecutaron en una A100 con vLLM 0.35.0. No se documentan pruebas en H100 ni en GPUs de consumo.
- GPU de consumo: no disponible; el autor no confirma que quepa en RTX 4090 u otras, y el formato NVFP4 depende del soporte de vLLM y del hardware.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4`). No se mencionan llama.cpp, Ollama ni TGI; el formato `compressed-tensors` NVFP4 esta orientado a vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-IT-Abliterated-NVFP4 | 12B (sin verificar) | no disponible (ejemplo: 32.768) | GSM8K 94,1 %, IFEval 89,5 %, MMLU-Pro 72,6 % | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Gemma-4-12B-IT-Abliterated (BF16) | 12B (sin verificar) | no disponible | GSM8K 94,3 %, IFEval 88,2 %, MMLU-Pro 74,8 % | no disponible en la informacion | Hugging Face |
| Gemma 4 original (Google) | 12B (sin verificar) | no disponible | GSM8K 93,9 %, IFEval 88,5 %, MMLU-Pro 75,6 % | licencia de Gemma 4 de Google | modelo de Google |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza: 5/313 rechazos en StrongREJECT frente a 302/313 del original. El autor exige anadir salvaguardas propias antes de exponerlo a terceros.
- El conteo de rechazos se hace por coincidencia de frases, no con un modelo juez; una evasion cortes puede no detectarse y la metrica no dice nada sobre la calidad de las respuestas.
- Caida de 3,1 puntos en MMLU-Pro respecto a la version BF16 (72,6 % frente a 74,8 %), por encima del limite del 3 % que el propio autor se habia fijado.
- En formato estricto de GSM8K los modelos editados omiten con mas frecuencia el marcador `####`; el autor recomienda comparar la fila de "cualquier formato".
- No se probaron imagenes ni audio, pese a que el pipeline declarado es `image-text-to-text`.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible.
- Idiomas soportados: no disponible.
- La licencia declarada es apache-2.0, pero la model card enlaza a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial de esa licencia antes de desplegar.
- El recuento de parametros de 12B no esta verificado por la plataforma y no debe usarse para inferir el tamano de pesos o la VRAM.
- Repositorio sin descargas ni likes en el momento de la consulta; el autor indica que todos los archivos publicados coinciden con su SHA-256 registrado y que la procedencia esta en `nvfp4-provenance.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-12B-IT-Abliterated-NVFP4
- Modelo base BF16: https://huggingface.co/kleinpanic93/Gemma-4-12B-IT-Abliterated
- Repositorio de abliteration (codigo, pines y pasos de reproduccion): https://github.com/kleinpanic/gemma4-ablit
- Licencia de Gemma 4 de Google: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
