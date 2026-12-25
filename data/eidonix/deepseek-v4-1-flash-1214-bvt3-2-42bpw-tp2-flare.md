# eidonix/DeepSeek-V4.1-Flash-1214-BVT3-2.42bpw-TP2-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214 BVT3 2.42bpw TP2 FLARE es una compilación cuantizada del modelo MoE DeepSeek-V4.1-Flash-1214, publicada por el usuario eidonix bajo licencia MIT. Se trata de un export específico para hardware Blackwell (sm_120a y sm_121a) que comprime los expertos enrutados del modelo base con el esquema BVT v3.1 a una tasa efectiva de 2,42 bits por peso, sin cuantización aproximada adicional (zero QAD).

El paquete está pensado para servir el modelo en configuraciones de dos GPU: dos RTX PRO 6000 Blackwell (plataforma gb202) o dos DGX Spark GB10 en clúster RoCE (plataforma gb10), con tensor parallelism de grado 2 y concurrencia máxima de 32 peticiones. La huella residente es de 86,14 GiB por rango y la caché KV puramente en VRAM alcanza unos 19 millones de tokens, lo que permite atender contextos muy largos (se reportan pruebas de aguja superadas hasta 401 192 tokens).

Su relevancia radica en que demuestra que un MoE de 543,58B parámetros totales puede ejecutarse íntegramente en VRAM en dos GPU de gama profesional con alrededor de 2,42 bpw, manteniendo métricas de calidad y benchmarks próximos o superiores a una referencia de 2,52 bpw. No obstante, se trata de un artefacto muy especializado: requiere el runtime FLARE 0.7.7 o superior y kernels propietarios, por lo que no es un checkpoint portable a vLLM, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos enrutados); cuantizacion BVT v3.1 con megakernel fusionado DS41-BVT-V3-MEGA |
| Parametros totales | 543,58B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 19 427 584 tokens de cache KV en VRAM (modo No-MTP); 18 997 504 con MTP-7; pruebas de aguja superadas hasta 401 192 tokens |
| Tipos de cuantizacion | BVT v3.1 Zero-SMEM 1× e2m1, 2,4200 bpw efectivos, mezcla all7 de 2,00 a 4,00 bpw; cabecera markov en fp8 y draft head en nvfp4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Formato propietario FLARE (repo de 579,1 GB); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 543,58B parámetros. La versión publicada no ha sido reentrenada: es una cuantizacion del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214. La compresión afecta a los expertos enrutados mediante BVT v3.1, un esquema Zero-SMEM de cuantizacion 1× e2m1 con trellis de Viterbi circular Korobov-Weyl, calibración Hessiana H_mid(A_hat) y plegado de ganancias beta_e por experto. El resultado son 2,4200 bpw efectivos con tasas mixtas all7 entre 2,00 y 4,00 bpw y sin cuantizacion aproximada (zero QAD).

