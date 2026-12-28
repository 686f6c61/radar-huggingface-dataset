# experimentalmachines/Qwen3-1.7B-f32kv-ExecuTorch

## Resumen

Qwen3-1.7B-f32kv-ExecuTorch es una exportación del modelo Qwen/Qwen3-1.7B (revisión `70d244cc86cc`) preparada por experimentalmachines para ejecución en dispositivos Android mediante ExecuTorch y el backend XNNPACK de CPU. Los pesos están cuantizados a 4 bits (esquema 8da4w con GPTQ) y la caché KV se mantiene en fp32, a diferencia de la variante hermana con caché int8. El paquete incluye cinco ficheros `.pte` con ventanas de contexto de 2k, 4k, 8k, 16k y 32k tokens, todos con los mismos pesos y distinto tamaño de caché.

El interés de esta ficha es doble: por un lado, documenta el coste real en memoria y velocidad de mantener una caché KV en fp32 frente a int8 en un móvil de gama alta (POCO X8 Pro Max, Dimensity 9500s, 12 GB); por otro, sirve como caso de estudio de despliegue on-device de un transformer de 1.700 millones de parámetros en CPU sin GPU. Los ficheros están pensados para ejecutarse con ExecuServe u OpenWeights, no con runtimes estándar como llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B), exportado a ExecuTorch |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens segun fichero `.pte` |
| Tipos de cuantizacion | Pesos 4 bits (8da4w, GPTQ); caché KV en fp32 |
| Idiomas soportados | no disponible en la model card (heredados del modelo base Qwen3-1.7B) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK, CPU) |
| Libreria | executorch |
| Tamano del repo | 6,5 GB |
| Tamano por fichero | 1,28 GB (2k) a 1,35 GB (32k) |
| Runtime requerido | ExecuTorch 1.5.1 con custom ops LLM y kernels cuantizados |
| Plataforma objetivo | Android (CPU, XNNPACK) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-1.7B original: un transformer decoder-only denso, sin mezcla de expertos. Este repositorio no reentrena el modelo; lo que hace es exportar los pesos a ExecuTorch tras una cuantización GPTQ a 4 bits con el esquema 8da4w (activaciones de 8 bits, pesos de 4 bits), manteniendo la caché KV en fp32. Cada fichero `.pte` corresponde a una ventana de contexto distinta pero comparte exactamente los mismos códigos de peso, por lo que la calidad del modelo es idéntica entre ventanas y solo cambia el consumo de memoria de la caché.

La innovación técnica relevante no está en el modelo sino en la comparación experimental que documenta: el mismo modelo con caché int8 frente a fp32. Según las mediciones del autor en x86 con ExecuTorch 1.5.1 sobre 141 prompts retenidos, la caché fp32 conserva el primer token del modelo fp32 de referencia en el 87,9 % de los casos (frente al 86,5 % con int8) y reduce la KL media de 1,079 a 0,573. A lo largo de las respuestas generadas, la retención de token sube del 88,3 % al 90,2 % y la KL media baja de 0,292 a 0,273. Son métricas de distribución y primera elección sobre un conjunto pequeño, no de precisión en tareas.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas del modelo base Qwen3-1.7B (la model card no detalla la lista de idiomas).
- Razonamiento y matemáticas básicas, heredados del Qwen3-1.7B original.
- Generación de código y respuesta a instrucciones, con las limitaciones propias de un modelo de 1.700 millones de parámetros.
- Ejecución completamente local en CPU de Android, sin conexión a red ni GPU.
- Ventanas de contexto seleccionables de 2k a 32k tokens según el fichero cargado.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta exportación.
- No se documenta modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Asistentes de texto offline en Android: el modelo cabe en un móvil de gama alta con 12 GB de RAM y ejecuta inferencia en CPU, por lo que sirve para aplicaciones que deben funcionar sin conectividad ni envío de datos a la nube.
- Estudio comparativo de cuantización de caché KV: los ficheros fp32 e int8 del mismo modelo permiten medir en hardware real el compromiso entre memoria, velocidad y fidelidad de distribución, algo útil para quien diseñe runtimes on-device.
- Pruebas de regresión de runtimes ExecuTorch: los cinco `.pte` con ventanas crecientes permiten validar el comportamiento de XNNPACK y de las custom ops LLM en distintos tamaños de caché sin reexportar el modelo.
- Aplicaciones de resumen o extracción de información en documentos cortos: con la ventana de 4k u 8k, el modelo puede procesar notas, correos o artículos en local; la recall medida por el autor es de 5/6 en 4k y 8k con fp32.
- Prototipado de chatbots de dominio cerrado en dispositivos de campo (tablets, terminales industriales Android) donde no se permite GPU ni conexión externa.
- Benchmarking de memoria en Android: la serie de ficheros sirve para reproducir las cifras de consumo del autor (2.176 MB en 4k, 3.072 MB en 8k, 4.857 MB en 16k con fp32) y ajustar límites de memoria de la app.
- Evaluación de viabilidad de contexto largo en móvil: el fichero de 32k permite comprobar empíricamente que en el dispositivo probado el sistema operativo cierra la app por memoria, lo que informa decisiones de producto sobre ventanas máximas.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un POCO X8 Pro Max (Dimensity 9500s, 12 GB), ExecuServe 0.1.2, solo CPU, con la ventana casi llena. Velocidad mediana de cuatro prompts; recall sobre seis prompts.

