# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw

## Resumen

VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw es una cuantizacion vectorial GGUF de 3,625 bits por peso (bpw) del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario karwin7664. Emplea el formato VTQ (Vector/Lattice Quantization) orientado especificamente a las tensor cores FP16 m8n8k4 de NVIDIA Volta (`sm_70`), de modo que el modelo pueda ejecutarse de forma nativa en una Tesla V100 de 16 GB. El paquete incluye el backbone de 30B en texto, un drafter especulativo DFlash-2 de 5 capas, una torre de vision de 50 capas en `mmproj` (dos variantes) y una licencia Apache 2.0.

Segun la model card, el conjunto completo (modelo de texto, DFlash-2, torre visual y cache KV de 32K) cabe en una unica V100 de 16 GB con 651,5 MiB de VRAM libre, lo que reduce drasticamente la barrera de hardware para un VLM de 30B. El modelo base es de tipo denso, no MoE, y el autor destaca mejoras de rendimiento frente a alternativas Q4_K o FITQ-128 en Volta: +27-55 % en prefill, +25-35 % en decode y mayor SQNR. Aunque los metadatos del Hub indican 2.772.159.744 parametros de pesos, la denominacion y el tamanio del repo (~16,4 GB, backbone de 11,77 GiB) corresponden a la familia 30B, por lo que la cifra del Hub probablemente refleje solo una parte de los tensores.

Es especialmente relevante ahora porque reutiliza GPUs Volta (generacion 2017-2018) para cargas multimodales de 32K de contexto, con un ecosistema propio de motores CUDA (CUDAXceed, VoltaXceed-Dense `vxd` v0.1.1) que no depende de las pilas usuales de vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE) con torre de vision de 50 capas y drafter especulativo DFlash-2 de 5 capas; cuantizacion VTQ nativa Volta; metadatos del Hub: 2.772.159.744 parametros |
| Parametros totales | 30B (familia Muse-Glimmer-1.5-30B); cifra exacta del checkpoint cuantizado no disponible |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K (cache KV citada en la model card) |
| Tipos de cuantizacion | VTQ_T3P5 (backbone, 3,625 bpw), VTQ_T4 + Q8_0 (drafter), VTQ_T5 y VTQ_T4 (mmproj); GGUF v3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (VTQ) |

## Arquitectura y entrenamiento

Es una cuantizacion de un modelo denso multimodal de la familia Muse-Glimmer-1.5-30B. El checkpoint principal `muse_glimmer_1_5_30b_vtq_t3p5.gguf` (11,77 GiB) contiene el backbone de texto en All-VTQ_T3P5 a 3,625 bpw con una SQNR media de 18,93 dB. Se acompana de un drafter especulativo oficial DFlash-2 de 5 capas en VTQ_T4 + Q8_0 (1,39 GiB) para decodificacion especulativa, y de una torre de vision de 50 capas separada (`mmproj`), disponible en VTQ_T5 (1,15 GiB, SQNR 28,36 dB) o VTQ_T4 (954 MiB, SQNR 22,30 dB). El codificador de vision se documenta como 50/50 FULL-VRAM junto con el backbone.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. La innovacion destacada es el formato VTQ, que asigna los pesos cuantizados a coord enadas de red que encajan con las operaciones m8n8k4 FP16 de las tensor cores Volta; el autor afirma ganancias de +27-55 % en prefill, +25-35 % en decode y mayor SQNR respecto a Q4_K o FITQ-128 en esa arquitectura. El ecosistema de ejecucion (CUDAXceed y forks por arquitectura: VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense) es proporcionado por el propio autor del fork.

## Capacidades

- Generacion de texto y razonamiento sobre entradas de hasta 32K tokens con el backbone de 30B.
- Entrada multimodal imagen + texto (pipeline `image-text-to-text`): descripcion de imagenes, VQA, lectura de documentos visuales.
- Decodificacion especulativa mediante el drafter DFlash-2 de 5 capas, con mejoras de velocidad documentadas (146,9 tok/s en VLM Q&A, 304,6 tok/s en modo estructurado sobre V100 16 GB).
- Modo estructurado compatible con salida controlada, segun las cifras del autor.
- Capacidades multilingues: no disponible (los idiomas soportados no se detallan en la model card).
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- **VQA y analisis de imagenes en produccion con GPU Volta**: una V100 de 16 GB puede atender peticiones imagen-pregunta con el backbone de 30B, el drafter y una ventana de 32K simultaneamente, sin migrar a hardware Ampere o Ada.
- **Digitalizacion y extraccion de documentos**: el modelo procesa imagenes de documentos con salida estructurada a 304,6 tok/s segun la medicion del autor, apta para pipelines de OCR-semantico o extraccion de campos en lote.
- **Asistentes multimodales de contexto largo**: las 32K de contexto permiten mantener conversaciones con multiples imagenes y texto acumulado, util para soporte tecnico guiado por capturas o diagramas.
- **Reutilizacion de flotas de V100 en investigacion**: laboratorios con servidores Volta (V100/Titan V) pueden desplegar un VLM de 30B sin adquirir GPUs nuevas, usando el motor VoltaXceed-Dense (`vxd`) documentado por el autor.
- **Prototipado de baja latencia con decodificacion especulativa**: el drafter DFlash-2 incluido permite estudiar o desplegar decodificacion especulativa sobre modelos densos de 30B en `sm_70`, escenario inusual en herramientas generalistas.
- **Procesamiento local con requisitos de soberania de datos**: los pesos GGUF pueden ejecutarse en una maquina con una unica V100, lo que permite flujos de vision y texto sin salida a la nube.
- **Evaluacion comparativa de cuantizacion**: el paquete sirve como referencia para medir SQNR y rendimiento de VTQ frente a Q4_K o FITQ-128 en Volta, dado que el autor publica cifras de SQNR por componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas internas:

