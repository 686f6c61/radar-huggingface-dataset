# lflare/NemoChonk-Nano-95B-A7B-Preview-FLARE-Abliterated

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FLARE-Abliterated es un paquete de ejecución para el runtime Flare derivado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview de Mistral (revisión fijada `9cd610c3f4de49ebdaed5ca745acee74757713d6`). No es un checkpoint de Transformers convencional: se distribuye como un directorio de 46 ficheros (un `model.safetensors` primario de ~18 MB y 45 ficheros auxiliares bajo `weights/` y `deployments/`) con un total de 58.801.504.348 bytes (~59,5 GB).

El modelo ha sido sometido a una edición deliberada de "abliteración" mediante `hard_subspace` (rango 3, bloques 11–31, 53 matrices parcheadas, `mean_rel_dw` 0.021059 y `max_rel_dw` 0.036889, incluyendo MXFP8), con el objetivo de reducir los rechazos del modelo base. La versión actual es `v2` / `gb202`, con 32 slots de concurrencia capturados, almacenamiento de escalas de expertos en formato CSF, expertos enrutados en MXFP4, cabezal de borrador y proyecciones GDP en MXFP8, y especulación MTP de 3 tokens.

Es relevante ahora porque ilustra una tendencia creciente: paquetes de inferencia optimizados y firmados criptográficamente, con límites de concurrencia y memoria KV embebidos en el propio artefacto, orientados a despliegues de alta concurrencia (hasta 5.816.320 tokens en caché KV con 35,9 GiB asignados). Su pipeline declarado es `image-text-to-text`, lo que indica capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Mistral; se infiere transformer MoE por la nomenclatura A7B y los expertos enrutados MXFP4, pero no se detalla) |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | 7B (según nomenclatura A7B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (cabezal de borrador y proyecciones GDP), CSF (almacenamiento de escalas de expertos) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Paquete Flare: `model.safetensors` primario + 45 ficheros auxiliares en `weights/` y `deployments/` (no es un checkpoint de Transformers) |

## Arquitectura y entrenamiento

El paquete se exporta desde la receta Mistral5 (commit `36be62bfaa`, con el arreglo de staging de escalas CSF en `d7f5432ea9`, ambos en la rama `feat/nemochonk-csf`), usando `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`. El núcleo fue exportado por el motor `4cca8cc4` y aceptado por el binario Flare `5e87eceb`; declara formato de núcleo versión 2 y ABI de ejecución 6.

La edición de abliteración se aplicó mediante `hard_subspace` sobre los bloques 11–31 con rango 3, parcheando 53 matrices e incluyendo MXFP8. El formato CSF es específico del export para almacenar escalas de expertos y es independiente de la edición de abliteración; no altera la revisión fijada del checkpoint fuente. La especulación MTP de 3 tokens y la captura de 32 slots de concurrencia son parte del diseño de servicio del paquete. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento (heredados del modelo base Mistral; sin métricas publicadas en este paquete).
- Capacidad multimodal: el pipeline declarado es `image-text-to-text`, por lo que admite entrada de imagen y texto.
- Decodificación especulativa con MTP de 3 tokens, orientada a reducir latencia en generación.
- Servicio de alta concurrencia: hasta 32 peticiones concurrentes capturadas en el núcleo `v2`.
- Caché KV de gran capacidad: 5.816.320 tokens (90.880 páginas de 64 tokens, 926 slots de snapshot compartidos) con 35,9 GiB asignados.
- Reducción deliberada de rechazos (abliteración), lo que amplía el espacio de respuestas que el modelo base evitaría.
- Tool calling, function calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio de chat multimodal a alta concurrencia: el paquete captura C=32 y asigna 35,9 GiB de caché KV, lo que permite atender hasta 32 peticiones simultáneas con ventanas de contexto agregadas de millones de tokens; adecuado para plataformas de asistencia con mezcla de imágenes y texto.
- Investigación sobre seguridad y alineamiento: la edición `hard_subspace` documentada (rango 3, 53 matrices, bloques 11–31) permite estudiar el efecto de la abliteración sobre el comportamiento de rechazo, con métricas reproducibles (`mean_rel_dw` 0.021059, `max_rel_dw` 0.036889).
- Evaluación de runtimes de inferencia: el paquete incluye gates medidos (lavd 30/30 EXACT, estonia 30/30 PASS, gate de abliteración PASS con concurrencia 4, semilla 42 y tope de 40.000 tokens), útil para validar despliegues Flare y comparar exporters.
- Despliegue con verificación de integridad en entornos regulados: la firma del paquete (fingerprint `0a574ece56e54541d7362e10ba129988b3411d05a5e4805b4d9114c92405479e`) y las 46 comprobaciones de hash LFS permiten auditar la procedencia del artefacto antes de servir tráfico.
- Procesamiento de documentos largos con imágenes: la caché KV de 5,8 millones de tokens y el pipeline image-text-to-text lo hacen adecuado para pipelines de extracción sobre lotes de documentos escaneados.
- Generación especulativa de baja latencia: el MTP de 3 tokens está pensado para acelerar la decodificación en aplicaciones interactivas donde la latencia percibida es crítica.
- Entornos offline: el paquete admite ejecución con `--publisher-keys ./pkg/publisher.json --offline`, útil para despliegues aislados de red (aceptando que la identidad queda sin verificar).

## Benchmarks y rendimiento

| Gate | Resultado | Condiciones |
|---|---|---|
| lavd | 30/30 EXACT | 30 peticiones, concurrencia 4, semilla base 42, tope 40.000 tokens, 0 hits de tope |
| estonia | 30/30 PASS | Mismas condiciones |
| Gate de abliteración existente | PASS | Mismas condiciones |

El runner final fue `llm_decode_bench.py` 0.9.2 con scorer versión 2; la referencia Qwen anterior usó runner 0.7.5, por lo que la comparación no es un benchmark controlado entre versiones. Los JSON adicionales incluyen evaluaciones a nivel de checkpoint, no todas medidas del runtime Flare. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria del modelo cargado: 58,56 GiB medidos en el host de exportación (frente a 57,81 GiB en el export C=8 histórico).
- Presupuesto de caché KV: 35,89 GiB asignados (36,64 GiB en el export C=8 histórico).
- Memoria total estimada en GPU: ~94,5 GiB combinando pesos y caché, lo que exige GPU de clase数据中心 (A100 80GB no basta en una sola unidad con esta configuración; se requiere H100 80GB o superior, o reparto multi-GPU). No se especifica el modelo de GPU usado en las mediciones.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en consumer GPU de 48 GB con esta configuración de caché; no hay datos de cuantización alternativa para reducir huella.
- Opciones de despliegue: runtime Flare (`flare run`), con verificación de pesos (`--verify-weights`), aprobación de clave (`--dangerously-approve-key`) y aceptación de publisher (`--dangerously-accept-publisher local-development`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan resultados de gates, no métricas de tokens por segundo.
- Núcleo: 59 grafos y 861 kernels en la versión C=32 (frente a 46 grafos y 770 kernels en C=8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lflare/NemoChonk-Nano-95B-A7B-Preview-FLARE-Abliterated | 95B totales / 7B activos (según nombre del base) | No disponible (caché KV de 5,8M tokens agregados) | mistral-5-ecosystem-open-weight-license | Paquete Flare, 0 descargas, 0 likes | Abliterado, C=32, MXFP4/MXFP8/CSF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Checkpoint oficial de Mistral | Modelo base sin abliterar; sin edición de rechazos |
| Referencia Qwen mencionada en la model card | No disponible | No disponible | No disponible | No disponible | Usada como referencia con runner 0.7.5; comparación no controlada |

## Limitaciones y advertencias

- Modelo abliterado deliberadamente: se aplicó una edición `hard_subspace` para reducir rechazos. La model card advierte explícitamente de leer la sección de seguridad antes de desplegarlo; no es apto para producción sin controles de contenido externos.
- Paquete de desarrollo local: el publisher es `local-development` y el runtime lo identifica como no oficial. Aprobar la clave de firma es una decisión de confianza; en modo offline la identidad queda sin verificar.
- No es un checkpoint de Transformers: `config.json` carece de `model_type`, `architectures` y `auto_map`; no se puede cargar con `from_pretrained` estándar.
- Límite de concurrencia fijo: el núcleo captura C=32 y Flare no permite solicitudes por encima del máximo capturado; un núcleo C=8 antiguo no puede servir C=32 con un flag mayor. La etiqueta C=8 fue eliminada y su commit es solo histórico, no un rollback soportado.
- Rutas relativas obligatorias: el `model.safetensors` primario referencia a los 45 companions; mover o renombrar ficheros rompe la carga.
- Licencia `mistral-5-ecosystem-open-weight-license` con restricciones no detalladas en la información disponible; verificar términos antes de uso comercial.
- Idiomas soportados no declarados; riesgo de comportamiento degradado fuera de los idiomas del modelo base.
- Sin datos de sesgos, tasas de alucinación ni benchmarks estándar publicados.
- Memoria muy elevada (~94,5 GiB con caché): inviable en GPU consumer y en A100 80GB de una sola unidad con esta configuración.
- Compatibilidad con drivers CUDA: la model card declara que no se reclama ninguna matriz de compatibilidad.
- Riesgo de alucinación y sesgos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/lflare/NemoChonk-Nano-95B-A7B-Preview-FLARE-Abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revisión fijada del base: `9cd610c3f4de49ebdaed5ca745acee74757713d6`
- Repositorio de la receta Mistral5 (rama `feat/nemochonk-csf`, commits `36be62bfaa` y `d7f5432ea9`): no se proporciona URL
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada
