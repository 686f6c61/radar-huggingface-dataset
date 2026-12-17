# kataguru/Qwen3.8-Flash-Next-SpitTake

## Resumen

Qwen3.8-Flash-Next-SpitTake es una edición modificada en formato Basalt de un solo archivo del modelo oficial Qwen/Qwen3.8-Flash-Next, publicada por el usuario kataguru. Se trata de un modelo Mixture-of-Experts (MoE) multimodal de tipo image-text-to-text con 48 capas y 512 expertos enrutados, derivado íntegramente de los pesos oficiales sin ningún tipo de entrenamiento adicional (0-SGD, sin fine-tuning ni LoRA). Su objetivo es reducir el peso en disco de los 336 GB en BF16 del modelo base hasta 85,71 GiB manteniendo la totalidad de los expertos enrutados activos.

La compresión se realiza mediante la técnica Kide V2, que asigna a cada experto un ancho de neuronas alineado con el hardware (retención media del 68,75 %, mínimo de 128 neuronas) en lugar de podar expertos completos. Además, aplica precisión mixta por capas (8 capas en MXFP8 y 40 en NVFP4 nativo de Blackwell) y un enrutamiento dinámico por presupuesto de ancho integrado en la cabecera del archivo. El modelo conserva el contexto nativo de 131.072 tokens (128k), el codificador de visión y el borrador especulativo MTP/DSpark.

Su relevancia radica en que permite ejecutar un MoE de frontera en GPUs de consumo NVIDIA Blackwell (RTX 50xx) con tan solo 12-16 GB de VRAM en la GPU primaria, algo inviable con los pesos originales. Está orientado a inglés y finés, con capacidades de codificación y visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, 48 capas, 512 expertos enrutados, ancho variable por experto (Kide V2) |
| Parametros totales | No disponible (el modelo base tiene 512 expertos x 48 capas; el recuento exacto de parametros no se indica) |
| Parametros activos | No disponible (enrutamiento dinamico: min_k = 10, max_k = 16, cum_n_ff = 7040) |
| Longitud de contexto | 131.072 tokens (128k) |
| Tipos de cuantizacion | NVFP4 (40 capas), MXFP8 (8 capas), IQ4 (tabla PLE); formato nativo Basalt |
| Idiomas soportados | Ingles (en), fines (fi) |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | Basalt (.basalt, archivo unico de 85,71 GiB) |
| Tamano en disco | 85,71 GiB (49,5 GiB expertos + 26,8 GiB PLE IQ4 + ~5,0 GiB tronco denso/vision/MTP) |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts multimodal con 48 capas y 512 expertos enrutados, heredado del Qwen3.8-Flash-Next oficial. No se ha realizado ningún entrenamiento, fine-tuning, LoRA ni generación de datos sintéticos: todos los pesos derivan de los pesos oficiales (0-SGD). La modificación consiste en una compresión estructurada mediante Kide V2, que conserva los 512 expertos (ninguno eliminado) pero reduce el ancho de neuronas de cada uno según su importancia medida, con un mínimo de 128 neuronas y una retención media del 68,75 %.

La precisión mixta asigna MXFP8 a las 8 capas más sensibles según el Hessiano (L00, L01, L03, L15, L19, L20, L21 y L23) y NVFP4 nativo de Blackwell a las 40 restantes. La tabla PLE se cuantiza en IQ4. El enrutamiento dinámico está integrado en la cabecera del archivo: cuando un token pasa por expertos más estrechos, el router recluta expertos adicionales (min_k = 10, max_k = 16, cum_n_ff = 7040) con amortiguación de fidelidad (θ = 0,40, ρ = 0,15) para restaurar el cómputo efectivo sin deriva en la distribución. Se preservan el codificador de visión (869 MiB), el borrador especulativo MTP/DSpark y el contexto de 128k. Requiere un runtime Basalt modificado (v9.2 Kide V2), con un parche incluido en el repositorio.

## Capacidades

