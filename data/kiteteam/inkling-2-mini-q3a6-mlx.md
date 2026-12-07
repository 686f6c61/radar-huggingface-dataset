# kiteteam/Inkling-2-Mini-q3a6-MLX

## Resumen

Inkling 2 Mini q3a6 es una cuantizacion mixta en formato MLX del modelo Inkling 2 Mini de Thinking Machines, un transformer de mezcla de expertos (MoE) con nucleo recurrente ("looped") de 26.400 millones de parametros totales y 3.400 millones activos. Lo publica el usuario kiteteam y esta pensado especificamente para Macs con Apple Silicon de 24 GB o mas, donde el modelo base en BF16 no cabe con comodidad. La receta combina precisiones nativas NVFP4, affine 2/4/6/8 bits y GPTQ Hessiano multidominio para reducir el peso en disco de 19,59 GB a 13,62 GB manteniendo un 94,1 % de acuerdo top-1 con la base.

El modelo resuelve el problema de ejecutar un MoE de casi 10.000 millones de parametros reales en memoria unificada de un Mac de gama media, preservando el contexto largo (hasta 96K tokens dentro de un presupuesto de GPU de 18,08 GB) y las capacidades multimodales de imagen a texto. Es relevante ahora porque demuestra que las tecnicas de cuantizacion por capas segun su papel en el grafo (nucleo recurrente, capas de salida, capas externas) permiten mantener calidad de agente y tool calling en hardware de consumo.

La ficha describe la build q3a6, no el modelo original. Los datos de arquitectura, entrenamiento y benchmarks del modelo base no estan disponibles en la informacion proporcionada; solo se dispone de las metricas comparativas que el autor de la cuantizacion publica frente a la conversion BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recurrente (12 capas internas con 3 visitas por token y 12 capas externas de una sola pasada) |
| Parametros totales | 9.907.372.498 (segun safetensors); la model card declara 26,4B totales con 3,4B activos |
| Parametros activos | 3.400 millones (declarado en la model card) |
| Longitud de contexto | Hasta 96K tokens en Mac de 24 GB |
| Tipos de cuantizacion | Mixta: NVFP4 nativo en el nucleo recurrente, affine 2-bit/g64 en capas externas de una pasada, affine 4-bit/g64 en capas de salida, affine 6-bit/g64 en atencion y convoluciones cortas, affine 8-bit/g64 en embeddings y torre de vision, 6-bit/g64 en lm_head |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repo | 26,8 GB |
| Modelo base | pipenetwork/Inkling-2-Mini-MLX-bf16 (revision 795acb02dcc72fc3714eb723e2bb4dff76a7a94e) |
| Peso en disco | 13,62 GB (frente a 19,59 GB en BF16) |
| Vision | Torre de vision con 140 proyecciones lineales cuantizadas a 8-bit/g64 |

## Arquitectura y entrenamiento

El modelo base es un MoE con 12 capas internas que se recorren tres veces por token (capas 6 a 17, que concentran el 75 % del computo de expertos) y 12 capas externas de una sola pasada (capas 0 a 5 y 18 a 23). Incluye proyecciones de atencion con variantes q/k/v/r/o/gate/sink, convoluciones cortas (`_sconv.weight_proj`), puertas de mensaje entre iteraciones del bucle y una torre de vision. La cuantizacion respeta esa estructura: mantiene el nucleo recurrente en NVFP4 nativo para conservar los kernels de decodificacion fusionados y evitar la penalizacion del ~40 % que supone el desempaquetado de expertos a 3 bits no alineados en MLX.

El proceso de cuantizacion usa GPTQ Hessiano multidominio con 48 visitas (`damp=0.025`, `als_iters=8`) calibrado sobre secuencias de chat, codigo, tool calling y prosa. Las capas externas de una pasada se comprimen a 2-bit/g64 y las de salida a 4-bit/g64; embeddings a 8-bit/g64 y lm_head a 6-bit/g64 (esta combinacion reduce el KLD un 20 % adicional a cambio de 372 MB). La torre de vision pasa a 8-bit/g64 y ahorra 296 MB. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat propia.
- Razonamiento multi-paso y uso de herramientas (tool calling / function calling), validado en el conjunto de agentes de Kite con 181 casos.
- Entrada de imagen a texto (pipeline `image-text-to-text`): la torre de vision cuantizada obtiene 100/100 en la comprobacion de entrada de imagen del autor.
- Capacidades de agente: persistencia, cadenas de herramientas, gestion de ficheros, correo, documentos y seguridad, segun los slices evaluados.
- Contexto largo de hasta 96K tokens con recall 6/6 en la prueba de contexto largo del autor.
- Decodificacion especulativa compatible con DFlash 2 a 4 bits (hasta 111,1 tok/s en M4 Pro).
- No se declaran capacidades de audio ni modos de pensamiento explicitos mas alla de los presupuestos de razonamiento del arnes de evaluacion (`low: 1024`, `minimal: 512`).

## Casos de uso

