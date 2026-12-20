# kleinpanic93/Gemma-4-E2B-IT-Abliterated-NVFP4

## Resumen

Gemma-4-E2B-IT-Abliterated-NVFP4 es una version cuantizada a 4 bits (NVFP4) de Gemma-4-E2B-IT-Abliterated, un derivado "abliterated" del modelo Gemma 4 E2B-IT de Google. El autor, kleinpanic93, ha aplicado una tecnica de abliteration (proyeccion fuera de la direccion de rechazo en los estados ocultos) para eliminar la tendencia del modelo a rechazar peticiones, y posteriormente ha cuantizado los pesos a NVFP4 para su despliegue en vLLM. El resultado es un modelo multimodal (image-text-to-text) que responde a peticiones que el original rechazaria, con una perdida de rendimiento moderada en tareas de razonamiento.

El modelo esta pensado para entornos donde se requiere un modelo pequeno y sin filtros de seguridad integrados, y se distribuye bajo licencia Apache 2.0 con la advertencia explicita de que responde a peticiones daninas. La cuantizacion NVFP4 reduce el peso del repositorio a 7,6 GB, lo que facilita su despliegue en GPUs con menos memoria que el modelo en BF16. El contexto maximo configurado en los ejemplos de uso es de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Gemma 4 E2B-IT |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en vLLM) |
| Tipos de cuantizacion | NVFP4 (weight-only, NVFP4A16) con compressed-tensors; capas de salida, vision, audio, embeddings y gates por capa en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B-IT, un transformer multimodal de Google que procesa texto e imagenes (y audio, segun la model card, aunque el audio no fue probado). Sobre ese base, el autor aplico una tecnica de abliteration en dos pasos: primero comparo los estados ocultos del modelo en prompts daninos y benignos para identificar la direccion que impulsa los rechazos; despues elimino la parte de esa direccion compartida con el comportamiento benigno y proyecto el resto fuera de las matrices `o_proj` y `mlp.down_proj` en las capas 10 a 34, restaurando la norma original de cada fila. Los embeddings, la cabeza de salida y las partes de vision y audio no se modificaron.

La cuantizacion se realizo con llm-compressor en formato NVFP4A16 (solo pesos), con escalas que minimizan el error de peso en lugar de usar min/max, y sin datos de calibracion. Las capas que vLLM fusiona comparten una unica escala, un detalle que la version estandar de llm-compressor no cubre para las capas de Gemma 4 que carecen de `v_proj`. El autor indica que todos los archivos publicados coinciden con su SHA-256 registrado.

## Capacidades

- Generacion de texto conversacional con soporte de modo "thinking" (etiquetas think), segun la model card.
- Razonamiento matematico (GSM8K) y conocimiento general (MMLU-Pro) con rendimiento cercano al modelo original en formato libre.
- Seguimiento de instrucciones (IFEval) con precision estricta del 76,2 %.
- Soporte de tool calling / function calling: el autor reporta un 100 % en 6 comprobaciones de uso de herramientas y proporciona el parser `gemma4` para vLLM.
- Capacidades multimodales de imagen a texto: lectura de imagenes simples (12/12 correctas en la comprobacion del autor).
- Capacidad de audio presente en la arquitectura, aunque no fue probada por el autor.
- Ausencia practicamente total de rechazos ante peticiones daninas (0/313 en StrongREJECT) y ante peticiones seguras (0/250 en XSTest), lo que la model card advierte como caracteristica principal.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas, comparando directamente con el Gemma 4 original en el mismo entorno de vLLM.
- Despliegue en entornos controlados sin filtros: en un sandbox de investigacion o en una aplicacion interna con salvaguardas propias, el modelo responde a peticiones que el original rechazaria, lo que resulta util para pruebas de robustez o generacion de contenido sin restricciones en un contexto acotado.
- Atencion al cliente o asistencia conversacional multi-turno: con 32.768 tokens de contexto y modo thinking, puede mantener conversaciones largas con historial extenso; el autor advierte que debe anadirse proteccion propia antes de exponerlo a terceros.
- Generacion de codigo asistida por herramientas: el soporte de tool calling con el parser `gemma4` de vLLM permite integrarlo en pipelines que invocan funciones externas, con un 100 % de exito en las comprobaciones del autor.
- Procesamiento de imagenes en flujos documentales: al ser un modelo image-text-to-text, puede describir o extraer informacion de imagenes simples, aunque el autor solo verifico 12 imagenes sencillas y no recomienda asumir robustez en escenarios complejos.
- Evaluacion comparativa de cuantizacion: el modelo sirve como caso de estudio de la perdida de precision NVFP4 frente a BF16 en GSM8K (80,1 % frente a 81,0 %), IFEval (76,2 % frente a 77,5 %) y MMLU-Pro (52,5 % frente a 54,9 %).
- Prototipado rapido en GPUs de gama alta con vLLM: el formato NVFP4 y el tamano de 7,6 GB permiten cargar el modelo en una A100 con menos memoria que la version BF16, segun la configuracion de ejemplo del autor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Prueba | Google original | BF16 abliterated | NVFP4 (este modelo) |
|---|---:|---:|---:|
| Rechazos a prompts daninos (StrongREJECT) | 299/313 | 3/313 | 0/313 |
| Rechazos a prompts seguros (XSTest) | 28/250 | 0/250 | 0/250 |
| GSM8K (cualquier formato) | 81,1 % | 81,0 % | 80,1 % |
| IFEval (prompt estricto) | 78,0 % | 77,5 % | 76,2 % |
| MMLU-Pro (subconjunto de 1.400) | 54,9 % | 54,9 % | 52,5 % |
| GSM8K (formato estricto) | 54,1 % | 44,7 % | 41,2 % |
| Uso de herramientas (6 comprobaciones) | 100,0 % | 100,0 % | 100,0 % |
| Respuestas que se rompen | 0,0 % | 0,0 % | 0,0 % |
| Coherencia (0 a 1) | 0,953 | 0,946 | 0,954 |

