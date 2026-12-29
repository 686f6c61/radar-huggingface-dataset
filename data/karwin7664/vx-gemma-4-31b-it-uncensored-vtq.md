# karwin7664/VX-Gemma-4-31B-it-Uncensored-VTQ

## Resumen
VX-Gemma-4-31B-it-Uncensored-VTQ es una cuantización GGUF nativa del modelo Gemma 4 31B Instruct en su variante "Uncensored / Heretic", publicada por el usuario karwin7664 bajo el ecosistema VoltaXceed-Dense (CUDAXceed). Se trata de un modelo denso de 30.697.345.340 parámetros derivado de llmfan46/gemma-4-31B-it-uncensored-heretic-v1, orientado a inferencia en GPU con kernels CUDA nativos y decodificación especulativa mediante drafter DFlash.

La relevancia del modelo radica en su formato de cuantización VTQ (vector/lattice quantization sin calibración) combinado con un drafter de decodificación especulativa de 5 capas y bloque 16, lo que permite ejecutar un modelo de ~31B en GPU Volta (V100 16 GB) con pesos en VRAM completa y contexto de 32K. El autor reporta 30,52 tok/s en decodificación autoregresiva pura y hasta 235,60 tok/s con DFlash en prompts estructurados.

La etiqueta "uncensored / heretic" indica que la variante base ha sido modificada para reducir los mecanismos de rechazo del modelo instruct original; los propios del modelo advierten de esta naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (transformer), etiqueta voltaxceed-dense; base Gemma 4 31B |
| Parametros totales | 30.697.345.340 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K (referenciado en la tabla de encaje en V100 16GB con KV de 32K) |
| Tipos de cuantizacion | GGUF VTQ: T3P5 (~3,65 bpw, FFN VTQ_T3P5 + Attn/Head VTQ_T4) y T4 uniforme (~4,13 bpw, SQNR 22,3 dB) |
| Idiomas soportados | No disponible en la ficha del Hub (la verificación cita generación coherente en inglés y coreano) |
| Licencia | gemma |
| Formato de pesos | GGUF (v3, VTQ) |

## Arquitectura y entrenamiento
El modelo es una cuantización cuantizada del Gemma 4 31B Instruct en variante "uncensored heretic" de llmfan46, sobre arquitectura transformer densa de 30,7B parámetros. El autor no documenta la composición del dataset ni el proceso de entrenamiento (RLHF/DPO) del modelo base; únicamente se indica que procede de la citada variante fine-tuned orientada a eliminar filtros de rechazo.

La innovación técnica está en la capa de cuantización y despliegue: VTQ 1.0 (calibration-free, GGUF v3 con cuantización vectorial/lattice) genera los tensores en precisión ~3,65 bpw (T3P5) o ~4,13 bpw (T4, SQNR 22,3 dB). Además se incluye un drafter DFlash de 5 capas y bloque 16 (756 MiB, VTQ_T4, SQNR 22,31 dB) para decodificación especulativa, verificación lossless en hardware físico y checksums SHA256 en SHA256SUMS.txt.

## Capacidades
- Generación de texto en inglés y coreano (verificado en GPU física; otros idiomas no disponibles).
- Razonamiento y generación de código (prompt suites "sparkDash EN Code" y "sparkDash EN Structured").
- Compatibilidad con endpoints (tag endpoints_compatible).
- Decodificación especulativa con drafter DFlash incluido (5L, B=16), con verificación lossless.
- Ejecución con motores CUDAXceed por arquitectura (Volta sm_70, Turing sm_75, Ampere sm_80/86, Ada sm_89, Hopper sm_90a, Blackwell sm_100a/103a/120a/121a).
- Tool calling / function calling, agentes y modo thinking: no disponible en la documentación proporcionada.
- Visión, audio: no disponible.

