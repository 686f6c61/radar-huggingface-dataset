# barandncgz72/qwen3.5-9b-turkish-tax-ruling-law-reference-extractor-mlx

## Resumen

Este repositorio contiene un ajuste fino (LoRA fusionado) del modelo Qwen3.5-9B en su conversion MLX de 4 bits, desarrollado por el usuario barandncgz72 para una tarea muy concreta: extraer todas las referencias a articulos de ley (numero de ley, nombre de la ley y articulo) contenidas en resoluciones tributarias turcas (vergi ozelgeleri) y devolverlas como un array JSON estructurado.

El modelo parte de `mlx-community/Qwen3.5-9B-MLX-4bit` (revision `938d891`), la conversion a 4 bits en formato MLX de `Qwen/Qwen3.5-9B`, y se ha entrenado con LoRA sobre 500 resoluciones de un conjunto de referencia de 750 documentos anotados manualmente y auditados contra la legislacion. El resultado se ha fusionado y almacenado en bfloat16 (unos 17 GB) para evitar la perdida de rendimiento que provoca la recuantizacion a 4 bits tras la fusion.

Su relevancia radica en que demuestra un caso de uso vertical muy especifico (extraccion de informacion legal en turco) con metricas de evaluacion detalladas (F1 core sobre identidad ley+articulo) y una metodologia reproducible: prompt de sistema fijo, decodificacion greedy, modo de razonamiento desactivado y evaluacion sobre conjuntos de validacion y test separados. Esta pensado exclusivamente para Apple Silicon mediante MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B, ajustado con LoRA y fusionado) |
| Parametros totales | 9B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Evaluado hasta 10.240 tokens (prompt incluido); no se probaron documentos mas largos |
| Tipos de cuantizacion | Pesos publicados en bfloat16; el modelo base es una conversion MLX 4-bit |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer denso Qwen3.5-9B de 32 capas, convertido a MLX y cuantizado a 4 bits por la comunidad (`mlx-community/Qwen3.5-9B-MLX-4bit`). Sobre esa base se aplico un ajuste fino con LoRA de rango 8, escala 20 y dropout 0, dirigido a todas las proyecciones lineales de las ultimas 16 de las 32 capas, con tasa de aprendizaje maxima de 2.5e-5. El entrenamiento usa ventanas de documento de hasta 1.536 tokens y calcula la perdida unicamente sobre la completion. El checkpoint publicado corresponde a la actualizacion de optimizador 550, seleccionado por el mayor F1 core en validacion; el SHA-256 del adaptador es `a7d8a63f53775b849c0c0ad6daf29d1fdf22d986f1a832fe3fef44ba242b9a8b`.

Los datos de entrenamiento son 500 resoluciones tributarias turcas extraidas de un conjunto de referencia de 750 documentos (500 entrenamiento / 50 validacion / 200 test), anotado por humanos y auditado contra el texto de la resolucion y la legislacion vigente. Cada etiqueta es un par ley-articulo (`kanun_no`, `kanun_ad`, `madde`). El adaptador se fusiono en el modelo base con `mlx_lm fuse --dequantize` (mlx-lm 0.31.2) y los pesos se almacenan en bfloat16, evitando la recuantizacion a 4 bits que, segun el autor, redujo el recall de 92,77 a 83,13 en validacion. El modelo se entreno y evalua con el modo de razonamiento desactivado (`enable_thinking=False`); si se deja activado, Qwen3.5 emite texto de "Thinking Process" en lugar de JSON y se corta en el limite de tokens.

## Capacidades

