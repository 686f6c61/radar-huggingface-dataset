# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw es una cuantización GGUF nativa FITQ-128 de 4,2 bits por peso del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. Se trata de una variante adaptada al coreano mediante una LoRA sobre las proyecciones densas (m=0,15) y optimizada específicamente para ejecutarse en GPUs Volta (V100) mediante el motor VoltaXceed, del ecosistema CUDAXceed.

El modelo conserva la arquitectura del base: 40 capas, dimensión oculta de 2048 y 256 expertos enrutados con 8 activos más 1 compartido por capa, lo que da lugar a un total de unos 56.400 millones de parámetros almacenados pero con un coste computacional de modelo de 3B activos. La receta FITQ-128 es "calibration-free" (sin imatrix), y el paquete incluye el borrador MTP oficial de Qwen del 7 de diciembre de 2026 para decodificación especulativa.

Su relevancia ahora radica en que permite servir un modelo MoE de clase 35B con menos de 12 GB de RAM adicional sobre GPUs V100 de 16 o 32 GB, sin perder calidad apreciable frente a una versión Q8_0 del mismo modelo (KL media de 0,083 y coincidencia de argmax del 90,5%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, H=2048, 256 expertos enrutados, 8 activos + 1 compartido, d.ff=512) |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub; etiquetado como 35B-A3B en el nombre) |
| Parámetros activos | 3B (según la convención A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FITQ-128 a 4,2 bpw (tipos GGUF FITQ_T2..FITQ_T5), proyecciones densas Q8_0, routers BF16, expertos IQ4_NL en el borrador MTP |
| Idiomas soportados | coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos nativos FITQ) |

## Arquitectura y entrenamiento

El modelo es una cuantización de Qwen/Qwen4-35B-A3B, un transformer parcialmente disperso con arquitectura MoE: 40 capas, 256 expertos enrutados con 8 activos y 1 experto compartido por capa, dimesión oculta de 2048 y dimensión de FFN de 512. Los metadatos del Hub reportan 56.376.690.560 parámetros totales almacenados.

La cuantización emplea la receta FITQ-128 (tipos GGUF FITQ_T4 en gate/up/down, Q8_0 en proyecciones densas con una LoRA coreana de m=0,15, y routers en BF16 con SQNR de 22,25 dB). El proceso es "calibration-free": no usa imatrix ni datos de calibración, reduciendo la probabilidad de fuga de tokens extranjeros en 87,7 veces (de 1,9206% a 0,0219%). Además, el paquete incrusta la capa MTP oficial (blk.40) de Qwen actualizada el 7 de diciembre de 2026, que actúa como drafter para decodificación especulativa sin consumir GPUs adicionales, y opcionalmente se puede combinar con el drafter auxiliar Qwen4-35B-A3B-KO-DMTP-v3 (770 MiB) en una segunda V100.

## Capacidades

- Generación de texto conversacional multilingüe (coreano, inglés y chino).
- Razonamiento y matemáticas heredados del modelo base Qwen4-35B-A3B.
- Generación de código y salidas estructuradas (se menciona soporte para JSON y GBNF en el guardián de idioma del motor).
- Decodificación especulativa mediante el borrador MTP oficial integrado (blk.40) y un drafter auxiliar opcional de 4+1 taps.
- Adaptación coreana que evita fugas de tokens extranjeros permaneciendo compatible con prompts en chino y japonés.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`) y formato conversacional.

## Casos de uso

- Atención al cliente en coreano: el modelo incorpora una LoRA coreana con reducción de fugas de tokens extranjeros del 87,7×, lo que permite conversaciones multi-turno en coreano sin contaminación idiomática.
- Generación de código y salidas estructuradas: soporta JSON y GBNF según la model card, lo que permite integrarlo en pipelines que requieran respuestas parseables.
- Despliegue en infraestructura heredada con V100: requiere una V100-32GB o dos V100-16GB, con un shard PLE de 11,52 GB en RAM, lo que permite reutilizar GPUs Volta sin adquirir Ampere o Hopper.
- Decodificación especulativa de bajo coste: el borrador MTP oficial integrado no necesita GPU extra y reduce la latencia de generación en modelos MoE.
- Asistente conversacional multilingüe (coreano, inglés y chino) en entornos con restricciones de memoria, gracias a los 4,2 bpw que reducen el peso del modelo a 32 GB de repo.
- Investigación en cuantización de modelos MoE: la receta FITQ-128 sin calibración y las métricas KL frente a Q8_0 (KL media 0,083, argmax 90,5%) sirven de referencia para estudiar cuantización sin imatrix.

## Benchmarks y rendimiento

| Métrica | Valor | Referencia |
|---|---|---|
| KL media vs KO-Q8_0 | 0,08303 (IC 95%: 0,0680-0,0997) | N=27 prompts, 4.946 posiciones |
| KL mediana vs KO-Q8_0 | 0,01742 | Mismo conjunto |
| KL p95 | 0,31039 | Mismo conjunto |
| Coincidencia de argmax | 90,50% (4.476/4.946) | Mismo conjunto |
| SQNR de routers | 22,25 dB | Receta FITQ-128 |
| Reducción de fuga de tokens extranjeros | 87,7× (1,9206% → 0,0219%) | Adaptación KO-LoRA m=0,15 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 20,52 GB de núcleo en GPU más 11,52 GB de shard PLE IQ4_NL residente en RAM compartida.
- GPU recomendadas: 1× V100-32GB, 2× V100-16GB o 4× V100-16GB (el autor reporta 0 misses en esta configuración). También es compatible con Titan V y, según la tabla del ecosistema Xceed, con GPUs Ampere, Turing, Ada Lovelace y Blackwell mediante los forks correspondientes.
- Consumer GPU: no se indica compatibilidad con GPUs de consumo; la configuración de referencia es profesional (V100).
- Despliegue: requiere VoltaXceed (PR #7 / PR #8+) o el hub CUDAXceed; para una variante compatible con llama.cpp estándar existe la versión Q8_0 denominada karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF FITQ | VoltaXceed / CUDAXceed |
| karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0 | 56,4B totales / 3B activos | no disponible | no disponible | GGUF Q8_0 | llama.cpp estándar |
| karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 | no disponible (drafter auxiliar, 770 MiB) | no disponible | no disponible | no disponible | VoltaXceed (V100 auxiliar) |
| Qwen/Qwen4-35B-A3B | ~56,4B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |

## Limitaciones y advertencias

- Los metadatos del Hub reportan 56,4B parámetros totales aunque el nombre comercial indique 35B-A3B; conviene verificar el tamaño real antes de planificar memoria.
- La licencia Apache 2.0 del modelo base se mantiene, pero el backend VoltaXceed/CUDAXceed es un ecosistema externo del mismo autor; verificar sus condiciones antes de uso comercial.
- La cuantización a 4,2 bpw introduce pérdida medible frente a Q8_0 (KL media 0,083, coincidencia de argmax 90,5%), por lo que puede haber divergencias en tareas sensibles.
- Riesgo de alucinación inherente a un modelo de 3B activos y a su cuantización agresiva; se recomienda validación en producción.
- Contexto máximo no documentado en la información disponible; no asumir ventanas largas.
- El 11,52 GB de shard PLE en RAM significa que el modelo no cabe íntegramente en 16 GB de VRAM y depende de memoria de host; la latencia puede verse afectada por el ancho de banda PCIe.
- No es compatible con llama.cpp estándar por el uso de tipos FITQ nativos; requiere VoltaXceed o CUDAXceed.
- Idioma: la adaptación es específica al coreano; el rendimiento en español u otros idiomas no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador interactivo GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
