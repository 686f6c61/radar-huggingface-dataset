# gatheluck/dinov3-7b-flowers102-probes

## Resumen

DINOv3 7B Flowers102 probes es un conjunto de sondas de clasificación (linear probes) entrenadas sobre el extractor de características congelado `facebook/dinov3-vit7b16-pretrain-lvd1689m`, el modelo de visión DINOv3 en su variante ViT de 7.000 millones de parámetros con parches de 16x16 píxeles. Lo publica el usuario `gatheluck` bajo el tag `vision-model-baselines`, lo que lo sitúa como un artefacto de referencia para evaluar la calidad de las representaciones del backbone DINOv3 en una tarea concreta de clasificación de imágenes, en este caso el dataset Flowers102 (102 clases de flores).

El repositorio no contiene un modelo generativo ni un clasificador entrenado de extremo a extremo: contiene sondas lineales (o cabezas ligeras) que se ajustan sobre las características extraídas por el ViT congelado. Su utilidad es metodológica: sirve para medir, de forma reproducible, cuánta información semántica linealmente separable aportan las representaciones de DINOv3 7B en una tarea de dominio específico. Es relevante para investigadores que comparan backbones de visión autosupervisados y necesitan líneas base estables.

El repo tiene 0 descargas y 0 likes en el momento de la consulta, tamaño de 0.0 GB (probablemente solo pesos de sondas o incluso únicamente metadatos), acceso restringido (gated) y licencia `dinov3`. La información pública disponible es muy escasa: no hay model card detallada, ni datos de entrenamiento de las sondas, ni resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de clasificación sobre backbone ViT (DINOv3 ViT-7B/16) congelado; el backbone usa atención global con RoPE y capas de parches 16x16 |
| Parametros totales | No disponible para las sondas; el backbone base DINOv3 ViT-7B/16 tiene aproximadamente 7.000 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada no disponible en la información proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (visión); no disponibles |
| Licencia | `dinov3` (licencia específica de DINOv3, distinta de Apache/MIT; consultar términos en el repositorio) |
| Formato de pesos | No disponible en la información proporcionada (repo de 0.0 GB) |

## Arquitectura y entrenamiento

El backbone subyacente es DINOv3 en configuración ViT-7B/16, un transformer de visión entrenado con objetivos autosupervisados (destilación de características tipo DINO más pérdidas de consistencia) sobre el dataset LVD-1689M según el sufijo del identificador del modelo base. DINOv3 introduce mejoras sobre DINOv2 orientadas a escalar el número de parámetros y a mantener la calidad de las representaciones densas (features por parche) además de las globales (CLS token), con normalización y estrategias de entrenamiento que permiten entrenar ViTs de miles de millones de parámetros de forma estable.

Las sondas de este repositorio se entrenan presumiblemente con el backbone congelado: se extraen características (CLS o pooled) de las imágenes de Flowers102 y se ajusta un clasificador lineal o una cabeza ligera sobre ellas. No se dispone en la información proporcionada del número de épocas, hiperparámetros, aumentos de datos ni del protocolo exacto de evaluación (split train/val/test de Flowers102). Tampoco se documenta si se usaron características globales o densas, ni si hubo fine-tuning parcial. No hay evidencia de RLHF, DPO ni entrenamiento instructivo, ya que no es un modelo generativo.

## Capacidades

- Extracción de características visuales de alta dimensionalidad mediante el backbone DINOv3 ViT-7B/16 (representaciones globales y densas por parche).
- Clasificación de imágenes de flores en 102 clases mediante las sondas incluidas (evaluación de linear probing).
- Evaluación de calidad de representaciones: sirve como línea base para comparar DINOv3 7B frente a otros backbones en tareas de clasificación fina.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No tiene modo thinking, audio ni vídeo documentado en la información disponible.

## Casos de uso

