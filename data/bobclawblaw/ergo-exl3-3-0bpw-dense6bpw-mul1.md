# BobClawblaw/Ergo-EXL3-3.0bpw-dense6bpw-mul1

## Resumen

Ergo-EXL3-3.0bpw-dense6bpw-mul1 es una cuantizacion EXL3 calibrada con Hessiano del modelo base Amazon-FMR/Ergo-bf16, un transformer MoE de gran escala (214.896.951.040 parametros totales, 1,1 billones segun la model card, 55B activos) desarrollado por Amazon FMR. El checkpoint reduce el peso original de 2,06 TiB a 404,54 GiB mediante una asignacion mixta de bits: 3,00 bpw para los expertos enrutados del MoE y 6,00 bpw para las proyecciones densas (atencion, MLP de la capa 0 y expertos compartidos). El objetivo declarado es servir la ventana nativa completa de 1.048.576 tokens en una unica maquina Apple Silicon de 512 GB.

La relevancia de esta ficha es doble. Por un lado, demuestra que es posible mantener una ventana de contexto de 1M tokens con perdida de perplejidad de solo +0,518% respecto al modelo en BF16 sobre un solo Mac Studio M5 Ultra de 512 GB. Por otro, ilustra una tecnica de cuantizacion selectiva por tipo de capa (routed MoE a 3 bpw, densas a 6 bpw) que reduce el espacio en disco un 30,6% frente al MXFP4 oficial de Amazon (583,1 GiB) con menor divergencia KL.

