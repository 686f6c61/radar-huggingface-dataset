# 1bit-MONSTER/Zamba-7B-v1-GGUF

## Resumen

Zamba-7B-v1-GGUF es la conversion a formato GGUF de Zamba-7B-v1, un modelo de lenguaje de 7.232.490.496 parametros (7,23B) desarrollado originalmente por Zyphra. La publica el usuario 1bit-MONSTER dentro de su proyecto de motor de inferencia propio ("1bit engine"), que mantiene un fork de llama.cpp con soporte nuevo para la arquitectura Zamba. El modelo base combina capas de espacio de estados (Mamba) con un unico bloque de atencion compartido entre todas las capas, una arquitectura hibrida poco comun en el ecosistema abierto.

El interes de esta publicacion es doble: por un lado ofrece pesos GGUF listos para usar en llama.cpp y derivados; por otro documenta problemas especificos de la conversion de esta arquitectura (pesos del bloque de atencion compartido almacenados una sola vez, intercalado de filas `[x, gate]` en `in_proj`, el parametro `ssm_n_group` y un bug upstream en `LlamaHfVocab` que afectaba al tokenizador BPE de SentencePiece). Los archivos publicados se han validado con acuerdo de tokens 96/96 frente a transformers en FP32 y mediciones de KLD contra un GGUF BF16 de referencia.

