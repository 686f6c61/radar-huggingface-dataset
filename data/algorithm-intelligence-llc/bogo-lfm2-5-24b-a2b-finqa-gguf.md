# algorithm-intelligence-llc/BOGO-LFM2.5-24B-A2B-FinQA-GGUF

## Resumen

BOGO-LFM2.5-24B-A2B-FinQA-GGUF es la distribucion en formato GGUF (cuantizacion Q8_0) del modelo BOGO-LFM2.5-24B-A2B-FinQA, desarrollado por Algorithm Intelligence LLC. Se trata de un ajuste fino completo (full fine-tune) del modelo base LiquidAI/LFM2.5-24B-A2B de Liquid AI, orientado a la tarea FinQA: responder preguntas sobre informes financieros de empresas mediante la generacion de un programa corto ejecutable en lugar de texto libre.

El modelo tiene 24.000 millones de parametros totales con 2.000 millones activos por token (arquitectura MoE), y su valor principal es demostrar que BOGO, el optimizador de memoria eficiente de Algorithm Intelligence, permite ajustar todos los pesos de un modelo de 24B en una unica NVIDIA A100 de 80 GB sin adaptadores ni capas congeladas, algo que AdamW no consigue ni con estado de optimizador en 8 bits.

La peculiaridad tecnica de este artefacto es que las matrices de pesos resultantes del ajuste ya son de 8 bits, por lo que el GGUF Q8_0 almacena los pesos exactamente tal como se entrenaron: no es una cuantizacion posterior a partir de un modelo de 16 bits, y cada tensor decodifica bit a bit a los pesos del modelo original publicado en safetensors. Este archivo reduce el peso de 47,9 GB (BF16) a 26,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion, convolucion corta y mezcla de expertos (MoE); 40 capas, 38 de ellas MoE con 64 expertos por capa |
| Parametros totales | 23.971.587.712 (24B) |
| Parametros activos | 2B por token |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | Q8_0 (pesos principales), BF16 (embeddings y algunas proyecciones del primer MoE), FP32 (routers, kernels de convolucion corta, sesgos de expertos y normalizacion) |
| Idiomas soportados | en |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (`BOGO-LFM2.5-24B-A2B-FinQA-Q8_0.gguf`, 26,1 GB; el original en safetensors BF16 ocupa 47,9 GB) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-24B-A2B es un transformer hibrido que combina capas de atencion, capas de convolucion corta y 38 capas de mezcla de expertos con 64 expertos cada una; en total 40 capas y 23.971.587.712 parametros, de los que solo 2B se activan por token. El ajuste fino consistio en una epoca completa sobre el split de entrenamiento de FinQA (6.251 preguntas, 6,95 millones de tokens), entrenado con BOGO en una unica A100 de 80 GB a 6.052 tokens por segundo (19,1 minutos por epoca; 10,4 minutos en una RTX PRO 6000).

La innovacion relevante no esta en la arquitectura sino en el procedimiento de entrenamiento y empaquetado: BOGO permite actualizar todos los parametros sin congelar nada y sin adaptadores, con matrices de peso mantenidas en 8 bits durante el ajuste. El GGUF contiene 428 tensores (218 en Q8_0, embeddings compartidos con la capa de salida en BF16, y routers, kernels, sesgos y normalizaciones en FP32) verificados tensor a tensor contra el modelo publicado. El comportamiento aprendido es notable: el modelo base razona antes de responder (unos 3.080 tokens por respuesta en FinQA), mientras que este ajuste responde de inmediato con el programa (15 tokens por respuesta).

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base LFM2.5-24B-A2B.
- Respuesta a preguntas sobre documentos financieros (FinQA) devolviendo un programa corto ejecutable, sin cadena de razonamiento previa en ese tipo de consulta.
- Modo conversacional con la plantilla de chat del modelo base; en preguntas distintas de FinQA el modelo sigue razonando primero.
- Ejecucion compatible con llama.cpp (llama-server) mediante `--jinja` y endpoint de chat con formato de mensajes.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documentan en la informacion disponible capacidades de tool calling, vision, audio ni agentes multi-paso.

## Casos de uso

- Extraccion de metricas financieras de informes: el modelo recibe el texto del filing, la tabla en formato fila-por-linea con celdas separadas por ` | ` y la pregunta, y devuelve un programa que se ejecuta contra la tabla para obtener el valor. Es su tarea de entrenamiento y la que evalua FinQA.
- Automatizacion de analisis de estados financieros: integrado en un pipeline que convierte tablas de PDF a texto y ejecuta los programas generados para calcular ratios (ROI, margenes, variaciones interanuales) sin postprocesado manual.
- Validacion de calculos en auditoria: al generar codigo ejecutable en lugar de cifras en texto libre, el resultado es verificable y reproducible, lo que reduce el riesgo de alucinacion numerica.
- Backend de bajo coste en llama.cpp: con 26,1 GB en Q8_0 y solo 2B activos por token, se puede servir en una A100 80 GB con 16K de contexto para cargas de preguntas y respuestas sobre documentos financieros.
- Base para experimentos de ajuste fino con memoria restringida: el caso demuestra que una A100 80 GB basta para full fine-tune de 24B, replicable para otras tareas de dominio con datasets pequenos.
- Servicio de chat general en ingles: fuera de FinQA mantiene el razonamiento del modelo base, por lo que puede atender consultas abiertas, aunque su especializacion y su licencia deben evaluarse antes de llevarlo a produccion.