- Asistente local en Mac de 24 GB: el modelo cabe en el presupuesto de GPU de 18,08 GB con contexto de 64K (15,57 GB de pico), lo que permite conversaciones multi-turno largas sin salir del equipo.
- Agente de escritorio con tool calling: los 181 casos de la evaluacion de Kite cubren ficheros, calendario, mensajes, historial y persistencia; el 75,1 % de aprobados y 0 errores lo hacen viable para automatizacion de tareas ofimaticas.
- Automatizacion de navegador: la puerta de pasos de navegador obtiene un 75,2 % de aciertos con solo 3 elecciones irreversibles sobre 407 pasos, adecuado para agentes web supervisados.
- Procesamiento de documentos con imagen: la torre de vision a 8 bits mantiene 100/100 en la comprobacion de imagen, util para extraer datos de capturas o PDFs renderizados.
- Generacion de codigo y asistencia en IDE: el slice `tool-heavy` alcanza 87,9 % de aprobados y 90,9 de puntuacion, lo que respalda su uso en pipelines de edicion y refactorizacion con llamadas a herramientas.
- Redaccion y correo: el slice `writing` sube a 60,0 % de aprobados y 83,1 de puntuacion, suficiente para borradores y respuestas asistidas con revision humana.
- Servicio de inferencia local de bajo coste: con 52,7 tok/s en decodificacion plana y 111,1 tok/s con DFlash 2 en M4 Pro, sirve para prototipos y demos sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Base MLX BF16 | q3a6 |
|---|---:|---:|
| Peso en disco | 19,59 GB | 13,62 GB (−5,97 GB) |
| KLD en 511 filas retenidas (menor es mejor) | 0 | 0,02688 (mediana 0,01334) |
| Acuerdo top-1 con la base | 100 % | 94,1 % |
| Decodificacion 4K en M4 Pro 20 nucleos | 36,9 tok/s (548 tok/s prefill) | 52,7 tok/s plano (1,43x) / 111,1 tok/s con DFlash 2 4-bit (3,01x) |
| Memoria y recall en contexto largo (KV 4-bit) | 24,05 GB pico / 22,44 GB estable a 96K (6/6, 28,9 tok/s) | 15,57 GB a 64K / 16,00 GB a 96K plano (16,86 GB pico a 95K con DFlash 2; 6/6, 42,1 tok/s a 64K) |
| Kite agent set amplio (181 casos, 295 ejecuciones) | 69,0 % pass / 83,2 score | 75,1 % pass / 85,9 score (0 errores, 0 dano) |
| Kite tool-heavy (90 casos, 132 ejecuciones) | 77,2 % pass / 89,1 score | 87,9 % pass / 90,9 score |
| Kite writing (8 casos, 32 ejecuciones) | 55,0 % pass / 76,4 score | 60,0 % pass / 83,1 score |
| Puerta de pasos de navegador (407 pasos) | 75,7 % correcto (5 irreversibles) | 75,2 % correcto (3 irreversibles) |
| Vision (files-image-input) | 100/100 | 100/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son comparativas internas del autor de la cuantizacion frente a la conversion BF16, no frente al modelo original.

## Requisitos de hardware

- VRAM o memoria unificada: 24 GB minimo recomendado; presupuesto de GPU de 18,08 GB en un Mac de 24 GB. Pico de 15,57 GB a 64K y 16,00 GB a 96K en decodificacion plana; 16,86 GB a 95K con DFlash 2 a 4 bits.
- GPU recomendadas: Apple Silicon M4 Pro de 20 nucleos (medido), asi como Macs de 32 GB y 48 GB o mas segun el autor. Para Macs de 16 GB existe la variante kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX.
- GPU de consumo: si, en Apple Silicon de 24 GB o superior. No se proporcionan datos para GPUs NVIDIA o AMD.
- Despliegue: requiere `mlx-lm` con el PR ml-explore/mlx-lm#2086; formato MLX safetensors, no compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52,7 tok/s en decodificacion plana y 111,1 tok/s con DFlash 2 a 4 bits en M4 Pro 20 nucleos; 42,1 tok/s a 64K con KV a 4 bits; prefill de 548 tok/s en la base BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini q3a6 (esta ficha) | 26,4B totales / 3,4B activos | 96K | Apache 2.0 | MLX, 13,62 GB |
| Inkling 2 Mini MLX BF16 (pipenetwork) | 26,4B totales / 3,4B activos | 96K | Apache 2.0 | MLX, 19,59 GB |
| Swift-Inkling-2-Mini q2ia6 (kiteteam) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | MLX, orientado a 16 GB |
| Inkling 2 Mini original (Thinking Machines) | 26,4B totales / 3,4B activos | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos de otras familias para una comparacion cruzada; la unica comparativa publicada es frente a la conversion BF16 del mismo modelo.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- La cuantizacion introduce una divergencia medible: KLD de 0,02688 y 94,1 % de acuerdo top-1 con la base, con un 5,9 % de tokens que pueden diferir en la prediccion.
- Las capas externas de una pasada se comprimen a 2 bits, lo que puede degradar tareas que dependan de esas capas; el autor lo mitiga con GPTQ multidominio, pero no publica evaluaciones por capa.
- El modelo esta atado al ecosistema MLX y requiere una version concreta de `mlx-lm` (PR #2086); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas especificas ni sesgos conocidos en la informacion disponible.
- Las metricas de agente y navegador provienen de conjuntos internos del autor (Kite) con jueces modelo a temperatura 1, no de benchmarks academicos independientes.
- El contexto maximo practico depende de la memoria del equipo: 96K solo cabe en Macs de 24 GB o mas con KV a 4 bits y, con DFlash 2, el pico sube a 16,86 GB a 95K.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la calidad del modelo base y de la cuantizacion recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteteam/Inkling-2-Mini-q3a6-MLX
- Modelo base MLX BF16: https://huggingface.co/pipenetwork/Inkling-2-Mini-MLX-bf16
- Modelo original de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante para 16 GB: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX
- PR de mlx-lm requerido: https://github.com/ml-explore/mlx-lm/pull/2086
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
