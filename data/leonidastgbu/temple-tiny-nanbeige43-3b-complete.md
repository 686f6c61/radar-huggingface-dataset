# LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Complete

## Resumen

Temple-Tiny-Nanbeige43-3B-Complete es un ajuste fino (fine-tune) del modelo base Nanbeige/Nanbeige4.3-3B, publicado por el usuario LeonidasTGBU bajo el paraguas de lo que la model card denomina "Temple Models" y "runa-os". El modelo se distribuye en formato BF16 completo (8,340 GB) con un conjunto de innovaciones técnicas propietarias del autor: fusion de pesos por "Riemann Soup" anclada en KL, memoria tipo Engram con Cuckoo Engram-v2, un drafter de decodificación especulativa DFlash-2, cuantización de KV cache (KV-QAT INT4) y variantes cuantizadas NVFP4 y SuperTern-v3.5 (Neutrino).

El problema que aborda es el de un modelo conversacional de ~4,17 mil millones de parámetros totales, orientado a instrucciones, con soporte de tool calling, que busca reducir huella de memoria (hasta 2,90x en la variante Neutrino) manteniendo calidad en benchmarks de razonamiento, matemáticas y código. Es relevante ahora por su enfoque agresivo de compresión (NVFP4, cuantización ternaria vectorial) y por publicar una suite de benchmarks propia con un "ship gate" fail-closed, aunque los resultados son autoinformados y no han sido verificados por terceros.

La información disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento e idiomas; esta ficha refleja únicamente lo que la model card y los metadatos del Hub proporcionan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Nanbeige4.3-3B; detalles internos no disponibles) |
| Parametros totales | 4.169.800.704 (~4,17 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona una "16K Long-Horizon Suite" en benchmarks, pero no se declara la ventana oficial) |
| Tipos de cuantizacion | BF16 (completo), NVFP4 (NVFP4A16), SuperTern-v3.5 / Neutrino (vq4d_256), KV-QAT INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige/Nanbeige4.3-3B y aplica una serie de palancas aditivas documentadas en la model card. La primera es una fusión de pesos denominada "S1 KL-Anchored Riemann Soup" con alpha=0,5, que reduce la NLL en held-out de 1,56845 a 1,52694 (delta de -0,04151, KL=0,01424). Sobre esa base se añade un mecanismo de memoria "Engram + Cuckoo Engram-v2", con NLL on=0,57998 frente a shuf=1,10389 y off=1,10413, con 499 aciertos registrados.

La decodificación especulativa se apoya en un drafter "DFlash-2", que reduce el MSE de 8,82168 a 0,17812 con coseno de 0,9808. La cuantización de la KV cache emplea "KV-QAT Fixed-Well INT4", con kv_int4_nll=1,47132 y KL frente a BF16 de 0,14118. Las variantes comprimidas son "Super NVFP4A16" (de 8,340 GB a 3,813 GB, 2,19x menor, n_drift=0) y "Neutrino SuperTern-v3.5 (vq4d_256)" (de 8,340 GB a 2,879 GB, 2,90x menor, 154 capas lineales, mean_cos=0,94746). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta "conversational").
- Razonamiento y conocimiento general: evaluado en ARC-Challenge y GPQA-Diamond.
- Matemáticas: evaluado en GSM8K y MATH-500.
- Generación de código: evaluado en HumanEval+ y MBPP+.
- Tool calling / function calling: evaluado en BFCL con métrica Tool AST Exact.
- Seguimiento de instrucciones: evaluado en IFEval.
- Decodificación especulativa mediante drafter DFlash-2 (capacidad de infraestructura, no de tarea).
- Memoria extendida tipo Engram (Cuckoo Engram-v2) según la model card.
- Capacidades multilingües: no disponible.
- Visión, audio o modo thinking: no disponibles.

## Casos de uso

