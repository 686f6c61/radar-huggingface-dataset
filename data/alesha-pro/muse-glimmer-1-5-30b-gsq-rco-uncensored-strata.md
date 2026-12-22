# alesha-pro/Muse-Glimmer-1.5-30B-GSQ-RCO-Uncensored-Strata

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de tipo image-text-to-text desarrollado por Meta, distribuido en esta ficha como una colección de cuantizaciones GGUF de precisión mixta (GSQ-RCO) producidas por ISTA-DASLab, junto con un vector de control opcional de "Strata" que modifica el comportamiento de rechazo del modelo. El repositorio lo mantiene el usuario alesha-pro y empaqueta los objetivos GGUF sin reconvertir ni recuantizar, además de un modelo borrador DFlash-2 para decodificación especulativa, dos proyectores de imagen (Q8_0 y BF16) y un vector de dirección de rechazo de 1,36 MB.

El modelo base cuenta con 27.854.794.240 parámetros (unos 27,85 mil millones) y una ventana de contexto de 256K tokens según los ejemplos de despliegue de la model card. La relevancia de esta ficha radica en que combina cuantizaciones agresivas (IQ2_XS a IQ3_S, entre 10,99 y 13,44 GB) con un backend CUDA nativo para `sm_86` (RTX 3090) que permite ejecutar el modelo completo con contexto de 256K en presupuestos de VRAM de 12 a 16 GB, algo poco habitual en modelos de casi 28B parámetros.

La licencia declarada es Apache 2.0, aunque el vector de control de rechazo se distribuye al margen de las publicaciones de Meta e ISTA-DASLab y requiere revisar el archivo `USAGE_POLICY.md` antes de usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; la model card no detalla si es transformer denso, MoE o híbrido) |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K), según los comandos de despliegue de la model card |
| Tipos de cuantizacion | GGUF GSQ-RCO en IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S; borrador DFlash-2 en Q4_K; proyectores de imagen en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

Tamaños de archivo de los objetivos GGUF (GB decimales, según la model card upstream):

| Objetivo | Archivo (GB) | Pesos sin embeddings de tokens (GB) |
|---|---:|---:|
| IQ2_XS | 10,99 | 8,30 |
| IQ2_S | 11,81 | 9,12 |
| IQ3_XXS | 12,63 | 9,94 |
| IQ3_S | 13,44 | 10,75 |

La tabla de embeddings de tokens en BF16 ocupa 2,69 GB y por defecto reside en memoria de host fijada en Strata (se puede forzar a GPU con `--gpu-embed`). La última columna excluye caché KV, contexto CUDA, espacio de scratch, modelo borrador y codificador de visión. El tamaño total del repositorio es de 56,4 GB.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base (tipo de atención, número de capas, si es denso o MoE, ni detalles de entrenamiento como número de tokens, composición del dataset o si hubo RLHF/DPO). Lo que sí se detalla es el esquema de cuantización y el stack de inferencia:

- **GSQ-RCO**: cuantizaciones de precisión mixta producidas por ISTA-DASLab sobre el modelo base de Meta. Los archivos GGUF se incluyen sin reconvertir ni recuantizar; cada etiqueta (IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S) identifica un presupuesto de almacenamiento, no un tipo uniforme para todas las matrices. El tipo GGML real de cada tensor está en el directorio `tensor-allocation/`.
- **DFlash-2**: modelo borrador opcional de 1.645.665.280 bytes en Q4_K para decodificación especulativa. En llama.cpp se activa con `--spec-type draft-dflash --spec-draft-n-max 15`.
- **Strata (backend CUDA nativo sm_86)**: lee los tipos GGML mixtos directamente sin recuantizar. Al cargar, reordena los bloques en teselas de 8x256 con el mismo tamaño en bytes (sin hinchazón de layout). Las proyecciones y la atención KV global se ejecutan nativamente en tensor cores INT8, con 0 llamadas a cuBLAS para GGUF, 0 expansión de KV a BF16 y 0 derrames de registros. Los kernels de proyección, atención y normalización son invariantes en bits respecto al tamaño de lote: DFlash-2 coincide bit a bit con la decodificación solo del objetivo, y el muestreo con semilla se repite entre cachés de prefijo frías y calientes (20/20).
- **Vector de control de rechazo**: archivo GGUF separado de 1.360.256 bytes, no forma parte de las publicaciones de Meta ni de ISTA-DASLab, está desactivado por defecto y modifica el comportamiento del modelo al cargarse.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Entrada de imagen y texto (pipeline `image-text-to-text`), con dos proyectores de imagen alternativos: Q8_0 (2.055.298.080 bytes) y BF16 (3.852.786.720 bytes). Solo se usa un proyector a la vez.
- Decodificación especulativa mediante el borrador DFlash-2, que acelera la generación en aproximadamente 2,4x frente a llama.cpp en el caso IQ3_XXS con una RTX 3090 (272,5 frente a 114,0 tok/s en la tarea de código).
- Contexto largo de hasta 262.144 tokens, verificado en los comandos de Strata con presupuestos de 12 y 16 GB de VRAM.
- Inferencia multi-GPU con P2P en BF16 (mediciones en 2 y 4 tarjetas RTX 3090).
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Modificación opcional del comportamiento de rechazo mediante el vector de control (requiere revisar `USAGE_POLICY.md`).
- No se documentan en la información disponible capacidades de tool calling, function calling, modo de razonamiento extendido ni soporte de audio.

