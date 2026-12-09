# kapitoshkina-ai/LingSante-3.1-air-VL-WHT128-HLUT4

## Resumen

LingSante-3.1-air-VL-WHT128-HLUT4 es una version cuantizada a 4 bits del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por el usuario kapitoshkina-ai. El modelo original es un transformer de mezcla de expertos (MoE) de 124.850 millones de parametros totales con 5.500 millones activos, orientado a tareas de imagen-texto a texto (image-text-to-text) con enfasis declarado en el dominio medico. Esta release redistribuye el checkpoint original en BF16 (232,57 GiB) a un formato empaquetado de 65,5602 GiB mediante una rotacion WHT128 y compensacion de Hessiano LDLQ.

La relevancia tecnica de esta ficha no esta en el modelo base, sino en el ejercicio de cuantizacion: el autor empaqueta los 61.440 matrices de expertos enrutados en un layout planar SoA (structure of arrays) optimizado para cacheline de 64 bytes, con 360 tensores apilados por capa, y lo valida sobre silicio no-CUDA (AMD MI50 gfx906, Tenstorrent Blackhole P150A y TPU v6e). El objetivo declarado es ejecutar el modelo con contexto de 131.072 tokens sobre 3 GPUs de 32 GB.

Conviene tratar esta ficha con cautela: buena parte de las cifras de la model card son afirmaciones del autor sin verificacion independiente, la fecha de creacion es futura respecto a estandares habituales y el repositorio tiene un volumen de descargas muy bajo (37). La licencia declarada es Apache-2.0, mientras que el modelo base upstream figura como MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl): 42 capas con atencion Kimi Delta Attention y MLA absorbida con compuerta, ViT Qwen3VLMoeVisionModel de 27 capas y 1152 dimensiones, 3D M-RoPE [8,12,12] |
| Parametros totales | 124.850 millones (modelo base); 20.103.582.416 parametros reportados en safetensors del repo cuantizado |
| Parametros activos | 5.500 millones |
| Longitud de contexto | 131.072 tokens (contexto KV sin perdida declarado) |
| Tipos de cuantizacion | WHT128-HLUT4 (4 bits, 4,125 bpw en expertos enrutados; columna BF16/FP32 sin tocar); codigo Lloyd-Max gaussiano de 16 niveles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base upstream: MIT) |
| Formato de pesos | safetensors (16 shards sin partir, <= 4,39 GiB cada uno); sin ficheros .py ni trust_remote_code |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos con 42 capas que combina Kimi Delta Attention y MLA absorbida con compuerta, con 512 expertos enrutados top-8 mas un experto compartido distribuidos entre las capas L02 y L41. Incorpora un codificador visual Qwen3VLMoeVisionModel de 27 capas y 1152 dimensiones, y usa embeddings posicionales 3D M-RoPE con reparto [8,12,12]. El modelo activa 5.500 millones de parametros sobre 124.850 millones totales.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay informacion en los materiales proporcionados. Lo que si documenta la model card es el proceso de cuantizacion: rotacion de incoherencia Rademacher WHT128 en 7 etapas, compensacion de Hessiano mediante LDLQ con Cholesky inverso en FP64, y un codebook Lloyd-Max gaussiano de 16 niveles. Los 61.440 matrices de expertos (943.718.400 bloques de 1x128) se empaquetan en un layout planar SoA con indices de 4 bits empaquetados de 8 en 8 por cada U32. El autor reporta un SQNR medio de calibracion de 15,097 dB (minimo 12,749 dB, maximo 19,073 dB) sobre el dominio de pesos.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline image-text-to-text, con entrada conjunta de imagen y texto.
- Procesamiento de imagenes medicas: la model card menciona imagenes de lampara de hendidura del segmento anterior ocular y datos de celulas single-cell de humor acuoso (GSE178833).
- Generacion de codigo y matematicas: no hay confirmacion explicita en los materiales, aunque el modelo base es de proposito general.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas figura como no disponible.
- Capacidad especial: contexto KV sin perdida de 131.072 tokens con hot-swap bit-exacto verificado por CRC32C a 23.246 tokens.
- Inferencia en hardware no-CUDA: kernels HIP para gfx906, runtime para TPU v6e y soporte para Tenstorrent Blackhole P150A.

## Casos de uso

- Analisis de imagen medica oftalmologica: el modelo puede procesar imagenes de lampara de hendidura del segmento anterior y generar descripciones o sintesis vectoriales, segun el estudio de concordancia ocular-axial citado por el autor. Adecuado por su naturaleza multimodal y su contexto largo para historiales clinicos extensos.
- Investigacion en single-cell: la model card documenta grounding sobre GSE178833 (12.304 celulas de humor acuoso humano), lo que sugiere uso en tareas de interpretacion de datos transcriptomicos acompanados de metadatos textuales.
- Procesamiento de documentos largos con imagenes intercaladas: con 131.072 tokens de contexto, el modelo puede ingerir informes extensos con figuras y tablas sin truncar, util en entornos de auditoria documental.
- Despliegue en infraestructura AMD heredada: los kernels HIP para gfx906 permiten reutilizar aceleradores MI50 de 32 GB en lugar de migrar a CUDA, con un throughput medido de 42,61 tok/s sostenidos en configuracion TP=3.
- Despliegue en TPU cloud: el runtime companion para TPU v6e-8 permite ejecutar la version BF16 sin cuantizar como oraculo de referencia o para validacion de paridad de kernels.
- Experimentacion con cuantizacion extrema: el repositorio sirve como referencia reproducible de un pipeline WHT128 + LDLQ + Lloyd-Max aplicado a un MoE multimodal grande, util para equipos que investiguen tecnicas de compresion.
- Validacion de paridad numerica: el test de paridad de kernels (cos = 1,000000 en MOE, KDA, MLA y TOPK) permite usar esta release como banco de pruebas para portar kernels entre backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas internas de cuantizacion y despliegue:

