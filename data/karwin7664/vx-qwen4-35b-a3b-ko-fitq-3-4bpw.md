# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw es una cuantización GGUF nativa en formato FITQ-128 de 3,4 bits por peso del modelo Qwen4-35B-A3B (arquitectura MoE con 40 capas y 56.376.690.560 parámetros totales en pesos completos segun los metadatos del Hub). La publica el usuario karwin7664 bajo licencia Apache 2.0 y esta orientada al ecosistema VoltaXceed/CUDAXceed, motores de inferencia adaptados a GPUs NVIDIA antiguas como la Tesla V100 (sm_70).

La cuantización es "calibration-free" (sin imatrix), emplea tensores FITQ_T3 en proyecciones gate/up, FITQ_T3P5 en down, Q8_0 en proyecciones densas e IQ4_NL en los expertos compartidos del modulo MTP. Incluye una adaptacion al coreano mediante una LoRA (m=0.15) que reduce la fuga de tokens extranjeros de 1,9206 % a 0,0219 % (factor de 87,7x) y un drafter MTP oficial embebido (capa blk.40 actualizada el 7 de diciembre de 2026), lo que permite decodificacion especulativa sin GPU adicional.

Su relevancia actual radica en que demuestra que modelos MoE de ~35B activando ~3B parametros pueden ejecutarse en una unica V100-32GB con 11,52 GB de RAM de sistema para el shard PLE, algo que historicamente exige hardware mucho mas moderno. El repositorio ocupa 28,7 GB e incluye 3.115 descargas y 0 likes desde su creacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp): 40 capas, hidden size H = 2048, 256 expertos enrutados + 1 compartido, 8 activos, d.ff = 512 |
| Parametros totales | 56.376.690.560 (metadatos completos del Hub); la denominacion 35B-A3B indica ~35B totales y ~3B activos |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la ficha; el vocabulario de drafter soporta 64K ids |
| Tipos de cuantizacion | FITQ-128 (FITQ_T3, FITQ_T3P5), Q8_0, IQ4_NL, BF16 (routers); 3,4 bits por peso |
| Idiomas soportados | Ko (coreano), en (ingles), zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con tipos FITQ_T2..FITQ_T5 (ids 58..63), nativo de VoltaXceed |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen4-35B-A3B, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer MoE con 40 capas y dimension oculta H=2048. Cada capa dispone de 256 expertos enrutados mas 1 experto compartido, activando 8 expertos enrutados por token (aproximadamente 3B de parametros activos). El modelo incluido en el archivo GGUF contiene: proyecciones gate/up en FITQ_T3, proyecciones down en FITQ_T3P5, proyecciones densas en Q8_0 (con la LoRA coreana m=0.15 integrada), routers en BF16 con SQNR de 15,88 dB y 19,19 dB, expertos compartidos del modulo MTP en IQ4_NL y capa densa MTP en Q8_0. La cuantizacion es calibration-free (sin imatrix, "zero-imatrix").

