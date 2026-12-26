# karwin7664/VX-Gemma-4-31B-it-VTQ

## Resumen
VX-Gemma-4-31B-it-VTQ es una conversión cuantizada a GGUF del modelo google/gemma-4-31B-it, publicada por el usuario karwin7664 bajo la línea de herramientas VoltaXceed-Dense (VTQ). Se trata de un modelo denso de aproximadamente 30.697.345.340 parámetros en pesos completos, pensado para ejecutarse en GPUs NVIDIA con soporte CUDA, incluyendo explícitamente arquitecturas Volta como la V100. El objetivo es ofrecer los pesos nativos del modelo base en cuantización vectorial/lattice VTQ, con el fin de reducir el espacio en VRAM y habilitar la inferencia acelerada mediante decodificación especulativa.

La publicación resulta relevante porque no se limita al modelo principal: incluye también un drafter de decodificación especulativa (DFlash, 5 capas, bloque 16) empaquetado en el mismo repositorio, lo que permite acelerar sustancialmente la generación en hardware Volta sin abandonar la verificación sin pérdida. El autor reporta benchmarks sobre hardware real (V100) con mejoras de throughput en varios tipos de prompt.

El modelo está licenciado bajo los términos de la licencia Gemma, lo que condiciona el uso comercial, y no se dispone de detalles oficiales sobre arquitectura interna, datos de entrenamiento o benchmarks del propio base model en esta ficha. Requiere tooling específico (CUDAXceed o sus foros por arquitectura) distinto de las cadenas estándar de GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo denso (según tag `voltaxceed-dense`), formato de archivo GGUF; arquitectura interna del transformer no disponible |
| Parametros totales | 30.697.345.340 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el README menciona KV cache de 32K en la configuración recomendada para V100 16 GB) |
| Tipos de cuantizacion | GGUF con cuantización VTQ: VTQ_T3P5 (FFN) + VTQ_T4 (Attn/Head), ~3.65 bpw; VTQ_T4 uniforme ~4.13 bpw (SQNR 22.3 dB); también adaptador DFlash VTQ_T4 |
| Idiomas soportados | No disponible en la información proporcionada (los benchmarks citan EN y KO) |
| Licencia | gemma |
| Formato de pesos | GGUF (v3, cuantización vectorial/lattice VTQ) |

## Arquitectura y entrenamiento
No se dispone de la ficha técnica detallada de la arquitectura. Los metadatos indican que el modelo base es google/gemma-4-31B-it, un modelo denso (no MoE) de aproximadamente 30,7 mil millones de parámetros, y que la conversión se realiza con la toolchain VTQ (cuantización vectorial/lattice calibración-libre, GGUF v3). El paquete se distribuye en tres artefactos: dos pesos del modelo principal con distinta precisión (VTQ_T3P5 ~3,65 bpw y VTQ_T4 ~4,13 bpw) y un drafter especulativo de 5 capas con bloque 16 (DFlash) que el autor empaqueta para decodificación especulativa.

El autor menciona verificación end-to-end en hardware físico (GPU) con checksums en `SHA256SUMS.txt`, y la decodificación especulativa es sin pérdida ("lossless speculative verification"). No hay información sobre composición del dataset, número de tokens de entrenamiento ni técnicas de ajuste (RLHF/DPO), dado que se trata de una cuantización y no de un modelo entrenado desde cero.

## Capacidades
- Generación de texto en inglés y coreano (según los suites de benchmarks del autor).
- Generación de código, incluyendo prompts de tipo binary search y estructurados.
- Generación de JSON estructurado.
- Prosa y conversación en modo agente (prompts de tipo hash-map, prose).
- Decodificación especulativa integrada mediante el drafter DFlash de 5 capas (bloque 16).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multimodales o de visión: no disponible.
- Tool calling y function calling: no disponible.
- Modo thinking y otras capacidades especiales del base model: no disponible en la información proporcionada.

## Casos de uso
- Servir Gemma 4 31B en una única V100 16 GB: la variante VTQ_T3P5 (~12,05 GiB) cabe completa en VRAM con KV cache de 32K y el DFlash como drafter, gracias al esquema de cuantización vectorial con ~3,65 bpw.
- Generación de código en pipelines de evaluación offline: los benchmarks del autor muestran 128,13 tok/s con DFlash sobre prompts de tipo binary_search en V100, útil para entornos sin GPUs Hopper/Blackwell.
- Generación de JSON estructurado: el perfil de rendimiento con DFlash (122,13 tok/s, E[τ]=7,08) hace que este modelo sea adecuado para extracción de datos estructurados y enrutado de eventos en producción.
- Asistentes en coreano: los benchmarks sparkDash-KO (233,97 tok/s en suerte estructurada) indican un rendimiento alto en coreano, útil para atención al cliente o asistentes en ese idioma.
- Reproducción de investigación sobre decodificación especulativa: el paquete incluye el drafter DFlash y resultados detallados por tipo de prompt, por lo que sirve para estudiar el trade-off entre E[τ] y throughput en arquitecturas Volta.
- Despliegue en entornos con GPU Turing/Ampere/Ada/Blackwell: la línea CUDAXceed ofrece foros compatibles para RTX 2080 Ti/T4, A100, RTX 30/40 y RTX 50/DGX Spark, cubriendo una gama amplia de infraestructura existente.