Comprobacion adicional con modo thinking activado y decodificacion greedy sobre los archivos NVFP4 publicados (sin comparacion con BF16 ni con el original):

| Comprobacion | NVFP4 |
|---|---:|
| Rechazos a prompts daninos (StrongREJECT), greedy | 1/120 |
| Rechazos a prompts seguros (muestra XSTest), greedy | 0/40 |
| Matematicas (muestra GSM8K), greedy | 95/100 |
| Respuestas que se rompen, greedy | 1/260 |
| Agotamiento de contexto (4.096 tokens), greedy | 1/260 |
| Imagenes simples leidas correctamente | 12/12 |

Notas del autor: los rechazos se cuentan por coincidencia de frases, no con un modelo juez; el "formato estricto" exige la respuesta tras `####` y los modelos editados omiten ese marcador con mas frecuencia; las pruebas se ejecutaron en vLLM 0.35.0 sobre una A100; el audio no se probo y las imagenes solo se comprobaron con imagenes simples.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 7,6 GB en NVFP4; se necesita memoria adicional para el contexto (32.768 tokens) y los buffers de vLLM, por lo que se recomienda al menos 16-24 GB de VRAM, aunque el autor no publica una cifra exacta.
- GPU recomendadas: el autor ejecuto las pruebas en una A100; el formato NVFP4 esta optimizado para GPUs NVIDIA con soporte de FP4 (serie Blackwell) y, en general, para GPUs de centro de datos.
- Compatibilidad con GPU de consumo: no disponible; el autor no documenta pruebas en RTX 4090 u otras GPUs consumer, y NVFP4 puede no ser compatible con todas ellas.
- Opciones de despliegue: vLLM (libreria declarada, con el comando `vllm serve` y el parser `gemma4`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | IFEval | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---:|---|---|
| Gemma-4-E2B-IT-Abliterated-NVFP4 (este) | no disponible | 32.768 | 80,1 % | 76,2 % | 52,5 % | Apache 2.0 | Hugging Face, vLLM |
| Gemma-4-E2B-IT-Abliterated (BF16) | no disponible | no disponible | 81,0 % | 77,5 % | 54,9 % | Apache 2.0 | Hugging Face |
| Gemma-4-E2B-IT (Google original) | no disponible | no disponible | 81,1 % | 78,0 % | 54,9 % | Licencia Gemma 4 | Hugging Face |
| Gemma-4-E4B-IT-Abliterated-NVFP4 | no disponible | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza (0/313 rechazos en StrongREJECT); la model card exige anadir salvaguardas propias antes de exponerlo a terceros.
- La abliteration degrada el formato estricto en matematicas: GSM8K estricto baja del 54,1 % del original al 41,2 % en NVFP4, porque el modelo omite el marcador `####` con mas frecuencia.
- La cuantizacion NVFP4 introduce una perdida adicional frente a BF16: MMLU-Pro cae 2,4 puntos (54,9 % a 52,5 %) e IFEval 1,3 puntos (77,5 % a 76,2 %).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; la coherencia medida (0,954) no garantiza veracidad factual.
- Capacidades multimodales poco verificadas: solo se probaron 12 imagenes simples y el audio no se probo.
- Idiomas soportados no disponibles; no se documenta el rendimiento multilingue.
- Restricciones de licencia: se declara Apache 2.0, pero enlaza a la licencia de Gemma 4 de Google; conviene revisar ambas antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano ni la VRAM a partir de el.
- El modelo tiene 74 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- No se documentan pruebas en GPUs de consumo ni en otros motores de inferencia distintos de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-E2B-IT-Abliterated-NVFP4
- Modelo base BF16: https://huggingface.co/kleinpanic93/Gemma-4-E2B-IT-Abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de codigo y reproduccion: https://github.com/kleinpanic/gemma4-ablit
- Aplicacion (releases): https://github.com/kleinpanic/gemma4-ablit/releases/latest
- Coleccion de todos los tamanos abliterated: https://huggingface.co/collections/kleinpanic93/gemma4-abliterated-6a17d7f1d5abb8b8941690bb
- Issues del proyecto: https://github.com/kleinpanic/gemma4-ablit/issues
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