- Evaluación de backbones de visión: usar las sondas como referencia para medir cuánto aporta DINOv3 7B frente a variantes menores (ViT-S/B/L) en Flowers102, manteniendo el mismo protocolo de linear probing.
- Selección de extractor para pipelines de clasificación fina: si las sondas alcanzan buena precisión, justifica emplear DINOv3 7B como extractor congelado en dominios con pocas etiquetas (botánica, agricultura, catalogación de especies).
- Baseline reproducible en investigación: publicar comparativas de métodos de adaptación (linear probe, LoRA, fine-tuning completo) usando este repo como punto de partida congelado.
- Destilación de conocimiento: emplear las representaciones del ViT-7B y las predicciones de las sondas como profesor para entrenar modelos más pequeños desplegables en edge.
- Búsqueda y recuperación visual: reutilizar los embeddings del backbone para indexar imágenes de flores y hacer búsqueda por similitud, usando las sondas como verificador de etiqueta.
- Control de calidad en datasets: detectar imágenes mal etiquetadas en Flowers102 comparando la predicción de la sonda con la etiqueta original y revisando discrepancias.
- Prototipado académico: punto de partida para experimentos de clasificación de grano fino con backbone congelado y cabezas ligeras, sin necesidad de reentrenar el ViT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el backbone DINOv3 ViT-7B/16 en fp16: aproximadamente 14 GB solo para pesos, más activaciones; en la práctica se recomienda al menos 24-40 GB para inferencia por lotes con resolución moderada.
- En fp32: aproximadamente 28 GB solo para pesos, lo que exige GPUs de 40 GB o más (A100 40/80 GB, H100).
- GPU recomendadas: A100 80 GB o H100 para el backbone a resolución completa y lotes grandes; A100 40 GB o L40S para lotes pequeños; RTX 4090 (24 GB) solo con cuantización o resolución reducida y lotes de 1.
- Las sondas en sí son ligeras (milisegundos de cómputo) una vez extraídas las características; el coste real está en el forward del ViT.
- Despliegue: no hay información específica para este repo; para el backbone se puede usar PyTorch nativo, `transformers` (si soporta DINOv3) o `timm`; no se documenta soporte en vLLM, llama.cpp ni Ollama (no aplica a visión de este tamaño).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 7B Flowers102 probes (este repo) | ~7B (backbone) + sondas | Clasificación Flowers102 vía linear probe | No disponible | `dinov3` | Gated en HF |
| DINOv2 ViT-L/14 | ~300M | Backbone visión autosupervisado | Resolución variable | Apache 2.0 (DINOv2) | Abierto en HF |
| CLIP ViT-L/14 | ~428M | Visión-lenguaje, zero-shot | 224 px | MIT (OpenCLIP) | Abierto |
| SigLIP ViT-SO400M | ~400M | Visión-lenguaje, zero-shot | 384 px | Apache 2.0 | Abierto |

La comparación directa con estos modelos no es posible en términos de precisión en Flowers102 porque no se han publicado resultados en la información disponible para este repo. La diferencia principal es de escala (7B frente a 300-400M) y de propósito: este repo es una sonda de evaluación, no un modelo listo para producción.

## Limitaciones y advertencias

- El repositorio está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- La licencia `dinov3` no es Apache ni MIT; hay que revisar los términos exactos para uso comercial, ya que puede imponer restricciones adicionales.
- Tamaño del repo de 0.0 GB: es posible que solo contenga metadatos o pesos de sondas muy ligeros; verificar el contenido antes de asumir que incluye el backbone.
- No hay model card detallada ni resultados publicados: no se puede validar la precisión de las sondas sin ejecutarlas.
- Las sondas están entrenadas específicamente para Flowers102 (102 clases); no generalizan a otras tareas sin reentrenamiento.
- El backbone de 7B es costoso de ejecutar; el uso práctico en producción requiere GPUs de gama alta o destilación.
- Riesgo de sobreajuste en Flowers102 si el protocolo de linear probing no se documenta con claridad; sin esa información no se puede evaluar la robustez de los resultados.
- No es un modelo generativo ni de lenguaje: no admite prompts de texto, tool calling ni razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-flowers102-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- Repositorio DINOv3 (Meta): no disponible en la información proporcionada
- Paper DINOv3: no disponible en la información proporcionada
- Dataset Flowers102: no disponible en la información proporcionada
