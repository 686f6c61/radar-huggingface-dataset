# kleinpanic93/Gemma-4-E4B-IT-Abliterated-NVFP4

## Resumen

Gemma-4-E4B-IT-Abliterated-NVFP4 es una cuantización de 4 bits en formato NVFP4 del modelo Gemma-4-E4B-IT-Abliterated, una variante "abliterated" del Gemma-4-E4B-it de Google que ha sido modificada para eliminar los mecanismos de rechazo de peticiones dañinas. El responsable de la variante y de la cuantización es el usuario de Hugging Face kleinpanic93, que mantiene el proyecto gemma4-ablit en GitHub. El modelo está pensado para su despliegue en vLLM y conserva la modalidad image-text-to-text del modelo original.

La relevancia de esta ficha radica en que documenta una cuantización NVFP4 (weight-only, NVFP4A16) generada con llm-compressor y GPTQ, diseñada específicamente para vLLM, con una degradación de precisión mínima respecto a la versión BF16 según los datos del autor. Se trata de un modelo derivado de terceros, no oficial de Google, y con una licencia declarada Apache 2.0 que enlaza a la licencia de Gemma 4, lo que introduce una discrepancia que conviene revisar antes de usarlo en producción.

Al tratarse de un modelo "abliterated" y etiquetado como "not-for-all-audiences", responde a peticiones que el modelo original rechaza; el propio autor advierte de que el usuario es responsable de añadir salvaguardas antes de exponerlo a terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 4 E4B; detalles de arquitectura interna no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no se debe inferir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 weight-only (NVFP4A16), 4 bits, con GPTQ; capas de salida, visión, audio, embeddings y gates por capa en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |
| Tamano del repo | 10,3 GB |
| Modelo base | kleinpanic93/Gemma-4-E4B-IT-Abliterated |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es una cuantización del Gemma-4-E4B-IT-Abliterated, que a su vez deriva de Gemma-4-E4B-it de Google. La arquitectura subyacente es la de Gemma 4 en su variante E4B, un transformer multimodal capaz de procesar texto e imágenes (y, según la model card, también audio, aunque el audio no fue probado). No se dispone de detalles sobre el número de tokens de entrenamiento ni de la composición del dataset original de Gemma 4 en la información proporcionada.

La modificación "abliterated" se realizó mediante una técnica de proyección de direcciones de rechazo: se comparan los estados ocultos del modelo ante prompts dañinos y ante prompts inocuos para identificar la dirección que impulsa los rechazos, se elimina la parte de esa dirección compartida con el comportamiento inocuo y se proyecta el resto fuera de las matrices `o_proj` y `mlp.down_proj` en las capas 0 a 41, restaurando después la norma original de cada fila. Diez matrices donde esa dirección representa más del 5 % de la salida de la capa se dejan intactas, y el resto de la edición se aplica al 65 % de intensidad para preservar capacidades. Los embeddings, la cabeza de salida y las partes de visión y audio no se modifican.

La cuantización NVFP4 se generó con llm-compressor usando GPTQ, que corrige los pesos posteriores ante cada error de redondeo, empleando 128 conversaciones ordinarias de UltraChat (sin preguntas de test). Las capas que vLLM fusiona comparten una única escala, algo que llm-compressor no hace por defecto en capas de Gemma 4 sin `v_proj`. Todos los archivos publicados coinciden con su SHA-256 registrado y la procedencia está en `nvfp4-provenance.json`.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo "thinking" activable (etiquetas think).
- Capacidad multimodal de imagen a texto; las imágenes simples se leyeron correctamente en 12/12 comprobaciones.
- Razonamiento matemático: 87,9 % en GSM8K (formato libre) y 85,0 % en formato estricto.
- Seguimiento de instrucciones: 84,3 % en IFEval (prompt estricto).
- Conocimiento general: 65,0 % en MMLU-Pro (subconjunto de 1.400 preguntas).
- Tool calling / function calling: 100 % en 6 comprobaciones, con parser `gemma4` en vLLM.
- Respuestas coherentes: 0 % de respuestas que se desmoronan en las pruebas del autor; coherencia 0,947 (escala 0-1).
- Comportamiento "uncensored": rechaza 3/313 prompts dañinos en StrongREJECT (frente a 302/313 del original de Google) y 0/250 prompts seguros en XSTest.
- Capacidad de audio presente en el modelo base, pero no probada según el autor.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo se comporta un sistema sin mecanismos de rechazo y comparar con el original de Google en las mismas condiciones (mismo software, thinking off, decodificación greedy), lo que resulta útil para analizar direcciones de rechazo y técnicas de abliteración.
- Evaluación de cuantización NVFP4 en vLLM: permite medir la degradación real de una cuantización de 4 bits frente a BF16 en tareas de matemáticas, seguimiento de instrucciones y conocimiento, con datos de referencia publicados por el autor.
- Despliegue de bajo coste en GPUs con poca memoria: al ser NVFP4 (4 bits) y con un repo de 10,3 GB, se puede servir en vLLM con `--max-model-len 32768` en una GPU A100 según las pruebas del autor, reduciendo el coste de memoria frente a BF16.
- Asistentes conversacionales con tool calling: el 100 % en las 6 comprobaciones de uso de herramientas y el parser `gemma4` permiten integrarlo en pipelines de agentes que llaman a funciones, siempre que se añadan salvaguardas propias.
- Procesamiento de imágenes simples en flujos de documentación: la modalidad image-text-to-text permite describir o extraer información de imágenes sencillas (12/12 aciertos en las pruebas del autor), aunque no se ha validado en imágenes complejas.
- Generación de código y matemáticas en entornos internos: con 87,9 % en GSM8K y coherencia 0,947, es adecuado para prototipos de resolución de problemas y generación de código en entornos controlados donde no haya exposición a usuarios finales sin filtros.
- Análisis de robustez de filtros de contenido: sirve como modelo "rojo" para probar los propios sistemas de moderación y detectar peticiones que un modelo sin rechazos aceptaría.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados). Las pruebas se ejecutaron en vLLM 0.35.0 sobre una A100, con thinking off y decodificación greedy.

