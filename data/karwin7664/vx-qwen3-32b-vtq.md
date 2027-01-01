# karwin7664/VX-Qwen3-32B-VTQ

## Resumen

VX-Qwen3-32B-VTQ es una conversión cuantizada del modelo denso Qwen/Qwen3-32B al formato GGUF propietario VTQ (vector/lattice quantization) de la familia VoltaXceed-Dense, publicada por el usuario karwin7664. El modelo resuelve el problema de servir un LLM de 32.000 millones de parámetros en GPUs de gama profesional y consumer con VRAM limitada (desde 16 GiB), manteniendo el formato nativo del ecosistema CUDAXceed y sin necesidad de recalibración.

La publicación incluye además dos modelos auxiliares para decodificación especulativa: un drafter DFlash de 5 capas con bloque de tamaño 16 (AICP-Labs/qwen3-32b-dflash-en-zh) y un modelo companion Qwen3-0.6B, ambos empaquetados en el mismo repositorio. El repositorio ocupa 31,9 GB e incluye sumas de verificación SHA256 y validación declarada en GPU física (V100) con generación coherente en inglés y coreano.

Es relevante porque demuestra un flujo de cuantización alternativo (VTQ 1.0, sin calibración) orientado a GPUs Volta y posteriores, con soporte explícito para bloques de cuantización mixta por componente (FFN, atención y cabeza de salida con precisión distinta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-32B); cuantización VTQ (vector/lattice, sin calibración) sobre formato GGUF v3 |
| Parametros totales | 32.000 millones (modelo base Qwen/Qwen3-32B; recuento del repo sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | VTQ_T3 (FFN T3 + atención T3P5 + cabeza T4), VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB); drafter y companion también en VTQ_T4 |
| Idiomas soportados | No disponibles como lista oficial; la model card declara generación coherente verificada en inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (variante VTQ), con SHA256SUMS.txt para verificación de integridad |

Tamaños de fichero incluidos en el repositorio:

| Fichero | Formato / precisión | Tamaño | Ajuste de GPU recomendado |
|---|---|---|---|
| qwen3_32b_vtq_t3.gguf | VTQ_T3 FFN + VTQ_T3P5 atención + VTQ_T4 cabeza | 12,46 GiB | 1× V100 16 GB con DFlash / Companion |
| qwen3_32b_vtq_t4.gguf | VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) | 15,74 GiB | 1× V100 32 GB / RTX 3090 24 GB con DFlash |
| qwen3_32b_dflash_vtq_t4.gguf | DFlash 5 capas, B=16, VTQ_T4 | 1,23 GiB | Drafter especulativo incluido |
| qwen3_0.6b_vtq_t4.gguf | Qwen3-0.6B companion autorregresivo, VTQ_T4 | 299 MiB | Drafter companion ultraligero |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es una cuantización directa de Qwen/Qwen3-32B, un transformer denso de 32.000 millones de parámetros. La capa de cuantización emplea VTQ 1.0, un cuantizador vectorial/de retícula (vector/lattice) sin calibración, que se aplica de forma diferenciada según el bloque: en la variante T3 el FFN usa T3, la atención T3P5 y la cabeza de salida T4, mientras que la variante T4 aplica una precisión uniforme de aproximadamente 4,13 bits por peso con una relación señal-ruido de cuantización (SQNR) declarada de 22,3 dB.

El soporte de decodificación especulativa se resuelve con un drafter DFlash de 5 capas y bloque 16 derivado de AICP-Labs/qwen3-32b-dflash-en-zh y con un companion Qwen3-0.6B, ambos convertidos a VTQ_T4. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO), ya que el modelo base no se ha reentrenado; la cuantización no aporta datos nuevos. La model card declara validación extremo a extremo en hardware GPU físico con verificación sin pérdidas de la decodificación especulativa.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas heredadas del modelo base Qwen3-32B (no se detallan capacidades específicas en la información disponible).
- Decodificación especulativa con drafter DFlash incluido y companion Qwen3-0.6B para acelerar la generación.
- Ejecución nativa mediante el motor CUDAXceed y sus forks por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell).
- Compatibilidad declarada con endpoints de inferencia (tag "endpoints_compatible").
- Capacidades multilingües no acreditadas oficialmente; la única verificación de idioma reportada es inglés y coreano.
- No se acredita soporte de tool calling, function calling, visión, audio ni otras modalidades en la información proporcionada.

## Casos de uso

