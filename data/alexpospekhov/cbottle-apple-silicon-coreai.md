# alexpospekhov/cBottle-Apple-Silicon-CoreAI

## Resumen

cBottle-Apple-Silicon-CoreAI es una conversión nativa para Apple Core AI del modelo generativo climático nvidia/cbottle, un SongUNetHPX64 con 148,82 millones de parámetros que opera sobre una malla esférica HEALPix de nivel 6 (12 caras de 64x64) y predice 45 campos atmosféricos y oceánicos globales. El autor de la conversión es alexpospekhov, y el modelo original pertenece a NVIDIA (Earth-2 Team). El objetivo de esta versión es ejecutar inferencia on-device en GPU Metal de Apple Silicon sin dependencias de CUDA.

La relevancia de esta conversión radica en que habilita la generación de campos climáticos globales (temperatura a 2 m, vapor de agua precipitable total, radiación de onda larga saliente, temperatura superficial del océano, etc.) directamente en un portátil con chip M-series, compilando el grafo de difusión en paquetes `.aimodelc` con especialización para GPU h15c. El paquete incluye variantes FP16 (298,5 MB) y FP32 (595,8 MB) y verifica la integridad con SHA256SUMS.

El modelo base es un modelo de difusión EDM con backbone SongUNetHPX64 entrenado sobre datos climáticos en rejilla HEALPix, y esta conversión sustituye la extensión CUDA/C++ de padding esférico por un grafo de dos gathers geodésicos exactos sobre las 12 caras, además de reemplazar el GroupNorm por cara por un GroupNorm global de 12 caras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SongUNetHPX64 (UNet de difusión sobre malla HEALPix nivel 6) |
| Parametros totales | 148,82 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión sobre campos espaciales, no secuencial) |
| Tipos de cuantizacion | FP16 y FP32 (variantes compiladas Core AI) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodelc` (Apple Core AI, especialización GPU h15c) |

## Arquitectura y entrenamiento

El backbone es un SongUNetHPX64 que opera sobre 12 caras HEALPix de 64x64, con una entrada de estado de 78 canales y una salida de 45 canales (campos atmosféricos y oceánicos). La inferencia se realiza mediante difusión EDM de segundo orden (Heun) con 18 pasos y 35 evaluaciones de función (NFE). La conversión a Core AI sustituye la extensión CUDA/C++ de padding esférico HEALPix por un grafo de dos gathers geodésicos exactos sobre las 12 caras, con 0 discrepancias frente a earth2grid en 71.232 índices de halo. También reemplaza el GroupNorm por cara (que normalizaba cada cara de forma independiente a lo largo del eje de batch) por un GroupNorm global de 12 caras con forma `[1, C, 12, H*W]`, lo que eleva la correlación de SST oceánica en AMIP real de 0,887 a 0,9850 con un MAE de 1,99 °C en una generación completa de 18 pasos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO, ya que el modelo base es un modelo de difusión climático y no un modelo de lenguaje. La compilación se realizó con coreai-build 3610.5.4 para macOS 27.3 y especialización GPU h15c de M3 Max.

## Capacidades

- Generación de campos climáticos globales sobre malla HEALPix: 45 campos atmosféricos y oceánicos (temperatura a 2 m, TCWV, OLR, SST, etc.) en 12 caras de 64x64.
- Difusión EDM de segundo orden (Heun) con 18 pasos y 35 NFE para una generación completa.
- Inferencia on-device en GPU Metal de Apple Silicon (M3 Max verificado).
- Variantes FP16 y FP32 compiladas con especialización GPU h15c.
- Verificación de integridad mediante SHA256SUMS.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación climática on-device: un investigador puede generar campos climáticos globales sintéticos en un MacBook con M3 Max sin acceso a GPU NVIDIA, ejecutando la difusión EDM completa en 25,06 s en FP16.
- Prototipado de pipelines de Earth-2: permite validar visualizaciones y métricas de correlación (SST, TCWV, OLR) localmente antes de escalar a infraestructura CUDA.
- Educación y demos interactivas: la generación de un globo terráqueo 3D con TCWV, OLR y temperatura a 2 m en 25 s facilita demostraciones en vivo en portátiles Apple.
- Evaluación de conversiones Core AI: sirve como referencia para medir fidelidad numérica (coseno FP64 de 0,999999 en FP16 y 1,000000 en FP32) de portes de modelos científicos a Metal.
- Generación de datos sintéticos para aumento de datasets climáticos en entornos sin GPU dedicada.
- Benchmarking de especialización h15c: permite comparar latencias FP16 (794,4 ms por paso N=1) frente a FP32 (488,9 ms) en M3 Max.
- Validación de padding geodésico HEALPix: el grafo de dos gathers con 0 discrepancias en 71.232 índices de halo puede reutilizarse en otros portes de modelos sobre malla esférica.

## Benchmarks y rendimiento

Mediciones registradas de forma síncrona en Apple M3 Max (GPU de 40 núcleos, 48 GB de memoria unificada, macOS 27.3 RC) para un paso único (N=1) de denoising de 12 caras, de 12x78x64x64 a 12x45x64x64, sobre 2.211.840 valores de salida, verificadas en float64 contra PyTorch FP32.

| Variante | Tamano (MB) | 1 paso N=1 (ms) | Coseno FP64 | SNR (dB) |
|---|---:|---:|---:|---:|
| Core AI GPU FP16 | 298,5 | 794,4 | 0,999999 | 55,93 |
| Core AI GPU FP32 | 595,8 | 488,9 | 1,000000 | 113,46 |

En una pasada única, FP16 presenta un sobrecoste de cast del GroupNorm global respecto a FP32. Una generación completa de 18 pasos EDM Heun de segundo orden (35 NFE más planificación en host) finaliza en 25,06 s en FP16 en GPU M3 Max, recuperando una correlación de Pearson oceánica de 0,9850 frente a SST AMIP, máximas de 34,6 °C en el Sáhara y mínimas de -37,6 °C en la Antártida.

## Requisitos de hardware

- VRAM/memoria unificada: el paquete ocupa 0,9 GB en disco; las variantes compiladas pesan 298,5 MB (FP16) y 595,8 MB (FP32). El estado de entrada es de 12x78x64x64 en FP16 (aproximadamente 7,7 MB) más el grafo de inferencia.
- GPU recomendadas: Apple M3 Max con GPU de 40 núcleos y 48 GB de memoria unificada (verificado). No se han publicado mediciones en otros chips Apple.
- Cabe en GPU consumer: sí, en Apple Silicon con GPU Metal; no se ha verificado en GPUs NVIDIA consumer porque el paquete es específico de Core AI.
- Opciones de despliegue: Apple Core AI 1.0 GA con `coreai-core` 1.0.0, ejecutando con `USE_OS_COREAI=1` en macOS 27.3 o superior. No se soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 794,4 ms por paso N=1 en FP16 y 488,9 ms en FP32; 25,06 s para una generación completa de 18 pasos en FP16 en M3 Max.
- Apple Neural Engine: la compilación produce un bundle de 461,6 MB, pero falla en tiempo de ejecución (`AIModelError 1`) porque el gather de 49.152 elementos de la cara HEALPix excede los límites del Neural Engine. Debe usarse la especialización GPU Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cBottle-Apple-Silicon-CoreAI | 148,82 M | no aplica | 25,06 s por generación de 18 pasos en M3 Max FP16; correlación SST 0,9850 | Apache 2.0 | Hugging Face (Core AI, Apple Silicon) |
| nvidia/cbottle | 148,82 M | no aplica | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (modelo base, CUDA/PyTorch) |
| Otros modelos climáticos HEALPix | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base nvidia/cbottle, del que esta ficha es una conversión cuantizada y recompilada. No se dispone de datos de benchmarks de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El paquete compila solo el backbone de denoising grueso de nivel 6 (`hp64`); la planificación de difusión EDM multi-paso y las etapas de superresolución permanecen en el host.
- La compilación para Apple Neural Engine falla en tiempo de ejecución (`AIModelError 1`) por el límite de gather de 49.152 elementos; debe usarse la especialización GPU Metal.
- Requiere macOS 27.3 o superior, `coreai-core` 1.0.0 y `USE_OS_COREAI=1`; no es portable a otras plataformas.
- El modelo no procesa texto ni lenguaje natural: la etiqueta de idioma `en` de la model card no implica capacidades multilingües.
- Riesgo de alucinación en el sentido de campos climáticos físicamente plausibles pero no realistas: es un modelo generativo de difusión, no un modelo determinista de asimilación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base nvidia/cbottle y citar el trabajo original.
- Solo se han publicado mediciones en M3 Max; el rendimiento en otros chips Apple (M1, M2, M4) no está verificado.
- La correlación de 0,9850 se ha medido frente a SST AMIP en un caso concreto; no hay garantías de generalización a otras condiciones de contorno.

## Enlaces

- Hugging Face: https://huggingface.co/alexpospekhov/cBottle-Apple-Silicon-CoreAI
- Modelo base: https://huggingface.co/nvidia/cbottle
- Paper: https://huggingface.co/papers/2505.06474
- Repositorio GitHub: https://github.com/alexpospekhov/earth2-apple-silicon
- Colección NVIDIA Earth-2 en Apple Silicon: https://huggingface.co/collections/alexpospekhov/nvidia-earth-2-on-apple-silicon-6b1e413ca5fe652cbde2c5aa
- DOI: https://doi.org/10.57967/hf/12392
