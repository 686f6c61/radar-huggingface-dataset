# cbarkinozer/LFM2.5-8B-A1B-Turkish-SFT

## Resumen

LFM2.5-8B-A1B-Turkish-SFT es un ajuste fino del modelo LiquidAI/LFM2.5-8B-A1B, un transformer de mezcla de expertos (MoE) con 8.467.856.128 parámetros totales y aproximadamente 1.000 millones de parámetros activos por token. Lo desarrolla el usuario cbarkinozer y su objetivo es mejorar el comportamiento en turco de un modelo originalmente orientado a inglés, mediante preentrenamiento continuado en turco y SFT con objetivos de destilación mixta.

El modelo conserva la arquitectura y la plantilla de chat del original, con 22 capas dispersas (32 expertos por capa) más 2 capas densas, y se ha ajustado sobre secuencias de hasta 8.192 tokens, evaluándose con 12.288 tokens de contexto. Los pesos se distribuyen en bfloat16 fusionado, además del adaptador LoRA y dos cuantizaciones GGUF (Q4_K_M y Q8_0). La licencia es la LFM Open License v1.0, la misma del modelo base.

Es relevante ahora porque demuestra una receta de "autodestilación" para transferir capacidad turca desde un modelo menor (LFM3-1.7B) a un MoE mayor, con mejoras medibles en gramática, lectura y matemáticas en turco, a costa de retrocesos en código, seguimiento de instrucciones y tool calling en turco. El autor lo etiqueta explícitamente como una release de investigación con calidad absoluta modesta en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (LFM2-MoE): 22 capas dispersas con 32 expertos cada una, más 2 capas densas |
| Parametros totales | 8.467.856.128 |
| Parametros activos | Aproximadamente 1.000 millones por token |
| Longitud de contexto | Ajustado en secuencias de hasta 8.192 tokens; evaluado con 12.288 tokens; contextos mayores no probados |
| Tipos de cuantizacion | bfloat16 (pesos fusionados), GGUF Q4_K_M y Q8_0; adaptador LoRA incluido |
| Idiomas soportados | Turco (tr) e inglés (en); otros idiomas del modelo original no evaluados |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors (bfloat16 fusionado), GGUF (Q4_K_M, Q8_0) y adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte del checkpoint post-entrenado LiquidAI/LFM2.5-8B-A1B (revisión dd83f5cb), un MoE con 8B de parámetros totales y unos 1B activos por token, distribuidos en 22 capas dispersas de 32 expertos más 2 capas densas. El ajuste se realizó en dos fases: primero un preentrenamiento continuado en turco y después un SFT sobre objetivos de profesores mixtos, ambas fases con LoRA y posterior fusión de los adaptadores en los pesos finales en bfloat16.

La receta de destilación es la innovación principal: las respuestas en turco provienen de un modelo menor (LFM3-1.7B), mientras que las respuestas en inglés las genera el propio modelo base, seleccionando el profesor según el idioma del prompt. El autor documenta que esta mezcla busca preservar el rendimiento en inglés mientras se inyecta capacidad turca. Se mantiene la plantilla de chat original, con el modo de razonamiento activado por defecto y sin interruptor nativo para desactivarlo; en la evaluación, el "thinking off" se simuló insertando etiquetas think vacías tras el prompt de generación. El razonamiento se produce mayoritariamente en inglés, incluso ante preguntas en turco.

## Capacidades

- Generación de texto conversacional en turco e inglés, con mejora medida en gramática turca (TurBLiMP de 65,9% a 73,0%) y lectura en turco (Belebele de 28,9% a 36,8%).
- Razonamiento matemático en turco: problemas de enunciado (41,4% a 51,8%) y matemáticas de nivel escolar (44,8% a 54,8%).
- Generación de código: soportada, pero con un retroceso de 7 puntos en HumanEval respecto al original.
- Seguimiento de instrucciones: soportado, con una caída de 3 a 5 puntos en IFEval.
- Tool calling / function calling: soportado, aunque el tool calling en turco cae 14 puntos respecto al original.
- Modo de razonamiento (thinking) activado por defecto mediante etiquetas think, con razonamiento predominantemente en inglés.
- Capacidades multilingües limitadas a turco e inglés evaluados; el resto de idiomas del modelo base no se ha medido.
- Escritura en turco más natural según una evaluación ciega con IA: mejor en 29 de 40 prompts y menos palabras inventadas (de 9,5 a 2,3 por respuesta).

