# Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-v2-Spark-TP2

## Resumen

NemoChonk Flash 422B-A24B Preview · Myron v2 (2x DGX Spark TP2) es una reconstruccion cuantizada del checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo multimodal de Mistral (422B parametros totales, 24B activos por token) en arquitectura Mixture-of-Experts. Lo publica el usuario `Avifenesh` en Hugging Face con su propia herramienta de conversion, Myron (`myron.flash.mxfp4.2`), orientada a ejecutar el modelo completo en dos estaciones NVIDIA DGX Spark (2x 128 GB GB10 unidas por 200GbE RoCE) en tensor parallel de grado 2.

El peso de la publicacion no es el modelo en si, sino el formato: un checkpoint TP2 de 190,64 GiB con expertos MoE enrejados en MXFP4, tronco denso en MXFP8, vision Pixtral sin perdida y modulo MTP nativo, que no cargan Transformers, vLLM ni llama.cpp en su forma estandar. El autor reporta degradacion media de KL de 0,004003 frente al profesor sin cuantizar en 116 filas de evaluacion, con contexto configurado de 1.048.576 tokens y decodificacion especulativa de hasta 5 tokens.

Es relevante ahora porque demuestra inferencia de un modelo de 422B con vision y contexto de 1M tokens sobre hardware de escritorio/edge de 128 GB por nodo, a unos 47-53 tok/s en decodificacion individual y hasta 166-171 tok/s agregados con concurrencia 8, sin perder calidad medible en tool calling, retrieval de aguja en 1M y OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Mistral 5 Flash), con expertos enrutados, expertos compartidos, capas densas GDP y atencion Sparse MQA; vision Pixtral; modulo MTP nativo |
| Parametros totales | 422B (modelo base) |
| Parametros activos | 24B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, 512 por capa, 36 capas), MXFP8 (`float8_e4m3fn` + escala UE8M0 por bloque de 32 en tronco denso), BF16/BF12 sin perdida en atencion Sparse MQA, proyecciones latentes MoE, `lm_head` y embeddings; vision Pixtral sin perdida; Dual-NVFP4 en decodificacion (Core 2) |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (campo `other` con `license_name` propio) |
| Formato de pesos | Formato propietario Myron/Hyperflare (bancos de ancho variable); repo de 204,7 GB en Hugging Face |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview` (revision `5941d164b2d55751022d52304750b9878eafac29`) es un transformer MoE con 36 capas que combinan 512 expertos enrutados por capa, expertos compartidos y 4 FFN densas, mas 40 capas GDP y 12 capas de atencion Sparse MQA. Sobre esa arquitectura, esta publicacion aplica una reescritura de pesos en tres bloques: los expertos enrutados se mantienen en la rejilla MXFP4 E2M1 nativa de Mistral con grupos de escala E8M0, con poda de columnas nulas previa al presupuesto de energia ReLU² (`max_energy_loss = 1e-5`) y reparto equilibrado 50/50 entre rangos (80,72 / 80,74 GiB); el tronco denso (40 capas GDP, 36 expertos compartidos, 4 FFN densas y lineales densas del MTP) pasa a MXFP8, mientras atencion, proyecciones latentes MoE, `lm_head` y embeddings se conservan sin perdida en BF16 en disco; y la torre de vision Pixtral (3,16 GiB, 275 tensores) se mantiene bit-exacta con `max_abs_error = 0.0`.

La innovacion tecnica clave es el pairing Myron/Hyperflare: empaquetado de escala 4 bits sin perdida con delta y desbordamientos dispersos, exportacion a BF12 o MXFP8 para `lm_head`, y decodificacion especulativa con MTP nativo (512 expertos enrutados del MTP intactos, media medida de 5,8 neuronas muertas por experto), que queda fijado en `k=5` segun la politica de rendimiento. No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); los datos disponibles describen unicamente la cuantizacion y sus experimentos de ablacion.

## Capacidades

- Generacion de texto y razonamiento de alto nivel (evaluado con "high reasoning" y contexto largo).
- Vision: procesamiento de imagenes con Pixtral lossless, validado en pruebas de colores y OCR a 512x384 y 1024x768.
- Razonamiento matematico y edicion/escritura de codigo (dominios incluidos en la evaluacion de 116 filas).
- Tool calling y funcion calling: validado con el esquema OpenAI Tool Calling.
- Recuperacion de aguja en contexto de hasta 1.005.302 tokens (prueba PASS).
- Decodificacion especulativa nativa con MTP (hasta 5 tokens candidatos), con modo adaptativo y fijo.
- Multilenguaje: no disponible; la evaluacion incluye un dominio de QA en hebreo (HeQ test v1.1) junto con dominios en ingles, pero no hay lista de idiomas soportados.
- Prompt caching y concurrencia de hasta 8 peticiones simultaneas en el despliegue TP2.

## Casos de uso

- Analisis de repositorios y cambios de codigo a gran escala: el modelo soporta contextos de 1M tokens y fue evaluado en `code_long` (19.175 tokens) con 0,00245 de KL medio y 98,93 % de Top-1, lo que permite cargar un proyecto entero y razonar sobre diffs. El formato TP2 puede desplegarse en dos DGX Spark sin GPU de datacenter.
- Atencion al cliente y agentes con tool calling: validado el esquema OpenAI Tool Calling sobre un tronco con atencion y proyecciones MoE sin perdida (KL de tool calling 0,0157 frente a 0,0214 al cuantizar todo el tronco), adecuado para pipelines de agentes que encadenan llamadas a APIs.
- Document understanding y OCR: la torre Pixtral sin perdida (`max_abs_error = 0.0`) permite extraer texto y describir imagenes a 1024x768 con fidelidad equivalente al modelo base, util para digitalizacion de formularios y facturas.
- Long-context retrieval sobre corpus privados: la prueba de aguja en 1.005.302 tokens pasa en `c=1` a 47,19 tok/s, apropiada para busqueda semantica sobre bases de conocimiento extensas sin la infraestructura de un cluster A100/H100.
- Evaluacion y auditoria de cuantizacion: las tablas de ablacion (KL, Top-1/Top-5, delta PPL en 116 filas y 9 dominios) sirven como referencia reproducible para equipos que investigan el impacto de MXFP4/MXFP8 en modelos MoE grandes.
- Despliegue de investigacion multiusuario en edge: con concurrencia 8 y 166,22 tok/s agregados en `Core 2 Fixed MTP k=5`, es viable atender a un equipo reducido de investigadores desde dos estaciones GB10.
- Generacion rapida de codigo en interior: la latencia de decodificacion en corto (50,22 tok/s, 280,5 ms TTFT) con MTP adaptativo es adecuada para autocompletado asistido en entornos con conectividad limitada.

## Benchmarks y rendimiento

Calidad frente al profesor sin cuantizar (116 filas, 115.145 tokens, 9 dominios, contexto de evaluacion 262.144, KV cache FP8 block-128):

| Brazo | Mean KL | Median Row KL | Top-1 | Top-5 | PPL Nativo -> Cuantizado | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| `eps0_lossless_dense` | 0,001754 | 0,001684 | 98,57 % | 99,99 % | 3,6198 -> 3,6178 | -0,055 % |
| `eps0_gdp_mxfp8` | 0,003181 | 0,003076 | 97,97 % | 99,99 % | 3,6198 -> 3,6219 | +0,057 % |
| `eps0_balanced_mxfp8` | 0,003889 | 0,004069 | 97,64 % | 99,99 % | 3,6198 -> 3,6200 | +0,006 % |
| `eps1e5_balanced_mxfp8` (esta publicacion) | 0,004003 | 0,004252 | 97,69 % | 99,99 % | 3,6198 -> 3,6198 | +0,001 % |
| `eps0_full_trunk_mxfp8` | 0,005100 | 0,005431 | 97,42 % | 99,99 % | 3,6198 -> 3,6188 | -0,027 % |
| `eps0_full_trunk_mxfp8+lmhead_mxfp8` | 0,005472 | 0,006071 | 97,17 % | 99,99 % | 3,6198 -> 3,6196 | -0,004 % |

Rendimiento medido en 2x DGX Spark (medianas de 3 pruebas, Hyperflare `4264e26`, DCP=2, 1.048.576 tokens KV en 4,7 GiB/Spark, concurrencia 8):

| Carga | Core 1 (BF12 `lm_head`, MTP k=3) | Core 2 (Dual-NVFP4 decode, MXFP8 `lm_head`, MTP adaptativo k=5) | Core 2 MTP fijo k=5 (`throughput`) |
|---|---:|---:|---:|
| Decode corto en frio (`c=1`, high reasoning) | 40,33 tok/s (280,5 ms TTFT) | 50,22 tok/s | 42,49 tok/s |
| Decode en frio 10K (10.362 tok) | 43,65 tok/s (4,58 s TTFT) | 52,68 tok/s (mejor 54,36; 4,46 s TTFT) | 52,76 tok/s |
| `c=1` por usuario (TTFT) | 40,62 tok/s (0,09 s) | 52,14 tok/s (0,07 s) | 52,77 tok/s (0,08 s) |
| `c=2` por usuario | 36,16 tok/s | 47,32 tok/s | 37,58 tok/s |
| `c=4` por usuario / agregado E2E | 31,15 / 97,68 tok/s | 32,95 / 99,74 tok/s | 33,94 / 110,99 tok/s |
| `c=8` por usuario / agregado E2E | 23,83 / 123,05 tok/s | 27,46 / 149,87 tok/s | 26,48 / 166,22 tok/s (mejor 171,18) |
| Aguja de 1.005.302 tokens | PASS, 30,78 tok/s (562,3 s TTFT) | PASS, 47,19 tok/s (483,5 s TTFT) | no disponible |
| Vision Pixtral (512x384 y 1024x768, colores + OCR) | PASS | PASS | PASS |
| OpenAI Tool Calling | PASS | PASS | PASS |

Techo de memoria medido en GB10: lectura contigua LPDDR5X de 236,7 GB/s (`memcpy` 223,3 GB/s). El decode plano `width=1` tarda 35,32 ms por ronda para ~7,97 GB/rank (225,7 GB/s sostenidos, 95,3 % del techo contiguo, incluyendo 104 all-reduces RoCE); `width=4` especulativo tarda 56,00 ms por ronda (91,1 %). Con `batch=8, width=6` se alcanzan 207,3 tok/s agregados en GPU pura (30,44 tokens por ronda). No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/alojamiento: checkpoint TP2 de 190,64 GiB, repartido en dos nodos de 128 GB GB10 (80,72 / 80,74 GiB de expertos enrutados, 20,17 GiB de tronco denso, 5,84 GiB de MTP, 3,16 GiB de vision a 1,64 GiB/rank). Con KV cache de 1.048.576 tokens se reservan 4,7 GiB por Spark.
- GPU soportadas: NVIDIA DGX Spark (GB10 SM121, 128 GB LPDDR5X) en pares, con interconexion dual-rail 200GbE RoCE y MTU 9000. No hay datos de soporte en A100, H100, RTX 4090 u otras GPU consumer: el formato variable-width no es cargable por vLLM, llama.cpp ni Transformers estandar.
- Opcion consumer GPU: no disponible.
- Despliegue: Myron/Hyperflare con kernels GB10 (build `4264e26`, recetas rebasadas sobre `47494bda` con PR #743 y #755), DCP=2, concurrencia 8, `temperature=1.0`, `top_p=1.0`, `min_p=0.005`. No apto para vLLM, llama.cpp, Ollama ni TGI en su forma actual.
- Latencia y throughput: 280,5 ms de TTFT en corto; 4,46-4,58 s en prompts de 10K; 52-53 tok/s en `c=1`; 166-171 tok/s agregados en `c=8`; 483,5-562,3 s de TTFT para 1M tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| `Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-v2-Spark-TP2` | 422B | 24B | 1.048.576 | `mistral-5-ecosystem-open-weight-license` | Formato propietario Myron/Hyperflare, 0 descargas y 0 likes en HF | 50,22 tok/s en `c=1`, 166,22 tok/s agregado en `c=8`; KL 0,004003 frente al profesor |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` (modelo base) | 422B | 24B | no disponible | no disponible | Checkpoint original en Hugging Face (revision `5941d164b2`) | Profesor de referencia; no se reportan cifras de rendimiento |
| Versiones anteriores de Myron (`v1`) | 422B | 24B | 1.048.576 | misma licencia del ecosistema Mistral 5 | No disponible como artefacto publico distinto | Expertos ocupaban 200,81 GiB y el tronco denso 30,47 GiB frente a 161,46 y 20,17 GiB en v2; caidas de KL no disponibles |
| Otros modelos de 422B con vision: no disponible | - | - | - | - | - | - |