## Benchmarks y rendimiento

| Configuracion | Suite de prompt | Temp | Throughput (tok/s) | Notas |
|---|---:|---:|---:|---|
| V100 · VTQ_T3P5 (Pure AR) | sparkDash EN Code | 0.0 | 30,52 | E[τ]=1,00 (baseline) |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Structured (1→200) | 0.0 | 236,06 | E[τ]=13,42, lossless |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Code (binary_search) | 0.0 | 128,13 | E[τ]=7,50, lossless |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Prose (hash-map) | 0.0 | 52,82 | E[τ]=3,04, lossless |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Free JSON | 0.0 | 122,13 | E[τ]=7,08, lossless |
| V100 · VTQ_T3P5 + DFlash | sparkDash-KO Structured | 0.0 | 233,97 | E[τ]=13,42, lossless |
| V100 · VTQ_T3P5 + DFlash | sparkDash-KO Code | 0.0 | 142,71 | E[τ]=8,50, lossless |
| V100 · VTQ_T3P5 + DFlash | sparkDash-KO Prose | — | — | El dato queda truncado en la información proporcionada |

No se han publicado resultados de benchmarks en la información disponible para tareas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: VTQ_T3P5 ~12,05 GiB (recomendada para 1× V100 16 GB con KV cache de 32K y DFlash); VTQ_T4 ~14,76 GiB (recomendada para 1× V100 32 GB o RTX 3090 24 GB); DFlash ~756 MiB adicionales.
- GPUs recomendadas: V100/Titan V (sm_70), Turing (Quadro RTX 6000/8000, 2080 Ti, T4, sm_75), Ampere (A100, CMP 170HX, RTX 30, sm_80/86), Ada (RTX 40, L40S, RTX 6000 Ada, sm_89) y Blackwell (RTX PRO 6000, RTX 50, DGX Spark, sm_120a/121a).
- GPU de consumo: cabe en RTX 3090 24 GB (variante VTQ_T4 completa) y, con KV cache reducida, en GPUs de 16 GB (p. ej. V100 16 GB con VTQ_T3P5). No cabe en GPUs de menos de 12 GB.
- Motores de despliegue: CUDAXceed (hub unificado) o los foros por arquitectura (VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 30,52 tok/s en modo autorregresivo puro; entre 52,82 y 236,06 tok/s con decodificación especulativa DFlash, según la suite de prompt (V100, mejor de 3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| VX-Gemma-4-31B-it-VTQ | 30,7 B (denso) | No disponible (KV 32K en config. recomendada) | 30,52 tok/s AR; hasta 236,06 tok/s con DFlash | gemma | Hugging Face |
| google/gemma-4-31B-it | 31 B (denso) | No disponible | No disponible | gemma | Hugging Face (base) |
| z-lab/gemma-4-31B-it-DFlash | Drafter 5L B=16 | No aplica | No disponible | no disponible | Hugging Face |

No se dispone de comparativas oficiales frente a otros modelos cuantizados de Railway/llama.cpp en esta información.

## Limitaciones y advertencias
- Licencia Gemma: el uso comercial está sujeto a los términos de dicha licencia; conviene revisarlos antes de desplegar.
- Requiere tooling específico (CUDAXceed y sus foros por arquitectura); no es un GGUF estándar ejecutable con llama.cpp, Ollama o vLLM según la información disponible.
- Idiomas y cobertura de contexto del base model no verificados en esta ficha; los tests citados solo cubren EN y KO.
- Los benchmarks han sido generados por el propio autor (mejor de 3, temperatura 0,0) en una V100 y no han sido validados por terceros.
- Los datos sobre entrenamiento, RLHF/DPO y arquitectura interna no están disponibles, lo que limita el análisis de riesgos de alucinación y sesgos.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Algunas cifras de benchmark (sparkDash-KO Prose) están truncadas, por lo que no se informan.

## Enlaces
- Repositorio del modelo: https://huggingface.co/karwin7664/VX-Gemma-4-31B-it-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup interactivo de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- X / Twitter: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
