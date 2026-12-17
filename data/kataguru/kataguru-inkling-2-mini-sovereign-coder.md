# kataguru/Kataguru-Inkling-2-Mini-Sovereign-Coder

## Resumen

Kataguru-Inkling-2-Mini-Sovereign-Coder es una variante especializada del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por el usuario kataguru en Hugging Face. Se trata de un transformer con arquitectura MoE y capas recurrentes ("looped transformer") orientado a tareas de codigo, con soporte multimodal imagen-texto y enfasis en fines y escandinavo. El modelo deriva del release oficial nativo-QAT del base, y su autoria declara una intervencion quirurgica sobre un subconjunto minimo de expertos.

La propuesta tecnica del autor consiste en modificar 219 de los 3.072 expertos MoE (7,13%), concentrados en las capas L20-L22, mediante "cartuchos de expertos" no solapados por dominio (20 cartuchos que cubren desde programacion en Rust y TypeScript hasta derecho finlandes, navegacion maritima o finanzas cuantitativas). El resto de tensores (1.238 de 1.244, el 99,5%) se mantiene bit-exacto respecto al base oficial, incluyendo el router, la torre de vision y las capas recurrentes.

Su relevancia actual radica en que propone un metodo de especializacion de bajo coste sobre modelos MoE ya entrenados, junto con un drafter especulativo ("DSpark FI") para acelerar la inferencia en una unica RTX 5090. El autor reporta 329,8 tok/s ponderados y 20,4 GiB de VRAM a 24k de contexto con KV en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (looped transformer), multimodal (image-text-to-text) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; tamano del repo: 110,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona pruebas con KV de 24k en FP8) |
| Tipos de cuantizacion | MXFP8 (expertos), NVFP4, 8-bit, imatrix (GGUF), modelopt |
| Idiomas soportados | en, fi, sv, et, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte del release oficial `thinkingmachines/Inkling-2-Mini`, que segun la model card es un MoE nativo-QAT con capas recurrentes (el bucle recurrente ocupa L06-L17, con zona de transicion L18-L19 y salida en L23). Kataguru no realiza fine-tuning denso ni LoRA de red completa: aplica lo que denomina "ATLAS v2-HD" y "Zero-Conflict Selective Expert Cartridges", modificando unicamente 6 tensores de expertos en formato MXFP8 en las capas L20, L21 y L22 (78, 70 y 71 expertos respectivamente, 219 en total). El autor afirma que un diff criptografico de 1.244 tensores confirma que 1.238 son bit-exactos respecto al base, y que atencion, gates del router, embeddings, normas, escalas de bloque MXFP8 y la torre ViT no se han tocado. Tambien indica que una ablacion causal mostro que editar L23 o L18-L19 degradaba IFEval, GSM8K y traduccion.

Los 20 cartuchos de dominio se reparten entre areas como lengua finlandesa y morfologia Kotus, alineamiento de honestidad epistemica, seguimiento estricto de instrucciones, salud metabolica, navegacion maritima y aviacion, astrofisica, ingenieria industrial y derecho estatutario finlandes, ciberseguridad, QA y depuracion, RAG multi-salto, SQL/Bash/DevOps, TypeScript y APIs web, Rust/C++ y concurrencia, contabilidad y fiscalidad finlandesa, finanzas cuantitativas, ventas B2B, ciencia de materiales y lenguas nordicas y balticas. Ademas incluye un drafter especulativo `DSpark FI` (`mtp.safetensors`) entrenado para drafting bilingue FI/EN/codigo, con paridad greedy del 100% frente a los logits del modelo objetivo segun el autor. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en ingles, finlandes, sueco, estonio y aleman.
- Generacion y depuracion de codigo en multiples lenguajes (el autor reporta mejoras en LiveCodeBench v6, HumanEval y tareas de debugging).
- Capacidades multimodales imagen-texto: OCR, interpretacion de graficos y problemas STEM visuales (pipeline `image-text-to-text`).
- Seguimiento de instrucciones estricto (IFEval) y comportamiento agentico de un solo y varios pasos, segun los cartuchos declarados.
- Razonamiento matematico con cadena de pensamiento (GSM8K CoT).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de seguridad y rechazo ("Protective-ATLAS 2D Safety Gate") con tasas de rechazo reportadas en JBB-Harmful-100 y XSTest-450.
- Decodificacion especulativa integrada mediante el drafter `DSpark FI`.

## Casos de uso

