# karwin7664/AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una cuantización GGUF en formato NVFP4 (4,50 bpw) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario karwin7664 el 23 de diciembre de 2026. El checkpoint ocupa 15,7 GB en el repositorio (14,61 GiB según la model card) y está orientado a GPUs NVIDIA Ada Lovelace (sm_89) y Blackwell (sm_120) mediante el ecosistema de motores de inferencia CUDAXceed.

El modelo base tiene 27.854.794.658 par��metros según los metadatos del Hub, pero la cuantización a 4 bits reduce el peso en disco a unos 14,61 GiB y la VRAM activa a unos 13,89 GiB, lo que permite ejecutar un modelo de casi 28.000 millones de parámetros en tarjetas consumer de 16 GB (RTX 4080 en Linux) y 24 GB (RTX 4090). La model card menciona la reutilización de un draft model DFlash-2 para decodificación especulativa y un proyector de visión QAT MXFP8/NVFP4, lo que sugiere que el modelo base es multimodal y admite aceleración mediante speculative decoding.

La relevancia principal de esta ficha es que el autor no proporciona información detallada sobre la arquitectura del modelo base, los datos de entrenamiento ni resultados de benchmarks; el valor de esta publicación reside en la cuantización NVFP4 optimizada para Tensor Cores y en la integración con los motores CUDAXceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Muse-Glimmer-1.5-30B; la model card no describe la arquitectura interna) |
| Parametros totales | 27.854.794.658 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4,50 bpw), GGUF; cuantización mixta con proyector de visión QAT MXFP8/NVFP4 y draft DFlash-2 en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (NVFP4) |

## Arquitectura y entrenamiento

No hay información disponible en la documentación proporcionada sobre la arquitectura interna del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored: ni el tipo de transformer, ni el número de capas, ni la composición del conjunto de datos de entrenamiento, ni si se emplearon técnicas de RLHF, DPO u otras. El único dato técnico relevante es que el modelo base tiene 27.854.794.658 parámetros y que la cuantización NVFP4 comprime este peso a 4,50 bits por peso, con un total de aproximadamente 14,61 GiB en disco.

La innovación técnica destacable de esta publicación es la cuantización NVFP4 destinada a Tensor Cores de NVIDIA Ada Lovelace (sm_89) y Blackwell (sm_120). La model card indica que esta cuantización es complementaria a otra variante del mismo autor (BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ) orientada a Windows WDDM con 16 GB de VRAM, y que esta versión Pure NVFP4 mantiene la precisión completa en las capas FFN. También se menciona la reutilización del draft model DFlash-2 para decodificación especulativa y un proyector de visión QAT MXFP8/NVFP4, aunque no se detalla el papel de la visión en el modelo base.

## Capacidades

- Generación de texto en general (asumido del modelo base, no detallado en la documentación proporcionada).
- Soporte de visión, inferido de la mención a un proyector de visión (muse_glimmer_1_5_vision_qat_mxfp8_nvfp4.gguf) reutilizable desde otro repositorio; no se detallan las tareas concretas de visión.
- Decodificación especulativa mediante el draft model DFlash-2 (muse_glimmer_1_5_30b_dflash2_nvfp4.gguf), reutilizable desde el repositorio del autor.
- Compatibilidad declarada con los motores CUDAXceed: CUDAXceed (hub unificado), AdaXceed-Dense, BlackwellXceed-Dense, AdaXceed, BlackwellXceed.
- Ejecución en Tensor Cores de NVIDIA Ada Lovelace (sm_89) y Blackwell (sm_120).
- No se documentan capacidades de razonamiento, matemáticas, tool calling, generación de código, agentes ni multilingüismo; todas las etiquetas correspondientes son "no disponible".

## Casos de uso