| Metrica | Valor | Fuente |
|---|---|---|
| SQNR medio del backbone VTQ_T3P5 | 18,93 dB | Model card |
| SQNR del mmproj VTQ_T5 | 28,36 dB | Model card |
| SQNR del mmproj VTQ_T4 | 22,30 dB | Model card |
| Rendimiento VLM Q&A (V100 16 GB) | 146,9 tok/s | Model card |
| Rendimiento modo estructurado (V100 16 GB) | 304,6 tok/s | Model card |
| VRAM libre tras cargar todo | 651,5 MiB | Model card |
| Mejora prefill vs. Q4_K / FITQ-128 en Volta | +27-55 % | Model card |
| Mejora decode vs. Q4_K / FITQ-128 en Volta | +25-35 % | Model card |

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,6 GiB para backbone (11,77 GiB) + drafter DFlash-2 (1,39 GiB) + mmproj VTQ_T4 (954 MiB) o VTQ_T5 (1,15 GiB) + cache KV de 32K. Cabe en una Tesla V100 de 16 GB con ~651,5 MiB libres.
- GPU recomendadas: Tesla V100 16 GB (objetivo principal, `sm_70`); Titan V y otras Volta compatibles. El ecosistema CUDAXceed ofrece forks para Turing (`sm_75`), Ampere (`sm_80/86`), Ada (`sm_89`) y Blackwell (`sm_120a/121a`).
- En consumer GPU: no hay datos de ejecucion en RTX 3090/4090 en la informacion; los forks AmpereXceed-Dense y AdaXceed-Dense podrian soportar el formato, pero no se proporcionan cifras verificadas.
- Opciones de despliegue: motor VoltaXceed-Dense `vxd` v0.1.1 (binarios Linux x86_64 `sm_70` precompilados); CUDAXceed como hub unificado; forks por arquitectura. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 146,9 tok/s en VLM Q&A y 304,6 tok/s en modo estructurado segun la model card, medidos en una unica V100 de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw | 30B (denominacion) | 32K | VTQ 3,625 bpw | V100 16 GB (nativo `sm_70`) | Apache 2.0 |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | pesos sin cuantizar | GPU con >= 60 GB VRAM en FP16/BF16 (estimado) | no disponible |
| Q4_K clasica de Muse-Glimmer-1.5-30B | 30B | no disponible | GGUF Q4_K | Volta/Ampere; rendimiento inferior en Volta segun el autor | no disponible |
| FITQ-128 de Muse-Glimmer-1.5-30B | 30B | no disponible | FITQ-128 | Volta; rendimiento inferior al VTQ segun el autor | no disponible |

La comparativa con alternativas de la misma categoria (otros VLM de 30B) no esta disponible en los datos proporcionados.

## Limitaciones y advertencias

- La cuantizacion a 3,625 bpw introduce degradacion frente a los pesos originales; la SQNR media del backbone es 18,93 dB, inferior a la del mmproj (22,30-28,36 dB), por lo que puede haber perdida de calidad tangible en tareas sensibles a precision.
- La model card no detalla el comportamiento sobre idiomas distintos del ingles; los idiomas soportados figuran como no disponibles.
- No hay benchmarks estandar verificables (MMLU, HumanEval, GSM8K); la evaluacion se limita a metricas del propio autor, con riesgo de sesgo de medicion.
- La ejecucion optima requiere el motor propietario del autor (VoltaXceed-Dense `vxd` / CUDAXceed) y sus binarios Linux x86_64; no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad.
- La licencia Apache 2.0 cubre el paquete cuantizado, pero la licencia del modelo base Muse-Glimmer-1.5-30B no se especifica y debe comprobarse antes de uso comercial.
- Los enlaces del autor apuntan a un ecosistema propio (CUDAXceed, forks por arquitectura, VTQ); la estabilidad a largo plazo de estos repositorios no esta garantizada.
- La discrepancia entre la denominacion 30B y los 2.772.159.744 parametros registrados en el Hub sugiere que los metadatos son incompletos; conviene verificar el tamanio real de los tensores al cargar el modelo.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw
- Version en coreano del README: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-3.6bpw/blob/main/README.ko.md
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- X (Twitter) del autor: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