| Metrica | Valor reportado |
|---|---|
| Throughput pico (3x MI50 32 GB, TP=3, contexto 10K) | 45,82 tok/s |
| Throughput sostenido (media de 20 pasos, contexto 30K) | 42,61 tok/s |
| Throughput a contexto 60K | 38,33 tok/s |
| Throughput a contexto 106K | 35,63 tok/s |
| Memoria asignada por GPU (contexto 131.072) | ~26,18 GiB/GPU |
| SQNR de calibracion (expertos enrutados) | media 15,097 dB (min 12,749 / max 19,073) |
| Paridad de kernels (MOE, KDA, MLA, TOPK) | cos = 1,000000 |
| Hot-swap KV (CRC32C a 23.246 tokens) | kvblk_boundary_cos = 1,000000 |
| Tamano del checkpoint | 65,5602 GiB (frente a 70,85 GiB de un W4A16 estandar) |
| Referencia BF16 en TPU v6e-8 | 232,5559 GiB, 28,982 GiB/chip HBM |

## Requisitos de hardware

- VRAM estimada: el checkpoint cuantizado ocupa 65,5602 GiB; con contexto completo de 131.072 tokens el autor reporta ~26,18 GiB por GPU en configuracion de 3 GPUs (~78,5 GiB totales).
- GPU recomendadas: 3x AMD Instinct MI50 de 32 GB (gfx906) es la configuracion medida. Para la version BF16 se necesita un entorno de ~233 GiB, cubierto por 8x TPU v6 lite.
- Cabe en consumer GPU: no de forma directa; el checkpoint de 65,56 GiB excede la VRAM de una RTX 4090 (24 GB) y requeriria al menos 3 GPUs de 24 GB o superiores, o descarga a memoria del sistema con penalizacion de latencia.
- Opciones de despliegue: motor propio en C++17 con kernels HIP para gfx906 (repositorio bespokeontology/lingsante-air-vl-mi50-p150a), runtime para TPU v6e (bespokeontology/lingsante-air-vl-tpu) y soporte declarado para Tenstorrent Blackhole P150A. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,82 tok/s pico y 42,61 tok/s sostenidos en la configuracion medida con AMD EPYC 7542 como host; el rendimiento decrece con el contexto hasta 35,63 tok/s a 106K tokens.
- Nota: el uso de kernels propietarios y ausencia de integracion con ecosistemas estandar implica un coste de integracion alto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL-WHT128-HLUT4 (esta ficha) | 124,85B total / 5,5B activos | 131.072 | Apache-2.0 | safetensors 4-bit planar SoA | Cuantizacion WHT128-HLUT4, motores C++17 para gfx906/TPU/P150A |
| inclusionAI/LingSante-3.1-air-VL (base) | 124,85B total / 5,5B activos | 131.072 | MIT | safetensors BF16 (232,57 GiB) | Referencia sin cuantizar, requiere ~233 GiB |
| W4A16 estandar (g=32, compressed-tensors / Marlin) | mismo modelo base | 131.072 | segun base | safetensors 4-bit | 70,85 GiB, ecosistema CUDA/Marlin, requiere 4 GPUs en contexto largo |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada. La comparacion se limita a tamano de checkpoint, encaje en memoria y compatibilidad de ecosistema.

## Limitaciones y advertencias

- Las cifras de rendimiento, paridad y SQNR son afirmaciones del autor sin verificacion independiente; deben tratarse como no auditadas.
- El repositorio tiene 37 descargas y 1 like, lo que indica adopcion practicamente nula y ausencia de validacion por la comunidad.
- La fecha de creacion (2026-12-04) es posterior a la fecha habitual de publicacion, lo que anade incertidumbre sobre la trazabilidad del artefacto.
- La licencia declarada es Apache-2.0, pero el modelo base upstream figura como MIT; conviene verificar la compatibilidad antes de uso comercial.
- El campo de idiomas no esta disponible, por lo que no se puede garantizar cobertura multilingue ni calidad en castellano.
- No hay evidencia de soporte de tool calling ni de razonamiento agentico multi-paso.
- La cuantizacion a 4 bits introduce perdida de precision (SQNR medio de 15,097 dB en expertos), con posible degradacion en tareas sensibles a la precision numerica.
- El despliegue depende de kernels propietarios en C++17 y de hardware especifico (gfx906, TPU v6e, P150A); no hay integracion con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Riesgo de alucinacion: no cuantificado en los materiales; aplicable el riesgo habitual de los modelos generativos, agravado en dominio medico.
- Uso en contexto clinico: las menciones a imagenes oftalmologicas y datos single-cell no constituyen validacion regulatoria; no debe usarse para decision clinica sin evaluacion independiente.
- El modelo base se distribuye sin datos publicos sobre composicion del dataset de entrenamiento, lo que impide evaluar sesgos de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kapitoshkina-ai/LingSante-3.1-air-VL-WHT128-HLUT4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Motor C++17 / HIP para gfx906 y P150A: https://github.com/bespokeontology/lingsante-air-vl-mi50-p150a
- Runtime companion para TPU v6e: https://github.com/bespokeontology/lingsante-air-vl-tpu
- Estudio de concordancia ocular-axial: https://github.com/bespokeontology/as-uveitis-kolmogorov-concordance