El modelo esta pensado para despliegue local de altas prestaciones en hardware Apple con el motor TensorFold (rama Metal 4) y el drafter especulativo Ergo-dspark. No es un checkpoint para GPU CUDA convencional ni para entornos de inferencia estandar como vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 64 capas, 256 expertos enrutados por capa mas experto compartido; atencion densa |
| Parametros totales | 214.896.951.040 (segun safetensors); la model card declara 1,1T totales / 55B activos |
| Parametros activos | 55B (declarado en la model card) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 `mul1` con `--adaptive-eb`: 3,00 bpw en expertos enrutados MoE y 6,00 bpw en proyecciones densas; embeddings en FP32, `output.weight` en BF16 (cuantizado a Q8/64 al cargar), routers y normas en FP32 |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (license: other) |
| Formato de pesos | safetensors (65 shards, 404,54 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 64 capas con 256 expertos enrutados por capa mas un experto compartido, y una ventana de contexto nativa de 1M tokens. La model card declara 1,1 billones de parametros totales y 55B activos, aunque el recuento real de safetensors del checkpoint cuantizado es de 214.896.951.040 parametros; esta discrepancia no se explica en la informacion disponible. No se detallan en la informacion proporcionada los datos de entrenamiento (numero de tokens, composicion del corpus) ni si hubo RLHF o DPO; la model card solo menciona que Ergo esta entrenado con un esfuerzo de razonamiento fijo, lo que explica que el modo thinking desactivado rinda peor en pruebas de logica.

La innovacion tecnica de este checkpoint es la cuantizacion EXL3 calibrada con Hessiano y codebook `mul1`, con escalado adaptativo de presupuesto de error (`--adaptive-eb`). La asignacion de bits es asimetrica por funcion: los 63 niveles MoE (L01-L63) con sus 256 expertos (`up_proj` y `down_proj`) van a 3,00 bpw uniforme, mientras que las 64 proyecciones de atencion (`wqkv`, `wo`), el MLP denso de la capa 0 y los 63 expertos compartidos van a 6,00 bpw. Permanecen sin cuantizar en FP32 o BF16 los embeddings (`tok_embeddings.weight` en FP32), la cabeza de salida (`output.weight` en BF16, cuantizada a Q8/64 al cargar), las normas, los escalares `expert_output_norm.scale`, las escalas residuales esfericas y los 63 routers MoE (`gate_kernel`, `router_bias`). El resultado se ejecuta sobre el kernel Metal 4 EXL3 residente en L1 de TensorFold, con KV cache global `k8v4` y decodificacion especulativa mediante Ergo-dspark.

## Capacidades

- Generacion de texto y razonamiento con modo thinking nativo (etiquetas think); el modo thinking fijo es el que obtiene mejores resultados en las pruebas del autor (10/10 en logica frente a 8/10 sin thinking).
- Generacion de codigo, incluido codigo ensamblador para `linux-x86` y `apple-silicon` (4/4 en la prueba de codegen del autor, con binarios Mach-O verificados).
- Tool calling y function calling: 5/5 herramientas superadas y 18/18 en salida estructurada con validacion por regex (rechazo con HTTP 400 ante regex invalida).
- Razonamiento multi-turno y agentico: prueba `hermes` de 12K a 24K tokens superada con 4/4 modulos de trail y 0 repeticiones.
- Contexto largo nativo de 1M tokens con KV cache `k8v4`, adecuado para documentos extensos y conversaciones de muchas vueltas.
- Decodificacion especulativa con Ergo-dspark: paridad exacta 4/4 y aceleracion de 1,40x en texto y 1,50x en codigo.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible; la model card no menciona capacidades multimodales.

## Casos de uso

- Analisis de repositorios completos en local: con 1M tokens de contexto y 404,54 GiB en disco, el modelo puede ingerir un arbol de codigo extenso y razonar sobre el sin fragmentacion, algo inviable en checkpoints de contexto corto desplegados en un solo equipo.
- Asistente de desarrollo con tool calling: la superacion de 5/5 herramientas y 18/18 pruebas de salida estructurada permite integrarlo en pipelines que invocan compiladores, linters o APIs internas mediante function calling validado.
- Generacion de codigo de bajo nivel y portabilidad: la prueba de codegen con verificacion de binarios Mach-O para `linux-x86` y `apple-silicon` lo hace util para tareas de traduccion entre arquitecturas y generacion de ensamblador.
- Atencion al cliente con contexto largo: la ventana de 1M tokens y la cache de prompt de 4 GiB permiten mantener historiales de conversacion muy extensos con TTFT en cache caliente de 0,494 s frente a 7,374 s en frio.
- Procesamiento de documentacion legal o tecnica en una sola pasada: la ventana nativa de 1M tokens evita tecnicas de retrieval sobre corpus que quepan en contexto, con perplejidad practicamente identica al BF16 (+0,518%).
- Investigacion y evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible de cuantizacion mixta MoE/densa con metricas FP64 publicadas (KL, acuerdo top-1 y top-5, perplejidad) sobre 65.472 tokens reservados.
- Despliegue de agentes multi-paso en estacion de trabajo Apple: el rendimiento sostenido de 26-38 tok/s en texto, codigo, estructurado y listas, con prefill de 736-801 tok/s en chunks de 4K a 32K, permite bucles agenticos locales sin depender de la nube.

## Benchmarks y rendimiento

La model card publica una comparacion en FP64 sobre el vocabulario completo de 262.144 tokens con 65.472 tokens reservados estrictamente disjuntos:

| Metrica | MXFP4 oficial (Amazon-FMR/Ergo) | 3.00bpw + 6bpw (este modelo, 1M) | 3.21bpw + 6bpw (131K) | 4.0bpw mcg (2x Mac) |
|---|---:|---:|---:|---:|
| Huella en disco | 583,1 GiB | 404,54 GiB (65 shards) | 431,54 GiB | 553 GiB |
| Cabe en un Mac de 512 GB | No | Si, 1M `k8v4` (440,0 GiB wired) | Si, 131K `i8` (445,2 GiB wired) | No (2x Mac) |
| KL forward global (menor mejor) | 0,0270 | 0,01643 (1,64x menor que MXFP4) | 0,01447 | 0,00811 |
| Acuerdo top-1 (mayor mejor) | 95,87% | 95,05% | 95,38% | 96,45% |
| Acuerdo top-5 (mayor mejor) | no disponible | 99,940% | 99,950% | 99,979% |
| Perplejidad (gold 5,5435, menor mejor) | no disponible | 5,5722 (+0,518%) | 5,5755 (+0,575%) | 5,5549 (+0,206%) |

Rendimiento medido en un M5 Ultra de 512 GB con TensorFold `ergo-metal-showcase` @ `a5c02fe58`, KV `k8v4`, densas Q8/64 y Ergo-dspark:

| Prueba | Resultado |
|---|---|
| TTFT con prompt corto ("Hello there") | 364-369 ms (frio, caliente y thinking) |
| Logica con thinking activo (max_tokens=50176) | 10/10 (100%) a 28,4-33,8 tok/s, 0 cortes y 0 fugas |
| Logica sin thinking (max_tokens=4096) | 8/10 (0 cortes; esfuerzo de razonamiento fijo) |
| Prefill en frio por chunks de 8.192 filas | 4K: 736,6 tok/s; 8K: 792,1; 16K: 801,0; 32K: 775,8 |
| Agentico multi-turno (`hermes`, 12K->24K) | 4/4 modulos, 0 repeticiones, 12,6K a 743,4 tok/s, 68,4% de cache caliente |
| Relato creativo (500 palabras) | Directo: 553 palabras a 24,4 tok/s; thinking: 500 palabras a 30,3 tok/s |
| Codegen en ensamblador (`linux-x86` + `apple-silicon`) | 4/4 a 29,3 tok/s (directo y thinking) |
| Cadena de 4 turnos (hello -> relato -> x86 -> arm64) | 4/4 (hello 369 ms; relato 499 palabras a 29,9 tok/s; binarios Mach-O verificados) |
| Ruler fresca / despues (c=1) | prosa 26,4->26,2; codigo 38,5->38,4; estructurado 32,6->32,5; listas 32,7->32,4 tok/s (TTFT 0,13-0,42 s) |
| Salida estructurada y tool calling | 18/18 (12/12 drafted == plain, regex invalida -> 400); 5/5 herramientas |
| Paridad especulativa (Ergo-dspark) | Exacta 4/4 (29,8 vs 21,3 tok/s, 1,40x; codigo 31,9 tok/s, 1,50x) |
| Determinismo de muestreo y cache multi-turno | 9/9 muestreo; turnos: 0,494 s caliente vs 7,374 s frio, 5.491/5.590 cacheados |

## Requisitos de hardware

- VRAM/RAM: el checkpoint requiere 404,54 GiB en disco y, con KV `k8v4` de 1M tokens, cache de prompt de 4 GiB y prefill de 8.192 filas, deja 440,0 de 450,6 GiB wired en un Mac de 512 GB con unos 72 GiB de margen para macOS y 0 pageouts.
- GPU recomendadas: Apple M5 Ultra con 512 GB de memoria unificada (unica configuracion validada por el autor para 1M de contexto). La variante hermana de 3,21 bpw cabe en un solo Mac con contexto de 131K; la de 4,0 bpw requiere 2x M5 Ultra.
- GPU consumer: no cabe en ninguna GPU consumer (RTX 4090, etc.) ni en configuraciones CUDA de 80 GB; el checkpoint esta disenado para memoria unificada Apple.
- Opciones de despliegue: motor TensorFold (rama `ergo-metal-showcase` @ `a5c02fe58`) con `tensorfold-native`; variables `TF_ERGO_KV_QUANT=k8v4` y `TF_ERGO_DENSE_QUANT=q8_64`; drafter Ergo-dspark. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 364-369 ms en prompt corto y 0,13-0,42 s en Ruler; decodificacion de 24,4-38,5 tok/s segun tarea; prefill de 736,6-801,0 tok/s; aceleracion especulativa de 1,40x-1,50x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella | Calidad (KL / perplejidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ergo-EXL3-3.0bpw (este) | 214,9B (1,1T declarados) | 1M | 404,54 GiB | KL 0,01643; ppl +0,518% | amazon-ergo-open-weight-license | Hugging Face |
| Amazon-FMR/Ergo (MXFP4 oficial) | mismo base | no disponible | 583,1 GiB | KL 0,0270; top-1 95,87% | amazon-ergo-open-weight-license | Hugging Face |
| Ergo-EXL3-3.21bpw + 6bpw | mismo base | 131K | 431,54 GiB | KL 0,01447; ppl +0,575% | amazon-ergo-open-weight-license | Hugging Face |
| Ergo-EXL3-4.0bpw mcg | mismo base | 1M | 553 GiB (2x Mac) | KL 0,00811; ppl +0,206% | amazon-ergo-open-weight-license | Hugging Face |

No se dispone de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta disenado y validado exclusivamente para Apple Silicon con el motor TensorFold; no hay soporte documentado para CUDA, vLLM, llama.cpp u otros runners, lo que limita su portabilidad.
- El modo thinking desactivado rinde notablemente peor (8/10 frente a 10/10 en logica) porque Ergo se entrena con esfuerzo de razonamiento fijo; usarlo sin thinking degrada tareas de razonamiento.
- La discrepancia entre los 214,9B parametros de safetensors y los 1,1T totales / 55B activos declarados en la model card no se explica en la informacion disponible y debe verificarse antes de asumir capacidades.
- La cuantizacion introduce una perdida medible: +0,518% de perplejidad y 95,05% de acuerdo top-1 frente al BF16, con divergencia KL de 0,01643.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad en la informacion proporcionada; el riesgo de alucinacion no esta cuantificado.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue mas alla de lo observado en las pruebas del autor.
- La licencia amazon-ergo-open-weight-license es de tipo "other"; deben revisarse sus terminos en LICENSE.md antes de cualquier uso comercial.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y fue creado el 2026-12-11; es un artefacto reciente sin validacion independiente de la comunidad.
- El rendimiento medido (24-38 tok/s) depende de la configuracion exacta de TensorFold, del drafter Ergo-dspark y de la cache de prompt; sin ellos el throughput baja (21,3 tok/s en texto sin especulacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ergo-EXL3-3.0bpw-dense6bpw-mul1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial de Amazon: https://huggingface.co/Amazon-FMR/Ergo
- Drafter especulativo Ergo-dspark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Recipe flagship para un solo Mac con 1M de contexto: https://github.com/BobClawblaw/ergo-exl3-3bpw-m5-ultra
- Recipe hermana de maxima fidelidad (3,21 bpw + 6,0 bpw): https://github.com/BobClawblaw/ergo-exl3-m5-ultra
- Pesos de la variante 3,21 bpw: https://huggingface.co/BobClawblaw/Ergo-EXL3-3.21bpw-dense6bpw-mul1
- Recipe para 2x M5 Ultra (4,0 bpw mcg, 1M): https://github.com/BobClawblaw/ergo-exl3-2x-m5-ultra
- Pesos de la variante 4,0 bpw mcg: https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg
- Motor TensorFold, rama Metal 4: https://github.com/BobClawblaw/TensorFold/tree/ergo-metal-showcase
- Informe de evaluacion: https://huggingface.co/BobClawblaw/Ergo-EXL3-3.0bpw-dense6bpw-mul1/blob/main/eval_report.json
- Licencia: https://huggingface.co/BobClawblaw/Ergo-EXL3-3.0bpw-dense6bpw-mul1/blob/main/LICENSE.md
