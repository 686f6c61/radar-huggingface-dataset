# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw es una cuantización GGUF de tipo FITQ-128, sin calibración (zero-imatrix), del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. El modelo base emplea una arquitectura de mezcla de expertos con 40 capas, dimensión oculta H = 2048, 256 expertos enrutados con 8 activos más 1 experto compartido (d.ff = 512). La cuantización reduce el peso a 3,7 bits por parámetro efectivos y está diseñada específicamente para el motor VoltaXceed, orientado a GPU Volta (V100 / Titan V).

El paquete se distribuye en aproximadamente 30,0 GB de repositorio, con un núcleo de GPU de 18,50 GB más un fragmento PLE de 11,52 GB residente en RAM compartida en formato IQ4_NL. Incluye además el drafter MTP oficial del 7 de diciembre de 2026 embebido (capa blk.40) para decodificación especulativa sin GPUs adicionales, y una adaptación al coreano mediante KO-LoRA (m = 0,15) en las proyecciones densas Q8_0.

Su relevancia radica en tres factores: permite ejecutar un MoE de 56,4 mil millones de parámetros totales en GPUs Volta de 16-32 GB mediante descarga a RAM del fragmento PLE, incorpora adaptación específica al coreano con guardas de idioma, y añade decodificación especulativa nativa con el drafter MTP oficial. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp): 40 capas, H = 2048, 256 expertos enrutados / 8 activos + 1 compartido, d.ff = 512 |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (no se especifica el total de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128 (FITQ_T3P5 en gate/up/down, ~3,7 bpw), Q8_0 en proyecciones densas, IQ4_NL en expertos del drafter MTP y en el fragmento PLE, BF16 en routers |
| Idiomas soportados | ko, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion FITQ-128 nativa GGUF) |

## Arquitectura y entrenamiento

El modelo es una cuantización del MoE Qwen/Qwen4-35B-A3B (arquitectura qwen4exp), con 40 capas, dimensión oculta de 2048, 256 expertos enrutados de los que 8 están activos por token más un experto compartido, y dimensión de feed-forward de 512. La receta de cuantización es FITQ-128 sin imatrix: FITQ_T3P5 en las matrices gate/up/down, Q8_0 en las proyecciones densas y BF16 en los routers (SQNR de 19,19 / 19,19 dB). No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO).

Sobre el modelo base se aplica una adaptación al coreano mediante KO-LoRA con magnitud m = 0,15 en las proyecciones densas Q8_0, que según la model card reduce la probabilidad de fuga de tokens extranjeros no guardados en un factor de 87,7 (de 1,9206 % a 0,0219 %). Combinada con la opción `--lang-guard auto` de VoltaXceed, las fugas CJK llegan a 0/15 en el conjunto komix15. El paquete incorpora el drafter MTP oficial (capa blk.40) de la actualización del 7 de diciembre de 2026 del modelo base, en Q8_0 denso e IQ4_NL en expertos, junto con un vocabulario de borrador de 64K que preserva Hangul. Opcionalmente puede combinarse con un drafter auxiliar DMTP-v3 de 770 MiB en una GPU auxiliar.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la información disponible).
- Decodificación especulativa nativa mediante el drafter MTP oficial embebido, sin GPUs adicionales.
- Soporte opcional de un drafter auxiliar DMTP-v3 para aceleración adicional.
- Adaptación específica al coreano con reducción de fugas de tokens extranjeros (87,7×) y guarda de idioma configurable (`--lang-guard auto`).
- Soporte de peticiones estructuradas JSON/GBNF sin alteración según la model card.
- Ejecución en GPUs Volta (V100 / Titan V) mediante VoltaXceed, y en otras arquitecturas (Ampere, Turing, Hopper, Ada, Blackwell) mediante los forks correspondientes de CUDAXceed.
- Compatible con endpoints (`endpoints_compatible`).
- Capacidades de tool calling, agentes o visión: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de un MoE de 56,4 mil millones de parámetros en V100: el fragmento PLE de 11,52 GB se mantiene en RAM compartida y el núcleo de 18,50 GB reside en GPU, lo que permite servir el modelo en tarjetas Volta de 32 GB sin adquirir hardware más reciente.
- Asistentes conversacionales en coreano: la adaptación KO-LoRA y la guarda de idioma reducen las fugas de tokens CJK, adecuado para atención al cliente o chat en producción en coreano.
- Generación acelerada con decodificación especulativa: el drafter MTP embebido acelera la generación sin coste de VRAM adicional, útil en servicios de baja latencia.
- Servicio de API compatible con endpoints: el tag `endpoints_compatible` permite desplegarlo tras una capa de inferencia compatible con la API de OpenAI para integrarlo en pipelines existentes.
- Procesamiento de salidas estructuradas: según la model card, las peticiones JSON/GBNF pasan sin alteración, adecuado para extracción de datos y function calling estructurado.
- Entornos con hardware heterogéneo: los forks de CUDAXceed cubren sm_61 a sm_121a (Ampere, Turing, Hopper, Ada, Blackwell), lo que permite reutilizar el mismo artefacto GGUF en flotas mixtas.
- Investigación y evaluación de técnicas de cuantización: la receta FITQ-128 sin imatrix y el verificador fitq-Volta permiten reproducir y auditar el proceso de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas internas de cuantización y adaptación: SQNR de 19,19 / 19,19 dB en los routers BF16, reducción de fuga de tokens extranjeros de 1,9206 % a 0,0219 % (87,7×) y 0/15 fugas CJK en komix15 con `--lang-guard auto`.

