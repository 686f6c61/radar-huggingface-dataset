# BobClawblaw/Ergo-EXL3-3.0bpw-dense6bpw-mul1

## Resumen

Ergo-EXL3-3.0bpw-dense6bpw-mul1 es una cuantización EXL3 calibrada con Hessian del modelo Amazon-FMR/Ergo-bf16, un modelo de mezcla de expertos (MoE) de aproximadamente 1,1 billones de parámetros totales y 55.000 millones activos, con 64 capas, 256 expertos enrutados por capa más un experto compartido y una ventana de contexto nativa de 1.048.576 tokens (1M). El autor de la cuantización es BobClawblaw y el modelo base pertenece a Amazon-FMR.

La pieza se ha diseñado específicamente como checkpoint "flagship" para servir el contexto completo de 1M en un único Mac Studio con Apple M5 Ultra de 512 GB de memoria unificada, ocupando 404,54 GiB repartidos en 65 shards. La cuantización aplica 3,00 bits por peso a los expertos enrutados y 6,00 bits por peso a las proyecciones densas, con codebook `mul1` y escalado adaptativo de presupuesto de error (`--adaptive-eb`).

Su relevancia radica en que reduce el peso en disco un 30,6 % respecto a la cuantización oficial MXFP4 de Amazon (583,1 GiB frente a 404,54 GiB) manteniendo un delta de perplejidad de solo +0,518 % sobre el modelo en BF16, lo que permite ejecutar un modelo de escala frontera con contexto de un millón de tokens en hardware de consumo profesional (Apple Silicon) sin recurrir a clústeres multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 64 capas, 256 expertos enrutados por capa y 1 experto compartido |
| Parametros totales | 214.896.951.040 según metadatos del Hub (la model card indica ~1,1T totales; discrepancia no resuelta) |
| Parametros activos | ~55.000 millones (55B), según la model card |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | EXL3: 3,00 bpw en expertos enrutados (uniforme, `mul1`, `--adaptive-eb`) + 6,00 bpw en proyecciones densas; capas FP32/BF16 sin cuantizar en embeddings, output, normas y routers |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (licencia "other" en el Hub) |
| Formato de pesos | safetensors (65 shards, 404,54 GiB) |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo-bf16 es un transformer de tipo MoE con 64 capas, 256 expertos enrutados por capa y un experto compartido adicional, con un total de aproximadamente 1,1 billones de parámetros y 55.000 millones activos por token. La ventana de contexto nativa es de 1.048.576 tokens. La model card del modelo cuantizado no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco describe innovaciones de entrenamiento del modelo base. Sí indica que Ergo está entrenado con "esfuerzo de razonamiento fijo" (fixed reasoning effort), lo que explica que el modo thinking sea necesario para obtener el rendimiento completo en tareas lógicas.

La cuantización EXL3 se ha calibrado con matrices Hessian y un presupuesto de error adaptativo (`--adaptive-eb`). Las 64 proyecciones de atención (`wqkv`, `wo`), la MLP densa de la capa 0 y los expertos compartidos de las 63 capas restantes se cuantizan a 6,00 bpw; los 256 expertos enrutados de las capas 1 a 63 se cuantizan a 3,00 bpw uniforme. Permanecen sin cuantizar en FP32 o BF16 los embeddings (`tok_embeddings.weight` en FP32), la cabeza de salida (`output.weight` en BF16, cuantizada a Q8/64 al cargar con `TF_ERGO_DENSE_QUANT=q8_64`), las normas, los escalares de salida por experto y todos los routers (`gate_kernel`, `router_bias`). El resultado se ejecuta sobre el kernel EXL3 de TensorFold para Metal 4, con decodificación especulativa opcional mediante el drafter `Amazon-FMR/Ergo-dspark` (6,48 GB en BF16, cargado como 2,94 GiB en Q4/64).

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) de esfuerzo fijo; con thinking activado obtiene 10/10 en pruebas de lógica del harness del autor, frente a 8/10 con thinking desactivado.
- Contexto largo real de hasta 1.048.576 tokens, con cuantización KV `k8v4` y caché de prompt de 4 GiB en configuración de un solo Mac.
- Generación de código, incluyendo ensamblador para `linux-x86` y `apple-silicon` (4/4 en las pruebas del autor, con binarios Mach-O verificados).
- Tool calling y function calling estructurado: 5/5 herramientas y 18/18 pruebas de salida estructurada superadas.
- Razonamiento agéntico multi-turno: 4/4 módulos de trail sin repeticiones en una sesión de 12K a 24K tokens.
- Generación creativa de historias largas (500 palabras en modo directo y en modo thinking).
- Capacidades multilingües: no disponibles (la model card no las documenta).
- Visión y audio: no disponibles (no se mencionan en la información proporcionada).