## Limitaciones y advertencias

- Solo verificacion parcial de la decodificacion Dual-NVFP4 (Core 2): la model card indica que fue verificada extremo a extremo en vision, tool calling y aguja de 1M, pero el texto de la evaluacion de 116 filas queda cortado en la informacion proporcionada.
- No se aportan datos de sesgos, alineacion ni seguridad del modelo base en la informacion disponible.
- Riesgo de alucinacion inherente a los LLM; el modelo conserva 97,69 % de Top-1 frente al profesor, pero no es identico al modelo sin cuantizar.
- Idiomas soportados no disponibles: la lista no esta publicada, y solo se ha validado un dominio en hebreo (HeQ test v1.1) ademas de dominios en ingles.
- Licencia `mistral-5-ecosystem-open-weight-license` (campo `other`): las condiciones comerciales no se detallan en la informacion disponible y deben consultarse en el repositorio antes de uso en produccion.
- Restriccion tecnica critica: el formato variable-width Myron/Hyperflare no lo cargan Transformers, vLLM ni llama.cpp, por lo que el despliegue esta atado a kernels GB10 y a dos nodos DGX Spark con RoCE.
- El prefijo "Preview" del modelo base y las 0 descargas y likes del repositorio sugieren un artefacto experimental cuyo soporte y trazabilidad de versiones no se pueden verificar desde los datos disponibles.
- La ejecucion en 1M tokens exige TTFT de 8-9 minutos, lo que descarta usos interactivos en contextos extremos.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/NemoChonk-Flash-422B-A24B-Preview-Myron-v2-Spark-TP2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview (revision `5941d164b2d55751022d52304750b9878eafac29`)
- Herramienta Myron: https://github.com/avifenesh/myron
- Protocolo de licencia: `LICENSE.md` dentro del repositorio
- Recibo de evaluacion de ablacion: `ablation-v2-116rows.json` (referenciado en la model card)
- Build de despliegue Hyperflare: commit `4264e26` y receta `hyperflare-recipes` sobre `47494bda` (referenciados en la model card)