- Generación de texto y razonamiento en inglés y finés.
- Codificación (etiqueta "coding" en el modelo).
- Capacidades multimodales de visión: el pipeline es image-text-to-text y se conserva el codificador de visión completo.
- Enrutamiento dinámico de expertos con reclutamiento automático de expertos adicionales según el ancho disponible.
- Decodificación especulativa mediante el borrador MTP/DSpark preservado.
- Contexto largo de 128.000 tokens.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE de frontera en estaciones de trabajo con GPU Blackwell de consumo: con una RTX 5060 Ti de 16 GB como GPU primaria (el tronco denso, la caché KV int8 de 4x128k y el borrador MTP ocupan ~5 GiB) y reparto de expertos entre varias tarjetas, se puede ejecutar el modelo sin depender de la nube.
- Asistencia de codificación en local: la etiqueta "coding" y el contexto de 128k permiten trabajar sobre repositorios completos y mantener conversaciones largas de depuración sin salir del equipo.
- Procesamiento de documentos con imágenes en finés e inglés: al conservar el codificador de visión y el pipeline image-text-to-text, sirve para extraer información de capturas, formularios o diagramas en entornos finlandeses.
- Atención al cliente multilingüe (inglés/finés): el contexto de 128k y la naturaleza MoE permiten gestionar conversaciones multi-turno extensas con historial largo.
- Inferencia con decodificación especulativa: el borrador MTP/DSpark incluido acelera la generación de tokens en tareas de texto largo, útil en pipelines de generación de contenido.
- Investigación sobre compresión de MoE: el modelo sirve como caso de estudio reproducible (paper en Zenodo) para evaluar ancho variable por experto y precisión mixta NVFP4/MXFP8 frente a poda de expertos completos.
- Despliegue en configuraciones heterogéneas multi-GPU: el modo peer de Basalt particiona capas proporcionalmente a la VRAM libre de cada tarjeta, permitiendo combinar, por ejemplo, una RTX 5090 con varias RTX 5060 Ti.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM en GPU primaria: 12-16 GB en una GPU NVIDIA Blackwell (RTX 5070 de 12 GB o RTX 5060 Ti de 16 GB). El tronco denso fijo, la caché KV int8 de 4x128k (0,44 GiB) y el borrador MTP ocupan ~5,0 GiB en GPU 0; la lectura de imágenes toma temporalmente 1,55 GiB adicionales.
- GPU obligatoria: la GPU 0 debe ser NVIDIA Blackwell (RTX 50xx, RTX PRO Blackwell o DGX Spark, sm_120/sm_121). Las RTX 40xx (Ada) y RTX 30xx (Ampere) no pueden actuar como GPU 0; en este modelo NVFP4/MXFP8 las GPU secundarias también deben ser RTX 50xx.
- Multi-GPU heterogéneo: 2-4 tarjetas de modelos y VRAM distintos funcionan de forma nativa con `--gpu-mode peer` (p. ej., RTX 5070 Ti 16 GB + 2x RTX 5060 Ti 16 GB, o 1x RTX 5090 32 GB + 1-2x RTX 5060 Ti 16 GB).
- RAM del sistema: >= 64 GB para 1x 16 GB de GPU (ple-io: direct) o 2x RTX 5090 con PLE en RAM (ple-io: ram). Con 2x RTX 5090 y ple-io: direct + peer-exclusive: true bastan >= 32 GB (0,7 GiB medidos).
- Almacenamiento: >= 95 GiB libres en SSD NVMe PCIe Gen4/Gen5 (el archivo .basalt ocupa 85,71 GiB); se recomienda evitar HDD o unidades USB por el streaming de la tabla PLE de 26,8 GiB.
- Opciones de despliegue: runtime Basalt modificado v9.2 Kide V2 con el parche `runtime/basalt_v92_patch.diff`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada (la tabla de hardware del autor incluye una columna de velocidad de decodificación en tok/s, pero los valores no aparecen en la información disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-SpitTake | MoE, 512 expertos x 48 capas (recuento exacto no disponible) | 128k | Basalt, NVFP4/MXFP8/IQ4, 85,71 GiB | qwen-community-1.0 | Hugging Face (kataguru) |
| Qwen/Qwen3.8-Flash-Next (base) | MoE, 512 expertos x 48 capas | 128k | BF16, 336 GB | qwen-community-1.0 | Hugging Face (Qwen) |
| Alternativas de poda uniforme o de expertos completos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al modelo base: SpitTake reduce el peso de 336 GB en BF16 a 85,71 GiB (y de ~100 GiB en 4 bits Basalt a 85,71 GiB) conservando los 512 expertos, mientras que el autor afirma superar a líneas base más pesadas de poda uniforme o de expertos completos, sin cifras de benchmark publicadas.

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell (sm_120/sm_121) como GPU primaria; no funciona en RTX 40xx ni RTX 30xx, lo que restringe enormemente el parque de GPU compatible.
- Requiere un runtime Basalt modificado (v9.2 Kide V2) con parche propio; no es compatible con ecosistemas estándar como llama.cpp, vLLM u Ollama según la información disponible.
- El streaming de la tabla PLE (26,8 GiB) exige SSD NVMe y >= 95 GiB libres; el rendimiento en HDD o USB no está soportado.
- Idiomas limitados a inglés y finés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada (al derivar de pesos oficiales, hereda el perfil de conocimiento y seguridad del modelo base, según el autor).
- Licencia qwen-community-1.0: es necesario revisar sus términos para uso comercial; la model card la etiqueta como "other".
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 17 de diciembre de 2026; es un artefacto muy reciente sin validación comunitaria.
- La compresión con retención media del 68,75 % y precisión NVFP4 puede degradar la calidad frente al BF16 original; no hay benchmarks publicados que lo cuantifiquen.
- No se documenta soporte de tool calling, agentes ni modo de pensamiento.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen3.8-Flash-Next-SpitTake
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paper en Zenodo (Parte I): https://doi.org/10.5281/zenodo.25297127
- Parche de runtime: runtime/basalt_v92_patch.diff (incluido en el repositorio de Hugging Face)