- Despliegue de un LLM de 32B en una única V100 de 16 GiB: la variante VTQ_T3 de 12,46 GiB más el drafter DFlash de 1,23 GiB cabe completa en VRAM, lo que permite experimentar con un modelo de gran tamaño en hardware Volta.
- Servicio de generación de texto autoalojado en RTX 3090 de 24 GB: la variante T4 de 15,74 GiB deja margen para el contexto, los estados KV y el drafter, y CUDAXceed cubre el target Ampere.
- Aceleración por decodificación especulativa: el drafter DFlash (5 capas, bloque 16) y el companion Qwen3-0.6B están pensados para reducir la latencia de generación en despliegues interactivos, con verificación sin pérdidas declarada.
- Integración en endpoints existentes: el tag de compatibilidad con endpoints permite servir el modelo a través de infraestructuras de inferencia que consumen GGUF, reduciendo el esfuerzo de integración.
- Evaluación por investigadores de técnicas de cuantización vectorial: con SQNR declarada de 22,3 dB a ~4,13 bpw, el modelo sirve como referencia para comparar VTQ frente a cuantizaciones uniformes o de tipo K-quant.
- Pruebas de inferencia en arquitecturas distintas: los forks Hopper, Ada, Blackwell o Turing permiten validar el mismo artefacto GGUF en diferentes niveles de CUDA (sm_70 a sm_121a), útil en entornos con GPUs heterogéneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,46 GiB para qwen3_32b_vtq_t3.gguf; 15,74 GiB para qwen3_32b_vtq_t4.gguf; 1,23 GiB adicionales si se usa el drafter DFlash y 299 MiB para el companion Qwen3-0.6B. Hay que añadir el espacio de contexto y los estados KV, no cuantificados en la información disponible.
- GPUs recomendadas por el autor: 1× V100 16 GB para la variante T3 con DFlash/Companion; 1× V100 32 GB o RTX 3090 24 GB para la variante T4 con DFlash.
- ¿Cabe en consumer GPU? La variante T4 (15,74 GiB) cabe en tarjetas de 24 GB como la RTX 3090; también en GPUs Turing con 24 GB (Quadro RTX 6000/8000) o Ampere/Ada/Blackwell de 24 GB o más. Con 16 GB solo es viable la variante T3 y con margen de contexto muy reducido.
- Opciones de despliegue: CUDAXceed (hub unificado, NVIDIA sm_61 a sm_121a), VoltaXceed-Dense (V100/Titan V, sm_70) y los forks TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed. Los despliegues cloud en 1 clic son Vast.ai y RunPod. No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles (solo se declara que la decodificación especulativa es verificada sin pérdidas, sin cifras).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen3-32B-VTQ | 32B denso | No disponible | VTQ_T3 / VTQ_T4 (GBU v3) | Apache 2.0 | Hugging Face (marwin7664/VX-Qwen3-32B-VTQ), descargas 4.983 |
| Qwen/Qwen3-32B (base) | 32B denso | No disponible | safetensors (precisión original) | Apache 2.0 | Hugging Face (oficial) |
| AICP-Labs/qwen3-32b-dflash-en-zh | Drafter 5 capas (DFlash) | No disponible | No disponible | No disponible en esta información | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B denso | No disponible | No disponible | Apache 2.0 (modelo base) | Hugging Face (oficial) |

No se dispone de datos de rendimiento de ninguno de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser una cuantización de Qwen3-32B, heredaría los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no se reporta evaluación específica; la cuantización a ~4 bpw puede degradar la fidelidad en tareas sensibles frente al modelo original en fp16/bf16.
- Contexto e idiomas: la longitud de contexto no está especificada; la verificación multilingual se limita a inglés y coreano, pese a que Qwen3-32B cubre más idiomas.
- Restricciones de licencia: el repo declara Apache 2.0, coherente con el modelo base; no se indican restricciones adicionales de uso comercial.
- Compatibilidad: el formato GGUF VTQ es propietario del ecosistema CUDAXceed/VoltaXceed-Dense, por lo que no es utilizable con motores GGUF estándar sin conversión.
- El recuento de parámetros del repositorio no está verificado; los tamaños reales de peso deben tomarse de los ficheros listados.
- El autor no publica likes ni datos de benchmarks, y la validación se limita a pruebas en una V100; falta evidencia en producción.
- La model card contiene contenido promocional y enlaces externos (sponsor, referidos de proveedores cloud); deben evaluarse críticamente.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen3-32B-VTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion: https://huggingface.co/Qwen/Qwen3-0.6B
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Vast.ai (1 clic): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd
- RunPod: https://runpod.io?ref=f5b5tjov
- X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