| Ventana | Escritura tok/s (fp32 / int8) | Ganancia escritura | Ganancia lectura | Recall (fp32 / int8) | Memoria MB (fp32 / int8) |
|---|---|---|---|---|---|
| 2k | 10,0 / 16,7 | 1,69x | 1,10x | 6/6 | no registrado |
| 4k | 6,1 / 12,6 | 2,05x | 1,06x | 5/6 | 2.176 / 1.525 |
| 8k | 3,4 / 8,0 | 2,34x | 1,14x | 5/6 | 3.072 / 1.756 |
| 16k | 1,5 / 4,9 | 3,36x | 1,23x | 6/6 | 4.857 / 2.217 |
| 32k | sin resultado / 2,6 | no disponible | no disponible | sin resultado / 0/6 | sin resultado / 3.192 |

En 32k con fp32 Android cerró la app por memoria en todas las ejecuciones. El fichero int8 de 32k solo se ejecutó en una build de prueba con límite de memoria ampliado; la app publicada requiere versión 0.1.4 o superior. En PC, el modelo original encontró 1 de los 6 hechos a 32k.

Calidad respecto al modelo fp32 de Hugging Face (medido en x86 con ExecuTorch 1.5.1, 141 prompts retenidos y 1.416 tokens a lo largo de las respuestas del modelo fp32):

| Métrica | Caché int8 | Caché fp32 |
|---|---|---|
| Primer token del fp32 conservado | 86,5 % | 87,9 % |
| KL media en prompts retenidos | 1,079 | 0,573 |
| Token del fp32 conservado en respuestas | 88,3 % | 90,2 % |
| KL media en respuestas | 0,292 | 0,273 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 2,1 GB (4k, fp32) y 4,9 GB (16k, fp32) de memoria de proceso en el dispositivo probado; el fichero de 32k con fp32 no llega a ejecutarse por límite de memoria del sistema.
- GPU recomendadas: no aplica; la exportación es exclusivamente CPU con XNNPACK. No hay kernels GPU en estos ficheros.
- Cabe en consumer GPU: no es el objetivo; en móvil cabe en dispositivos con 12 GB de RAM como el POCO X8 Pro Max. En equipos de escritorio puede ejecutarse en CPU x86 con ExecuTorch 1.5.1.
- Opciones de despliegue: ExecuServe 0.1.2 (o 0.1.4+ para el fichero int8 de 32k) y OpenWeights en Android; en x86, ExecuTorch 1.5.1 con custom ops LLM y kernels cuantizados. No es compatible con llama.cpp, vLLM, TGI ni Ollama sin reconversión.
- Latencia y throughput: 10,0 tok/s en 2k, 6,1 en 4k, 3,4 en 8k y 1,5 en 16k con fp32 en el dispositivo probado; sin resultado en 32k. La variante int8 alcanza 16,7, 12,6, 8,0, 4,9 y 2,6 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-f32kv-ExecuTorch (este) | 1.700 M | 2k a 32k según fichero | ExecuTorch `.pte` | Apache 2.0 | Hugging Face, 15 descargas |
| Qwen3-1.7B-q8kv-ExecuTorch | 1.700 M | 2k a 32k | ExecuTorch `.pte` con caché int8 | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen3-1.7B-ExecuTorch | 1.700 M | no disponible en la información | ExecuTorch `.pte` estándar | Apache 2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen3-1.7B (original) | 1.700 M | no disponible en la información | safetensors fp32/bf16 | Apache 2.0 | Hugging Face |

La diferencia frente a la variante q8kv es únicamente la precisión de la caché KV: fp32 ofrece mejor fidelidad de distribución (KL 0,573 frente a 1,079 en prompts retenidos) a costa de entre un 40 % y un 120 % más de memoria y hasta 3,36 veces menos velocidad en 16k. Frente al Qwen3-1.7B original, esta exportación no añade capacidades nuevas; cambia el formato y la cuantización para hacer viable la ejecución en CPU de móvil.

## Limitaciones y advertencias

- La caché KV en fp32 consume mucha más memoria que int8: en 16k la diferencia es de 4.857 MB frente a 2.217 MB, y en 32k el fichero fp32 no llega a ejecutarse en el dispositivo probado.
- El rendimiento cae de forma acusada con la ventana: de 10,0 tok/s en 2k a 1,5 tok/s en 16k, lo que limita su uso interactivo en contextos largos.
- Las métricas de calidad son de distribución (KL, retención de token) sobre 141 prompts, no de precisión en tareas; no hay benchmarks estándar publicados.
- La recall de 6 hechos es una medida muy ruidosa: el propio autor advierte que una sola respuesta mueve el resultado.
- La model card no detalla los idiomas soportados ni sesgos conocidos; hay que remitirse al Qwen3-1.7B original para esas advertencias.
- Riesgo de alucinación propio de un modelo de 1.700 millones de parámetros, agravado por la cuantización a 4 bits.
- Requiere ExecuTorch 1.5.1 con custom ops LLM y kernels cuantizados; no funciona en runtimes estándar sin reconversión.
- El fichero int8 de 32k necesita ExecuServe 0.1.4 o superior; versiones anteriores no lo cargan.
- Licencia Apache 2.0 heredada del modelo base, con los ficheros de licencia upstream incluidos sin modificar; no se documentan restricciones adicionales para uso comercial.
- Repositorio con 15 descargas y 0 likes: es un artefacto de estudio, no un modelo con soporte comunitario ni mantenimiento garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/Qwen3-1.7B-f32kv-ExecuTorch
- Variante con caché int8: https://huggingface.co/experimentalmachines/Qwen3-1.7B-q8kv-ExecuTorch
- Release estándar del autor: https://huggingface.co/experimentalmachines/Qwen3-1.7B-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Estudio del autor sobre caché KV en apps Android: https://experimentalmachines.org/experiments/kv-cache-apps/
- Runtime OpenWeights: https://github.com/ExperimentalMachines/openweights