- Extraccion de referencias legales: devuelve un array JSON de objetos con los campos `kanun_no`, `kanun_ad` y `madde`, o `[]` si la resolucion no cita ningun articulo.
- Procesamiento de documentos largos: evaluado con entradas de hasta 10.240 tokens (prompt incluido), con una media de 1.874 tokens en validacion y un maximo de 7.163.
- Salida estructurada estricta: entrenado para producir exclusivamente JSON con decodificacion greedy (temperatura 0, `max_tokens` 2048).
- Idioma: turco, tanto en la entrada (resoluciones tributarias) como en la salida (nombres de leyes en turco).
- Modo de razonamiento: soporta las etiquetas think de Qwen3.5, pero debe desactivarse (`enable_thinking=False`) para obtener JSON.
- No dispone de capacidades de vision, audio, tool calling ni agentes multi-paso documentadas.

## Casos de uso

- Extraccion masiva de citas legales en expedientes tributarios: el modelo procesa cada resolucion y devuelve las referencias ley-articulo en JSON, listo para indexar en una base de datos o un grafo de conocimiento legal.
- Construccion de un indice de jurisprudencia tributaria: a partir de miles de resoluciones, se generan automaticamente las referencias normativas para enlazar cada resolucion con los articulos citados y habilitar busquedas por ley o articulo.
- Control de calidad y auditoria documental: comparar las referencias extraidas por el modelo con las anotadas por revisores humanos para detectar resoluciones mal citadas o incompletas antes de su publicacion.
- Asistencia a asesores fiscales: integrar el modelo en una herramienta interna que, dado el texto de una resolucion, muestre al asesor la lista de articulos aplicables sin necesidad de leer el documento completo.
- Automatizacion de flujos de compliance: en pipelines de revision de expedientes, extraer las referencias normativas para comprobar que cada decision cita los articulos exigidos por la normativa interna.
- Investigacion academica en derecho tributario turco: analizar la evolucion de las citas normativas a lo largo del tiempo y detectar que articulos son los mas invocados en las resoluciones.
- Prototipado local en Apple Silicon: al ejecutarse con MLX en un Mac con Apple Silicon, permite desarrollar y validar el pipeline de extraccion sin depender de servicios en la nube ni de GPU dedicadas.

## Benchmarks y rendimiento

Todas las metricas son F1 core sobre la identidad ley+articulo (`kanun_no` + `madde`), calculadas con el motor de emparejamiento de referencias del proyecto, que expande rangos de articulos y resuelve nombres de ley. El articulo 413 de la VUK (ley 213), base legal citada habitualmente por las resoluciones, se excluye de ambos lados de todas las comparaciones.

Fidelidad de los pesos publicados (validacion, 50 resoluciones):

| Pesos | F1 | Precision | Recall | Misma lista que el adaptador |
|---|---:|---:|---:|---:|
| Base + adaptador LoRA (referencia) | 94,29 | 95,85 | 92,77 | — |
| Publicado bf16 fusionado (este repo) | 94,09 | 95,45 | 92,77 | 49 / 50 |
| Fusion 4-bit simple (no publicado) | 89,22 | 96,28 | 83,13 | 34 / 50 |

Conjunto de test reservado (200 resoluciones, medido una sola vez con base + adaptador LoRA, no re-medido con los pesos fusionados):

| Pesos | F1 [IC 95%] | Precision | Recall |
|---|---:|---:|---:|
| Base + adaptador LoRA | 93,10 [91,40; 94,68] | 93,68 | 92,53 |

El intervalo del 95% es un bootstrap a nivel de documento con 10.000 remuestreos. Las etiquetas de test proceden de la version final auditada del conjunto de referencia.

Rendimiento en tiempo de ejecucion (Apple M3 Ultra con 96 GB, mlx-lm 0.31.2, batch size 1, decodificacion greedy):