La ejecución se apoya en 40 capas de megakernel fusionado DS41-BVT-V3-MEGA con rutas en fp32, pre-fusión W2_rot = H512 · W2, decodificacion especulativa multi-token (MTP-7 con verificacion adaptativa), Deep Context Parallelism de grado 2 y page_tokens de 256. La release del 22 de diciembre de 2026 incorpora un arreglo de barrera PDL en bvt_v3_kernels.cu que reduce la discrepancia prefill-decode del 88,5 % en MTP-7 y del 37,2 % sin MTP. No se informa del número de tokens de entrenamiento ni de la composición del dataset, ni de si hubo RLHF o DPO; en cualquier caso, corresponden al modelo base y no son modificados por esta cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en un rango amplio de dominios, con resultados altos en GPQA Diamond, MMLU-Pro y AA-Omniscience.
- Razonamiento matematico: puntuacion del 98,40 % en MATH-500 y 100 % en AIME 24+25.
- Generacion de codigo: la prueba de comportamientos incluye 3/3 tareas de Python y 5/5 de matematicas; la decodificacion en modo coding alcanza 271,4 tok/s con concurrencia 1.
- Tool calling / function calling: la suite Gate B incluye 2/2 de tool calls con JSON exacto, por lo que el modelo es apto para integraciones con herramientas estructuradas.
- Seguimiento de instrucciones: 73,00 % estricto y 77,67 % laxo en IFBench.
- Contexto largo: pruebas de aguja a 32K, 128K y 401K martcheadas, con 8/8 en lavd y estonia.
- Decodificacion especulativa integrada (MTP-7) y modo sin MTP, seleccionables por flags del runtime.
- Capacidad multimodal, de audio y de vision: no disponible en la informacion.
- Idiomas soportados: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con 19 millones de tokens de cache KV en VRAM (0,0 GiB de spill a host) el modelo puede mantener sesiones multi-turno extremadamente largas o agregar varios documentos de cliente en un único contexto; la concurrencia de 32 permite servir a decenas de conversaciones simultáneas por par de GPU.
- Generacion de codigo en producción asistida por herramientas: la puntuacion 100 % en Gate B de JSON de tool calls y 3/3 en Python lo hacen apto para agentes que invocan APIs y devuelven respuestas estructuradas; la decodificacion de 271,4 tok/s en concurrencia 1 encaja en asistentes en IDE.
- Analisis de documentos muy extensos: los PASS a 401 192 tokens permiten cargar contratos, expedientes o informes completos en una sola pasada con TTFT reportado de 19,25 s a 401K en hardware Max-Q.
- Agentes multi-paso con planificacion: MTP-7 con verificacion adaptativa y 84,00 % en AA-LCR v1.1 (~95K de contexto) sustentan tareas de razonamiento encadenado y recuperacion de informacion en contextos largos.
- Evaluacion matematica y científica: 98,40 % en MATH-500 y 100 % en AIME 24+25 permiten usar el modelo como solucionador en pipelines de verificacion o generacion de problemas en entornos de investigacion.
- Despliegue on-premise con alto secreto: al ejecutarse totalmente en VRAM en dos GPU RTX PRO 6000 o dos DGX Spark GB10, encaja en organizaciones que no pueden enviar datos a APIs externas; la licencia MIT simplifica la distribucion interna.
- Procesamiento de registros o logs extensos: la ventana de facto de ~19M tokens y la concurrencia 32 permiten ingerir lotes de logs o trazas completas por petición sin fragmentar.

## Benchmarks y rendimiento

Resultados medidos en `2× RTX PRO 6000 Blackwell Max-Q` con FLARE 0.7.7 y `--verify-weights`:

| Suite | DS41 BVT v3.1 (2,42 bpw, 0 QAD) | DS41 PRQ-TP2 (2,52 bpw) | Delta |
|---|---:|---:|---:|
| GPQA Diamond (198) | 88,89 % ± 2,23 % (176/198) | 86,87 % | +2,02 pp |
| MMLU-Pro (500) | 85,80 % ± 1,56 % (429/500) | 85,00 % | +0,80 pp |
| MATH-500 (500) | 98,40 % ± 0,56 % (492/500) | 98,20 % | +0,20 pp |
| AIME 24+25 (60) | 100,0 % (60/60) | 100,0 % | 0,00 pp |
| IFBench (300) | 73,00 % estricto / 77,67 % laxo | 62,33 % / 68,00 % | +10,67 pp |
| AA-LCR v1.1 (100, ~95K ctx) | 84,00 % ± 3,80 % (84/100) | 81,00 % | +3,00 pp |
| AA-Omniscience (600) | +2,50 ± 3,58 | +0,67 | +1,83 |

Métricas de calidad y verificacion:

| Métrica | Resultado | Notas |
|---|---|---|
| EidoCat v2.2.0 ctrl32 KLD | 0,0323-0,0346 nats, 92,8-93,2 % Top-1 | p95 = 0,15035 |
| EidoCat v2.2.0 full256 (4 096 pos) | 0,03888 nats, 90,75 % Top-1 | zero QAD |
| LIL OOD15 (960 pos) | 0,05197-0,05225 nats, 90,42-91,35 % Top-1 | — |
| Gate 5A prefill-vs-decode | 0,00993 (MTP-7) / 0,01211 (No-MTP) | -88,5 % / -37,2 % frente a pre-PDL |
| Long-context needles | 32K (1,50 s), 128K (5,94 s), 401K (19,25 s) PASS | 8/8 lavd y 8/8 estonia |
| Gate B Behavioral | 100 % PASS (10/10) | 5/5 matemática, 3/3 Python, 2/2 tool calls |

Throughput medido en `2× RTX PRO 6000 Max-Q` a 300 W:

| Escenario | C=1 | C=4 | C=8 | C=16 | C=32 |
|---|---:|---:|---:|---:|---:|
| decode_bench MTP-7 (tok/s) | 217,7 | 434,4 | 553,6 | 672,3 | no reportado |
| Real-Chat MTP-7 comm (tok/s) | 250,7-266,5 | 569,6 | 771,2 | 1 069,0 | 1 399,9 |
| Real-Chat MTP-7 sum (tok/s) | — | — | — | 1 160,5 | 1 595,5 |

