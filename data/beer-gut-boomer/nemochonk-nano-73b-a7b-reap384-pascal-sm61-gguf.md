# Beer-Gut-Boomer/NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF

## Resumen
NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF es una reedición cuantizada en GGUF v3 de mistralai/NemoChonk-Nano-95B-A7B-Preview, creada por Beer-Gut-Boomer (Pascal Factory) para GPUs NVIDIA Pascal (arquitectura sm_61, como P40, P100 o P6000). El modelo de origen es un MoE híbrido grande de unos 95,2B de parametros totales y aproximadamente 7B activos por token, del que se han podado 128 de los 512 expertos por capa (de 512 a 384, un 75% retenido) mediante REAP, guiado por una puntuacion de importancia y cadenas I-Matrix y DoRA/teacher tuning en FP64, dejando unos 72,7B de parametros contenidos en un solo archivo de 42,22 GiB.

Su interes practico ahora es doble: por un lado, demuestra un flujo de compresion de MoE (REAP + KL-DoRA de recuperacion + I-Matrix en FP64) junto con requisitos especificos de cuantizacion para Pascal, stos en cuantos de K, sin bloques IQ en tablas de busqueda, sin tensores F16/BF16 en el cuerpo principal, apto para operadores dp4a y sin DFTs en disco; por otro, ofrece una via para ejecutar un MoE multilingue de decenas de miles de millones de parametros y capaces de "image-text-to-text" en dos P6000/P40 (48 GB) o en una tarjeta de 24 GB con respaldo en RAM del host, con ventana de contexto de 65.536 tokens y presupuesto de razonamiento de 32.768 tokens segun la model card.

Cambien conviene señalar que es una edicion temprana: son publicas en el momento de lanzamiento y la propia author no ha ejecutado aun la bateria de evaluacion N=200 de Z420 (GSM8K, ARC-C, MMLU-Pro, HumanEval), de modo que las cifras de rendimiento son provisionales y todas las comparaciones deberian tratarse como orientativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (expertos dispersos, con SSM y MTP, inferencia multimodal) |
| Parametros totales | ~75.127.448.079 (metadatos Hub) / ~72,7B tras el recorte REAP384 del soporte de 95,2B (100,2B con MTP+Vision) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | 65.536 tokens (presupuesto de razonamiento: 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M (principal, 42,22 GiB) + mmproj Q8_0 (vision, 1,70 GiB); sin IQ*, Q3_K, Q5_K, BF16, F16 ni F64 en disco |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia base "other"; tooling AGPL-3.0-or-later) |
| Formato de pesos | GGUF v3 (libreria: gguf) |

## Arquitectura y entrenamiento
La pieza base es un transformer MoE de la linea NemoChonk-Nano de Mistral, con 512 expertos por capa (de los que se conservan 384 tras REAP), modulo MTP (multi-token prediction), componentes SSM y un proyector multimodal incluido como archivo ggml mmproj separado (1,70 GiB, Q8_0). El modelo no se ha "abliterado": la model card afirma "100% unmodified base weights"; lo que si se hace en esta reedicion es recortar expertos y reajustar los pesos que sin completar el entrenamiento..

El entrenamiento de la cuantizacion sigue la "Tier-4" del "Pascal Factory": (1) ajuste del teacher con I-Matrix en FP64 y DoRA, (2) poda REAP en FP64 conservando 384/512 expertos por capa, criterio que retiene el 97,22% de la energia media de activacion (minimo 91,91%, aciertos 95,16%), y (3) recuperacion de precision post-REAP con KL-DoRA, fusión en FP64 `FP64` con una reduccion de divergencia KL del -19,26%, e I-Matrix compuesta en FP64 y fusion final en fp32. El resultado, en cuanto a cuantizacion, es un archivo unico (Q4_K_M) pensado para ejecutarse en GPU con capacidad de operador dot4-int8 coalescido (SM_61) sin la carga de una tabla de cuantizacion IQ* ni bloques de 3 o 5 bits, y con las normas, routers y SSM en F32. La construccion se realizo en NVIDIA Blackwell G4 y se verifico con pf-foundry; la comprobacion final fue `clean_z420: true` para las bibliotecas predeterminadas assembly/ius/ITDN.

## Capacidades
- Generacion de texto conversacional con historial multi-turno.
- Razonamiento con "think tags" y presupuesto de cadena de pensamiento de hasta 32.768 tokens.
- Entrada multimodal imagen-texto mediante el mmproj Q8_0 adjunto (pipeline `image-text-to-text`).
- Instrucciones de agente y uso de utilis con function/tool calling, heredado del modelo base.
- Capacidades mezcladas de MoE con 384 expertos por capa y ~7B activos que en teoria deberian mantener buena parte del rendimiento del 95B.
- Compatibilidad implicita con endpoints (tag `endpoints_compatible`) y formato conversacional.
- Multilingue: las actuaciones, segun la model card, son las del base Mistral; la lista de idiomas no se detalla ("no disponibles").

