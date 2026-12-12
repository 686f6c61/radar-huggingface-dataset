# DaoCloud/GLM-5.3-Flash-W4A4-Ascend-Exp

## Resumen

DaoCloud/GLM-5.3-Flash-W4A4-Ascend-Exp es un checkpoint experimental del modelo GLM-5.3-Flash (desarrollado por zai-org) cuantizado por DaoCloud para su despliegue eficiente sobre hardware Ascend de Huawei. El modelo base es multimodal (image-text-to-text) y este checkpoint aplica cuantización W4A4 MXFP4 sobre los expertos enrutados y W8A8 MXFP8 sobre el experto compartido, las proyecciones MLP densas y las proyecciones de atención dispersa, manteniendo el encoder de visión y el camino de estado KDA en BF16.

La relevancia de este checkpoint radica en que permite ejecutar un modelo de gran tamano sobre aceleradores Ascend (concretamente Atlas 950DT) usando vLLM-Ascend, con soporte de paralelismo de expertos y decodificación multi-token (MTP). El autor reporta una degradación muy contenida en GPQA Diamond respecto a una cuantización W8A8 de referencia: con caché KV en FP4 la diferencia es de solo 0,25 puntos porcentuales, lo que sugiere que la cuantización agresiva de los expertos enrutados es viable en producción sobre esta plataforma.

El checkpoint es de caracter experimental y esta pensado para servir con vLLM-Ascend en cuatro dispositivos Atlas 950DT con TP1/DEP4. Conserva la licencia MIT del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con expertos enrutados (MoE) y atención dispersa con indexador KPool; camino de estado KDA; capa MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona un limite de razonamiento de 65.536 tokens en la evaluación) |
| Tipos de cuantizacion | W4A4 MXFP4 (expertos enrutados, incluida la capa MTP), W8A8 MXFP8 (experto compartido, MLP densa, proyecciones de atención dispersa), BF16 (pesos del indexador KPool, encoder de visión y camino de estado KDA) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); el procesador de imagen `image_processing_glm5_next.py` conserva licencia Apache 2.0 |
| Formato de pesos | safetensors (49 shards, 184,83 GB / 172,14 GiB); 37.152 pesos W4A4 de expertos enrutados |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer multimodal con mezcla de expertos (MoE) que incorpora atención dispersa con un indexador KPool, un camino de estado KDA y una capa de predicción multi-token (MTP). Este checkpoint no ha sido reentrenado: es una cuantización post-entrenamiento del checkpoint BF16 `zai-org/GLM-5.3-Flash-BF16`. La cuantización se realizó con msModelSlim 26.1.0 y el autor verifica que los 120 shards de origen coinciden con los checksums SHA-256 de la revisión de Hugging Face enlazada.

La receta de cuantización es mixta: los expertos enrutados (incluida la capa MTP) se cuantizan a W4A4 MXFP4, mientras que el experto compartido, la MLP densa y las proyecciones de atención dispersa pasan a W8A8 MXFP8. El encoder de visión, el indexador KPool y el camino de estado KDA permanecen en BF16. El export incluye metadatos QuaRot que permiten tamaños de tensor-parallel de hasta 4. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento extenso (se observan razonamientos que alcanzan el límite de 65.536 tokens en la evaluación).
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo un encoder de visión en BF16.
- Razonamiento científico y de dominio experto, evaluado en GPQA Diamond.
- Decodificación multi-token (MTP3 en la configuración de evaluación), que acelera la generación.
- Soporte de paralelismo de expertos (expert parallel) y tensor parallel hasta 4.
- Soporte de caché KV en FP8 y en FP4 (este último requiere una build de vLLM-Ascend con soporte FP4 KV).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento científico asistido: el modelo muestra un rendimiento alto en GPQA Diamond (en torno al 90% avg@4 con cuantización W4A4), por lo que es adecuado para responder preguntas de nivel experto en física, química y biología, con cadenas de razonamiento largas.
- Despliegue sobre infraestructura Ascend: organizaciones con clústeres Atlas 950DT pueden servir el modelo con vLLM-Ascend usando TP1/DEP4, aprovechando la cuantización W4A4 para reducir el uso de memoria de los expertos enrutados.
- Análisis de documentos con imagen y texto: al ser multimodal, puede procesar capturas, diagramas o figuras junto con texto para tareas de extracción y respuesta sobre documentos técnicos.
- Evaluación de cuantizaciones en producción: sirve como referencia para medir la degradación de precisión de W4A4 frente a W8A8 con distintos formatos de caché KV (FP8 y FP4) antes de adoptar una receta en un pipeline real.
- Razonamiento con contexto largo: el límite de 65.536 tokens observado en la evaluación permite tareas de análisis de documentos extensos o conversaciones multi-turno largas, siempre que se confirme la ventana de contexto efectiva del modelo base.
- Investigación en eficiencia de inferencia: útil para estudiar el impacto de MXFP4 en expertos enrutados, el uso de QuaRot para tensor parallel y la interacción entre cuantización de pesos y formato de caché KV.