Prefill en frío (cached=0): 17 029 tok/s a 2K, 23 906 a 8K, 24 724 a 32K, 24 142 a 128K (TTFT 5,43 s a 128K). La release con el arreglo PDL mejora la concurrencia 32 en +21,4 %. En modo servidor de 600 W (RTX PRO 6000 Server) no se detallan cifras completas en la informacion disponible.

## Requisitos de hardware

- VRAM por rango: 86,14 GiB; carga total de payloads 363,31 GiB entre TP2 y Engram (0 extents externos). Se recomienda minimo 96 GiB por GPU para margen.
- Hardware objetivo: `2× NVIDIA RTX PRO 6000 Blackwell` (sm_120a, gb202) o `2× NVIDIA DGX Spark GB10` como clúster RoCE (sm_121a), ambos con TP=2.
- Cache KV: 15,9-16,3 GiB de VRAM por la coleccion de paginas (DCP=2, 74 209 páginas de 256 tokens), sin spill a host.
- Compatibilidad con GPU consumer: no se declara. Las sm_120a y sm_121a corresponden a Blackwell profesional y GB10; el cuantizador requiere sm120/sm121 y kernels específicos.
- Despliegue: runtime FLARE 0.7.7/0.7.8 con `flare run --verify-weights`; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia y draft: `--max-concurrency 32 --mtp-draft-tokens 7 --mtp-adaptive-verification --speculative-token-capacity 64 --speculative-graph-budget 48`.
- Consumo declarado: 300 W TDP (Max-Q) y 600 W TDP (Server Edition). En Max-Q la temperatura máxima reportada en real-chat es 61 °C.
- Latencia y throughput: hasta 1 595,5 tok/s sumarizados en C=32 (Max-Q, MTP-7), TTFT de 5,43 s a 128K en prefill frío.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| eidonix/DeepSeek-V4.1-Flash-1214-BVT3-2.42bpw-TP2-FLARE | 543,58B | ~19M tokens KV en VRAM | MIT | HF, repo 579,1 GB | Cuantizado a 2,42 bpw, requiere FLARE 0.7.7+ |
| DeepSeek-V4.1-Flash-1214 (deepseek-ai) | 543,58B | no disponible | no disponible | HF (modelo base) | Sin cuantizar; pesos propietarios, no confirmado safetensors |
| DS41 PRQ-TP2 (2,52 bpw) | 543,58B | no disponible | no disponible | citado en la model card | Misma arquitectura, ligeramente menos comprimido |
| DS41 NativeTP4 | 543,58B | no disponible | no disponible | citado en la model card | Referencia comparativa de kernel |

No hay en la informacion proporcionada alternativas de otros proveedores con las que comparar de forma directa (mismo tamano y misma tarea).

## Limitaciones y advertencias

- Dependencia total del runtime FLARE: los pesos en formato propietario no pueden ejecutarse en llama.cpp, vLLM ni Ollama; el uso en producción exige aceptar las condiciones del runtime.
- Licencia MIT sobre el artefacto cuantizado, pero la licencia y condiciones reales del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no están disponibles en la informacion; conviene verificar antes de un uso comercial.
- Restricción de hardware: solo está validado en sm_120a (gb202) y sm_121a (gb10) con TP=2 y DCP=2; en otras GPU el funcionamiento no está garantizado.
- Requirement de memoria muy alto (86,14 GiB por rango, 363,31 GiB total en el repo); imposible en GPU consumer de gama alta actual salvo con un gran número de tarjetas, que no se documenta.
- Sesgos conocidos: no se reportan análisis de sesgo; al ser un derivado cuantizado de un modelo base, hereda los sesgos del original, que no se detallan.
- Riesgo de alucinación: no hay tasas específicas publicadas. Las metricas KLD y de aguja evalúan fidelidad frente a la referencia, no veracidad factual.
- Idiomas soportados no documentados; no se confirma cobertura multilingüe aparte de los datos de evaluación en inglés.
- Efectos de la cuantizacion: la perdida frente al modelo base se mide con EidoCat (KLD 0,032-0,039 nats) y AA-Omniscience (+2,50 ± 3,58), pero estas cifras provienen de métricas propietarias y deben considerarse orientativas.
- Cifras de rendimiento publicadas por el autor, no auditadas de forma independiente; las configuraciones de 600 W no tienen datos completos.
- Repo con 0 likes y 79 descargas en el momento de la consulta: ecosistema pequeño, poco soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eidonix/DeepSeek-V4.1-Flash-1214-BVT3-2.42bpw-TP2-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Documentacion y demos del runtime FLARE, papers o blogs: no disponibles en la informacion proporcionada.
