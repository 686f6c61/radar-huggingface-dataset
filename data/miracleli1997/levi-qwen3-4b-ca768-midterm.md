# Miracleli1997/levi-qwen3-4b-ca768-midterm

## Resumen

LeVi-Qwen3-4B es un modelo multimodal vision-language desarrollado por Miracleli1997 que combina el codificador visual ViT de Qwen3-VL-2B-Instruct con el LLM Qwen3-4B-Instruct-2507, unidos mediante un proyector multimodal de 9,2 M de parámetros. El modelo resuelve la comprensión conjunta de imagen y vídeo con un presupuesto de tokens visuales reducido, mediante un compresor espacial de atención por canales (CA Pooling, 3,15 M) que reduce representaciones de 768×768 a un equivalente de 384×384, y un compresor espacio-temporal ligero (VTC, 10,5 M) que aplica una compresión temporal 2× sobre vídeo de 64 fotogramas.

El repositorio publica dos variantes completas por fases: una línea base con el codificador visual nativo y una variante propia ("Ours") con los módulos de compresión añadidos, entrenadas en cuatro etapas (distilación visual, alineamiento del proyector, ajuste de instrucciones sobre imagen y ajuste conjunto imagen-vídeo). Su relevancia radica en que mantiene el presupuesto de tokens visuales del LLM mientras mejora métricas de vídeo como Video-MME (+1,78) y MLVU_dev (+3,13) respecto a la línea base, lo que resulta útil para despliegues con recursos limitados en comprensión de vídeo de 64 fotogramas.

El modelo está orientado a investigación y evaluación comparativa de técnicas de compresión visual; el repositorio ocupa 57,5 GB e incluye todos los checkpoints intermedios de ambas variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: ViT de Qwen3-VL-2B-Instruct + LLM Qwen3-4B-Instruct-2507 + proyector multimodal (9,2 M); módulos CA Pooling (3,15 M) y VTC (10,5 M) en la variante Ours |
| Parametros totales | No disponible (el LLM base es de 4B; el total no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en BF16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | en, zh |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoints por fase: baseline/stage1, stage1_5, stage2 y ours/stage0, stage1, stage1_5, stage2) |

## Arquitectura y entrenamiento

La arquitectura sigue el patrón de un modelo vision-language estándar: un codificador visual ViT (procedente de Qwen3-VL-2B-Instruct) que produce tokens visuales, un proyector multimodal de 9,2 M de parámetros que los alinea con el espacio del LLM, y el LLM Qwen3-4B-Instruct-2507 como decodificador. La variante Ours añade dos módulos: CA Pooling, insertado tras el bloque 23 del ViT, que comprime parches de 768×768 a una representación equivalente de 384×384 (576 tokens por parche); y VTC, situado entre `merger.norm` y el proyector, que aplica compresión temporal 2× sobre 64 fotogramas de 384×384, reduciendo a 32 unidades espacio-temporales (4.609 tokens).

El entrenamiento se organiza en fases con datos públicos: la fase 0 (solo Ours) realiza destilación espacio-temporal del codificador visual con unos 896K datos de imagen (Cambrian-10M, LLaVA-CC3M, MS-COCO) y unos 224K de vídeo (LLaVA-Video-178K, PE-Video, Valley), durante 3.500 pasos con batch global de 256 imágenes y 64 vídeos. La fase 1 alinea el proyector con LLaVA-Pretrain (~558K imágenes, 2.180 pasos en baseline y 2.181 en Ours). La fase 1.5 hace ajuste de instrucciones sobre imagen con LLaVA-OneVision-1.5 Mid-Training 3M (~3,43M imágenes, 9.009 pasos). La fase 2 realiza ajuste conjunto imagen-vídeo con LLaVA-NeXT-Data (~739K imágenes) y un subconjunto equilibrado de LLaVA-Video-178K (~285K vídeos de 64 fotogramas), durante 1.677 pasos. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen y vídeo (pipeline `image-text-to-text`).
- Comprensión de vídeo con muestreo uniforme de 64 fotogramas y compresión temporal 2× en la variante Ours.
- Comprensión de imagen de alta resolución con compresión espacial de 768×768 a 384×384 equivalente.
- Respuesta a instrucciones en inglés y chino.
- Evaluación en tareas de razonamiento visual, percepción y conocimiento multimodal (MMBench, MMStar, MME-RealWorld, BLINK, MMMU-Pro).
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento explícito.
- No se documenta soporte de audio.

## Casos de uso