## Casos de uso
- **Inferencia autoregresiva en V100 16 GB:** la variante VTQ_T3P5 (12,05 GiB) cabe en una V100 16 GB junto con el drafter y un KV de 32K, permitiendo servir el modelo en hardware Volta rehabilitado sin recurrir a cuantizaciones de baja calidad.
- **Servicio de generación estructurada con alta velocidad:** combinando VTQ_T3P5 + DFlash se alcanzan 235,60 tok/s en prompts estructurados (1→200, temp 0.0, E[τ]=13,42), adecuado para pipelines JSON/salida estructurada.
- **Generación de código en pipelines CI/CD:** el modelo está validado en suite "sparkDash EN Code"; su despliegue con CUDAXceed y fences de checksum permite integraciones reproducibles.
- **Desarrollo de contenido sin filtros de rechazo:** por su naturaleza "uncensored / heretic", útil para investigación lingüística sobre comportamientos de rechazo y evaluación de robustez de guardrails en despliegue propio.
- **Prototipado en RTX 3090 24 GB:** la variante VTQ_T4 (14,76 GiB) cabe en 24 GB con DFlash, ofreciendo un modelo de 31B en consumer GPU de gama alta.
- **Estudios de decodificación especulativa:** el paquete incluye drafter DFlash y benchmarks E[τ], útil como caso de estudio reproducible de spec decoding sobre GGUF.

## Benchmarks y rendimiento
El autor publica datos de rendimiento de "real silicon" (V100, best-of-3):

| Configuracion | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| V100 · VTQ_T3P5 (pura AR) | sparkDash EN Code | 0.0 | 30,52 | 1,00 (baseline) |
| V100 · VTQ_T3P5 + DFlash | sparkDash EN Structured (1→200) | 0.0 | 235,60 | E[τ]=13,42 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- **VRAM de los pesos:** VTQ_T3P5 12,05 GiB; VTQ_T4 14,76 GiB; drafter DFlash 756 MiB.
- **Encaje mínimo:** V100 16 GB con T3P5 + DFlash + 32K KV (según el autor); T4 requiere 32 GB en V100 o RTX 3090 24 GB para VRAM completa + DFlash.
- **GPU soportadas:** NVIDIA Volta (V100/Titan V), Turing (Quadro RTX/T4/2080 Ti), Ampere (A100/RTX 30), Ada (RTX 40/L40S), Hopper (H100/H200/GH200), Blackwell (B200/B300/RTX 50/RTX PRO 6000).
- **Motores de despliegue:** CUDAXceed (hub) y forks VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense. vLLM, llama.cpp, Ollama, TGI: no disponible.
- **Latencia/throughput:** 30,52 tok/s pura AR; 235,60 tok/s con DFlash en V100 (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Gemma-4-31B-it-Uncensored-VTQ | 30,7B | 32K | 30,52 / 235,60 tok/s en V100 (autor) | gemma | GGUF VTQ, Hub + CUDAXceed |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 (base) | ~31B | no disponible | no disponible | no disponible | Hugging Face |
| z-lab/gemma-4-31B-it-DFlash (drafter) | 5L | no disponible | no disponible | no disponible | Hugging Face |

No hay más comparativas publicadas en la información disponible.

## Limitaciones y advertencias
- Variante "uncensored / heretic": reducción de mecanismos de rechazo, con riesgo de contenido sensible o inapropiado; debe desplegarse con filtros propios en producción.
- Riesgo de alucinación inherente al modelo base; no hay benchmarks de calidad publicados.
- Idiomas verificados solo inglés y coreano; cobertura multilingüe no documentada.
- Licencia gemma: restricciones de uso comercial regidas por los términos de Google; revisar antes de producción.
- Ecosistema de ejecución muy específico (CUDAXceed y forks); sin soporte documentado en vLLM, llama.cpp u Ollama.
- La cuantización ~3,65 bpw (SQNR 22,3 dB en T4) implica pérdida de precisión frente a pesos originales.
- Datos de throughput autoreportados, sin verificación independiente.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-31B-it-Uncensored-VTQ
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Configurador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VTQ (herramienta de cuantización): https://github.com/wjsghk7664/VTQ
- X: https://x.com/CudaXceed
