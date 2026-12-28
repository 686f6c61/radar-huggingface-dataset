# experimentalmachines/gemma-3-1b-it-f32kv-ExecuTorch

## Resumen

`experimentalmachines/gemma-3-1b-it-f32kv-ExecuTorch` es un paquete de pesos cuantizados del modelo `google/gemma-3-1b-it` empaquetados en formato ExecuTorch (`.pte`) para ejecucion en el CPU de dispositivos Android mediante el backend XNNPACK. Lo publica el usuario `experimentalmachines` como material reproducible de un estudio sobre el impacto de la cache KV de 8 bits frente a 32 bits en dos aplicaciones Android. La revision del modelo base utilizada es `dcc83ea841ab` y los pesos cuantizados son de tipo 8da4w con GPTQ (activaciones de 8 bits, pesos de 4 bits).

El paquete incluye cinco variantes segun la ventana de contexto: 2k, 4k, 8k, 16k y 32k tokens, con tamanos de 0,88 GB a 1,14 GB. La particularidad de esta variante es que mantiene la cache KV en fp32 (32 bits), a diferencia de la version hermana `gemma-3-1b-it-q8kv-ExecuTorch`, que usa cache KV int8. El autor indica explicitamente que estos archivos no cumplen su criterio de calidad para tool calling (7 de 11 aciertos frente al 90 % exigido) y que se publican unicamente por reproducibilidad del estudio, no como recomendacion.

Es relevante para desarrolladores que necesitan ejecutar modelos de lenguaje en movil sin GPU, con control sobre el equilibrio entre precision de la cache KV, memoria y velocidad de decodificacion. La ficha describe un artefacto de inferencia, no un modelo entrenado desde cero: la arquitectura y el entrenamiento corresponden a Gemma 3 1B instruct de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-3-1b-it); empaquetado para ExecuTorch con backend XNNPACK |
| Parametros totales | 1B (modelo base); pesos cuantizados 8da4w GPTQ |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens segun el archivo `.pte` elegido |
| Tipos de cuantizacion | Pesos 4 bits, activaciones 8 bits (8da4w) con GPTQ; cache KV en fp32 (32 bits) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma (terminos de Google); derivado cuantizado de google/gemma-3-1b-it |
| Formato de pesos | `.pte` (ExecuTorch); cinco archivos entre 0,88 GB y 1,14 GB |
| Libreria | executorch |
| Version de ExecuTorch | 1.5.1 |
| Tamano del repositorio | 4,9 GB |
| Backend de ejecucion | CPU, XNNPACK |

## Arquitectura y entrenamiento

El artefacto es una exportacion a ExecuTorch de `google/gemma-3-1b-it` (revision `dcc83ea841ab`), un transformer decoder-only de 1.000 millones de parametros afinado para instrucciones. No se ha entrenado ningun modelo nuevo: el proceso consiste en cuantizar los pesos a 8da4w con GPTQ y compilar el grafo a `.pte` con ExecuTorch 1.5.1 para ejecucion en CPU Android via XNNPACK.

La innovacion tecnica del paquete es la gestion de la cache KV: se mantiene en precision fp32 (32 bits), lo que permite comparar frente a la variante con cache int8 del mismo repositorio hermano. Segun las mediciones del autor en un POCO X8 Pro Max (Dimensity 9500s, 12 GB de RAM, solo CPU), la cache fp32 es entre 1,34x y 1,70x mas lenta en escritura que la int8 a medida que crece la ventana, y consume mas memoria (1.274 MB frente a 1.048 MB a 32k). No se documentan datos de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) porque corresponden al modelo base y no se detallan en esta model card.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas del modelo base (los idiomas concretos no se listan en la informacion disponible).
- Razonamiento y respuesta a instrucciones heredados de Gemma 3 1B instruct.
- Ejecucion en dispositivo (on-device) en CPU Android mediante ExecuTorch y XNNPACK, sin GPU.
- Ventanas de contexto seleccionables de 2k a 32k tokens mediante archivos `.pte` independientes.
- Soporte de tool calling: el modelo base lo soporta, pero el autor advierte que estas exportaciones cuantizadas fallan su comprobacion de tool calling (7 de 11 aciertos con cache fp32, 8 de 11 con cache int8, frente al 90 % exigido).
- Capacidades multimodales, de vision o de audio: no disponibles en este paquete (solo texto).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Reproduccion de estudios de cache KV: el paquete permite replicar exactamente las mediciones de velocidad, memoria y recall del articulo "The 8-bit KV cache in two Android apps", comparando fp32 frente a int8 en el mismo dispositivo.
- Asistentes de texto offline en Android: integrado con ExecuServe o OpenWeights, el modelo puede generar respuestas en un movil sin conexion usando la variante de 2k u 8k, adecuada para chat breve y notas.
- Procesamiento de documentos largos en dispositivo: la variante de 32k (1,14 GB) permite resumir o consultar textos extensos localmente, con la advertencia de que el throughput baja a unos 9,7 tok/s en el dispositivo de referencia.
- Clasificacion y etiquetado de texto en el borde: tareas de extraccion de entidades o categorizacion de mensajes en aplicaciones moviles donde no se quiere enviar datos a la nube.
- Pruebas de regresion de calidad de cuantizacion: util como referencia para medir cuanto degrada la cuantizacion 8da4w GPTQ las capacidades del modelo base, especialmente en tool calling.
- Banco de pruebas de memoria en dispositivos: los datos de consumo (886 MB a 2k, 1.274 MB a 32k) sirven para dimensionar aplicaciones Android en telefonos de gama media con 8-12 GB de RAM.
- Educacion e investigacion: ejemplo practico de exportacion a ExecuTorch con kernels cuantizados y custom ops de LLM para quienes estudian despliegue en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de inferencia en un POCO X8 Pro Max (Dimensity 9500s, 12 GB, solo CPU, ExecuServe 0.1.2) comparando cache fp32 frente a int8:

| Ventana | Escritura tok/s (fp32 / int8) | Ganancia int8 | Lectura (ganancia) | Recall de 6 (fp32 / int8) | Memoria MB (fp32 / int8) |
|---|---|---|---|---|---|
| 2k | 24,8 / 33,2 | 1,34x | 1,01x | 2 / 1 | no registrado |
| 4k | 23,1 / 31,5 | 1,38x | 0,97x | 0 / 0 | 886 / 835 |
| 8k | 19,2 / 27,6 | 1,46x | 1,02x | 0 / 0 | 932 / 884 |
| 16k | 14,5 / 23,1 | 1,60x | 1,07x | 0 / 0 | 1038 / 915 |
| 32k | 9,7 / 16,5 | 1,70x | 1,11x | 1 / 1 | 1274 / 1048 |

Cada velocidad es la mediana de cuatro prompts emparejados; el recall se mide sobre seis prompts, por lo que una sola respuesta altera mucho la cifra. Las pruebas de 2k a 8k se ejecutaron en Android 16 y las de 16k y 32k en Android 17. En tool calling, la cache fp32 mantuvo la eleccion del modelo original en 7 de 11 prompts (8 de 11 con int8).

## Requisitos de hardware

- VRAM: no aplica, la ejecucion es en CPU; el consumo de RAM medido en el dispositivo de referencia va de 886 MB (4k) a 1.274 MB (32k) con cache fp32.
- GPU recomendadas: no aplica; el backend es XNNPACK sobre CPU. No hay soporte documentado para GPU en este paquete.
- Dispositivo de referencia: POCO X8 Pro Max con Dimensity 9500s y 12 GB de RAM; el autor no garantiza funcionamiento en telefonos de gama mas baja.
- Tamano en disco: 0,88 GB (2k), 0,90 GB (4k), 0,93 GB (8k), 1,00 GB (16k) y 1,14 GB (32k).
- Opciones de despliegue: ExecuServe 0.1.2 y OpenWeights (github.com/ExperimentalMachines/openweights). En otros entornos se requiere el runtime de ExecuTorch con custom ops de LLM y kernels cuantizados; construido con ExecuTorch 1.5.1.
- Latencia y throughput: 24,8 tok/s de escritura a 2k y 9,7 tok/s a 32k con cache fp32 en el dispositivo de referencia; la lectura apenas varia (ganancias de 0,97x a 1,11x frente a int8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-3-1b-it-f32kv-ExecuTorch (este) | 1B | 2k-32k | `.pte` / ExecuTorch XNNPACK CPU | Gemma | Cache KV fp32; falla el criterio de tool calling del autor |
| gemma-3-1b-it-q8kv-ExecuTorch | 1B | 2k-32k | `.pte` / ExecuTorch XNNPACK CPU | Gemma | Misma base con cache KV int8; 1,34x-1,70x mas rapido en escritura |
| google/gemma-3-1b-it | 1B | no disponible en esta ficha | safetensors / transformers | Gemma | Modelo base sin cuantizar; no ejecutable directamente en Android via ExecuTorch |
| Gemma 3 4B instruct (familia) | 4B | no disponible en esta ficha | safetensors, GGUF (via terceros) | Gemma | Mayor calidad pero requiere mas memoria; no comparable en movil de gama media |

## Limitaciones y advertencias

- Calidad insuficiente para tool calling segun el propio autor: 7 de 11 aciertos con cache fp32 frente al 90 % que exige su criterio; no se recomienda su uso en produccion para agentes o function calling.
- El autor publica los archivos por reproducibilidad del estudio, no como recomendacion de uso.
- La cuantizacion 8da4w GPTQ introduce perdida de precision respecto al modelo base; no se documenta la degradacion en benchmarks estandar.
- La cache KV en fp32 consume mas memoria y es mas lenta que la variante int8, especialmente con ventanas largas.
- Riesgo de alucinacion inherente a un modelo de 1B, agravado por la cuantizacion.
- Idiomas soportados no documentados en esta ficha; el modelo base es multilingue pero no se detalla cobertura.
- Licencia Gemma: uso comercial sujeto a los terminos de Google; es obligatorio incluir el archivo NOTICE con la atribucion que exige la licencia.
- Dependencia de una version concreta de ExecuTorch (1.5.1) y de sus custom ops de LLM; la portabilidad a otros runtimes no esta garantizada.
- Las mediciones de rendimiento provienen de un unico dispositivo de gama alta; en telefonos inferiores el throughput y el consumo de memoria pueden degradarse.
- No se dispone de soporte GPU documentado; todo el calculo recae en el CPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/experimentalmachines/gemma-3-1b-it-f32kv-ExecuTorch
- Variante con cache KV int8: https://huggingface.co/experimentalmachines/gemma-3-1b-it-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Articulo del estudio: https://experimentalmachines.org/experiments/kv-cache-apps/
- Repositorio OpenWeights: https://github.com/ExperimentalMachines/openweights
