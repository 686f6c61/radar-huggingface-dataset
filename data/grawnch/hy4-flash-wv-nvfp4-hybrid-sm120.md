# Grawnch/Hy4-Flash-WV-NVFP4-Hybrid-SM120

## Resumen

Hy4-Flash-WV-NVFP4-Hybrid-SM120 es una cuantizacion hibrida de precisión mixta del modelo multimodal tencent/Hy4-flash, publicada por el usuario Grawnch. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 220,25B parametros activos y una torre de vision SigLIP2 en BF16 exacto, orientado a tareas image-text-to-text. La cuantizacion combina NVFP4 rotado de dos niveles para expertos y proyecciones criticas con un esquema VQ-4096 de 4 dimensiones y precision SWZ8_G32 en capas densas, alcanzando 3,9650 bits por peso (bpw) en el backbone MoE.

La relevancia de esta ficha reside en que demuestra que es posible comprimir un modelo MoE de gran tamano hasta ~83 GB de backbone GPU manteniendo una fidelidad notable frente a la referencia BF16, con una Rel-MSE de salida del 0,0329% (27,4 veces menor que NVFP4 estandar libre de datos). Incorpora tambien un drafter especulativo DFly2 recalibrado de 0,85B parametros y un runtime propio (Weave Universal Runtime) que soporta Linux x86_64 y Windows amd64 sobre arquitecturas sm_80 a sm_120a.

El modelo esta empaquetado con servidores OpenAI y Open-WebUI, y su licencia es la tencent-hy-license, lo que condiciona el uso comercial. Esta pensado para despliegue en GPUs Blackwell (RTX PRO 6000 de 96 GB), con opciones de offload en frio para presupuestos de VRAM mas reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base tencent/Hy4-flash) con torre de vision SigLIP2 ViT y drafter especulativo DFly2 |
| Parametros totales | No disponible (modelo base con 220,25B parametros activos reportados) |
| Parametros activos | 220,25B (backbone) + 0,85B (drafter DFly2) |
| Longitud de contexto | Hasta 32.768 tokens medidos en prefill; ventana de servicio configurable (ejemplo con --max-seq 8192) |
| Tipos de cuantizacion | NVFP4 rotado de dos niveles (4,5000 bpw) + VQ-4096 4D (3,3125 bpw) + SWZ8_G32 (8,50 bpw) en capas densas; mezcla W-NVFP4 / A8 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | Pesos propietarios empaquetados para el runtime Weave (no safetensors/GGUF estandar); incluye host-mmap Engram en fp8_exact |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atencion MLA (multi-head latent attention), expertos compartidos y una torre de vision SigLIP2 en BF16 exacto. La cuantizacion de Grawnch aplica NVFP4 rotado de dos niveles (E2M1 con escalas de bloque UE4M3/16 optimas en MSE y escala de experto FP32 potencia de 2 exacta en dominio FWHT-128) a los expertos "calientes" y proyecciones de alto jacobiano, complementado con VQ-4096 de 4 dimensiones en espacio de salida (MODE3) para el resto de expertos. Las capas densas MLA, expertos compartidos, embed_tokens y lm_head se mantienen en SWZ8_G32 (8,50 bpw).

El pipeline de calibracion emplea hessianos secuenciales Gate/Up -> Down en cascada, parches SVD de rango 8 en down_proj Top-32 y una transformacion Snake P_pi en dominio FWHT-128 para evitar subnormales UE4M3 (0,0% reportado). El drafter especulativo DFly2 se recalibra en bucle cerrado y se valida con paridad greedy 96/96 y 64/64 con CUDA Graph exacto. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo (hasta 32K tokens medidos).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre SigLIP2 en BF16.
- Generacion de codigo, con rendimiento medido en decodificacion especulativa de 55,26 tok/s.
- Razonamiento matematico, con 65,44 tok/s en decodificacion especulativa.
- Generacion de JSON estructurado, con 63,79 tok/s en decodificacion especulativa.
- Decodificacion especulativa nativa mediante drafter DFly2 + SAM, con paridad greedy exacta.
- Recuperacion exacta multi-needle en contextos largos (3/3 en prueba de 21.606 tokens).
- Despliegue como servidor compatible con API OpenAI y Open-WebUI.
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32K tokens, lo que permite mantener historiales extensos y documentos de referencia en la misma ventana sin truncar.
- Generacion de codigo en produccion: con 55,26 tok/s en decodificacion especulativa y soporte de servidor OpenAI, puede integrarse en pipelines de CI/CD o asistentes de IDE que requieran baja latencia por token.
- Razonamiento matematico asistido: la decodificacion especulativa alcanza 65,44 tok/s en dominios matematicos, adecuado para tutoria o resolucion de problemas paso a paso.
- Extraccion de datos estructurados: la generacion de JSON a 63,79 tok/s y la fidelidad de cuantizacion (KLD 0,07413 en math/code) lo hacen apto para pipelines ETL que parsean documentos e imagenes.
- Analisis de documentos con imagen: la torre SigLIP2 en BF16 permite tareas image-text-to-text como descripcion de capturas, extraccion de tablas o respuesta a preguntas sobre figuras.
- Recuperacion en contextos largos: la prueba de multi-needle con 21.606 tokens y recall 3/3 lo habilita para RAG sobre contratos, manuales o bases de conocimiento extensas.
- Despliegue en estaciones Blackwell: con 83,15 GB de backbone y ~16 GiB de margen para KV, cabe en una RTX PRO 6000 de 96 GB, permitiendo inferencia local de un MoE de 220B activos.