- Despliegue de un modelo de ~28.000 millones de parámetros en una RTX 4090 de 24 GB: la cuantización NVFP4 reduce el uso activo de VRAM a unos 13,89 GiB, por lo que el modelo puede cargarse en una GPU consumer de 24 GB con margen para el contexto y los buffers de inferencia. La model card orienta este checkpoint precisamente a sm_89 (RTX 4090, L40S, RTX 6000 Ada) y sm_120.
- Inferencia en RTX 4080 de 16 GB en Linux: la variante Pure NVFP4 está declarada como compatible con GPUs de 16 GB en Linux bajo el motor AdaXceed-Dense, lo que permite ejecutar el modelo en una tarjeta consumer de gama alta sin recurrir al tier Win16G para Windows WDDM.
- Aceleración mediante decodificación especulativa: reutilizando el draft model DFlash-2 (muse_glimmer_1_5_30b_dflash2_nvfp4.gguf) del repositorio del autor, se puede reducir la latencia por token en tareas de generación larga; el uso concreto depende del soporte del motor CUDAXceed.
- Aplicaciones multimodales con el proyector de visión QAT MXFP8/NVFP4: la reutilización de muse_glimmer_1_5_vision_qat_mxfp8_nvfp4.gguf permite añadir entrada de imagen al pipeline de inferencia cuando el modelo base y el motor lo soportan.
- Evaluación de cuantizaciones NVFP4 frente a otras variantes (Win16G, GGUF estándar): el checkpoint sirve como referencia para medir el impacto de la cuantización a 4,50 bpw en calidad de generación y throughput en GPUs Ada Lovelace.
- Servicio de endpoints compatibles: la etiqueta endpoints_compatible sugiere que el modelo puede servirse mediante endpoints de Hugging Face (Inference Endpoints) u otros endpoints compatibles, sujeto al motor de inferencia disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM activa estimada: ~13,89 GiB según la model card; tamaño en disco ~14,61 GiB (15,7 GB en el repositorio según los metadatos del Hub).
- GPU objetivo primaria: NVIDIA Ada Lovelace sm_89 (RTX 4090 24 GB, RTX 4080 16 GB en Linux, L40S, RTX 6000 Ada).
- GPU compatible: NVIDIA Blackwell sm_120/sm_121a (RTX PRO 6000, RTX 50, DGX Spark, B200) mediante BlackwellXceed-Dense.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) y RTX 4080 (16 GB con Linux) según la model card; no se confirma en GPUs de menos de 16 GB.
- Motores de despliegue: CUDAXceed y sus forks (AdaXceed-Dense, BlackwellXceed-Dense, AdaXceed, BlackwellXceed); no se menciona soporte de llama.cpp, vLLM, Ollama ni TGI en la documentación proporcionada.
- Latencia y throughput: no disponibles; la model card menciona "native Tensor-Core speed" con CUDAXceed v1.0.0 pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 27.854.794.658 | no disponible | other | GGUF (NVFP4, 4,50 bpw) | Hugging Face, 816 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 27.854.794.658 | no disponible | no disponible | no disponible | Hugging Face |
| karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ | no disponible | no disponible | no disponible | GGUF (NVFP4, tier Win16G para Windows WDDM) | Hugging Face |

No se han proporcionado datos comparativos de rendimiento entre estas variantes; la model card solo indica que esta versión Pure NVFP4 mantiene la precisión completa en las capas FFN respecto al tier Win16G.

## Limitaciones y advertencias

- Licencia "other": las condiciones exactas de uso comercial, redistribución y atribución no están documentadas en la model card; es imprescindible consultar el archivo de licencia antes de cualquier uso en producción.
- Al ser una cuantización NVFP4, puede introducir degradación de calidad frente al modelo base en tareas sensibles a la precisión numérica; no hay benchmarks comparativos publicados que cuantifiquen este impacto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la documentación; inherente a los modelos generativos de este tamaño.
- Longitud de contexto e idiomas soportados: no disponibles; no se puede verificar el comportamiento en español ni en ventanas largas.
- El modelo base lleva la etiqueta "uncensored"; esta denominación implica un filtrado de seguridad reducido o ausente, por lo que su uso en aplicaciones de cara al público exige controles adicionales.
- Compatibilidad restringida a NVIDIA Ada Lovelace (sm_89) y Blackwell (sm_100/120/121a) mediante los motores CUDAXceed; no hay soporte documentado para GPUs AMD, Apple Silicon ni CPUs.
- La model card indica que el draft DFlash-2 y el proyector de visión se reutilizan desde otro repositorio del autor; la disponibilidad de esos archivos y su licencia deben verificarse por separado.
- Número de descargas (816) y likes (0): la comunidad aún no ha validado masivamente el checkpoint; el creador es un perfil individual (karwin7664), no una organización.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Repositorio base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio complementario Win16G: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- Simulador interactivo de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- X (@CudaXceed): https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