## Benchmarks y rendimiento

| FinQA test (1.147 preguntas) | Modelo base | Modelo original (safetensors) | Este archivo (GGUF) |
|---|---|---|---|
| Motor | vLLM 0.28.0, BF16 | vLLM 0.28.0, BF16 | llama.cpp, Q8_0 |
| Precision | 68,4% tras razonamiento | 75,0% (860 aciertos) | 74,4% (853 aciertos) |
| Tokens por respuesta | aprox. 3.080 | 15 | 15 |
| Respuestas que no son un programa ejecutable | 58 (34 sin programa) | 0 | 0 |

La evaluacion es por precision de ejecucion con decodificacion greedy y los mismos prompts token a token en ambos motores. En 1.124 de las 1.147 preguntas ambos motores coinciden en el veredicto y en 1.067 escriben el mismo programa; llama.cpp acierta 8 que vLLM falla y falla 15 que vLLM acierta. En logits sobre 5 preguntas con sus respuestas correctas (5.739 posiciones), llama.cpp y transformers eligen el mismo token mas probable en el 93,0% de las posiciones (93,7% para la conversion BF16 propia de llama.cpp); la perdida media de las respuestas correctas es 0,115 frente a 0,108 y 0,110 respectivamente.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 26,1 GB, por lo que se necesita aproximadamente 27-32 GB de VRAM incluyendo cache KV segun la longitud de contexto (las pruebas del autor se hicieron en una A100 80 GB con `-ngl 99 -c 16384`).
- GPU recomendadas: NVIDIA A100 80 GB (entorno de referencia del autor). Una RTX 4090 (24 GB) queda justo por debajo del tamano del archivo y no permite cargarlo completo en VRAM sin particionar capas a CPU; tarjetas de 32 GB o mas (por ejemplo A6000 Ada, H100 o RTX PRO 6000) son opciones razonables.
- En GPU de consumo: no cabe completo en una RTX 4090 de 24 GB; seria necesario descargar capas a RAM con llama.cpp, con la perdida de rendimiento correspondiente.
- Opciones de despliegue: llama.cpp (`llama-server -m ... -ngl 99 -c 16384 --jinja --reasoning-format none`, probado con el commit 6db905fd7330a1684474c418282effaf8f418a6a del 24 de diciembre de 2026). Para vLLM y transformers se indica usar el modelo original en safetensors.
- Latencia y throughput: no disponibles para inferencia en la informacion proporcionada; durante el entrenamiento se registraron 6.052 tokens por segundo en una A100 80 GB y 10,4 minutos por epoca en una RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FinQA (precision) | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Este archivo (BOGO-LFM2.5-24B-A2B-FinQA-GGUF) | 24B totales / 2B activos | no disponible | 74,4% | lfm1.0 | GGUF Q8_0 |
| BOGO-LFM2.5-24B-A2B-FinQA (original) | 24B totales / 2B activos | no disponible | 75,0% | lfm1.0 | safetensors BF16 |
| LiquidAI/LFM2.5-24B-A2B (base) | 24B totales / 2B activos | no disponible | 68,4% | LFM Open License v1.0 | safetensors |

No se dispone de datos de otros modelos ajustados a FinQA en la informacion proporcionada.

## Limitaciones y advertencias

- Solo idioma ingles; no se ha documentado rendimiento en castellano ni en otros idiomas.
- Especializacion evidente en FinQA: fuera de ese formato de prompt (texto antes de la tabla, tabla con celdas separadas por ` | `, texto posterior, pregunta y forma de la respuesta) el comportamiento vuelve al del modelo base y puede no producir el formato esperado.
- El prompt debe reproducir literalmente el ultimo parrafo de formato; desviarse de el degrada la salida.
- La plantilla de chat del modelo base abre cada respuesta con su etiqueta de razonamiento; el ajuste escribe el programa directamente tras esa etiqueta, por lo que hay que servir el modelo sin parser de razonamiento (`--reasoning-format none`) para no clasificar el programa como razonamiento.
- Riesgo de alucinacion en los valores y calculos: la mitigacion es que la respuesta es un programa ejecutable, pero el programa puede ser incorrecto; hay que ejecutarlo y validar el resultado.
- Diferencia con el modelo original: 7 preguntas menos de acierto (853 frente a 860) por la aritmetica del motor (llama.cpp redondea activaciones a 8 bits antes de multiplicar), no por los pesos.
- La licencia LFM Open License v1.0 debe revisarse con detalle antes de uso comercial; los metadatos del Hub la marcan como `other` y no consta autorizacion explicita de uso comercial en la informacion disponible.
- El modelo tiene escasas descargas y ninguna marca de likes en el momento de la consulta; no hay evidencia de uso en produccion.
- El archivo no ha sido recuantizado: si se necesita menor tamano (por ejemplo Q4), habra que cuantizar desde el modelo original, con la perdida correspondiente.

## Enlaces

- Hugging Face (este archivo GGUF): https://huggingface.co/algorithm-intelligence-llc/BOGO-LFM2.5-24B-A2B-FinQA-GGUF
- Modelo original en safetensors: https://huggingface.co/algorithm-intelligence-llc/BOGO-LFM2.5-24B-A2B-FinQA
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Dataset FinQA: https://github.com/czyssrs/FinQA
- Commit de llama.cpp usado en las pruebas: https://github.com/ggml-org/llama.cpp/commit/6db905fd7330a1684474c418282effaf8f418a6a