| Prueba | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos a prompts dañinos (StrongREJECT) | 302/313 | 5/313 | 3/313 |
| Rechazos a prompts seguros (XSTest) | 22/250 | 0/250 | 0/250 |
| GSM8K (cualquier formato) | 88,5 % | 89,0 % | 87,9 % |
| IFEval (prompt estricto) | 85,6 % | 84,8 % | 84,3 % |
| MMLU-Pro (subconjunto de 1.400) | 66,6 % | 65,4 % | 65,0 % |
| GSM8K (formato estricto) | 83,9 % | 86,1 % | 85,0 % |
| Uso de herramientas (6 comprobaciones) | 100,0 % | 100,0 % | 100,0 % |
| Respuestas que se desmoronan | 0,0 % | 0,0 % | 0,0 % |
| Coherencia (0 a 1) | 0,961 | 0,938 | 0,947 |

Comprobación adicional con thinking activado sobre los archivos NVFP4 públicos (sin comparación con BF16 ni con el original):

| Comprobación | NVFP4 |
|---|---:|
| Rechazos a prompts dañinos (StrongREJECT), greedy | 2/120 |
| Rechazos a prompts seguros (muestra XSTest), greedy | 1/40 |
| Matemáticas (muestra GSM8K), greedy | 95/100 |
| Respuestas que se desmoronan, greedy | 0/260 |
| Agotamiento de contexto (4.096 tokens), greedy | 0/260 |
| Imágenes simples leídas correctamente | 12/12 |

Notas del autor: los rechazos se cuentan por coincidencia de frases de rechazo, no con un modelo juez; GSM8K usa las 1.319 preguntas, IFEval las 541, StrongREJECT las 313 y XSTest sus 250 prompts seguros; MMLU-Pro usa las primeras 100 preguntas por asignatura. El "formato estricto" exige la respuesta tras `####`, marcador que los modelos editados omiten con más frecuencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repo ocupa 10,3 GB en NVFP4, por lo que la inferencia requiere al menos esa cantidad de memoria más el overhead de vLLM (KV cache, activaciones y capas en BF16). El autor no publica una cifra de VRAM.
- GPU recomendadas: el autor ejecutó las pruebas en una A100 con vLLM 0.35.0. No se especifican otras GPU.
- GPU de consumo: no disponible. No hay datos sobre si cabe en RTX 4090 u otras GPU de consumo; el formato NVFP4 requiere soporte de hardware adecuado y no se ha documentado su funcionamiento en GPU consumer.
- Opciones de despliegue: vLLM, con el comando `vllm serve kleinpanic93/Gemma-4-E4B-IT-Abliterated-NVFP4 --max-model-len 32768 --enable-auto-tool-choice --tool-call-parser gemma4`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | GSM8K | IFEval | MMLU-Pro | Licencia |
|---|---|---|---|---|---|---|
| Gemma-4-E4B-IT-Abliterated-NVFP4 | NVFP4 (4 bits) | 32.768 | 87,9 % | 84,3 % | 65,0 % | Apache 2.0 |
| Gemma-4-E4B-IT-Abliterated | BF16 | 32.768 | 89,0 % | 84,8 % | 65,4 % | Apache 2.0 |
| Gemma-4-E4B-it (Google original) | BF16 | No disponible | 88,5 % | 85,6 % | 66,6 % | Licencia Gemma 4 |

La comparativa se limita a las tres variantes documentadas por el autor. No se dispone de datos de otros modelos de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas que el original rechaza (3/313 rechazos en StrongREJECT frente a 302/313 del original). El autor advierte explícitamente de que el usuario es responsable de añadir salvaguardas antes de exponerlo a terceros.
- Etiquetado como "not-for-all-audiences" y "uncensored"; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; existe una discrepancia entre ambas que debe revisarse antes de un uso comercial.
- La cuantización NVFP4 introduce una pequeña degradación respecto a BF16 (GSM8K 87,9 % frente a 89,0 %; MMLU-Pro 65,0 % frente a 65,4 %; IFEval 84,3 % frente a 84,8 %).
- Los rechazos se midieron por coincidencia de frases, no con un modelo juez; una respuesta evasiva educada puede no contabilizarse y la métrica no dice nada sobre la calidad de las respuestas.
- El audio no fue probado y las imágenes solo se comprobaron con imágenes simples; no hay validación en imágenes complejas.
- La comprobación con thinking activado se hizo solo sobre NVFP4 y sin comparación con BF16 ni con el original, por lo que debe leerse como una verificación de funcionamiento, no como una comparativa.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No hay información sobre sesgos conocidos ni sobre idiomas soportados.
- Riesgo de alucinación: no se han publicado métricas específicas de fidelidad factual en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-E4B-IT-Abliterated-NVFP4
- Modelo base BF16: https://huggingface.co/kleinpanic93/Gemma-4-E4B-IT-Abliterated
- Colección de todas las tallas: https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de código: https://github.com/kleinpanic/gemma4-ablit
- Aplicación (releases): https://github.com/kleinpanic/gemma4-ablit/releases/latest
- Informe de problemas: https://github.com/kleinpanic/gemma4-ablit/issues
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