## Benchmarks y rendimiento

Los datos disponibles corresponden a GPQA Diamond (198 preguntas, cuatro semillas 1024–1027, 792 respuestas por configuración, avg@4). La comparación es frente a una cuantización W8A8 de referencia (Eco-Tech W8A8). El autor advierte que las recetas de cuantización difieren, por lo que las diferencias no se pueden atribuir únicamente a la precisión de los expertos enrutados.

| Caché KV MLA dispersa | W8A8 avg@4 | W4A4 avg@4 | W4A4 − W8A8 (pp) | IC bootstrap 95% pareado (pp) |
|---|---:|---:|---:|---|
| FP8 | 722/792 (91,16%) | 707/792 (89,27%) | −1,89 | [−3,66, −0,38] |
| FP4 | 716/792 (90,40%) | 714/792 (90,15%) | −0,25 | [−1,64, +1,01] |

Muestreo con temperatura 1,0 y top-p 0,95, respuesta final restringida a A/B/C/D. Con KV en FP8 y FP4 respectivamente, W4A4 alcanzó el límite de razonamiento de 65.536 tokens en 101 y 112 muestras; W8A8 lo alcanzó en 51 y 45. Todas las ejecuciones usaron TP1/DEP8 en Atlas 950DT con MTP3 y caché de índice FP8. En una prueba visual separada (smoke check), el checkpoint W4A4 superó los tres casos con ambos formatos de KV.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 184,83 GB (172,14 GiB) en 49 shards; el checkpoint completo del repo es de 95,6 GB según Hugging Face, aunque el export de pesos reportado por el autor es mayor. Se requiere memoria adicional para caché KV y activaciones.
- GPU/aceleradores recomendados: Atlas 950DT (Huawei Ascend). La configuración de ejemplo usa cuatro dispositivos con TP1/DEP4.
- ¿Cabe en GPU consumer? No disponible; el checkpoint esta diseñado para aceleradores Ascend, no para GPU NVIDIA de consumo.
- Opciones de despliegue: vLLM con vLLM-Ascend (`--quantization ascend`), `--trust-remote-code`, `--data-parallel-size 4`, `--enable-expert-parallel`, `--kv-cache-dtype fp8` o `fp4`. Requiere variables de entorno `VLLM_USE_V2_MODEL_RUNNER=1`, `HCCL_OP_EXPANSION_MODE=AIV` y `HCCL_BUFFSIZE=1024`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GPQA (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaoCloud/GLM-5.3-Flash-W4A4-Ascend-Exp | no disponible | no disponible | 89,27% (KV FP8) / 90,15% (KV FP4) avg@4 | MIT | Hugging Face |
| Eco-Tech/GLM-5.3-Flash-w8a8-mxfp8 | no disponible | no disponible | 91,16% (KV FP8) / 90,40% (KV FP4) avg@4 | no disponible | ModelScope |
| zai-org/GLM-5.3-Flash-BF16 (base) | no disponible | no disponible | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor lo etiqueta como experimental; no se recomienda para producción sin validación previa.
- Degradación de precisión: con caché KV en FP8 la caída frente a W8A8 es de 1,89 pp (IC 95% que no incluye cero), por lo que la pérdida es estadísticamente significativa en esa configuración.
- Mayor tendencia a agotar el límite de razonamiento: W4A4 alcanzó los 65.536 tokens en 101 y 112 muestras (KV FP8 y FP4), frente a 51 y 45 de W8A8, lo que puede incrementar coste y latencia.
- Atribución de diferencias: las recetas de cuantización difieren entre checkpoints, por lo que las diferencias de precisión no se pueden atribuir solo a la precisión de los expertos enrutados.
- Dependencia de hardware específico: requiere Atlas 950DT y una build de vLLM-Ascend; el soporte de KV FP4 exige una build con el PR correspondiente.
- Compatibilidad limitada: tensor parallel soportado hasta 4 según los metadatos QuaRot.
- Idiomas y sesgos: no se documentan idiomas soportados ni sesgos conocidos en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Licencia: los pesos conservan MIT; el procesador de imagen incluido conserva Apache 2.0 y su aviso de copyright, que debe mantenerse.

## Enlaces

- Hugging Face: https://huggingface.co/DaoCloud/GLM-5.3-Flash-W4A4-Ascend-Exp
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Revisión del checkpoint BF16: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16/tree/f9fed3bbc82291073373d67452e9f25317ef7577
- Cuantización W8A8 de referencia: https://www.modelscope.cn/models/Eco-Tech/GLM-5.3-Flash-w8a8-mxfp8
- PR de soporte FP4 KV en vLLM-Ascend: https://github.com/vllm-project/vllm-ascend/pull/23767
- PR de caché de índice FP8: https://github.com/vllm-project/vllm-ascend/pull/18447
- Licencia de pesos: LICENSE
- Licencia del procesador de imagen: LICENSE-APACHE-2.0
