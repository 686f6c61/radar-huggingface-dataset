# litert-community/Olmo-3-7B-Think

## Resumen

Olmo-3-7B-Think es un modelo de razonamiento de 7.298 millones de parametros desarrollado por el Allen Institute for AI (Ai2), publicado como parte de la familia Olmo 3. Se trata de un transformer denso de 32 capas entrenado con un flujo completamente abierto: preentrenamiento sobre Dolma 3, postentrenamiento sobre Dolci y una secuencia final de SFT, DPO y RLVR. Su rasgo distintivo es que siempre razona: la plantilla de chat abre una etiqueta think antes de la respuesta y el modelo cierra el bloque de pensamiento antes de emitir el texto visible, sin posibilidad de desactivar ese modo.

Esta ficha concreta corresponde a la conversion comunitaria de litert-community al formato LiteRT-LM (`.litertlm`), pensada para ejecucion en dispositivo (on-device) y en el borde mediante el runtime LiteRT-LM de Google. Se ofrecen tres ficheros: int8, int4 y una variante int4 con cache KV de 2.048 tokens para telefonos de 12 GB. La conversion recorta el contexto original de 65.536 posiciones a 4.096 (o 2.048 en la variante movil), lo que la convierte en una opcion interesante para prototipos de razonamiento local en Mac, Android de gama alta y entornos sin GPU dedicada, aunque con perdidas medibles frente al modelo bf16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (32 capas: 24 con sliding-window attention de 4.096 y 8 con atencion completa cada cuatro capas) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en estos ficheros (65.536 en el modelo original); 2.048 en la variante `int4_c2048` |
| Tipos de cuantizacion | int8 dinamico por capa lineal + embedding int8; int4 blockwise-32 (OCTAV) + embedding int8; activaciones en float (fp16 por defecto en GPU) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con 32 capas, hidden size 4.096, intermediate size 11.008, 32 cabezas de atencion y 32 cabezas KV de dimension 128 (multi-head attention sin agrupacion). Usa QK-norm sobre toda la anchura de la proyeccion, bloque post-norm, RoPE con theta 500.000 y extension YaRN (factor 8 sobre 8.192 posiciones originales) aplicada en las capas de atencion completa. El vocabulario tiene 100.278 tokens con embeddings no atados. El entrenamiento se realizo sobre Dolma 3 (preentrenamiento) y Dolci (postentrenamiento), con una cadena final de SFT, DPO y RLVR que produce este checkpoint de razonamiento; la fecha de corte de datos es diciembre de 2024 y el trabajo se describe en el paper de Olmo 3 (arXiv 2512.13961).

La conversion a LiteRT-LM mantiene en todas las capas una cache KV de longitud completa de 4.096 posiciones, igual a la ventana deslizante, de modo que las capas sliding-window ven todos los tokens anteriores para conversaciones de hasta 4.096 tokens, replicando el comportamiento del modelo original en ese rango. Los ficheros int4 aplican cuantizacion blockwise-32 (OCTAV) con escalas de bloque con suelo en 2^-14, mientras que el fichero int8 usa cuantizacion dinamica por capa lineal. La conversion se hizo con litert-torch 0.9.4 y se probo con litert-lm 0.18.0.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento obligatorio: el modelo abre y cierra etiquetas think antes de la respuesta, y el runtime devuelve el razonamiento por separado (canal `thought`).
- Razonamiento matematico y de sentido comun de varios pasos, con cadenas de pensamiento largas (media de ~1.600 tokens de respuesta en GSM8K con presupuesto de 2.048).
- Generacion de codigo y resolucion de problemas algorítmicos, segun los resultados de HumanEval+ y LiveCodeBench reportados por Ai2 para el modelo base.
- Seguimiento de instrucciones (IFEval) y tareas de conocimiento general (MMLU, GPQA, BBH).
- Ejecucion local en dispositivo mediante LiteRT-LM, con soporte de GPU y CPU en macOS y Android.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles en la informacion disponible.

## Casos de uso

- Asistente de razonamiento en macOS: el fichero int4 sobre GPU de un Mac Studio M4 Max decodifica a 34,8 tok/s, suficiente para un asistente interactivo local que resuelve problemas matematicos o de logica sin conexion.
- Aplicacion movil de resolucion de problemas en Android de gama alta: la variante `int4_c2048` arranca el motor GPU en un Galaxy S26 de 12 GB y decodifica a 7,0 tok/s, adecuada para consultas puntuales de matematicas o programacion en el dispositivo.
- Prototipado offline de cadenas de razonamiento: util para investigar el comportamiento de modelos que siempre piensan en un entorno controlado y reproducible, con el canal de pensamiento separado del texto visible.
- Evaluacion comparativa de cuantizacion: los tres ficheros permiten medir el impacto de int8 frente a int4 (81 frente a 80 en GSM8K con presupuesto de 2.048, frente a 84 del bf16) en el mismo runtime.
- Generacion de codigo asistida en local: el modelo base obtiene 89,9 en HumanEval+ y 75,2 en LiveCodeBench v3, por lo que el fichero int8 sobre GPU de escritorio puede usarse para autocompletado y explicacion de codigo en entornos sin acceso a la nube.
- Educacion y tutoria paso a paso: el razonamiento expuesto (canal `thought`) permite mostrar al estudiante el desarrollo de la solucion antes de la respuesta final, algo aprovechable en aplicaciones didacticas.
- Validacion de pipelines de despliegue en el borde: util para equipos que quieran verificar la integracion de LiteRT-LM en Android o macOS antes de adoptar modelos mayores o con contexto mas largo.

## Benchmarks y rendimiento

Resultados reportados por Ai2 para el modelo base Olmo-3-7B-Think (con sus ajustes de evaluacion):

| Benchmark | Resultado |
|---|---|
| MATH | 95,1 |
| AIME 2024 | 71,6 |
| AIME 2025 | 64,6 |
| BBH | 86,6 |
| HumanEval+ | 89,9 |
| LiveCodeBench v3 | 75,2 |
| IFEval | 88,2 |
| MMLU | 77,8 |
| GPQA | 46,2 |

Rendimiento medido en los ficheros LiteRT-LM (GSM8K, presupuesto de salida de 2.048 tokens, respuestas puntuadas tras cerrar el bloque think):

| Modelo | GSM8K |
|---|---|
| bf16 en transformers | 84 |
| int8 `.litertlm` (GPU Mac) | 81 |
| int4 `.litertlm` (GPU Mac) | 80 |

Tiempos para prefill de 1.024 tokens mas 256 tokens decodificados con contexto 2.048:

| Configuracion | Mac M4 Max | Galaxy S26 | Pixel 8a |
|---|---|---|---|
| int4 GPU | 8,59 s | El motor GPU no compila | No ejecutado |
| int4 con cache 2.048, GPU | 6,58 s | 41,32 s | No ejecutado |
| int8 GPU | 9,64 s | No ejecutado | No ejecutado |
| int8 CPU | 46,04 s | No ejecutado | No ejecutado |
| int4 CPU | 51,97 s | No ejecutado | No ejecutado |

En el Mac, el fichero int4 es mas rapido en GPU (34,8 frente a 30,4 tok/s de decodificacion) y el int8 en CPU (prefill de 131 frente a 64 tok/s). La variante con cache de 2.048 alcanza 46,6 tok/s de decodificacion en GPU del Mac.

## Requisitos de hardware

- VRAM estimada: el fichero int8 ocupa 7,43 GB y el int4 4,31 GB; con activaciones en fp16 y cache KV de 4.096 posiciones, el int4 cabe en torno a 5-6 GB de memoria y el int8 en torno a 8-9 GB.
- GPU recomendadas: cualquier GPU Apple Silicon con al menos 16 GB unificados (probado en Mac Studio M4 Max); en Android, telefonos de 12 GB como el Galaxy S26 con la variante de cache 2.048.
- Cabe en GPU de consumo: si, el int4 en tarjetas con 8 GB o mas; el int8 requiere 12 GB o mas.
- Opciones de despliegue: exclusivamente el runtime LiteRT-LM (CLI y libreria `litert-lm`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para estos ficheros.
- Latencia y throughput: 34,8 tok/s (int4, GPU Mac), 30,4 tok/s (int8, GPU Mac), 46,6 tok/s (int4 con cache 2.048, GPU Mac) y 7,0 tok/s en Galaxy S26 con la variante de cache 2.048. En CPU del Mac los tiempos son 4-6 veces mayores. No se probo en iOS ni en Pixel 8a; en el Galaxy S26 los ficheros con cache de 4.096 no consiguen compilar el motor GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Olmo-3-7B-Think (LiteRT-LM, esta ficha) | 7,30 B | 4.096 (2.048 en variante movil) | Apache 2.0 | `.litertlm`, solo runtime LiteRT-LM |
| allenai/Olmo-3-7B-Think (original) | 7,30 B | 65.536 | Apache 2.0 | safetensors, transformers y ecosistema estandar |
| Modelos de razonamiento de ~7-8 B de otras familias | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificados en la informacion disponible; la diferencia principal frente al modelo original es el recorte de contexto (4.096 frente a 65.536) y la perdida de 3-4 puntos en GSM8K a cambio de ejecucion en dispositivo.

## Limitaciones y advertencias

- El modo de razonamiento no se puede desactivar: las opciones `--thinking false` y `--thinking-budget 0` del CLI producen la misma salida byte a byte, y un presupuesto positivo cierra el canal pero el modelo sigue razonando en el texto visible.
- Las respuestas son largas: en GSM8K la media fue de unos 1.600 tokens y un tercio de las respuestas del modelo bf16 agotaron el presupuesto de 2.048 tokens, frente a los 32.768 recomendados por Ai2; con el contexto de 4.096 de estos ficheros, prompt, pensamiento y respuesta comparten ese limite.
- El contexto se reduce de 65.536 a 4.096 posiciones (2.048 en la variante movil), lo que limita conversaciones largas y documentos extensos.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La cuantizacion int4 introduce una perdida medible (80 frente a 84 en GSM8K) y el prefill en CPU del int4 es mas lento que el del int8 (64 frente a 131 tok/s).
- En el Galaxy S26 probado, los ficheros con cache de 4.096 no consiguen construir el motor GPU; solo funciona la variante de 2.048 tokens.
- No se ha medido en iOS ni en Pixel 8a, y el grafo decodificador de cada fichero es unico, sin variantes adicionales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y esta conversion no incluyen garantias de exactitud; el riesgo de alucinacion en tareas de conocimiento (GPQA 46,2) es relevante para produccion.
- El modelo esta limitado al runtime LiteRT-LM, lo que restringe la portabilidad frente a formatos como GGUF o safetensors.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/litert-community/Olmo-3-7B-Think
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Think
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Script de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Paper de Olmo 3: https://arxiv.org/abs/2512.13961