| Ejecucion | Latencia media / p50 / p95 (s) | Tokens de salida p50 / p95 | Prefill (tok/s) | Decode (tok/s) | Memoria pico |
|---|---|---|---:|---:|---:|
| Publicado bf16, validacion (50) | 5,42 / 4,46 / 12,55 | 114 / 419 | ~1.135 | 41,2 | 19,9 GB |
| Base + adaptador, test (200) | 4,85 / 3,81 / 8,36 | 108 / 301 | — | — | 9,5 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 19,9 GB en pico para los pesos publicados en bfloat16 (medido en un M3 Ultra de 96 GB); unos 9,5 GB para la ejecucion con base 4-bit + adaptador LoRA.
- GPU recomendadas: Apple Silicon con al menos 24-32 GB de memoria unificada para los pesos bf16; el modelo esta pensado para MLX, no para CUDA.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) con 24 GB o mas de memoria unificada; en GPU NVIDIA no es el formato nativo.
- Opciones de despliegue: mlx-lm (Python) y servidores compatibles con OpenAI como oMLX, pasando `"chat_template_kwargs": {"enable_thinking": false}` en cada peticion.
- Latencia y throughput estimados: en M3 Ultra con bf16, decodificacion de 41,2 tok/s y prefill de ~1.135 tok/s; latencia media de 5,42 s por resolucion (p95 de 12,55 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-9B ajustado, MLX bf16) | 9B | Evaluado hasta 10.240 tokens | F1 core 94,09 en validacion; 93,10 en test (con adaptador) | Apache 2.0 | Hugging Face, formato MLX |
| `mlx-community/Qwen3.5-9B-MLX-4bit` (base sin ajustar) | 9B | No disponible | No disponible para esta tarea | Apache 2.0 | Hugging Face, formato MLX |
| `Qwen/Qwen3.5-9B` (base sin ajustar) | 9B | No disponible | No disponible para esta tarea | Apache 2.0 | Hugging Face, safetensors |

No se han identificado en la informacion disponible otros modelos ajustados para extraccion de referencias legales en resoluciones tributarias turcas. Los dos modelos base son los unicos comparables directos y no hay datos publicados de su rendimiento en esta tarea concreta.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en turco y sobre resoluciones tributarias turcas; no se ha probado en otros dominios legales ni en otros idiomas.
- Las entradas de mas de 10.240 tokens (prompt incluido) no se han probado; los documentos mas largos pueden truncarse o degradar la extraccion.
- Debe usarse el prompt de sistema exacto de `system_prompt.txt` y el mensaje de usuario debe contener solo el texto de la resolucion, sin instrucciones adicionales.
- Es obligatorio desactivar el modo de razonamiento (`enable_thinking=False`); con el activado, el modelo emite texto de "Thinking Process" en lugar de JSON y se corta en el limite de tokens.
- La decodificacion debe ser greedy (temperatura 0); no se han validado otros parametros de muestreo.
- Los pesos publicados estan en bfloat16 (unos 17 GB), por lo que no caben en Mac con menos de 24 GB de memoria unificada; la fusion a 4 bits degrada el recall de 92,77 a 83,13 en validacion.
- El modelo puede alucinar referencias legales o inventar numeros de articulo; no se han publicado tasas de alucinacion especificas, pero la precision de 95,45 en validacion implica que existe un porcentaje no nulo de falsos positivos.
- El ajuste se realizo con 500 resoluciones de entrenamiento; la generalizacion a estilos de redaccion o administraciones tributarias no representadas en el conjunto de referencia es incierta.
- Las metricas de test (200 resoluciones) se midieron con el adaptador LoRA, no con los pesos fusionados publicados; la validacion indica que los pesos fusionados reproducen el adaptador en 49 de 50 resoluciones, pero no se ha verificado en test.
- No hay datos de rendimiento en hardware distinto de Apple Silicon (M3 Ultra), por lo que las latencias y el throughput en otras maquinas pueden diferir sustancialmente.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que el uso de las resoluciones tributarias y las anotaciones cumple con la normativa aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barandncgz72/qwen3.5-9b-turkish-tax-ruling-law-reference-extractor-mlx
- Modelo base en MLX 4-bit: https://huggingface.co/mlx-community/Qwen3.5-9B-MLX-4bit
- Modelo base original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Prompt de sistema: https://huggingface.co/barandncgz72/qwen3.5-9b-turkish-tax-ruling-law-reference-extractor-mlx/blob/main/system_prompt.txt