Datos de entrenamiento originales de Qwen4-35B-A3B: no disponibles en la informacion proporcionada. El MTP embebido corresponde a la actualizacion oficial del 7 de diciembre de 2026 (commit e45bb95). El paquete incluye tambien un vocabulario de drafter de 64K ids que preserva hangul. Existe un drafter auxiliar opcional (Qwen4-35B-A3B-KO-DMTP-v3, 770 MiB, con taps attn_mix en las capas L20/24/28/32/36) que se puede ejecutar en una segunda V100. La innovacion tecnica principal es el formato FITQ-128, pensado para GPUs Volta sin soporte de tipos de cuantizacion modernos (los tipos FITQ requieren VoltaXceed, PR #7 / PR #8+).

## Capacidades

- Generacion de texto conversacional (pipeline: text-generation) multilingue en coreano, ingles y chino.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (sin mediciones especificas publicadas en la ficha).
- Decodificacion especulativa via modulo MTP oficial embebido (capa blk.40) y drafter auxiliar opcional de 770 MiB.
- Estructuracion de salida mediante JSON/GBNF (prueba documentada: pasa peticiones estructuradas sin alteraciones).
- Filtro de idioma integrado (--lang-guard auto en VoltaXceed): 0/15 fugas CJK en el test komix15, manteniendo intactas las peticiones en chino y japones.
- Prevencion de fuga de tokens extranjeros mediante LoRA coreana m=0.15 (reduccion de 87,7x).
- Soporte de inferencia en GPUs Volta (V100-32GB x1, V100-16GB x2 o x4) con offloading parcial a RAM (PLE, 11,52 GB).

## Casos de uso

- Inferencia en hardware legacy (V100): el modelo cabe en una sola Tesla V100-32GB (17,16 GB en GPU) con 11,52 GB de RAM para el shard PLE. Ideal para organizaciones con parques de V100 sin migrar a Ampere/Hopper.
- Despliegue en multi-GPU 16GB: configuraciones 2x V100-16GB y 4x V100-16GB con 0 fallos de memoria, para entornos academicos o de investigacion con V100 antiguas.
- Generacion de texto en coreano: la LoRA integrada m=0.15 elimina practicamente la mezcla de tokens no coreanos (0,0219 %), adecuado para chatbots dirigidos a usuarios coreanos.
- Aplicaciones de produccion con salida estructurada: soporta JSON/GBNF, lo que permite integraciones con APIs, agentes y sistemas de extraccion de datos.
- Investigacion sobre cuantizacion MoE: el tamaño reducido (3,4 bpw) y la ausencia de imatrix hacen del modelo una referencia para estudiar el impacto de FITQ-128 en calidad.
- Aceleracion especulativa en produccion: el MTP embebido permite reducir la latencia por token en entornos que no pueden asignar una segunda GPU; con el drafter auxiliar opcional se obtiene mayor throughput.
- Inferencia multilingue de corpus tecnico (ko/en/zh) para documentacion, resumenes o busqueda semantica en pipelines de conocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha tecnica del autor menciona dos cifras de calidad de cuantizacion (SQNR de 15,88 dB y 19,19 dB para routers BF16), un ratio de fuga de tokens extranjeros (1,9206 % -> 0,0219 %, factor 87,7x) y 0/15 fugas en el conjunto komix15, pero no incluye MMLU, HumanEval, GSM8K ni otras metricas comparables.

## Requisitos de hardware

- VRAM estimada: 17,16 GB en GPU (nucleo cuantizado) mas 11,52 GB en RAM del host para el shard PLE en IQ4_NL. El repositorio pesa 28,7 GB en disco.
- GPU recomendadas: 1x V100-32GB, 2x V100-16GB o 4x V100-16GB, con 0 fallos de memoria segun el autor. Se menciona compatibilidad alternativa con Ampere (A100, CMP 170HX, RTX 30), Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Hopper (H100 SXM5/PCIe/NVL, H200, GH200), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark), siempre via los motores CUDAXceed o sus forks.
- Consumer GPU: si, en GPUs de 24 GB o mas con suficientes GB de RAM del sistema (por ejemplo RTX 3090/4090 o RTX 5090) mediante AdaXceed/BlackwellXceed, aunque las configuraciones validadas por el autor son V100.
- Motores de despliegue: VoltaXceed (target primario), CUDAXceed (hub), AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed. No compatible con llama.cpp estandar para los tipos FITQ_T2..FITQ_T5; el autor ofrece una variante Q8_0 compatible con llama.cpp (VX-Qwen4-35B-A3B-KO-Q8_0).
- Latencia y throughput: no disponibles. Se menciona que la decodificacion especulativa via MTP reduce el coste de generacion respecto a decodificacion autoregresiva pura.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw (karwin7664) | 56,4B en pesos / ~3B activos | No disponible | Benchmarks no publicados; fuga de tokens extranjeros 0,0219 % | Apache 2.0 | Hugging Face (3.115 descargas) |
| Qwen/Qwen4-35B-A3B (base) | ~35B / ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| VX-Qwen4-35B-A3B-KO-Q8_0 (karwin7664) | 56,4B en pesos / ~3B activos | No disponible | No disponible; formato 8 bits, compatible llama.cpp | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar) | 770 MiB (drafter) | No aplica | Acelera decodificacion especulativa | No disponible | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion propio del modelo base Qwen4-35B-A3B; no hay evaluaciones publicadas en la ficha.
- La cuantizacion a 3,4 bpw conlleva perdida de calidad respecto al modelo completo; los SQNR de routers (15,88 y 19,19 dB) indican ruido apreciable en las decisiones de enrutamiento.
- Requiere motores especificos (VoltaXceed o forks de CUDAXceed); los tipos FITQ_T2..FITQ_T5 no son compatibles con llama.cpp ni con motores estandar, lo que limita portabilidad.
- El componente PLE necesita 11,52 GB de RAM del host, por lo que el despliegue no es posible en sistemas con poca memoria aunque la GPU sea suficiente.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo solo esta validado en coreano (con LoRA integrada), en proyectos de investigacion y en pruebas de fuga; las pruebas de idioma confirman fugas de CJK en ausencia del filtro --lang-guard auto.
- El soporte oficial de idiomas se limita a ko, en y zh; otros idiomas pueden producir salidas degradadas o mezclas.
- El commit de referencia (e45bb95) indica actualizaciones frecuentes del MTP por parte del autor; la reproducibilidad de resultados a largo plazo puede verse afectada.
- Los datos de contexto, benchmarks y rendimiento del modelo base no estan disponibles en la informacion proporcionada; conviene validarlos en entorno propio antes de produccion.
- El drafter auxiliar opcional (DMTP-v3) requiere una segunda GPU, y no se detalla su licencia ni calidad de prediccion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Q8_0 compatible llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter opcional: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Motor VoltaXceed (Volta): https://github.com/wjsghk7664/VoltaXceed
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ-Volta: https://github.com/wjsghk7664/fitq-Volta
- Demos e instalacion: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
