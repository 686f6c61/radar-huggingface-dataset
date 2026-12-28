# litert-community/Spark-X2.5-1.7B

## Resumen
Spark-X2.5-1.7B es un modelo de generacion de texto de 1.710 millones de parametros, denso y de tipo decoder-only, desarrollado por SparkLLM Team (iFLYTEK) y publicado en agosto de 2026 bajo licencia Apache-2.0. La version analizada aqui es la conversion realizada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo, con el runtime LiteRT-LM de Google AI Edge, pensada para telefonos moviles y portatiles sin necesidad de un servidor en la nube.

El modelo incorpora un modo de razonamiento nativo: resuelve el problema dentro de etiquetas think antes de emitir la respuesta final, y los bundles LiteRT-LM declaran un canal `thought` en los metadatos para que el runtime separe el razonamiento del texto de salida y respete un presupuesto de tokens de pensamiento. El modelo original soporta un contexto nativo de 1M tokens, aunque el empaquetado en LiteRT-LM limita ese aspecto a lo soportado por el runtime y la memoria del dispositivo.

Su relevancia practica radica en que combina un tamano muy pequeno (1,26 GB en int4 y 1,84 GB en int8) con calidad de razonamiento util (paridad con bf16 en GSM8K en la version int8, segun el autor) y velocidades de decodificacion superiores a 100 tokens/s en un Mac Studio M4 Max y de 15 a 38 tokens/s en un Samsung Galaxy S26. El repositorio acumula 1.082 descargas y 2 likes desde su creacion el 6 de septiembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (28 capas, oculto 2048, 8 cabezas query y 2 KV de 256 dimensiones) |
| Parametros totales | 1.710 millones (1,71B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens nativos en el modelo original; contexto efectivo no disponible en los bundles LiteRT-LM |
| Tipos de cuantizacion | int8 (dynamic en lineales y embedding) e int4 (blockwise-32 con OCTAV en lineales, embedding int8 externalizado) |
| Idiomas soportados | No disponible (la model card no detalla idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM); int8: 1836 MB; int4: 1264 MB |

Layout de atencion: tres capas de atencion de ventana deslizante (512) por cada capa de atencion completa. Vocabulario de 131.072 entradas con pesos atados (tied vocab).

## Arquitectura y entrenamiento
El modelo es un decoder denso con MLP con compuerta y funcion exact-GELU, y gates sigmoid por cabeza en la salida de la atencion. La combinacion de atencion de ventana deslizante con atencion completa en proporcion 3:1 busca reducir el coste de prefill a la vez que mantener capacidad de recuperacion de largo alcance; el modelo original declara un contexto nativo de 1M tokens.

No se proporciona informacion en la material disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de post-entrenamiento (RLHF, DPO u otros), por lo que estos datos se consideran no disponibles. La innovacion tecnica documentada en la conversion es de caracter de despliegue, no de entrenamiento: los archivos del 15 de noviembre de 2026 reescriben el grafo de prefill y decode para GPU manteniendo intactos todos los pesos, y el chat template pre-rellena la apertura del bloque de razonamiento tal como lo hace la plantilla del proveedor.

## Capacidades
- Generacion de texto y razonamiento multi-paso mediante etiquetas think, con el bloque de pensamiento separado del texto final por el canal `thought` del bundle.
- Capacidad de respetar un presupuesto de tokens de razonamiento dictado por el runtime.
- Razonamiento matematico evaluado con GSM8K (76 puntos en int8 a paridad con bf16, 66 en int4).
- Soporte de plantilla de chat actualizada al formato de content-parts de la version 0.18 de LiteRT-LM (la forma de cadena no cambio).
- Escritura en un vocabulario de 131.072 entradas con tokenizador BPE de nivel de bytes derivado del `tokenizer.json` del modelo base.
- No consta en la informacion disponible soporte de tool calling, agentes, vision, audio ni capacidades multilingues explicitas.

## Casos de uso
- Asistente local de razonamiento en telefono: integrado via LiteRT-LM en un Galaxy S26 o un Pixel 11 Pro, el modelo responde a preguntas cortas con razonamiento interno y una latencia de prefill de cientos de milisegundos, sin enviar datos a la nube.
- Resolucion de problemas matematicos en dispositivo: la calidad declarada en GSM8K (paridad con bf16 en int8) lo hace util para tutores o apps educativas sin conexion.
- Inferencia en navegador: la demo web de LiteRT-LM carga el archivo int4 (1,26 GB) y lo ejecuta con WebGPU, lo que permite demos y prototipos sin instalacion.
- Aplicaciones de privacidad en entornos regulados: al ejecutarse sobre el dispositivo y distribuirse con licencia Apache-2.0, puede embeberse en apps de escritorio o moviles que no pueden delegar a un API externo.
- Procesamiento de texto en portatiles Apple Silicon: en un Mac Studio M4 Max alcanza 103,6 tok/s de decode y 2492 tok/s de prefill con el archivo int4, suficiente para generacion interactiva de documentos largos.
- Clasificacion y extraccion offline en dispositivos aislados: el modo CPU funciona en el telefono a 13,6–15,9 tok/s, adecuado para tareas por lotes en segundo plano.

## Benchmarks y rendimiento
Datos de rendimiento medidos en dispositivo (los autores reportan estas cifras para los archivos previos o nuevos segun se indica):

| Dispositivo | Runtime y backend | Archivo | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|---|
| Mac Studio M4 Max | LiteRT-LM 0.17.0, GPU | int4 | 103,6 | 2492 | 112 ms |
| Mac Studio M4 Max | LiteRT-LM 0.17.0, GPU | int8 | 95,8 | 2308 | 121 ms |
| Galaxy S26 | LiteRT-LM 0.16.0, GPU | int4 | 17,8 | 459 | 520 ms |
| Galaxy S26 | LiteRT-LM 0.16.0, GPU | int8 | 15,8 | 637 | 400 ms |
| Galaxy S26 | LiteRT-LM 0.16.0, CPU | int4 | 13,6 | 83 | 2,65 s |
| Galaxy S26 | LiteRT-LM 0.16.0, CPU | int8 | 12,3 | 165 | 1,37 s |
| Galaxy S26 | LiteRT-LM v0.19.0, GPU | int4 (archivos nuevos) | 38,2 | 546 | no disponible |
| Galaxy S26 | LiteRT-LM v0.19.0, GPU | int8 (archivos nuevos) | 27,7 | 537 | no disponible |

Mediciones de correctitud y calidad:

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K | 76 (int8), 66 (int4) | Paridad con bf16 en int8; en int4 se pierden 10 puntos, aproximadamente la mitad por cadenas de razonamiento que agotan el presupuesto de 3584 tokens |
| 8 preguntas cortas | 8/8 en int8 CPU/GPU y 8/8 en int4 CPU/GPU | Apple M4 Max, litert-lm 0.17.0, greedy, thinking on; todas las respuestas limpias y sin fuga de razonamiento |
| iPhone 17 Pro | 8/8 en ambos backends con int4 | Archivo previo |

Memoria en Galaxy S26: `VmHWM` de 1,07 GB (int8 GPU) y 1,12 GB (int4 GPU) frente a 3,31 GB y 2,42 GB en CPU; la contabilidad de asignacion de GPU subio 2,67 GB (int8) y 1,89–1,95 GB (int4). En ejecuciones de preguntas cortas el pico fue mayor, 1,5–2,3 GB.

## Requisitos de hardware
- VRAM/RAM para inferencia: 1,26 GB (int4) y 1,84 GB (int8) en archivo; en telefono el pico de proceso medido fue de entorno a 1,1 GB en GPU y de 2,4–3,3 GB en CPU.
- GPU recomendadas: despliegue movil con delegacion completa (1736–1733 operaciones en los archivos previos); portatiles Apple Silicon (Mac Studio M4 Max como referencia medida); la demo web funciona con WebGPU.
- Cabe con holgura en cualquier GPU de consumo: incluso el CPU de un telefono decodifica a mas de 12 tok/s.
- Opciones de despliegue: runtime LiteRT-LM (CLI, API y demo web); no se mencionan GGUF, vLLM, llama.cpp, Ollama ni TGI para estos archivos.
- Latencia y throughput: TTFT de 112–520 ms en GPU y 1,37–2,65 s en CPU de telefono; prefill de 2308–2492 tok/s en Mac y de 83–637 tok/s en Galaxy S26.
- No se incluye archivo para NPU en este repositorio.

## Comparativa con modelos similares
No se dispone de resultados de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada. La unica alternativa documentada es el modelo base sin cuantizar `XHToken/Spark-X2.5-1.7B` (bf16, 8/8 en las 8 preguntas cortas y paridad en GSM8K con el int8), que es el mismo modelo en formato y tamano distintos.

| Modelo | Parametros | Contexto | Licencia | Formatos | Rendimiento |
|---|---|---|---|---|---|
| Spark-X2.5-1.7B (LiteRT-LM, int8) | 1,71B densos | No disponible en el bundle (1M en el original) | Apache-2.0 | `.litertlm` | GSM8K 76 |
| Spark-X2.5-1.7B (LiteRT-LM, int4) | 1,71B densos | No disponible en el bundle | Apache-2.0 | `.litertlm` | GSM8K 66 |
| XHToken/Spark-X2.5-1.7B (base bf16) | 1,71B densos | 1M | Apache-2.0 | No disponible | GSM8K paridad con int8 |

## Limitaciones y advertencias
- La cuantizacion int4 cuesta 10 puntos en GSM8K respecto a int8, parcialmente atribuibles a cadenas de razonamiento que superan el presupuesto de 3584 tokens; el autor recomienda int8, lo que duplica casi el tamano en disco.
- Las cifras de rendimiento proceden de mediciones propias del autor de la conversion, no de evaluaciones independientes ni de suites completas.
- No hay datos sobre idiomas soportados, composicion del entrenamiento, sesgos ni tasas de alucinacion.
- El contexto efectivo de los bundles no esta especificado; el presupuesto de pensamiento y la ventana real dependen del runtime LiteRT-LM y de la memoria del dispositivo.
- No hay archivo para NPU; el despliegue acelerado se reduce a CPU y GPU.
- La version int8 se mantiene desde hace tiempo y la int4 es mas pequena, pero la calidad declarada en int4 es inferior: elegir en funcion de la tolerancia al error.
- Licencia Apache-2.0 con permisividad comercial, pero sin garantias del autor sobre el comportamiento en produccion; no se documentan clausulas adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/Spark-X2.5-1.7B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Spark-X2.5-1.7B
- Ficha de compatibilidad int4: https://github.com/john-rocky/edge-compat/blob/main/cards/spark-x2.5-1.7b-int4/CARD.md
- Ficha de compatibilidad int8: https://github.com/john-rocky/edge-compat/blob/main/cards/spark-x2.5-1.7b-int8/CARD.md