- Evaluación comparativa de técnicas de compresión visual: el repositorio permite reproducir la comparación baseline frente a Ours en Video-MME, MLVU_dev, MVBench y benchmarks de imagen, usando los checkpoints `baseline/stage2` y `ours/stage2` con el mismo presupuesto de tokens visuales.
- Análisis de vídeo de 64 fotogramas en entornos con memoria limitada: la compresión temporal 2× de VTC reduce el número de tokens visuales a 32 unidades espacio-temporales (4.609 tokens), lo que facilita procesar clips largos en GPUs de menor capacidad.
- Investigación en destilación de codificadores visuales: la fase 0 de Ours documenta un procedimiento de destilación espacio-temporal sobre unos 896K datos de imagen y 224K de vídeo, reutilizable como receta para otros backbones.
- Comprensión de imagen de alta resolución: CA Pooling permite procesar parches de 768×768 manteniendo 576 tokens por parche, útil en tareas de lectura de documentos o detalle fino donde se necesita resolución sin disparar el coste de contexto.
- Punto de partida para ajuste fino multimodal: los checkpoints por fase (stage1, stage1_5, stage2) permiten reanudar el entrenamiento en cualquiera de las etapas con datos propios en inglés o chino.
- Prototipado de asistentes de descripción y respuesta visual en inglés y chino: el pipeline `image-text-to-text` con `AutoProcessor` y `AutoModelForCausalLM` permite integrar el modelo en flujos de pregunta-respuesta sobre imagen y vídeo.
- Reproducción de benchmarks multimodales: el modelo se evaluó con `lmms-eval` y `VLMEvalKit` en Ascend 910B2 con BF16 y FlashAttention 2, lo que sirve como referencia para validar despliegues en hardware Ascend.

## Benchmarks y rendimiento

Evaluación en el estado final `stage2`, con Ascend 910B2 (BF16, FlashAttention 2), `lmms-eval` (`MMBench_DEV_EN_V11` con `VLMEvalKit`), zero-shot, `batch_size = 1`, decodificación greedy y muestreo uniforme de 64 fotogramas en vídeo.

| Benchmark | Baseline (`baseline/stage2`) | Ours (`ours/stage2`) | Delta |
|---|---:|---:|---:|
| Video-MME | 59,59 | 61,37 | +1,78 |
| MVBench | 55,73 | 55,48 | -0,25 |
| MLVU_dev | 62,80 | 65,93 | +3,13 |
| Video-3 Avg | 59,37 | 60,92 | +1,55 |
| MMBench_DEV_EN_V11 | 80,42 | 80,11 | -0,31 |
| MMStar | 56,29 | 57,01 | +0,72 |
| MME-RealWorld (Full) | 59,12 | 60,16 | +1,04 |
| Image-3 Avg | 65,28 | 65,76 | +0,48 |
| Core-6 Avg | 62,33 | 63,34 | +1,01 |
| BLINK | 48,84 | 50,09 | +1,25 |
| MMMU-Pro | 29,65 | 31,33 | +1,68 |

## Requisitos de hardware

- VRAM estimada: los checkpoints finales pesan aproximadamente 8,84 GiB (Ours) y 8,82 GiB (Baseline) en BF16, por lo que la inferencia en BF16 requiere del orden de 10-12 GB de VRAM considerando activaciones y caché.
- GPU recomendadas: la evaluación se realizó en Ascend 910B2 con BF16 y FlashAttention 2; no se documentan pruebas en GPU NVIDIA.
- GPU de consumo: con pesos de ~8,8 GiB en BF16, el modelo es viable en GPUs de 16 GB o superiores (por ejemplo, RTX 4080/4090) si se dispone de memoria suficiente para activaciones; no se documenta cuantización para reducir requisitos.
- Opciones de despliegue: carga mediante `transformers` (`AutoProcessor` y `AutoModelForCausalLM` con `trust_remote_code=True`), añadiendo el repositorio de código raíz a `PYTHONPATH` para los checkpoints `stage1`, `stage1_5` y `stage2` porque dependen del módulo `levi.model`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (LLM) | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LeVi-Qwen3-4B (Ours) | 4B | No disponible | No disponible | Hugging Face (Miracleli1997) | ViT de Qwen3-VL-2B + Qwen3-4B; compresión espacial y temporal |
| LeVi-Qwen3-4B (Baseline) | 4B | No disponible | No disponible | Hugging Face (Miracleli1997) | Mismo backbone sin módulos de compresión |
| Qwen3-VL-2B-Instruct | 2B | No disponible | No disponible | Hugging Face | Origen del codificador visual ViT empleado |
| Qwen3-4B-Instruct-2507 | 4B | No disponible | No disponible | Hugging Face | LLM base empleado por LeVi |

## Limitaciones y advertencias

- Licencia no disponible: no se especifican los términos de uso comercial ni las condiciones de redistribución de los pesos.
- Solo se documentan idiomas inglés y chino; el rendimiento en otros idiomas no está evaluado.
- La longitud de contexto del modelo no se especifica en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni tasas de alucinación.
- En los benchmarks de imagen, la variante Ours empeora ligeramente en MMBench_DEV_EN_V11 (-0,31) y en MVBench (-0,25) respecto a la línea base, por lo que la compresión no es uniformemente beneficiosa.
- Requiere código externo (`levi.model`) y `trust_remote_code=True` para cargar los checkpoints, lo que implica ejecutar código no auditado del autor.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran invocación de funciones.
- El repositorio de 57,5 GB incluye todos los estados intermedios; la descarga selectiva por patrón (`--include`) es necesaria para obtener solo los pesos finales.
- Uso en producción: no hay datos publicados de latencia, throughput ni estabilidad bajo carga, y las pruebas se limitaron a hardware Ascend 910B2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Miracleli1997/levi-qwen3-4b-ca768-midterm
