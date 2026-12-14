# gatheluck/dinov3-7b-cifar100-probes

## Resumen

DINOv3-7B CIFAR-100 probes es un conjunto de clasificadores lineales (probes) entrenados sobre las representaciones congeladas del modelo de vision auto-supervisado facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer de aproximadamente 7 mil millones de parametros. Lo publica el usuario gatheluck bajo el tag "vision-model-baselines", con el objetivo de servir como referencia reproducible para la evaluacion de caracteristicas visuales en tareas de clasificacion de imagenes sobre el dataset CIFAR-100.

No se trata de un modelo generativo ni de un modelo entrenado de forma end-to-end para clasificacion: son cabezas lineales que se ajustan sobre los embeddings de DINOv3 mientras el backbone permanece congelado. Esto los convierte en una herramienta de evaluacion de la calidad de las representaciones del backbone, no en un modelo para despliegue en produccion como clasificador general.

El interes actual reside en que DINOv3 es una de las familias de modelos de vision auto-supervisados mas grandes publicadas, y disponer de baselines de probing lineales sobre CIFAR-100 permite comparar de forma estandarizada la calidad de sus features frente a otros backbones. El repositorio tiene un tamano de 0.0 GB y cero descargas en el momento de la consulta, y el acceso esta restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) como backbone DINOv3 + cabezas lineales de clasificacion (probes) |
| Parametros totales | Aproximadamente 7B en el backbone DINOv3 ViT-7B/16 (los probes lineales anaden una capa de salida sobre el embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrada no especificada en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 (etiquetada como "other" en Hugging Face; acceso gated) |
| Formato de pesos | No disponible en la informacion proporcionada |

## Arquitectura y entrenamiento

El backbone es facebook/dinov3-vit7b16-pretrain-lvd1689m, un Vision Transformer con patch size 16 y aproximadamente 7 mil millones de parametros, preentrenado de forma auto-supervisada por Meta AI sobre el dataset LVD-1689M. DINOv3 emplea tecnicas de auto-destilacion con un teacher EMA, perdidas de coherencia entre vistas y regularizacion tipo Gram anchoring, orientadas a producir representaciones densas de alta calidad sin necesidad de etiquetas.

Los artefactos de este repositorio son probes lineales: clasificadores entrenados sobre los embeddings extraidos del backbone congelado para las 100 clases de CIFAR-100. No hay evidencia en la informacion proporcionada de fine-tuning del backbone, de RLHF ni de entrenamiento adicional del transformer. La innovacion relevante es, por tanto, la del backbone subyacente (features auto-supervisados a gran escala) y el uso de probing lineal como protocolo de evaluacion estandarizado.

## Capacidades

- Extraccion de caracteristicas visuales mediante el backbone DINOv3 ViT-7B/16.
- Clasificacion de imagenes en las 100 clases de CIFAR-100 mediante probes lineales.
- Evaluacion de la calidad de representaciones (linear probing) como baseline reproducible.
- No dispone de generacion de texto, codigo, matematicas ni razonamiento simbolico.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo puramente visual).
- No incluye modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Evaluacion de backbones de vision: usar los probes como referencia para medir la calidad de las features de DINOv3 ViT-7B/16 frente a otros backbones sobre CIFAR-100, con un protocolo de linear probing comun.
- Investigacion en aprendizaje auto-supervisado: comparar la separabilidad lineal de las representaciones de DINOv3 en un dataset de baja resolucion y 100 clases, aislando el efecto del preentrenamiento.
- Reproducibilidad de baselines: incorporar los probes a un pipeline de evaluacion interno que verifique que las features extraidas coinciden con las esperadas tras cambios de version o de framework.
- Seleccion de backbone para clasificacion: estimar, antes de invertir en fine-tuning completo, si las features congeladas de DINOv3 son suficientemente discriminativas para una tarea de 100 clases.
- Docencia y formacion: ilustrar el paradigma de linear probing sobre modelos fundacionales de vision con un ejemplo concreto y acotado (CIFAR-100).
- Analisis de transferibilidad: estudiar como se transfieren features preentrenados en un dataset web a gran escala (LVD-1689M) hacia imagenes de 32x32 de CIFAR-100, un dominio con fuerte cambio de distribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ViT-7B/16 en precision completa (fp32) requiere del orden de 28 GB solo para pesos, mas activaciones; en bf16/fp16 se reduce a aproximadamente 14 GB para pesos, con overhead adicional por activaciones. Los probes lineales en si ocupan unos pocos megabytes.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o GPUs con al menos 24 GB para inferencia en bf16 con batch pequeno; para extraccion de features a gran escala se recomienda A100/H100.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en bf16 y batch reducido; en 16 GB puede requerir offloading o cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: no se especifican en la informacion; al ser un modelo de vision basado en transformers, seria compatible con frameworks de inferencia estandar (PyTorch, ONNX, TensorRT), aunque no hay confirmacion en la ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-cifar100-probes | ~7B (backbone) + probe lineal | No disponible | Clasificacion CIFAR-100 por probing | DINOv3 (gated) | Hugging Face, acceso restringido |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | ~7B | No disponible | Backbone visual auto-supervisado | DINOv3 | Hugging Face |
| CLIP ViT-L/14 | ~0.3B | 224 px | Vision-lenguaje (zero-shot) | MIT (segun version) | Abierto |
| SigLIP ViT-SO400M | ~0.4B | 384 px | Vision-lenguaje (zero-shot) | Apache 2.0 (segun version) | Abierto |

La comparacion directa con CLIP o SigLIP no es equivalente: aquellos son modelos vision-lenguaje entrenados con supervision de pares imagen-texto, mientras que DINOv3 es puramente visual y auto-supervisado. La comparativa mas justa seria frente a otros backbones DINOv2/DINOv3 de menor tamano, para los que no se dispone de datos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un backbone preentrenado sobre un corpus web a gran escala (LVD-1689M), puede heredar sesgos de representacion del dataset; no se documentan analisis especificos en la informacion disponible.
- Riesgo de alucinacion: no aplica en sentido generativo, pero los probes pueden producir clasificaciones erroneas con alta confianza en imagenes fuera de la distribucion de CIFAR-100.
- Limitaciones de contexto o idioma: es un modelo exclusivamente visual; no procesa texto ni tiene capacidades multilingues. La resolucion de entrada y el regimen de evaluacion no estan especificados.
- Restricciones de licencia: la licencia DINOv3 (etiquetada como "other") y el acceso gated implican condiciones de uso que deben revisarse antes de cualquier uso comercial; no se garantiza permiso de redistribucion.
- Caveat para produccion: los probes estan entrenados especificamente para CIFAR-100 y no deben usarse como clasificador general; su valor es como baseline de evaluacion, no como componente de un sistema en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha, lo que sugiere que es un artefacto reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-cifar100-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
