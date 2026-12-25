# Me-Daniel/Agent-Venus-35BA3B-GGUF

## Resumen

Agent-Venus 35B-A3B GGUF es una cuantización en formato GGUF del modelo multimodal inclusionAI/Agent-Venus-35BA3B, publicada por el usuario Me-Daniel. El modelo base es un modelo MoE de 35B de parámetros totales (con 3B activos por token) orientado a tareas de agente: llamadas a herramientas, gestión de ficheros y operación en navegadores y aplicaciones de escritorio, con capacidad de entrada de texto e imágenes y salida de texto.

La versión cuantizada emplea una mezcla de precisión (`DMix`) con una matriz de importancia calculada sobre el propio modelo base: los expertos se almacenan a 2,6-3,1 bits, mientras que las capas por las que pasa cada token (cabeza de salida, atención, expertos compartidos y enlaces entre capas) se conservan a 5-8 bits. El objetivo es ejecutar el modelo en GPUs de 16 GB y Macs de 24 GB: 13,8 GB de pesos en GPU más una tabla de 11,5 GB en SSD mediante memory mapping.

Es relevante porque permite desplegar un modelo de 35B en hardware de consumo con una deriva de distribución (KL) un 26% inferior a la cuantización Q2_K de bartowski al mismo tamaño en GPU, manteniendo cifras cercanas al original en tareas de matemáticas y tool calling. El repositorio tiene 27,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer; modelo base Agent-Venus 35B-A3B; cuantizado con llama.cpp) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B-A3B según el model card |
| Parametros activos | 3B por token (MoE A3B) |
| Longitud de contexto | 32K (configurado en los ejemplos de ejecución; medido con 32K de contexto) |
| Tipos de cuantizacion | GGUF con mezcla de precisión DMix: expertos a 2,6-3,1 bits, resto a 5-8 bits (fichero citado: IQ3_XXS); incluye imatrix |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (library_name: llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B de parámetros con 3B activos por token, especializado en tareas de agente. La cuantización GGUF conserva la arquitectura del original: los expertos se comprimen a 2,6-3,1 bits y las partes atravesadas por todos los tokens (cabeza de salida, atención, expertos compartidos y conexiones entre capas) se mantienen a 5-8 bits. La importancia matrix (imatrix) se calculó sobre el propio Agent-Venus con documentos, código, chats y conversaciones de tool calling, más 24 tareas de agente respondidas por el modelo original.

Se generaron varias versiones de cuantización y se seleccionó una combinación concreta de bits por capa, ajustando la distribución de bits entre pesos de expertos. El model card no detalla los datos de preentrenamiento, RLHF/DPO ni el proceso de entrenamiento del modelo base; solo documenta el procedimiento de cuantización. El sistema de "thinking" (etiquetas think) está activado por defecto con nivel de esfuerzo `xhigh`.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (thinking) activado por defecto.
- Llamadas a herramientas (tool calling y function calling), con resultados evaluados en BFCL en modos simple, múltiple y paralelo.
- Uso dentro de agentes: manejo de ficheros y operación en navegadores y aplicaciones de escritorio, según el model card.
- Procesamiento de imágenes como entrada (pipeline image-text-to-text) y respuesta en texto.
- Razonamiento matemático: 97,0% en GSM8K (200 tareas) con thinking activado.
- Seguimiento de instrucciones exactas (IFEval), con reservas en reglas de formato estrictas.
- Multilingüe limitado a inglés y chino.
- Compatible con endpoints (endpoints_compatible) y con llama.cpp (llama-server).

## Casos de uso

- Agente de escrow en escritorio: el modelo ejecuta llamadas a herramientas para gestionar ficheros y operar aplicaciones, apoyándose en el soporte de tool calling y en la ventana de 32K para mantener el estado de la sesión.
- Asistente de desarrollo en local: integrado vía llama-server en un flujo de trabajo con function calling para generar y aplicar cambios de código, con 97% en GSM8K y BFCL simple del 79,5%.
- Automatización de tareas de oficina en Mac de 24 GB: el modelo cabe con 14,5 GiB de memoria GPU y 26,3 GB de descarga, permitiendo procesar texto y herramientas en equipos sin GPU dedicada de gran tamaño.
- Atención al cliente con contexto largo: ventana de 32K para conversaciones multi-turno; la cuantización mantiene el 81,7-83,7% en BFCL según la batería de tareas.
- Extracción de información de documentos escaneados: la capacidad image-text-to-text permite leer imágenes y devolver texto, pensada para un par de entradas con 24 GB de GPU o 32 GB de RAM en Mac.
- Validación automatizada de prompts y herramientas en CI: el modelo cuantizado permite ejecutar pruebas de instrucciones y llamadas a funciones sin GPU de 80 GB, monitorizando las reglas de formato estrictas donde más deriva.
- Prototipado de agentes multi-herramienta: con BFCL paralelo del 66,0% frente al 44,0% del original, es adecuado para experimentar con planes de varias llamadas, aunque el model card advierte que las pruebas se hicieron paso a paso y no en cadenas largas.

## Benchmarks y rendimiento

Datos del model card. Tareas con thinking activado y temperatura 0; una respuesta cortada a 8.192 tokens cuenta como incorrecta.

| Tarea | Este fichero | Original |
|---|---:|---:|
| Matemáticas (GSM8K, 200) | 97,0% | 97,0% |
| Llamadas a herramientas, una (BFCL live_simple, 200) | 79,5% | 78,0% |
| Llamadas a herramientas, varias ofrecidas (BFCL multiple, 100) | 92,0% | 89,0% |
| Llamadas a herramientas, varias a la vez (BFCL parallel, 100) | 66,0% | 44,0% |
| Instrucciones exactas (IFEval, 200, usadas también para elegir el fichero) | 75,5% | 80,5% |

En las 341 tareas IFEval sin uso en la selección, este fichero obtiene 75,7%, igual que el Q2_K de bartowski (diferencia de 0,0 puntos, IC 95%: -5,3 a +5,3).

| Deriva en texto nuevo | Este fichero | Agent-Venus-35BA3B-Q2_K.gguf (bartowski) | Diferencia (IC 95%) |
|---|---:|---:|---:|
| Documentos (Wikipedia, código, chino, libros) | 0,258 | 0,347 | 26% menos (23 a 28) |
| Respuestas propias del original a 60 prompts | 0,278 | 0,382 | 28% menos (27 a 30) |

La deriva se mide como KL entre predicciones del siguiente token; el fichero fue más cercano en los 68 fragmentos evaluados y coincide con el token más probable del original el 81% de las veces en documentos y el 83% en respuestas.

## Requisitos de hardware

- Memoria GPU para un chat con contexto de 32K (medido con CUDA): 14,5 GiB para texto y herramientas (descarga de 26,3 GB); 15,6 GiB con imágenes (descarga de 27,2 GB).
- GPU con 16 GB: texto y herramientas (sin imágenes), con poco margen; ajusta con `--no-mmproj`.
- Mac con 24 GB: texto y herramientas, calculado pero no ejecutado según el autor.
- GPU con 24 GB o Mac con 32 GB: apto para entrada de imágenes.
- Despliegue: llama.cpp b12973 o posterior mediante `llama-server -hf Me-Daniel/Agent-Venus-35BA3B-GGUF:IQ3_XXS --no-mmproj -ngl 99 -np 1 -c 32768 --temp 1.0 --top-p 0.95 --top-k 20`; arquitectura probada con b13186.
- Mantener activado el memory mapping: `--no-mmap` cargaría en memoria la tabla de 11,5 GB completa.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tareas evaluadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (Agent-Venus 35B-A3B, DMix IQ3_XXS) | 35B totales, 3B activos | 32K | GSM8K 97,0%; BFCL 83,7% (300); IFEval 75,5% (200) | Apache 2.0 | Hugging Face, 27,2 GB, llama.cpp |
| Agent-Venus 35B-A3B original | 35B totales, 3B activos | 32K | GSM8K 97,0%; BFCL 81,7% (300); IFEval 80,5% (200) | Apache 2.0 | Pesos originales de 114 GB |
| Agent-Venus-35BA3B-Q2_K (bartowski) | 35B totales, 3B activos | 32K | Mismo tamaño en GPU; deriva KL 0,347 frente a 0,258; IFEval 75,7% en las 341 tareas | Apache 2.0 | GGUF en Hugging Face |

Los tres ficheros comparten modelo base, arquitectura y licencia; la diferencia está en la precisión por capa y la deriva frente al original.

## Limitaciones y advertencias

- Reglas de formato estrictas: el fichero cumple peor que el original; en 25 casos con reglas de puntuación como "sin comas" los mantuvo en 14 frente a 22 del original. Revisar la salida si el programa depende de esas reglas.
- Razona demasiado en ocasiones: en las 200 tareas de instrucciones 25 agotaron el límite de 8.192 tokens, frente a 16 del original.
- Las llamadas a herramientas se probaron paso a paso, no en ejecuciones de agente largas; las imágenes se comprobaron con una sola imagen.
- La fila BFCL paralela (66,0% frente a 44,0%) no implica mejor uso de herramientas: el original suele empezar con una sola llamada y el test lo cuenta como error.
- Idiomas limitados a inglés y chino; no hay evaluaciones en castellano.
- Riesgo de alucinación no cuantificado en el model card; la deriva de distribución respecto al original sí está medida (KL 0,258-0,278).
- El rendimiento en Mac de 24 GB es calculado, no medido.
- Las diferencias en tareas de IFEval tienen intervalos de confianza amplios (-11,5 a +1,5 puntos) y pueden ser casuales.
- Licencia Apache 2.0: sin restricciones conocidas para uso comercial, pero el uso en producción debe validar el comportamiento del agente con pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Agent-Venus-35BA3B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Descargas de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