## Casos de uso

- Generación de contenido en turco: redacción de artículos, correos y textos divulgativos donde la naturalidad de la escritura turca importa; el modelo produce menos palabras inventadas que el original, aunque requiere revisión humana por errores factuales.
- Tutorización de matemáticas escolares en turco: resolución de problemas de enunciado y aritmética de primaria con un presupuesto de salida amplio (hasta 8.192 tokens), aprovechando la mejora de 10 puntos en problemas de enunciado.
- Asistencia conversacional multi-turno en turco: atención al cliente o chatbots internos con contexto de hasta 8.192 tokens, adecuado para hilos moderadamente largos, no para documentos extensos.
- Procesamiento de textos en turco con lectura comprensiva: preguntas sobre pasajes (tipo Belebele) y tareas de comprensión, donde la mejora de 7,9 puntos frente al original aporta valor medible.
- Prototipado de investigación en adaptación lingüística: servir de base para estudiar recetas de destilación cruzada entre modelos de distinto tamaño y para experimentar con SFT multilingüe.
- Generación de código en inglés con soporte de tool calling: integrable en pipelines de desarrollo para autocompletado o llamadas a funciones, aceptando el coste de 7 puntos en HumanEval y prefiriendo el modelo original si el código es crítico.
- Evaluación comparativa de calidad lingüística: uso como referencia en estudios de gramática turca (TurBLiMP) y de escritura natural, con la salvedad de que las diferencias de pocos puntos pueden ser ruido.

## Benchmarks y rendimiento

Los resultados son porcentajes de respuestas correctas (mayor es mejor), con thinking activado salvo indicación. Las columnas de LFM2.5 se midieron con los mismos prompts, sampler y correctores; las de LFM3-1.7B se copian de la ficha de LFM3-1.7B-Turkish-SFT. Una ejecución de entrenamiento por modelo; en la línea LFM3, dos entrenamientos idénticos con semillas distintas difirieron hasta 7 puntos en matemáticas turcas, por lo que diferencias de pocos puntos son ruido.

