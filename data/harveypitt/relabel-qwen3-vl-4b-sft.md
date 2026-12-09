# harveypitt/relabel-qwen3-vl-4b-sft

## Resumen

Relabel Qwen3-VL-4B-SFT es un ajuste fino supervisado (SFT) del modelo vision-language Qwen3-VL-4B-Instruct de Alibaba, desarrollado por harveypitt bajo la marca Alive Intelligence (relabel.dev) para la competición White Circle Halo (`ft-hf`, pista de comparación a escala 4B). El modelo está especializado en detección y etiquetado de objetos en imágenes de videovigilancia (CCTV), una tarea en la que el modelo base rinde de forma notablemente inferior. El checkpoint se denomina internamente "Stage 3b Exhaustive CCTV SFT".

El problema que resuelve es concreto: convertir un VLM generalista de 4B parámetros en un detector/etiquetador de objetos para cámaras de seguridad, reduciendo falsos positivos y mejorando la precisión y el recall respecto tanto al modelo base como a un detector especializado (RT-DETR). Según la model card, el ajuste eleva el F1 de 54,9% (base) a 67,9% y reduce los falsos positivos por fotograma de 5,94 a 4,18 en un conjunto de test con 6 cámaras no vistas.

El modelo tiene 4.437.815.808 parámetros (aproximadamente 4,44B) en formato safetensors, con un repositorio de 8,9 GB, licencia Apache 2.0 y arquitectura Qwen3-VL. Es relevante ahora porque demuestra que un VLM de escala 4B, mediante SFT dirigido, puede competir con detectores especializados en dominios verticales concretos, manteniendo la flexibilidad de un modelo generativo multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-language) |
| Parametros totales | 4.437.815.808 (~4,44B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones habituales como GGUF/AWQ, no confirmadas para este checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL del modelo base Qwen3-VL-4B-Instruct: un transformer multimodal con un codificador visual y un decodificador de lenguaje, diseñado para entrada conjunta de imagen y texto. El checkpoint es el resultado de un ajuste fino supervisado (SFT) sobre dicho modelo base, orientado a la tarea de etiquetado de objetos en imágenes CCTV. La model card lo describe como "Stage 3b Exhaustive CCTV SFT", lo que sugiere un pipeline de entrenamiento por etapas con una fase final de SFT exhaustivo sobre datos de vigilancia.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá del propio ajuste supervisado. La evaluación se realizó con un post-procesado de umbral de confianza 0,45 y NMS a 0,70 sobre 116 fotogramas de 6 cámaras no vistas (conjunto `TEST_116`).

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes.
- Detección y etiquetado de objetos en imágenes de videovigilancia (CCTV), tarea principal del ajuste.
- Comprensión de escenas visuales y descripción de contenido de imágenes.
- Capacidades de visión heredadas del modelo base Qwen3-VL-4B-Instruct.
- Soporte de tool calling / function calling: no confirmado para este checkpoint (heredado potencialmente del base, no verificado).
- Soporte de agentes y razonamiento multi-paso: no confirmado para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso

- Etiquetado automático de datasets de videovigilancia: el modelo puede generar anotaciones de objetos (bounding boxes/etiquetas) sobre fotogramas CCTV para construir o ampliar datasets de entrenamiento de detectores, reduciendo el esfuerzo de anotación manual.
- Detección de objetos en producción con cámaras no vistas: el modelo muestra generalización a 6 cámaras no vistas en el conjunto de test, lo que lo hace adecuado para despliegues en entornos con diversidad de puntos de captura.
- Filtrado y triaje de falsas alarmas: con 4,18 falsos positivos por fotograma y 0 falsos positivos empíricos en el test, puede emplearse como capa de verificación sobre las alertas de un detector clásico para reducir ruido operativo.
- Auditoría de sistemas de detección existentes: al superar a RT-DETR en F1 (67,9% frente a 63,4%) en el conjunto de test, sirve como referencia o componente de validación cruzada en pipelines de visión.
- Análisis de escenas de seguridad con descripción en lenguaje natural: al ser un VLM generativo, puede complementar la detección con descripciones textuales de lo observado en el fotograma, útil para informes automatizados.
- Prototipado rápido en entornos con recursos limitados: con ~4,4B parámetros y licencia Apache 2.0, puede desplegarse en infraestructura moderada para pruebas de concepto de analítica de vídeo.

## Benchmarks y rendimiento

Resultados en el conjunto held-out `TEST_116` (116 fotogramas, 6 cámaras no vistas), con post-procesado `conf>=0.45 + NMS@0.70`:

| Modelo | F1 | Precision | Recall | mAP50 | FP/fr | EmpFP |
|---|---:|---:|---:|---:|---:|---:|
| Raw RT-DETR @ 0.45 + NMS@0.70 | 63,4% | 53,7% | 77,4% | 63,2% | 8,22 | 4 |
| Base Qwen3-VL-4B-Instruct | 54,9% | 53,8% | 56,1% | 47,3% | 5,94 | 0 |
| Qwen3-VL-4B Stage 3b HL SFT (este checkpoint) | 67,9% | 67,0% | 68,9% | 61,3% | 4,18 | 0 |

El checkpoint ajustado supera al modelo base en todas las métricas principales y supera a RT-DETR en F1 y precisión, aunque queda por debajo de RT-DETR en recall (68,9% frente a 77,4%) y mAP50 (61,3% frente a 63,2%). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~4,44B parámetros, en FP16 se requieren aproximadamente 8,9 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 4,5-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones, no confirmadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 con throughput alto; RTX 4090 (24 GB) para FP16 sin problema; RTX 3090/4080 (16-24 GB) también viables.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 3090 y tarjetas con 12 GB o más en cuantización, aunque no se confirma soporte de cuantización para este checkpoint.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones compatibles; al ser un VLM, requiere soporte de entrada multimodal en el servidor de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (TEST_116) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Relabel Qwen3-VL-4B-SFT | ~4,44B | no disponible | 67,9% | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | ~4B | no disponible | 54,9% | Apache 2.0 | Hugging Face |
| RT-DETR (detector especializado) | no disponible | no aplica | 63,4% | no disponible | no disponible |

La comparativa se limita a los modelos evaluados en la model card. No se dispone de datos de otros VLM de escala similar (por ejemplo, variantes de 4B de otras familias) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en etiquetado CCTV; su rendimiento en otras tareas visuales o de lenguaje puede haberse degradado respecto al modelo base por el ajuste SFT.
- Riesgo de alucinación inherente a los modelos generativos: puede generar etiquetas o descripciones no presentes en la imagen, especialmente fuera del dominio de vigilancia.
- El recall (68,9%) es inferior al de RT-DETR (77,4%), por lo que puede omitir objetos que un detector especializado sí detecta.
- Los resultados se basan en un único conjunto de test (116 fotogramas, 6 cámaras); la generalización a otros entornos, condiciones de iluminación o tipos de cámara no está verificada.
- No se especifican sesgos conocidos, idiomas soportados ni limitaciones de contexto en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3-VL-4B-Instruct y de los datos de entrenamiento (no detallados).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente y poco validado por la comunidad.
- No se confirma soporte de tool calling, agentes ni cuantización para este checkpoint concreto.

## Enlaces

- Hugging Face: https://huggingface.co/harveypitt/relabel-qwen3-vl-4b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Relabel / Alive Intelligence: https://relabel.dev
- Repositorio de reproducción (harness): no disponible como URL directa; la model card referencia `make -C relabel-harness train MODEL=qwen4b` y `make -C relabel-harness evals`
