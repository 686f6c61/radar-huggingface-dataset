# karwin7664/VX-Gemma-4-12B-it-VTQ

## Resumen

VX-Gemma-4-12B-it-VTQ es una conversión cuantizada en formato GGUF del modelo google/gemma-4-12B-it, publicada por el usuario karwin7664 bajo la librería voltaxceed-dense. Los pesos están generados con VTQ (una cuantización vectorial tipo lattice, sin calibración, en contenedor GGUF v3) y están pensados para ejecutarse en GPUs NVIDIA mediante el ecosistema CUDAXceed, con soporte nativo declarado para arquitecturas desde Volta (sm_70) hasta Blackwell (sm_121a).

El paquete incluye tres artefactos: dos cuantizaciones del modelo principal (VTQ_T4, de unos 4,13 bits por peso y 5,73 GiB, y VTQ_T5, de unos 5,13 bits por peso y 7,12 GiB) y un borrador de decodificación especulativa DFlash de 5 capas con bloque 16, de 358 MiB. El modelo base tiene 11.907.350.320 parámetros (~11,9 mil millones) y es de tipo denso, no MoE.

Su relevancia práctica es la combinación de tamaño reducido con decodificación especulativa: en una V100 de 16 GB el autor reporta 72,51 tok/s en autoregresión pura y hasta 434,05 tok/s con DFlash activado, lo que permite servir un modelo de casi 12B en GPUs consumer o de generación anterior con margen para la caché KV. La licencia es Gemma, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de google/gemma-4-12B-it); cuantización VTQ sobre GGUF v3 |
| Parámetros totales | 11.907.350.320 (~11,9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card menciona caché KV de 32K en la configuración verificada) |
| Tipos de cuantización | VTQ_T4 (~4,13 bpw, SQNR 22,31 dB) y VTQ_T5 (~5,13 bpw, SQNR 28,37 dB); borrador DFlash en VTQ_T4 (SQNR 22,32 dB) |
| Idiomas soportados | No disponibles en metadatos; las pruebas del autor solo verifican generación coherente en inglés y coreano |
| Licencia | Gemma |
| Formato de pesos | GGUF (contenedor GGUF v3, librería voltaxceed-dense) |

Artefactos incluidos:

| Fichero | Formato y precisión | Tamaño | GPU recomendada según el autor |
|---|---|---|---|
| gemma4_12b_it_vtq_t4.gguf | VTQ_T4 (~4,13 bpw, SQNR 22,31 dB) | 5,73 GiB | 1× V100 16 GB o GPU de 12 GB o más (VRAM completa + DFlash + KV de 32K) |
| gemma4_12b_it_vtq_t5.gguf | VTQ_T5 (~5,13 bpw, SQNR 28,37 dB) | 7,12 GiB | 1× V100 16 GB o GPU de 12 GB o más (casi sin pérdida, VRAM completa + DFlash) |
| gemma4_12b_it_dflash_vtq_t4.gguf | DFlash 5 capas, B=16, VTQ_T4 (SQNR 22,32 dB) | 358 MiB | Borrador especulativo incluido (~597 MiB de VRAM en total) |

## Arquitectura y entrenamiento

El modelo es una cuantización directa de google/gemma-4-12B-it, un transformer denso de aproximadamente 11,9B de parámetros. No hay datos publicados sobre el entrenamiento del modelo base en la información disponible (número de tokens, composición del dataset, ajustes con RLHF o DPO), y la conversión a VTQ no implica un reentrenamiento: el autor indica que los pesos se convierten directamente desde el modelo oficial.

La innovación técnica destacable es doble. Por un lado, VTQ es un cuantizador vectorial tipo lattice calibración-libre en GGUF v3, distribuido como herramienta separada, que produce dos niveles de precisión con calidad medida en SQNR (22,31 dB para T4 y 28,37 dB para T5). Por otro lado, el paquete incluye un borrador DFlash de 5 capas y bloque 16 (procedente de z-lab/gemma4-12B-it-DFlash) para decodificación especulativa, con verificación sin pérdida declarada. El autor afirma haber verificado todos los artefactos extremo a extremo en hardware físico con sumas de comprobación en SHA256SUMS.txt.