| Benchmark | LFM3-1.7B (original) | LFM3-1.7B-Turkish-SFT | LFM2.5-8B-A1B (original) | LFM2.5-8B-A1B-Turkish-SFT (este modelo) | Cambio vs original |
|---|---:|---:|---:|---:|---:|
| TurBLiMP gramática, 1.600 pares (likelihood, thinking off) | 71,8% | 85,9% | 65,9% | 73,0% | +7,1 |
| Belebele turco, 900 preguntas (likelihood de letra, thinking off; azar 25%) | 35,2% | 48,7% | 28,9% | 36,8% | +7,9 |
| Problemas matemáticos de enunciado en turco, 152 ítems x 4 semillas | no disponible | no disponible | 41,4% | 51,8% | +10,4 |
| Matemáticas escolares en turco | no disponible | no disponible | 44,8% | 54,8% | +10,0 |
| Belebele inglés | no disponible | no disponible | 58,8% | 67,1% | +8,3 |
| HumanEval | no disponible | no disponible | no disponible | no disponible | -7 |
| IFEval | no disponible | no disponible | no disponible | no disponible | -3 a -5 |
| Tool calling en turco | no disponible | no disponible | no disponible | no disponible | -14 |

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 8,47B parámetros ocupan aproximadamente 17 GB de pesos, por lo que se necesitan unos 20-24 GB de VRAM con caché KV para contexto moderado; en Q8_0 (9,01 GB) basta con unos 12-14 GB; en Q4_K_M (5,16 GB) cabe en unos 8-10 GB.
- GPU recomendadas: A100 40/80 GB o H100 para bfloat16 con contexto largo y batch alto; L40S o RTX 6000 Ada para bfloat16 en una sola GPU; RTX 4090 (24 GB) para bfloat16 justo o Q8_0 con holgura.
- GPU de consumo: sí cabe; Q4_K_M en GPUs de 8-10 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) y Q8_0 en RTX 4080/4090 o equivalentes de 16-24 GB.
- Opciones de despliegue: vLLM 0.30.0 (usado en la evaluación con pesos BF16 fusionados), transformers con soporte LFM2-MoE, llama.cpp con build compatible con LFM2-MoE (commit a274a394 para la conversión y cuantización); Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; el autor solo advierte que con thinking activado las matemáticas en turco requieren un presupuesto de salida amplio (8.192 tokens no siempre bastaron).
- Muestreo de referencia: temperatura 0,1, top_k 50 y repetition penalty 1,1 para texto general; temperatura 1,0, top_p 0,95 y top_k 20 para matemáticas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Turkish-SFT (este modelo) | 8,47B totales, ~1B activos (MoE) | 8.192 tokens de ajuste; evaluado a 12.288 | TurBLiMP 73,0%; Belebele tr 36,8%; matemáticas tr 51,8%/54,8% | LFM Open License v1.0 | Hugging Face, safetensors y GGUF |
| LiquidAI/LFM2.5-8B-A1B (original) | 8,47B totales, ~1B activos (MoE) | mismo esquema | TurBLiMP 65,9%; Belebele tr 28,9%; matemáticas tr 41,4%/44,8% | LFM Open License v1.0 | Hugging Face |
| cbarkinozer/LFM3-1.7B-Turkish-SFT | 1,7B | no disponible | TurBLiMP 85,9%; Belebele tr 48,7% | no disponible | Hugging Face |

El modelo menor LFM3-1.7B-Turkish-SFT supera a este en los benchmarks turcos de gramática y lectura, lo que refleja que la receta de destilación parte de él como profesor; este modelo, en cambio, ofrece mayor capacidad bruta y mejor inglés (Belebele en inglés 67,1%). No se dispone de comparaciones con otros MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Release de investigación con calidad absoluta modesta en turco: el modelo sigue inventando palabras y cometiendo errores factuales en escritura libre en turco.
- Retrocesos medidos frente al original: HumanEval -7 puntos, IFEval -3 a -5 puntos y tool calling en turco -14 puntos; no es recomendable para código o agentes con funciones en turco sin validación.
- Riesgo de alucinación: el autor documenta errores factuales en escritura libre; conviene verificación humana en producción.
- Contexto limitado: ajustado a 8.192 tokens y evaluado a 12.288; no se probaron contextos mayores, por lo que su comportamiento más allá no está garantizado.
- Idiomas: solo se evaluaron turco e inglés; el resto de idiomas del modelo base no se midió y pueden haber degradado.
- Modo de razonamiento sin interruptor nativo: desactivarlo requiere insertar etiquetas think vacías en el prompt, y el razonamiento se produce mayoritariamente en inglés aunque la pregunta sea en turco.
- Ruido estadístico: una sola ejecución de entrenamiento por modelo; diferencias de pocos puntos no son significativas (hasta 7 puntos entre semillas en matemáticas turcas).
- GGUF solo verificados con una generación corta cada uno; Q4_K_M mostró más repeticiones que Q8_0, por lo que se recomienda Q8_0 si hay memoria.
- Licencia LFM Open License v1.0: revisar sus términos antes de uso comercial, ya que no es una licencia permisiva estándar (MIT/Apache).
- Requiere versiones recientes de transformers o llama.cpp con soporte LFM2-MoE; versiones antiguas no cargarán el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbarkinozer/LFM2.5-8B-A1B-Turkish-SFT
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Dataset de SFT: https://huggingface.co/datasets/cbarkinozer/LFM2.5-8B-A1B-Turkish-SFT-Dataset
- Modelo profesor LFM3-1.7B-Turkish-SFT: https://huggingface.co/cbarkinozer/LFM3-1.7B-Turkish-SFT
- Licencia LFM Open License v1.0: incluida en el repositorio (archivo LICENSE)