La licencia es Apache 2.0, heredada del modelo base, y el repo ocupa 15,1 GB en total. Conviene tener presente que no se publican datos del modelo base (contexto, idiomas soportados, datos de entrenamiento) en la informacion disponible de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba (SSM) + un unico bloque de atencion compartido entre capas |
| Parametros totales | 7.232.490.496 (7,23B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (publicado, 7484 MiB); Q6_K medido y recomendado (6943 MiB, no publicado en este repo); BF16 de referencia (13821 MiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Zyphra/Zamba-7B-v1) |
| Formato de pesos | GGUF (safetensors en el modelo base Zyphra/Zamba-7B-v1) |

## Arquitectura y entrenamiento

Zamba-7B-v1 emplea una arquitectura hibrida en la que la mayor parte de las capas son bloques de espacio de estados (SSM, familia Mamba) y hay un unico bloque de atencion compartido entre todas las capas, en lugar de atencion completa en cada capa. En el checkpoint, los pesos de ese bloque de atencion compartido se almacenan una sola vez; duplicarlos ingenuamente en la conversion infla el recuento de parametros en unos 4,6B. Otros detalles tecnicos relevantes de la arquitectura que el autor del GGUF documenta: `in_proj` intercala filas `[x, gate]`, el parametro `ssm_n_group` debe permanecer a 0 para no inflar el estado de convolucion, y la configuracion del tokenizador anade un token `[PAD]` que seria la entrada 32001 y debe limitarse al tamano real del vocabulario.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO o fases de post-entrenamiento: esos datos no aparecen en la informacion proporcionada. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` sobre la revision `b8c9e7ede2f6` de Zyphra/Zamba-7B-v1, y cada archivo se genero con una llamada a `llama-quantize` desde el F16. La validacion incluyo acuerdo de 96/96 tokens contra transformers en FP32 en CPU y una correccion upstream del tokenizador: `LlamaHfVocab` puntuaba todos los merges como -1000, de modo que los merges BPE de modelos SentencePiece con solo `tokenizer.json` se resolvian en orden arbitrario; antes del arreglo solo 318 de 1500 lineas de wikitext hacian round-trip correctamente frente al tokenizador de HF, y despues las 1500.

## Capacidades

- Generacion de texto autoregresiva con decodificacion de un solo hilo en GGUF, integrable en llama.cpp.
- Capacidad base de modelo de lenguaje de 7B para razonamiento general, redaccion y conversacion; no se documentan capacidades especiales adicionales en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado para este repositorio.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidad especial: arquitectura SSM con bloque de atencion compartido, que reduce el coste de atencion por capa frente a un transformer denso equivalente.
- Inferencia con estado eficiente de tipo recurrent (Mamba), si bien el autor senala que el scan SSM de Zamba v1 no ha recibido la misma optimizacion que Zamba2, con margen de mejora en decodificacion.

## Casos de uso

- Inferencia local en hardware de escritorio: el GGUF Q8_0 (7484 MiB) se puede ejecutar con llama.cpp en equipos con 8-10 GB de VRAM o en sistemas Strix Halo usando la ruta HRX del motor de 1bit-MONSTER, con throughput medido de 289 tok/s de prefill y 14 tok/s de decodificacion en Q8_0.
- Despliegue en servidores de CPU o con GPU de gama media: al cargar el modelo en una sola GPU consumer sin necesidad de cuantizacion agresiva, la variante Q8_0 permite servir tareas de generacion de texto en aplicaciones internas o demos sin infraestructura dedicada.
- Investigacion sobre arquitecturas hamiltonianas/SSM: al ser una conversion validada frente a transformers en FP32 y documentar los detalles del checkpoint (pesos compartidos, intercalado de proyecciones), es util como referencia para quien quiera comparar calidad de cuantizacion o reproducir la arquitectura en otros backends.
- Benchmarking de cuantizacion: los ficheros incluyen mediciones de KLD y acuerdo top-1 contra el BF16 de referencia, lo que lo convierte en un caso de estudio replicable de metodologia de evaluacion de cuantizaciones para modelos hibridos.
- Prototipado de asistentes de texto de proposito general con contexto moderado: para tareas como resumen, categorizacion y generacion de respuestas en lote donde no se requiera ventana larga ni capacidades multimodales.
- Evaluacion comparativa de backends SSM: medir el impacto del scan Mamba en distintos backends (Vulkan, HRX, CPU) frente a transformers densos del mismo tamano, aprovechando que los numeros de prefill y decode estan publicados para Strix Halo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este repositorio GGUF. Las metricas disponibles son de calidad de cuantizacion y de velocidad:

| Metrica | Valor |
|---|---|
| Acuerdo de tokens (teacher-forced) vs transformers FP32 CPU | 96/96 |
| KLD medio Q8_0 vs BF16 (16 x 512 wikitext-2) | 0.000962 |
| Acuerdo top-1 Q8_0 vs BF16 | 97.97 % |
| KLD medio Q6_K vs BF16 (32 x 512, medicion del autor) | 0.002685 |
| Acuerdo top-1 Q6_K vs BF16 | 97.16 % |
| Round-trip de lineas wikitext con tokenizador corregido | 1500/1500 (antes: 318/1500) |
| pp512 (Strix Halo, HRX0, Q8_0) | 289 ± 22 tok/s (medicion de 2026-11-28) |
| tg128 (Strix Halo, HRX0, Q8_0) | 14 ± 0.2 tok/s (medicion de 2026-11-28) |
| pp512 / pp4096 / tg128 (Strix Halo, HRX0, Q8_0, benchmark detallado) | 100.54 / 89.14 / 11.40 tok/s (Tctl 63 C) |
| pp512 / tg128 (Strix Halo, Vulkan backend retirado, 2026-09) | 266 tok/s / 8.9 tok/s |
| Smoke test Q6_K (Strix Halo, HRX0, 2026-11-27) | pp512 305 ± 52 tok/s, tg128 16.2 ± 0.04 tok/s |

Las diferencias entre mediciones corresponden a ejecuciones distintas del mismo autor sobre una maquina compartida (una ventana de observacion). El autor indica que la decodificacion es mas lenta que en un transformer denso de tamano comparable porque el scan SSM de Zamba v1 no ha recibido la misma optimizacion en Vulkan que su hermano Zamba2.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 7484 MiB en disco y un BF16 de referencia 13821 MiB; Q6_K 6943 MiB. Para inferencia en GPU se suele necesitar algo mas de RAM/VRAM que el tamano del fichero por el estado KV y buffers de trabajo.
- GPU recomendadas: GPU consumer de gama alta con 12-16 GB (p. ej. RTX 4090 o equivalentes) para Q8_0 con margen; AMD Ryzen AI Max+ 395 (Radeon 8060S, Strix Halo) es el hardware medido por el autor con la ruta HRX0.
- Cabe en GPU consumer: si con Q8_0 en tarjetas de 10-12 GB o superiores; asimismo se puede ejecutar en CPU (el autor valida contra transformers en FP32 en CPU) con throughput reducido.
- Opciones de despliegue: llama.cpp (incluido el fork de 1bit-MONSTER con `src/models/zamba.cpp`), motor propio `1bit serve -m Zamba-7B-v1-Q8_0.gguf --device hrx`; vLLM, Ollama y TGI no se documentan para esta arquitectura en la informacion disponible.
- Latencia y throughput medidos: en Strix Halo con HRX0 y Q8_0, 289 ± 22 tok/s de prefill (pp512) y 14 ± 0.2 tok/s de decodificacion (tg128), y en benchmark detallado 100,54 tok/s pp512, 89,14 tok/s pp4096 y 11,40 tok/s tg128 con Tctl 63 C. Con Q6_K en la misma maquina: 305 ± 52 tok/s pp512 y 16,2 ± 0,04 tok/s tg128. En Vulkan (backend retirado) 266 tok/s y 8,9 tok/s respectivamente.

## Comparativa con modelos similares

Datos de modelos comparables no disponibles en la informacion proporcionada. El author menciona en el README que Zamba2 (su hermano) tiene optimizaciones SSM en Vulkan que Zamba v1 no tiene, lo cual se traduce en tasas de decodificacion mejores; no se aportan cifras de otros modelos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zamba-7B-v1-GGUF (este repo) | 7,23B | No disponible | KLD Q8_0 0.000962; 14 tok/s tg128 en Strix Halo | Apache 2.0 | Hugging Face, GGUF Q8_0 |
| Zamba-7B-v1 (base) | 7,23B | No disponible | No disponible | Apache 2.0 | Hugging Face, safetensors |
| Zamba2 | No disponible | No disponible | Decodificacion mas rapida segun el autor | No disponible | No disponible |
| Otros transformers densos 7B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan; al ser un modelo base sin informacion sobre composicion del dataset, no se puede acotar el sesgo.
- Alucinacion: el modelo es un LM generativo sin informacion sobre post-entrenamiento; se espera riesgo de alucinacion en tareas factuales.
- Contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados; no se debe asumir multilingue ni ventana larga sin verificar con Zyphra/Zamba-7B-v1.
- Licencia: Apache 2.0 heredada del modelo base, permisiva para uso comercial, pero conviene revisar los terminos del modelo base por si hubiera condiciones adicionales (no se documentan en la informacion disponible).
- Tokenizer: el autor advierte de un bug upstream en `LlamaHfVocab` que afecta a los merges BPE de modelos SentencePiece con solo `tokenizer.json`; los GGUF convertidos antes del arreglo deben reconvertirse. Este fichero incorpora la correccion, pero otros repositorios de terceros podrian no.
- Conversion: los errores habituales al convertir esta arquitectura (duplicar los pesos del bloque de atencion compartido, mal manejo de `in_proj` o de `ssm_n_group`, token `[PAD]` como entrada 32001) pueden producir modelos silenciosamente incorrectos; solo los ficheros validados como este deben usarse en produccion.
- Rendimiento: la decodificacion en Strix Halo con HRX0 es de 11-16 tok/s segun la ejecucion y el fichero; es lenta para aplicaciones interactivas de baja latencia, y el autor reconoce margen de mejora en la optimizacion del scan SSM.
- Backends: el soporte para esta arquitectura es especifico del llama.cpp fork de 1bit-MONSTER; otros backends (Ollama, vLLM, TGI) no estan documentados y podrian no reconocer la arquitectura Zamba.
- Metadatos incompletos: el repositorio no declara pipeline, idiomas ni resultados de benchmarks; la evaluacion se reduce a metricas de cuantizacion y velocidad.

## Enlaces

- Repositorio del GGUF: https://huggingface.co/1bit-MONSTER/Zamba-7B-v1-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba-7B-v1
- Repositorio del motor 1bit (llama.cpp fork): https://github.com/1bit-MONSTER/engine
- Documentacion del autor sobre la familia Zyphra: https://github.com/1bit-MONSTER/engine/blob/main/docs/zyphra.md
- Pagina de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Pagina de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here
- Paper, blog, demo: no disponibles en la informacion proporcionada.