## Capacidades

- Generación de texto y conversación (modelo instruct, sufijo -it, del modelo base Gemma 4 12B).
- Razonamiento y generación de código: las pruebas del autor incluyen suites de código, por ejemplo el caso binary_search.
- Salidas estructuradas: se han verificado pruebas de "Structured" con generación guiada de 1 a 200.
- Decodificación especulativa empaquetada (DFlash): acelera la generación con verificación sin pérdida, con E[τ] medido entre 8,50 y 10,20.
- Capacidades multimodales (VLM): los repositorios CUDAXceed y sus forks declaran soporte Dense/VLM, pero la model card no detalla capacidades de visión concretas de este modelo.
- Tool calling y uso como agente: no confirmado en la información disponible.
- Idiomas: solo se ha verificado inglés y coreano en las pruebas del autor; el resto no está documentado.

## Casos de uso

- Servicio de chat autoalojado en GPU de 12-16 GB: con VTQ_T4 (5,73 GiB) más el borrador DFlash (~597 MiB) y caché KV de 32K, cabe en VRAM completa en una V100 16 GB o una RTX 4070 Ti/4080 de 12-16 GB, permitiendo conversaciones de varios turnos sin descargar pesos a memoria del sistema.
- Reutilización de GPUs Volta y Turing: el ecosistema CUDAXceed da soporte nativo desde sm_70 y sm_75, de modo que clústeres con V100 o T4 pueden servir un modelo de ~12B a velocidades interactivas sin migrar a tarjetas más nuevas.
- Generación de código asistida con baja latencia: en la prueba sparkDash EN Code con DFlash sobre V100 16 GB se alcanzan 358,98 tok/s con E[τ]=8,50, lo que sirve para autocompletado y edición de código en IDE.
- Salidas JSON o estructuradas en pipelines: la suite de estructurados (1→200) rinde 434,05 tok/s con DFlash y temperatura 0,0, útil para extracción de campos y transformación de documentos con esquema fijo.
- Evaluación y prototipado rápido de un modelo de 12B en una máquina de desarrollo: VTQ_T4 reduce el peso a ~5,7 GiB y facilita comparar calidad frente a VTQ_T5 (7,12 GiB, SQNR 28,37 dB) antes de fijar la versión de producción.
- Sirvo detrás de una API compatible con endpoints (la etiqueta endpoints_compatible aparece en los metadatos): integración con clientes que hablen la API estándar de inferencia para prototipos internos.

## Benchmarks y rendimiento

Datos reportados por el autor en hardware físico (V100 16 GB, suites sparkDash EN y sparkDash-KO, mejor de tres ejecuciones):

| Configuración | Suite | Temp | Rendimiento (tok/s) | E[τ] / notas |
|---|---|---|---|---|
| V100 16 GB · VTQ_T4 (AR pura) | sparkDash EN Code | 0,0 | 72,51 | 1,00 (línea base) |
| V100 16 GB · VTQ_T4 + DFlash | sparkDash EN Structured (1→200) | 0,0 | 434,05 | E[τ]=10,20, sin pérdida |
| V100 16 GB · VTQ_T4 + DFlash | sparkDash EN Code (binary_search) | 0,0 | 358,98 | E[τ]=8,50, sin pérdida |
| V100 16 GB · VTQ_T4 + DFlash | sparkDash-KO | 0,0 | No disponible (tabla truncada) | — |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo. La tabla de rendimiento de la model card aparece truncada en el último punto, por lo que no hay cifras completas de la suite en coreano.

## Requisitos de hardware