## Casos de uso
- Asistente en servidor con dos P6000/P40 (48 GB): el modelo cabe 100% en VRAM y permite atencion conversacional con hasta 65.536 tokens de contexto, lo que lo hace adecuado para documentar de forma persistente y consultas sobre repositorios largos sin offload de estado.
- Razonamiento multimodal sobre imagenes: mediante el projector Q8_0 se puede analizar capturas, extractos de manga y fotografia tecnicas, generando descripciones y respuestas incluso en un entorno sin datos.
- Generacion de codigo asistida con agentes: el modelo base (serie NemoChonk-Nano) combina generacion de codigo con tool calling, y el presupuesto de razonamiento de 32.768 tokens permite planificar cambios multi-fichero en pipelines de CI.
- Sustitucion de un mixto de 95B en entornos con VRAM limitada: al requerir 42,2 GiB en vez de 54,9 GiB, con 97% de la energia de activacion retenida, permite servir un MoE de ~95B a coste 0 en GPU, ideal para laboratorios de infraestructura Pascal.
- Despliegue en llama.cpp/Ollama/vLLM a traves de los mismos nodos: el GGUF v3 es consumible directamente por llama.cpp con soporte sm_61, y el tag endpoints_compatible facilita probarlo en Hugging Face Inference Endpoints con GPU de memoria suficiente.
- Seguridad y analisis forense de imagenes: la combinacion vision + texto + contexto largo permite revisar lotes de capturas y emitir resumenes con referencias cruzadas sin exponer datos en la nube.
- Investigacion sobre compresion de MoE: el publico de benchmark puede usar tanto la version 95B completa como las variantes 73B y 50B para validar la perdida de precision introducida por REAP en tareas de codigo y matematicas.

## Benchmarks y rendimiento
La model card indica explicitamente: "No `N=200` Z420 benchmark suite (`GSM8K` / `ARC-C` / `MMLU-Pro` / `HumanEval`) has been run on these pressings yet". No hay, por tanto, datos propios de benchmarks. Un dato adicional es que la model card declara una reduccion del 19,26% de KL-divergence tras la recuperacion KL-DoRA en FP64.

| Metrica | Resultado |
|---|---|
| GSM8K | No disponible |
| ARC-C | No disponible |
| MMLU-Pro | No disponible |
| HumanEval | No disponible |
| KL-DoRA (recuperacion) | -19,26% describa como "KL" en la model card |

## Requisitos de hardware
- VRAM: 42,22 GiB para el archivo Q4_K_M principal mas 1,70 GiB del projector de vision Q8_0 (44 GiB en total). El diseno apunta a "Dual P6000 / Dual P40 (48 GB) 100% in-VRAM", con opcion "Single 24 GB + Host RAM (PF-Strata)" que implica capas en RAM del sistema.
- GPU recomendadas: NVIDIA Pascal (sm_61) como P40, P6000 o P100, con doble tarjeta de 24 GB e infraestructura con P2P/BAR1; la build se genera en Blackwell G4 y la model card garantiza compatibilidad con controladores Pascal sm_61.
- Cabe en consumer GPU? En una sola consumer de 24 GB no entra en VRAM completa; requiere reparto por capas o la variante REAP256 de 29,57 GiB en single file.
- Despliegue: llama.cpp/ggml (formato GGUF v3, con soporte sm_61 y dp4a), endpoints compatibles de Hugging Face; no se documenta soporte via vLLM, TGI ni Ollama en la informacion disponible.
- Controlador y stack: Driver 580 LTS o nvdriver con P2P; CUDA 12.6-12.9 (< 13.0); GGUF v3 estandar.
- Latencia y throughput: no disponibles; dependen del modelo elegido y del uso de dp4a y P2P.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Eleccion REAP / expertoss | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF (este) | ~72,7B activos ~7B | 65.536 | 384/512, 97,22% de energia retenida | M5 Ecosystem (other) | 42,22 GiB single file |
| NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF | 95,2B / ~7B | 65.536 | 512/512 (100%) | M5 Ecosystem | 54,91 GiB + DoRA-FP64 |
| NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61-GGUF | ~50,1B / ~7B | 65.536 | 256/512, 87,28% de energia | M5 Ecosystem | 29,57 GiB single file |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / ~7B | 65.536 | 512/512, sin recorte | M5 Ecosystem | pesos originales |

No se dispone de comparaciones con modelos publicos no pertenecientes al ecosistema Pascal Factory en la informacion aportada.

## Limitaciones y advertencias
- Es una version "hot off the press", sin evaluacion de la suite Z420 de N=200 (GSM8K, ARC-C, MMLU-Pro, HumanEval): no hay evidencia publicada de su rendimiento real tras el recorte de expertos.
- Riesgo de alucinacion, como cualquier modelo generativo; no hay estimaciones especificas publicadas.
- La licencia es "other" (mistral-5-ecosystem-open-weight-license): hay que revisar LICENSE y USAGE_POLICY.md antes de uso comercial; el tooling del author esta bajo AGPL-3.0-or-later.
- No se detalla la lista de idiomas; rendimiento en espanol u otros idiomas no esta documentado.
- El contexto maximo requiere configuracion y memoria adicional: al ser MoE de 72,7B a Q4_K_M, el coste de KV y los buffers de contexto reducen espacio en 48 GB.
- La build tiene un condicionamiento de hardware fuerte: sin controladores 580 LTS con CUDA 12.6-12.9, las optimizaciones de sm_61 (dp4a, sin tablas de busqueda IQ) pueden no ser operativas.
- "No se han publicado resultados de benchmarks en la informacion disponible" para comparar frente a alternativas no Pascal.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-73B-A7B-REAP384-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version 95B completa: https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-95B-A7B-Pascal-sm61-GGUF
- Version 50B (REAP256): https://huggingface.co/Beer-Gut-Boomer/NemoChonk-Nano-50B-A7B-REAP256-Pascal-sm61-GGUF
- Coleccion "Pascal Factory" de MoE gigantes: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-giant-moe-reap-and-polystrata-39b177b-6b32251f70350b9df5679f18
- Suite completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Guia de arquitectura y buscador de GPU sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