- Asistente conversacional en local: el modelo, con ~4,17 B de parámetros y variantes NVFP4 (3,813 GB) o Neutrino (2,879 GB), puede desplegarse en GPUs de consumo para chat multi-turno con tool calling, gracias a su BFCL de 97,50% en BF16.
- Generación de código asistida: con HumanEval+ de 72,56% pass@1 y MBPP+ de 63,49%, es adecuado para autocompletado y generación de funciones en editores o pipelines de revisión, siempre con verificación humana.
- Resolución de problemas matemáticos de nivel escolar: GSM8K de 78,17% permite usarlo en tutores o generadores de ejercicios con comprobación posterior.
- Agentes con llamadas a herramientas: el soporte de tool calling (BFCL 97,50% en BF16, 100% en NVFP4 sobre 40 casos) lo hace apto para orquestación de APIs en flujos multi-paso, aunque el conjunto de evaluación es pequeño.
- Despliegue en entornos con VRAM limitada: la variante Neutrino (2,879 GB) permite inferencia en GPUs de gama media o incluso CPU con cuantización adicional, a costa de una caída notable de calidad (ARC-Challenge 24,06%).
- Evaluación de técnicas de compresión: investigadores interesados en NVFP4, cuantización ternaria vectorial y KV-QAT pueden usar el modelo como banco de pruebas reproducible con su suite de benchmarks.
- Investigación sobre decodificación especulativa: el drafter DFlash-2 y su MSE/coseno documentados sirven para estudiar aceleración de inferencia en modelos de ~4 B.

## Benchmarks y rendimiento

Resultados autoinformados en la model card (suite "Full Split Expanded Benchmark Suite v2"):

| Benchmark | BF16 (-Complete) | NVFP4 | Neutrino |
|---|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 51,45% | 50,09% | 24,06% |
| GPQA-Diamond (198, zeroshot) | 46,46% | 45,45% | 23,74% |
| GSM8K (1319, flexible-extract) | 78,17% | 70,43% | — |
| MATH-500 (500) | 52,20% | 41,60% | — |
| IFEval (541, prompt_strict) | 30,50% | 30,31% | — |
| HumanEval+ (164, pass@1) | 72,56% | 68,90% | — |
| MBPP+ (378, pass@1) | 63,49% | 63,49% | — |
| BFCL (40, Tool AST Exact) | 97,50% | 100,00% | 0,00% |
| Coherency-v2 (64 probes) | 56/64 (0 leaks) | 56/64 (0 leaks) | 1/64 (0 leaks) |
| 16K Long-Horizon Suite v2 | 0/6 (0,00%) | 0/6 (0,00%) | — |

No hay comparación con modelos de terceros en la información disponible; los resultados no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 completo ~8,34 GB de pesos (más overhead de KV cache y activaciones, típicamente >10 GB en práctica); NVFP4 ~3,813 GB; Neutrino ~2,879 GB.
- GPU recomendadas: para BF16, GPUs con 12-16 GB o más (RTX 4080/4090, A10, L4); para NVFP4 y Neutrino, GPUs de 6-8 GB podrían ser suficientes según el formato soportado.
- Cabe en GPU de consumo: sí, en RTX 4090 sin problema en BF16; en GPUs de 8 GB con las variantes cuantizadas (si el runtime soporta NVFP4 o el formato ternario).
- Opciones de despliegue: transformers (librería declarada, con custom_code); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles; el drafter DFlash-2 sugiere aceleración por decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base Nanbeige/Nanbeige4.3-3B comparte los ~4,17 B de parámetros y la licencia Apache 2.0; el resto de comparativas (contexto, rendimiento, disponibilidad) no está disponible.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados por terceros; tómense con cautela.
- La variante Neutrino muestra una degradación severa (ARC-Challenge 24,06%, BFCL 0%), por lo que no es apta para tareas de razonamiento o tool calling.
- El rendimiento en contexto largo es nulo en la suite propia (0/6 en 16K Long-Horizon Suite v2), lo que sugiere problemas con ventanas extensas.
- IFEval de 30,50% indica un seguimiento de instrucciones estrictas limitado.
- El conjunto BFCL de 40 casos es pequeño; el 100% en NVFP4 no es estadísticamente robusto.
- Riesgo de alucinación no cuantificado; no hay datos de sesgos.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de Nanbeige4.3-3B y de código personalizado (custom_code) cuya licencia y mantenimiento no están detallados.
- El repositorio ocupa 21,4 GB, lo que incluye múltiples variantes; verificar qué archivos se descargan.
- Autor con 0 likes y 305 descargas: ecosistema de soporte y comunidad muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Nanbeige43-3B-Complete
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