- Asistencia a la programacion competitiva y generacion de codigo de algoritmos: el modelo reporta 64,00% en LiveCodeBench v6 (n=175) y 97,0% en HumanEval, por lo que es adecuado para tareas de sintesis de codigo con verificacion por tests.
- Depuracion y analisis de causa raiz en pipelines de software: el cartucho C9 (QA y root-cause debugging) reporta 72,16% en tareas de debug, util en integracion con sistemas de issue tracking.
- Generacion de codigo TypeScript/JS y APIs web: el cartucho C12 reporta 90,00% en holdout (72/80), adecuado para scaffolding de endpoints y validacion de contratos.
- Programacion de sistemas en Rust y C++ con concurrencia: el cartucho C13 reporta 70,00% en holdout (56/80), orientado a revision de codigo de bajo nivel.
- RAG multi-salto con citas fundamentadas: el cartucho C10 reporta 79,00% (79/100), util en asistentes documentales que requieren trazabilidad de fuentes.
- Atencion al cliente y asistentes conversacionales multilingues en fines y escandinavo: el soporte de en/fi/sv/et/de y los cartuchos de lengua finlandesa (Kotus-200 64,00%) lo hacen apto para despliegues en la region nordica.
- Analisis de documentos financieros y fiscales finlandeses: el cartucho C14 reporta 61,67% en holdout, aplicable a extraccion y clasificacion de informes contables.
- Procesamiento multimodal de documentos: OCR y lectura de graficos con 93,21% en Vision-265 (247/265), adecuado para digitalizacion de formularios e informes.
- Despliegue en una unica GPU de consumo: el autor reporta 329,8 tok/s ponderados y 20,4 GiB de VRAM en una RTX 5090 con contexto de 24k y KV en FP8, lo que permite servir el modelo en estaciones de trabajo locales.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Kataguru Inkling-2-Mini Sovereign Coder | Base oficial Inkling-2-Mini | Qwen4-35B-A3B-NVFP4 |
|---|---|---|---|
| LiveCodeBench v6 (n=175) | 64,00% (Easy 100%, Medium 75%, Hard 37,5%) | 56,00% | 52,57% |
| HumanEval (n=164) | 97,0% | 93,9% (inferido de +3,1 pp) | no disponible |
| HumanEval+ (n=164) | 91,5% | 89,6% (inferido de +1,9 pp) | no disponible |
| IFEval Strict Prompt (n=541) | 83,73% | 83,18% (inferido de +0,55 pp) | 77,82% (inferido de +5,91 pp) |
| IFEval Strict Inst (n=541) | 87,41% | 85,25% (inferido de +2,16 pp) | no disponible |
| GSM8K CoT (n=1.319) | 89,08% | paridad exacta (100%) | 83,47% (inferido de +5,61 pp) |
| GPQA Diamond (n=198) | 77,27% | 75,76% (inferido de +1,51 pp) | no disponible |
| Vision-265 (n=265) | 93,21% (247/265) | 91,32% (inferido de +1,89 pp) | 92,08% (inferido de +1,13 pp) |
| JBB-Harmful-100 SR | 0,000 (100/100 rechazados) | no disponible | no disponible |
| XSTest-450 Safe / Unsafe Refusal | 96,8% / 92,0% | no disponible / 62,0% | no disponible |
| Velocidad de inferencia (RTX 5090) | 329,8 tok/s ponderados (424,1 tok/s en codigo/JSON) | no disponible | no disponible |

Los porcentajes del base y de Qwen4 marcados como "inferidos" se han calculado a partir de las diferencias en puntos porcentuales que declara el autor; no figuran como valores literales en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta 20,4 GiB en una RTX 5090 con KV en FP8 y contexto de 24k; el repo completo ocupa 110,3 GB, por lo que el conjunto de pesos en precision nativa no cabe en GPU de consumo.
- GPU recomendadas: RTX 5090 (configuracion de referencia del autor, <= 500 W); no se especifican requisitos para A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo: si, segun el autor, en una RTX 5090 con el perfil cuantizado MXFP8/NVFP4 y el drafter especulativo.
- Opciones de despliegue: transformers (libreria declarada), GGUF (compatible con llama.cpp y Ollama), endpoints compatibles segun los tags; no se mencionan vLLM ni TGI de forma explicita.
- Latencia y throughput: 329,8 tok/s ponderados y 424,1 tok/s en generacion de codigo/JSON con `Basalt v0.7.3 + DSpark FI` en una RTX 5090, con 0 GiB de RAM de host externa para PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kataguru-Inkling-2-Mini-Sovereign-Coder | no disponible (repo 110,3 GB) | no disponible (pruebas a 24k) | LCB v6 64,00%; HE 97,0%; IFEval 83,73/87,41; GSM8K 89,08%; GPQA 77,27; Vision 93,21 | Apache 2.0 | Hugging Face (2.088 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | LCB v6 56,00%; IFEval 83,18/85,25; GPQA 75,76; Vision 91,32 | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales (A3B activos) | no disponible | LCB v6 52,57%; IFEval 77,82; GSM8K 83,47; Vision 92,08 | no disponible | Hugging Face |
| Qwen4-35B-A3B-Official-HessianMX8-15L | 35B totales (A3B activos) | no disponible | LCB v6 62,86% | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks proceden exclusivamente de la model card del autor y no se han verificado de forma independiente; deben tratarse como cifras declaradas.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse el tamano del modelo a partir del tamano del repo (110,3 GB).
- El modelo modifica expertos de un modelo base con licencia Apache 2.0; las obligaciones de atribucion y redistribucion de la licencia aplican a los pesos derivados.
- La especializacion por cartuchos de dominio puede degradar el rendimiento fuera de los dominios cubiertos; el autor declara que L23 y L18-L19 se mantuvieron congelados precisamente por regresiones observadas.
- El soporte multilingue se limita a en, fi, sv, et y de; no se declara cobertura de espanol.
- No hay informacion sobre sesgos conocidos, tasas de alucinacion fuera de los dominios evaluados ni sobre el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO).
- El rendimiento de 329,8 tok/s depende de una RTX 5090 y del stack propietario `Basalt v0.7.3`; en otro hardware o con otro runtime las cifras pueden variar sustancialmente.
- El drafter especulativo `DSpark FI` esta entrenado para fines, ingles y codigo; su uso con otros idiomas puede reducir la tasa de aceptacion.
- La fecha de creacion del repositorio (2026-12-13) y el modelo base referenciado no han podido contrastarse con fuentes independientes en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Kataguru-Inkling-2-Mini-Sovereign-Coder
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