## Casos de uso

- Servicio de contexto de 1M tokens en un único Mac Studio M5 Ultra de 512 GB: el checkpoint está optimizado para cargar los 1.048.576 tokens completos con KV `k8v4` y 440,0 GiB cableados, lo que permite analizar repositorios enteros, libros o expedientes legales sin trocear el contexto.
- Asistente de programación con contexto de repositorio completo: al caber el árbol de fuentes y el historial de conversación en 1M tokens, el modelo puede razonar sobre dependencias cruzadas y generar código consistente con el estilo del proyecto.
- Generación de código de bajo nivel y ensamblador: las pruebas del autor muestran 4/4 en generación de ensamblador x86 y ARM64 con binarios Mach-O verificados, útil en pipelines de compilación cruzada y análisis de binarios.
- Agentes autónomos multi-turno con tool calling: el modelo supera 5/5 herramientas y 18/18 pruebas de salida estructurada, lo que permite integrarlo en flujos de orquestación que encadenan llamadas a APIs y validan respuestas con esquemas.
- Procesamiento de documentos extensos con salida estructurada: combinando la ventana de 1M con salida JSON validada (el harness devuelve 400 ante regex inválidas), sirve para extracción de datos de contratos, informes o registros.
- Razonamiento matemático y lógico de alta precisión: con thinking activado y hasta 50.176 tokens de salida, obtiene 10/10 en las pruebas de lógica del harness, adecuado para verificación formal y resolución de problemas paso a paso.
- Despliegue en local sin nube para datos sensibles: al ejecutarse íntegramente en Apple Silicon con Metal 4 y sin pageouts, cumple requisitos de soberanía de datos en entornos sanitarios, jurídicos o financieros.

## Benchmarks y rendimiento

Evaluación en FP64 sobre 65.472 tokens held-out disjuntos con el vocabulario completo de 262.144 tokens:

| Metrica | MXFP4 oficial (Amazon-FMR/Ergo) | 3.00bpw + 6bpw (este modelo, 1M) | 3.21bpw + 6bpw (131K) | 4.0bpw mcg (2x Mac) |
|---|---:|---:|---:|---:|
| Huella en disco | 583,1 GiB | 404,54 GiB (65 shards) | 431,54 GiB | 553 GiB |
| Cabe en un Mac de 512 GB | No | Sí, 1M `k8v4` (440,0 GiB cableados) | Sí, 131K `i8` (445,2 GiB) | No (2x Mac) |
| KL forward global (menor mejor) | 0,0270 | 0,01643 (1,64x menor que MXFP4) | 0,01447 | 0,00811 |
| Acuerdo top-1 (mayor mejor) | 95,87 % | 95,05 % | 95,38 % | 96,45 % |
| Acuerdo top-5 (mayor mejor) | no disponible | 99,940 % | 99,950 % | 99,979 % |
| Perplejidad (gold 5,5435) | no disponible | 5,5722 (+0,518 %) | 5,5755 (+0,575 %) | 5,5549 (+0,206 %) |

Rendimiento medido con `tensorfold-native` en un M5 Ultra de 512 GB, KV `k8v4`, `Ergo-dspark` y prefill de 8.192 filas:

| Prueba | Resultado |
|---|---|
| TTFT con prompt corto ("Hello there") | 364-369 ms en frío, caliente y thinking |
| Lógica con thinking (máx. 50.176 tokens) | 10/10 (100 %) a 28,4-33,8 tok/s |
| Lógica sin thinking (máx. 4.096 tokens) | 8/10 |
| Prefill en frío por bloques de 8.192 | 4K: 736,6; 8K: 792,1; 16K: 801,0; 32K: 775,8 tok/s |
| Agente multi-turno (12K a 24K) | 4/4, 743,4 tok/s, 68,4 % de caché caliente |
| Historia de 500 palabras | 24,4 tok/s directo; 30,3 tok/s con thinking |
| Ensamblador x86 y Apple Silicon | 4/4 a 29,3 tok/s |
| Salida estructurada y tool calling | 18/18 y 5/5 |
| Ruler tras la prueba (c=1) | prosa 26,4→26,2; código 38,5→38,4; estructurado 32,6→32,5; listas 32,7→32,4 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 404,54 GiB de pesos en disco y 440,0 GiB cableados en la configuración de referencia con KV `k8v4` de 1M tokens, caché de prompt de 4 GiB, prefill de 8.192 filas y unos 72 GiB de margen para macOS.
- GPU recomendada: Apple M5 Ultra con 512 GB de memoria unificada (configuración objetivo). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no en tarjetas con 24 GB o 48 GB; requiere un Mac Studio de 512 GB o un sistema multi-GPU con al menos 553 GiB (variante 4,0 bpw en 2x M5 Ultra).
- Opciones de despliegue: `tensorfold-native` (rama `ergo-metal-showcase` de BobClawblaw/TensorFold, commit `a5c02fe58`) sobre Metal 4; drafter especulativo `Amazon-FMR/Ergo-dspark`; recetas en recipes.c21r.com. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 364-369 ms con prompt corto; prefill de 736-801 tok/s; decodificación de 24-38 tok/s según tarea; 743,4 tok/s en agente multi-turno con caché caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella en disco | KL forward | Cabe en 1 Mac de 512 GB | Licencia |
|---|---|---|---|---|---|---|
| MXFP4 oficial (Amazon-FMR/Ergo) | ~1,1T totales / 55B activos | 1M | 583,1 GiB | 0,0270 | No | amazon-ergo-open-weight-license |
| Este modelo (EXL3 3.00bpw + 6bpw) | ~1,1T totales / 55B activos | 1M | 404,54 GiB | 0,01643 | Sí | amazon-ergo-open-weight-license |
| EXL3 3.21bpw + 6bpw (hermana) | ~1,1T totales / 55B activos | 131K | 431,54 GiB | 0,01447 | Sí (131K `i8`) | amazon-ergo-open-weight-license |
| EXL3 4.0bpw mcg (2x Mac) | ~1,1T totales / 55B activos | 1M | 553 GiB | 0,00811 | No (2x Mac) | amazon-ergo-open-weight-license |

No se dispone de comparación con modelos de otros fabricantes de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado con esfuerzo de razonamiento fijo: sin thinking activado, el rendimiento en lógica cae a 8/10 frente a 10/10 con thinking.
- Licencia `amazon-ergo-open-weight-license`: es una licencia "other" del modelo base; deben revisarse los términos del archivo LICENSE.md antes de cualquier uso comercial.
- El modelo base pertenece a Amazon-FMR y la cuantización es de un tercero (BobClawblaw); la calidad depende del esquema EXL3 y del kernel TensorFold, no de un formato estándar como GGUF o AWQ.
- La model card declara 1,1T parámetros totales y 55B activos, pero los metadatos del Hub registran 214.896.951.040 parámetros de pesos; la discrepancia no está resuelta en la información disponible.
- El despliegue está orientado exclusivamente a Apple Silicon con Metal 4 y `tensorfold-native`; no se documentan rutas de ejecución en CUDA, ROCm ni CPU convencional.
- La cuantización a 3,00 bpw en expertos enrutados introduce un delta de perplejidad de +0,518 % y un acuerdo top-1 del 95,05 %, inferior al 95,87 % del MXFP4 oficial en top-1 aunque con mejor KL global.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; las pruebas del harness se centran en lógica, código y salida estructurada, no en veracidad factual.
- El tamaño del repositorio (434,4 GB) y la configuración de 440 GiB cableados dejan un margen de unos 72 GiB para macOS; cualquier proceso adicional en el equipo puede provocar pageouts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ergo-EXL3-3.0bpw-dense6bpw-mul1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Drafter especulativo: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Receta single-Mac 1M: https://recipes.c21r.com/recipe/ergo-exl3-3bpw-m5-ultra/ (archivo: https://recipes.c21r.com/archives/ergo-exl3-3bpw-m5-ultra.tar.gz)
- Receta hermana 3.21bpw: https://recipes.c21r.com/recipe/ergo-exl3-m5-ultra/ y pesos en https://huggingface.co/BobClawblaw/Ergo-EXL3-3.21bpw-dense6bpw-mul1
- Receta 2x M5 Ultra 4.0bpw: https://recipes.c21r.com/recipe/ergo-exl3-2x-m5-ultra/ y pesos en https://huggingface.co/BobClawblaw/Ergo-EXL3-4.0bpw-mcg
- Motor TensorFold Metal 4: https://recipes.c21r.com/BobClawblaw/TensorFold/
- Hub de recetas y telemetría: https://recipes.c21r.com/recipes/
- Informe de evaluación: https://huggingface.co/BobClawblaw/Ergo-EXL3-3.0bpw-dense6bpw-mul1/blob/main/eval_report.json