## Benchmarks y rendimiento

| Benchmark / metrica | Resultado medido |
|---|---|
| Throughput decode plano (M=1, B=1) | 47,93 tok/s |
| Throughput decode especulativo (code / math / json / prose) | 55,26 / 65,44 / 63,79 / 55,16 tok/s |
| Throughput decode batcheado (B=4 / B=8 / B=16, ctx 2K) | 111,0 / 165,4 / 233,8 tok/s |
| Prefill S=512 | 1983,1 tok/s (258,18 ms) |
| Prefill S=2048 | 1915,4 tok/s (1069,23 ms) |
| Prefill S=8192 | 1700,9 tok/s (4816,28 ms) |
| Prefill S=32768 | 1327,5 tok/s (24684,10 ms) |
| Paridad greedy DFly2 + SAM | 96/96 (100%) + 64/64 CUDA Graph exacto |
| Blind-Val 2K Overall: PPL BF16 vs WV-v6.7 | 13,4214 vs 11,9456 (delta -1,4758) |
| Blind-Val 2K Overall: KLD / Top-1 / Top-5 | 0,22712 / 90,413% / 97,869% |
| Blind-Val 2K Self-Gen Math/Code: KLD / Top-1 | 0,07413 / 95,09% |
| Blind-Val 8K Overall: PPL BF16 vs WV-v6.7 | 34,8908 vs 30,8164 (delta -4,0744) |
| Blind-Val 8K Overall: KLD / Top-1 / Top-5 | 0,34514 / 84,538% / 97,168% |
| Multi-needle 21.606 tokens | 3/3 (100%), prefill 37,6369 s, decode 49,3 tok/s, tau medio 5,222 |
| Rel-MSE salida MoE vs NVFP4 estandar | 0,0329% vs 0,9023% (27,4x menor) |

## Requisitos de hardware

- VRAM estimada: backbone GPU de 83,15 GB (77,44 GiB) mas ~16 GiB de margen para KV; disco total de 147,83 GB incluyendo Engram.
- GPU recomendadas: RTX PRO 6000 de 96 GB (Blackwell, sm_120a), A100/H100 mediante el runtime universal sm_80-sm_120a.
- Cabe en consumer GPU: no de forma nativa; requiere offload en frio con `--offload-cold --vram-budget-gb 12.0` para presupuestos reducidos, a costa de latencia.
- Opciones de despliegue: runtime propietario Weave (`wv_runtime v1.5.11+`) con servidor OpenAI y Open-WebUI; no compatible con vLLM, llama.cpp, Ollama o TGI en el estado actual.
- Latencia y throughput: prefill de 1983,1 tok/s a S=512 y 1327,5 tok/s a S=32768; decode plano de 47,93 tok/s y especulativo de hasta 65,44 tok/s en matematicas.
- Requiere compilacion SASS-only para sm_120a con instrucciones QMMA.16832.F32.E4M3.E2M1 y `__dp4a`; no funciona en arquitecturas anteriores sin el runtime universal.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | bpw MoE | Rel-MSE salida | Top-1 math/code | Licencia |
|---|---|---|---|---|---|---|
| Hy4-Flash-WV-NVFP4-Hybrid-SM120 | 220,25B + 0,85B drafter | 32K | 3,9650 | 0,0329% | 95,09% | tencent-hy-license |
| AngelSlim NVFP4 | 220,25B (base) | No disponible | 4,500 | 0,9023% | < 94% | no disponible |
| Avifenesh NVFP4 | 220,25B (base) | No disponible | 4,500 | 0,9023% | < 94% | no disponible |
| atakans NVFP4 | 220,25B (base) | No disponible | 4,500 | 0,9023% | < 94% | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria (por ejemplo, otros MoE multimodales de ~200B) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia tencent-hy-license: restricciones de uso comercial que deben revisarse antes de produccion; no es una licencia open source permisiva.
- Requiere el runtime propietario Weave; no es desplegable con herramientas estandar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- Dependencia de arquitectura Blackwell sm_120a para el maximo rendimiento; en GPUs anteriores el rendimiento puede degradarse.
- La cuantizacion NVFP4 introduce error de activacion (W-NVFP4 / A8), aunque el autor reporta 0,0329% de Rel-MSE frente a 0,9023% de NVFP4 estandar.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- El rendimiento en contextos de 8K muestra degradacion de Top-1 (84,538%) frente a 2K (90,413%), lo que debe tenerse en cuenta en tareas de recuperacion exacta.
- La ficha se basa exclusivamente en la model card del autor; no hay validacion independiente de las metricas reportadas.
- Tamano de disco de 147,83 GB y VRAM de ~83 GB limitan el despliegue a infraestructura de gama alta.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Hy4-Flash-WV-NVFP4-Hybrid-SM120
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Referencia de logits BF16: https://huggingface.co/Grawnch/Hy4-Flash-BF16-Reference-Logits
- Binarios del runtime Weave: https://huggingface.co/Grawnch/wv-runtime-binaries