## Requisitos de hardware

- VRAM estimada: 18,50 GB de núcleo en GPU más 11,52 GB de fragmento PLE IQ4_NL en RAM compartida; el repositorio completo ocupa 30,0 GB.
- GPU objetivo principal: Volta (V100 SXM2/PCIe de 16 o 32 GB, Titan V) mediante VoltaXceed (sm_70). Con V100 de 32 GB el núcleo cabe holgadamente; con V100 de 16 GB el núcleo de 18,50 GB no cabe y el fragmento PLE ya se descarga a RAM.
- GPUs compatibles mediante forks: Ampere (A100, RTX 30, CMP 170HX), Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Hopper (H100, H200, GH200), Ada (RTX 40, L40S), Blackwell (B200, RTX 50, RTX PRO 6000).
- GPU de consumo: no cabe en GPUs de consumo de 16 GB o menos por el núcleo de 18,50 GB; sería necesario hardware de 24 GB o más con descarga parcial a RAM.
- Opciones de despliegue: VoltaXceed y los forks de CUDAXceed (AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed); también plantillas cloud en Vast.ai y RunPod según la model card. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa con el drafter MTP y el drafter auxiliar DMTP-v3 está orientada a reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw | 56,4 B totales (MoE, 8+1 activos) | no disponible | sin benchmarks publicados; SQNR de routers 19,19 dB | Apache 2.0 | Hugging Face, motores CUDAXceed/VoltaXceed |
| Qwen/Qwen4-35B-A3B (base) | 35 B nominales (MoE) | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar) | 770 MiB | no aplica (drafter) | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada; la comparativa con alternativas de la misma categoría (cuantizaciones GGUF de otros autores del mismo modelo base) no está disponible.

## Limitaciones y advertencias

- Riesgo de alucinación inherente al modelo base: no se han publicado evaluaciones de fidelidad en la información disponible.
- Sesgos: la adaptación KO-LoRA está orientada al coreano; el comportamiento en otros idiomas distintos de ko/en/zh no está documentado.
- La cuantización a ~3,7 bpw con FITQ-128 puede degradar la calidad frente al modelo en BF16; no se publican comparativas de perplejidad ni de benchmarks frente al original.
- El núcleo de GPU (18,50 GB) más el fragmento PLE en RAM (11,52 GB) implica dependencia de ancho de banda de RAM compartida, con impacto en latencia no cuantificado.
- La ejecución requiere los motores específicos CUDAXceed/VoltaXceed y no se documenta compatibilidad con runtimes estándar como llama.cpp, vLLM u Ollama.
- Licencia Apache 2.0: permite uso comercial, pero debe revisarse la licencia del modelo base Qwen4-35B-A3B y cumplir sus condiciones de atribución.
- Los enlaces de la model card incluyen referral de afiliado en Vast.ai y RunPod; no afectan a la licencia pero conviene tenerlo en cuenta.
- No se documenta la longitud de contexto soportada; no asumir valores altos sin verificar con el motor de inferencia.
- El drafter MTP y el vocabulario de borrador de 64K están referidos a la actualización oficial del 7 de diciembre de 2026; versiones distintas del modelo base pueden no ser compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud CUDAXceed: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