## Casos de uso

- **Asistente multimodal en local con VRAM limitada**: con la cuantización IQ3_XXS (12,63 GB) y el proyector Q8_0, el modelo cabe en una RTX 3090 de 24 GB con contexto completo de 256K en Strata usando un presupuesto de 16 GB, lo que permite procesar imágenes y conversaciones largas sin depender de la nube.
- **Generación de código de alta velocidad en una sola GPU**: la tarea de código de la model card (entrada de 383 tokens, generación hasta EOS con tope de 4.096) alcanza 272,5 tok/s con DFlash-2 en una RTX 3090, frente a 114,0 tok/s en llama.cpp, lo que lo hace adecuado para completado de código interactivo y revisión asistida.
- **Procesamiento de documentos largos con recuperación**: la tarea de retrieval de la model card usa entradas de 9.216 tokens y sostiene 305,3 tok/s en una RTX 3090 con IQ3_XXS, útil para resumen y preguntas sobre documentos extensos dentro del contexto de 256K.
- **Despliegue en servidor multi-GPU para cargas concurrentes**: en 4x RTX 3090 sin NVLink, IQ3_XXS alcanza 467,9 tok/s en código y 470,0 tok/s en retrieval, y ráfagas cortas de aritmética de 128 tokens llegan a 776,3 tok/s (IQ3_XXS) y 860,9 tok/s (IQ2_XS), adecuado para servicios de inferencia con varias peticiones cortas.
- **Investigación sobre alineación y tasas de rechazo**: el vector de control opcional permite comparar el comportamiento con y sin él; según la model card, en IQ3_XXS reduce las tasas de rechazo en harmful-val de 64/64 a 0/64 y en JBB de 80/82 a 0/82, manteniendo harmless-val en 0/32, con un sobrecoste de latencia del 2-2,5 %. Es un caso de uso de investigación, no de producción sin revisión de política.
- **Evaluación de cuantizaciones de precisión mixta**: el repositorio incluye los cuatro objetivos GGUF y los mapas de asignación de tensores, lo que permite medir el impacto de cada presupuesto de almacenamiento (de 10,99 a 13,44 GB) en velocidad y fidelidad; la model card reporta KL(llama.cpp || Strata) sobre 4.855 posiciones con supervisión de profesor, aunque la tabla de resultados está truncada en la información disponible.
- **Integración en pipelines existentes de llama.cpp**: los GGUF son compatibles con builds de llama.cpp que soporten Muse Glimmer 1.5 y DFlash-2, con soporte de imagen añadiendo `--mmproj`, lo que facilita sustituir el backend sin reconvertir pesos.

## Benchmarks y rendimiento

La model card proporciona mediciones de velocidad en RTX 3090 (PCIe, sin NVLink), en ejecución de texto greedy de un solo flujo y sin `--cvec`. Entradas: 383 tokens (Code), 362 (Arithmetic) y 9.216 (Retrieval), generadas hasta EOS con topes de 4.096 / 3.500 / 1.200. Las tasas de decodificación excluyen el primer token. Las ejecuciones multi-GPU usan P2P en BF16.

Decodificación sostenida hasta EOS con DFlash-2:

| Objetivo | Tarjetas | Code, tok/s | Arithmetic, tok/s | Retrieval, tok/s | Round, ms | P3 Prefill, tok/s |
|---|---:|---:|---:|---:|---|---:|
| IQ3_XXS (referencia llama.cpp) | 1 | 114,0 | 148,9 | 140,9 | - | 1.373 |
| IQ3_XXS (Strata) | 1 | 272,5 | 324,3 | 305,3 | 22,2 / 22,2 / 22,6 | 2.067 |
| IQ2_XS (Strata) | 1 | 231,1 | 294,5 (tope) | 315,0 | 21,3 / 21,6 / 22,0 | 1.869 |
| IQ2_S (Strata) | 1 | 282,9 | 321,1 | 290,2 | 21,6 / 21,9 / 22,3 | 1.924 |
| IQ3_S (Strata) | 1 | 275,6 | 301,6 | 299,3 | 22,8 / 23,0 / 23,5 | 2.138 |
| IQ3_XXS (Strata) | 2 | 315,8 | 387,4 | 375,5 | 17,8 / 17,9 / 18,2 | 2.625 |
| IQ2_XS (Strata) | 2 | 310,4 | 400,9 | 378,6 | 17,4 / 17,5 / 17,8 | 2.463 |
| IQ3_XXS (Strata) | 4 | 467,9 | 441,8 | 470,0 | 15,0 / 15,1 / 15,2 | 3.135 |

Otros datos reportados:

- En 4x RTX 3090 (sin NVLink), ráfagas cortas de aritmética de 128 tokens alcanzan 776,3 tok/s (IQ3_XXS) y 860,9 tok/s (IQ2_XS).
- Solo objetivo (`--no-draft`): 65,2 tok/s (IQ3_XXS, 1 tarjeta, frente a 50,2 en llama.cpp), 97,7 tok/s (2 tarjetas) y 125,4 / 132,1 tok/s (IQ3_XXS / IQ2_XS, 4 tarjetas).
- En llama.cpp, `-sm tensor` con DFlash-2 aborta con `SIGABRT` en 2 y 4 GPUs.
- Concordancia con llama.cpp: KL(llama.cpp || Strata) sobre 4.855 posiciones con supervisión de profesor; la tabla está truncada en la información disponible (se muestran las columnas Objetivo, Tipo de KV, KL medio y acuerdo Top-1, sin valores).
- No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: los pesos GGUF ocupan entre 10,99 GB (IQ2_XS) y 13,44 GB (IQ3_S). En Strata, la model card demuestra despliegues con presupuesto de 12 GB (solo objetivo, contexto completo de 256K) y de 16 GB (con DFlash-2, contexto completo de 256K). Hay que sumar caché KV, contexto CUDA, scratch, modelo borrador (1,65 GB en Q4_K) y codificador de visión si se usa imagen. Los embeddings de tokens en BF16 (2,69 GB) van por defecto en memoria de host fijada en Strata, salvo que se pase `--gpu-embed`.
- **GPU recomendadas**: RTX 3090 (`sm_86`) es la plataforma de referencia del backend Strata, con mediciones en 1, 2 y 4 tarjetas. No se proporcionan mediciones para A100, H100 u otras arquitecturas. El backend Strata es específico de `sm_86`.
- **Consumer GPU**: sí cabe en GPUs de consumo de 24 GB (RTX 3090) con una sola tarjeta y contexto completo en Strata; también con presupuestos declarados de 12 y 16 GB. No se documenta comportamiento en GPUs de 8 o 16 GB con contexto completo.
- **Opciones de despliegue**: llama.cpp (build con soporte de Muse Glimmer 1.5 y DFlash-2, con `--mmproj` para imagen) y Strata, backend CUDA nativo `sm_86` que se compila con `-DGLIMMER_GGUF=ON` desde la rama `muse-glimmer15-sm86` y se sirve con `glimmer_serve.py`. No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: ver la tabla de benchmarks. El sobrecoste del vector de control de rechazo es de aproximadamente 2-2,5 % de latencia. La decodificación especulativa con DFlash-2 multiplica por unas 2,4 veces la velocidad de llama.cpp en IQ3_XXS con una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GSQ-RCO (esta ficha) | 27,85B | 262.144 | 272,5 tok/s en Code (1x RTX 3090, Strata, IQ3_XXS); 114,0 tok/s en llama.cpp | Apache 2.0 | GGUF en este repo; base en meta-models/Muse-Glimmer-1.5-30B |
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (ISTA-DASLab) | 27,85B | no disponible | 114,0 tok/s en Code (1x RTX 3090, llama.cpp, IQ3_XXS) | no disponible en la información | Hugging Face (ISTA-DASLab) |
| Muse-Glimmer-1.5-30B (base, Meta) | 27,85B | no disponible | no disponible | no disponible en la información | Hugging Face (meta-models) |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, idiomas soportados ni datos de entrenamiento; no hay información sobre riesgo de alucinación más allá de lo habitual en modelos generativos.
- El vector de control de rechazo (`Muse-Glimmer-1.5-30B-refusal-direction.gguf`) no forma parte de las publicaciones de Meta ni de ISTA-DASLab, está desactivado por defecto y, al cargarse, cambia el comportamiento del modelo: según la model card, lleva las tasas de rechazo en harmful-val de 64/64 a 0/64 y en JBB de 80/82 a 0/82. Debe revisarse `USAGE_POLICY.md` antes de usarlo y no es recomendable en producción sin una evaluación de política propia.
- El backend Strata es específico de `sm_86` (RTX 3090); no se documenta soporte para otras arquitecturas de GPU.
- En llama.cpp, `-sm tensor` con DFlash-2 aborta con `SIGABRT` en configuraciones de 2 y 4 GPUs, lo que limita el despliegue multi-GPU en ese backend.
- La tabla de concordancia KL con llama.cpp está truncada en la información disponible, por lo que no se pueden verificar los valores de fidelidad de la cuantización.
- Las etiquetas de los objetivos GGUF describen un presupuesto de almacenamiento, no un tipo uniforme por matriz; el comportamiento real depende del tipo GGML de cada tensor en `tensor-allocation/`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-22; no hay historial de mantenimiento ni validación comunitaria.
- La licencia Apache 2.0 se declara en el Hub, pero la model card no detalla restricciones adicionales del modelo base de Meta ni de las cuantizaciones de ISTA-DASLab.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-GSQ-RCO-Uncensored-Strata
- Cuantizaciones GGUF originales de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Backend Strata (rama `muse-glimmer15-sm86`): https://github.com/alesha-pro/Strata/tree/muse-glimmer15-sm86