- VRAM para VTQ_T4: 5,73 GiB de pesos; el autor indica que cabe completamente en VRAM en GPUs de 12 GB o más y en 1× V100 de 16 GB junto con DFlash y caché KV de 32K.
- VRAM para VTQ_T5: 7,12 GiB de pesos; también recomendado para 1× V100 16 GB o GPU de 12 GB o más con DFlash.
- Borrador DFlash: 358 MiB en disco y ~597 MiB de VRAM totales para el conjunto especulativo.
- GPUs soportadas por el ecosistema: Volta (V100, Titan V, sm_70), Turing (Quadro RTX 6000/8000, 2080 Ti, T4, sm_75), Ampere (A100, CMP 170HX, RTX 30, sm_80/86), Ada (RTX 40, L40S, RTX 6000 Ada, sm_89), Hopper (H100 SXM5/PCIe/NVL, H200, GH200, sm_90a) y Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark, sm_100a/103a/120a/121a).
- GPU consumer: sí, en GPUs de 12 GB o más (por ejemplo 2080 Ti 11 GB queda justo por debajo del mínimo declarado; 3060 12 GB, 4070 Ti 12 GB o 4080 16 GB encajan).
- Despliegue: motores CUDAXceed (hub y forks por arquitectura: VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense). La disponibilidad en vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible.
- Rendimiento medido: 72,51 tok/s en AR pura y 358,98-434,05 tok/s con decodificación especulativa en una V100 16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Gemma-4-12B-it-VTQ (este) | ~11,9B denso | No disponible (KV de 32K mencionada) | 72,51 tok/s AR; hasta 434,05 tok/s con DFlash en V100 16 GB | Gemma | Hugging Face, requiere motores CUDAXceed |
| google/gemma-4-12B-it (base sin cuantizar) | ~11,9B denso | No disponible | No disponible | Gemma | Hugging Face (pesos originales) |
| z-lab/gemma4-12B-it-DFlash | Borrador especulativo de 5 capas | No aplica | E[τ]=8,50-10,20 en combinación con el modelo | No disponible | Hugging Face |
| Alternativas de cuantización estándar tipo GGUF Q4/Q5 de gemma-4-12B-it | ~11,9B denso | No disponible | No disponible en la información proporcionada | Gemma | No disponible |

La comparación con otras cuantizaciones del mismo modelo base no está documentada: no hay cifras públicas de llama.cpp, vLLM u Ollama para este modelo en la información disponible. El tamaño de 12B sitúa al modelo en la misma liga que otros instruct de ~12B, pero no se ofrecen datos de terceros.

## Limitaciones y advertencias

- Sesgos: no hay información publicada sobre sesgos; al derivar de Gemma 4, hereda los del modelo base, que no se detallan.
- Alucinación: no hay evaluaciones de veracidad publicadas; la generación a temperatura 0,0 reduce variabilidad pero no elimina riesgo.
- Idiomas: solo hay verificación en inglés y coreano; el soporte multilingüe del modelo base no está documentado aquí.
- Licencia Gemma: sujeta a los términos de Gemma; conviene revisar las restricciones de uso comercial y las cláusulas de uso prohibido antes de producción.
- Dependencia de un ecosistema propio: los motores son forks de CUDAXceed vinculados al autor de la conversión; no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita portabilidad y soporte comunitario.
- Calidad de cuantización VTQ_T4: SQNR de 22,31 dB, inferior al T5 (28,37 dB); para tareas sensibles a precisión conviene evaluar T5 o el modelo sin cuantizar.
- Metadatos escasos: la model card está truncada, no declara idiomas ni contexto oficial, y no hay pipeline ni likes; descargas recientes (3.965) no equivalen a validación de calidad.
- Especificación de contexto: la model card menciona KV de 32K en la configuración verificada, pero no es una cifra oficial de contexto máximo.
- La cuantización VTQ 1.0 se describe como calibración-libre; no hay evaluación independiente de degradación en tareas específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-12B-it-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Borrador especulativo: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Ecosistema CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Configuración GPU interactiva y simulador: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- VoltaXceed-Dense (motor nativo Volta): https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks completos MoE + Dense: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
