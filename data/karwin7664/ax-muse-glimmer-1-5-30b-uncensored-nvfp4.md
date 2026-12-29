# karwin7664/AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una cuantización GGUF en formato NVFP4 del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario karwin7664 dentro del ecosistema CUDAXceed. El modelo base es un transformer denso de aproximadamente 27.854 millones de parámetros de pesos (denominado comercialmente "30B"), y esta versión lo comprime a 4.50 bits por peso (bpw), generando un fichero de unos 14.61 GiB y un uso activo de VRAM estimado de 13.89 GiB.

El objetivo del checkpoint es ejecutar el modelo a velocidad nativa de Tensor Core en GPUs Ada Lovelace (sm_89: RTX 4090, L40S, RTX 6000 Ada), manteniendo compatibilidad con Blackwell (sm_120) mediante BlackwellXceed-Dense y con el hub unificado CUDAXceed. Es relevante porque permite servir un modelo de casi 28 000 millones de parámetros en tarjetas de consumo de 24 GB con una precisión de FFN NVFP4 completa, algo que en punto flotante de 16 bits sería inviable en esa clase de hardware.

El checkpoint está diseñado para combinarse con un drafter DFlash-2 y un proyector de visión QAT MXFP8/NVFP4 reutilizados de otro repositorio del mismo autor, lo que apunta a un pipeline de decodificación especulativa y a capacidades multimodales heredadas del modelo base. La model card no documenta el entrenamiento del modelo original, el contexto soportado, los idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag `adaxceed-dense`; no se detalla el tipo de atención ni si es híbrida) |
| Parametros totales | 27.854.794.658 (metadatos del Hub; etiquetado comercial 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4.50 bpw) en GGUF; proyector de visión QAT MXFP8/NVFP4 y drafter NVFP4 disponibles en repositorio complementario |
| Idiomas soportados | No disponibles |
| Licencia | other (no se detalla el texto ni las restricciones) |
| Formato de pesos | GGUF |
| Tamano del repo | 15.7 GB |
| Tamano del fichero de pesos | ~14.61 GiB |
| VRAM activa estimada | ~13.89 GiB |
| Modelo base | OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored |
| Motor de inferencia previsto | CUDAXceed / AdaXceed-Dense (sm_89) / BlackwellXceed-Dense (sm_120) |
| Descargas y likes | 1439 descargas, 0 likes |
| Fechas | Creado el 2026-12-23, actualizado el 2026-12-28 |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento en NVFP4 (formato de 4 bits con escalado de punto flotante) del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un transformer denso de 27.854.794.658 parámetros. La cuantización se aplica a los pesos en formato GGUF con un presupuesto de 4.50 bpw, lo que reduce el fichero a ~14.61 GiB y la huella activa de VRAM a ~13.89 GiB. Las etiquetas del repositorio (`adaxceed`, `adaxceed-dense`, `cudaxceed`, `blackwellxceed`, `nvfp4`, `ada-lovelace`, `sm89`, `muse-glimmer`, `uncensored`) describen el objetivo de ejecución, no la arquitectura interna del modelo base.

El pipeline previsto combina el modelo principal con dos artefactos auxiliares alojados en el repositorio `karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ`: un drafter DFlash-2 (`muse_glimmer_1_5_30b_dflash2_nvfp4.gguf`) para decodificación especulativa y un proyector de visión cuantizado con QAT en MXFP8/NVFP4 (`muse_glimmer_1_5_vision_qat_mxfp8_nvfp4.gguf`), lo que indica que el modelo base es multimodal con entrada de imagen. La model card no proporciona datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni las técnicas de ajuste del modelo original. Tampoco se documenta el procedimiento de cuantización (calibración, grupos, escalas) más allá del dato de 4.50 bpw.

## Capacidades

- Generación de texto autorregresiva con un modelo denso de ~27.85B parámetros.
- Razonamiento y generación de código: capacidades esperables del modelo base, aunque no documentadas en la model card.
- Entrada multimodal de imagen: el repositorio prevé un proyector de visión QAT MXFP8/NVFP4, lo que implica soporte de visión heredado del modelo base.
- Decodificación especulativa: compatible con el drafter DFlash-2 del repositorio complementario, orientada a reducir la latencia de generación.
- Ejecución en GPUs Ada Lovelace (sm_89) y Blackwell (sm_120) mediante los motores CUDAXceed, AdaXceed-Dense y BlackwellXceed-Dense.
- Modelo "uncensored": el ajuste del modelo base elimina o relaja las restricciones de contenido, según la denominación del autor.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas del modelo no se listan).
- Modo de razonamiento con etiquetas think: no se menciona en la model card.

## Casos de uso

- Inferencia local en GPU de consumo: el checkpoint cabe en una RTX 4090 de 24 GB con ~13.89 GiB de VRAM activa, lo que permite ejecutar un modelo de ~27.85B parámetros en una única tarjeta sin offload a CPU.
- Servicio de generación de texto en estaciones de trabajo con L40S o RTX 6000 Ada: el formato NVFP4 aprovecha los Tensor Cores sm_89 y el motor AdaXceed-Dense, adecuado para despliegues on-premise con latencia controlada.
- Pipelines de decodificación especulativa: al reutilizar el drafter DFlash-2 del repositorio complementario, se puede reducir la latencia por token en cargas interactivas de chat o completado.
- Procesamiento de documentos con imágenes: el proyector de visión QAT MXFP8/NVFP4 permite tareas de comprensión visual (descripción de imágenes, extracción de información) dentro del mismo stack CUDAXceed.
- Investigación sobre cuantización de baja precisión: el checkpoint sirve como referencia práctica de cuantización NVFP4 a 4.50 bpw sobre un modelo denso de ~28B, útil para comparar calidad y velocidad frente a FP16, FP8 o INT4 clásico.
- Generación de contenido sin filtros editoriales: el ajuste "uncensored" del modelo base lo hace adecuado para escenarios de escritura creativa o investigación donde se requiere menor rechazo de peticiones, siempre respetando la legalidad aplicable.
- Evaluación de compatibilidad Blackwell: el mismo checkpoint es compatible con BlackwellXceed-Dense (sm_120), lo que permite usarlo como banco de pruebas en RTX 50, B200 o RTX PRO 6000.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM activa estimada: ~13.89 GiB; el fichero de pesos ocupa ~14.61 GiB.
- GPU objetivo principal: Ada Lovelace sm_89 (RTX 4090 24 GB, RTX 4080 16 GB en Linux, L40S, RTX 6000 Ada).
- GPUs compatibles: Blackwell sm_120 / sm_100a / sm_103a / sm_121a (RTX 50, RTX PRO 6000, B200, B300 Ultra, DGX Spark) vía BlackwellXceed-Dense; Hopper sm_90a (H100, H200, GH200) vía HopperXceed-Dense, con el matiz de que la ruta HopperXceed documentada usa un puente W4A8-FP8 WGMMA para modelos MoE y no está confirmada para este checkpoint denso.
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB y en RTX 4080 16 GB bajo Linux; en Windows con WDDM 16 GB el autor remite a la variante Win16G del repositorio complementario.
- Opciones de despliegue: CUDAXceed (hub), AdaXceed-Dense, BlackwellXceed-Dense. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato GGUF no garantiza por sí solo que esos motores soporten NVFP4 con este layout.
- Latencia y throughput estimados: no disponibles. La model card solo indica ejecución a "velocidad nativa de Tensor Core" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Observaciones |
|---|---|---|---|---|---|
| AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 27.854.794.658 (denso) | No disponible | NVFP4 4.50 bpw, GGUF, ~13.89 GiB VRAM | other | Orientado a sm_89/sm_120 con CUDAXceed |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~27.85B (base) | No disponible | Pesos originales (precisión no indicada) | No disponible | Modelo base sin cuantizar; requiere más VRAM |
| karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ | Derivado del mismo base | No disponible | NVFP4 VTQ para WDDM 16 GB | No disponible | Variante para Windows 16 GB; aloja el drafter y el proyector de visión |

La información disponible no identifica otros modelos comparables fuera de la familia Muse-Glimmer del mismo autor.

## Limitaciones y advertencias

- Licencia "other": no se publica el texto ni las condiciones de uso comercial; hay que consultar la licencia del modelo base antes de producción.
- El modelo es "uncensored": presenta menor tasa de rechazo de peticiones, con el consiguiente riesgo de generar contenido inapropiado o ilícito según el caso de uso.
- Riesgo de alucinación: no cuantificado; son esperables errores factuales propios de un modelo de ~28B sin datos de evaluación publicados.
- Sin datos de benchmarks, de contexto ni de idiomas: no es posible estimar calidad frente al modelo base ni frente a alternativas.
- La cuantización NVFP4 a 4.50 bpw introduce pérdida de precisión frente al modelo original; no se documenta la degradación medida.
- La ejecución está documentada únicamente sobre el stack CUDAXceed y sus forks; la compatibilidad con motores estándar (vLLM, llama.cpp, Ollama, TGI) no está confirmada y el soporte NVFP4 en esos motores puede requerir kernels específicos.
- En Windows con 16 GB de VRAM bajo WDDM el modelo completo puede no caber; el autor redirige a la variante Win16G.
- El repositorio tiene 0 likes y 1439 descargas, sin historial de validación por parte de terceros.
- El modelo va acompañado de un proyector de visión y un drafter externos; sin ellos no se dispone de visión ni de decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/AX-Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio complementario (drafter DFlash-2 y proyector de visión): https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador y guía de configuración en GPU: https://wjsghk7664.github.io/CUDAXceed/
- Foro de discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
