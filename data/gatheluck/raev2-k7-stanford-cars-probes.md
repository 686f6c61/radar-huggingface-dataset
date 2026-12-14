# gatheluck/raev2-k7-stanford-cars-probes

## Resumen

`gatheluck/raev2-k7-stanford-cars-probes` es un modelo de visión por computador publicado por el usuario gatheluck en Hugging Face, orientado a clasificación de imágenes y etiquetado como `vision-model-baselines`. Se trata de un ajuste fino (finetune) del modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de DINOv3 con parche de 16 y tamaño "large", preentrenado por Meta con el dataset LVD-1689M.

El modelo está especializado en el conjunto de datos Stanford Cars, un benchmark clásico de clasificación de modelos de coches con 196 clases. Por su nombre (`raev2-k7-stanford-cars-probes`) y sus etiquetas, parece formar parte de una familia de probes o variantes experimentales (k7) sobre el backbone DINOv3, pensadas como línea base para evaluar representaciones visuales en tareas de clasificación fina.

Su relevancia es limitada y muy específica: no es un modelo generativo ni multimodal de propósito general, sino un clasificador de imágenes restringido al dominio de vehículos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, ocupa 0.0 GB y está sujeto a acceso restringido (gated), lo que indica que requiere aceptar condiciones en Hugging Face antes de su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) basado en DINOv3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | dinov3 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo se construye sobre `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de la familia DINOv3 con tamaño de parche 16 y variante "large". DINOv3 es un método de aprendizaje autosupervisado desarrollado por Meta que produce representaciones visuales densas de alta calidad, útiles como backbone para tareas downstream como clasificación, segmentación y detección.

El ajuste fino se realiza sobre el dataset Stanford Cars, que contiene imágenes de vehículos etiquetadas en 196 clases. El sufijo `probes` sugiere que el modelo puede haberse entrenado como una sonda lineal o cabeza de clasificación sobre las representaciones congeladas o parcialmente ajustadas del backbone. No se dispone de información sobre el número de épocas, hiperparámetros, composición exacta del dataset de entrenamiento ni si hubo aumento de datos. Tampoco se documenta el uso de técnicas como RLHF o DPO, que no aplican a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes de vehículos en las 196 clases de Stanford Cars.
- Extracción de representaciones visuales densas heredadas del backbone DINOv3.
- Ajuste fino sobre un dominio específico (coches), lo que limita su generalización fuera de ese dominio.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de visión-lenguaje.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación automática de modelos de coche en catálogos de concesionarios: el modelo puede etiquetar imágenes de vehículos en las 196 clases de Stanford Cars, útil para inventarios fotográficos.
- Línea base de evaluación de representaciones DINOv3: investigadores pueden usar este probe para medir la calidad de las features de `dinov3-vitl16` en una tarea de clasificación fina y comparar con otros backbones.
- Filtrado y organización de datasets de imágenes de vehículos: clasificar automáticamente imágenes recolectadas de la web en categorías de modelo para curar datasets.
- Investigación en visión por computador: servir como punto de partida para experimentos de transferencia de aprendizaje en dominios de grano fino.
- Sistemas de recomendación visual de vehículos: integrar la clasificación como paso previo para sugerir modelos similares a partir de una foto.
- Detección de modelos en flotas o aparcamientos: clasificar imágenes de vehículos captadas por cámaras para inventariar la composición de una flota.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un ViT-L/16, se estima que la inferencia en precisión completa requiere del orden de varios GB de VRAM, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. Por el tamaño del backbone (ViT-L), se espera que funcione en GPUs consumer de gama alta como RTX 3090 o RTX 4090, así como en A100 o H100 para lotes grandes.
- Cabe en consumer GPU: probablemente sí en GPUs con 16 GB o más, aunque no se confirma en la información disponible.
- Opciones de despliegue: no disponible. Al ser un modelo de visión basado en transformers, podría servirse con frameworks estándar de Hugging Face, pero no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-stanford-cars-probes | no disponible (ViT-L/16) | no aplica | no disponible | dinov3 | Gated en HF |
| facebook/dinov3-vitl16-pretrain-lvd1689m | no disponible (ViT-L/16) | no aplica | no disponible | dinov3 | Público en HF |
| Otros clasificadores Stanford Cars basados en ViT | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. El modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m` es el comparable más directo, ya que este repositorio es un finetune suyo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse sobre Stanford Cars, hereda los sesgos del dataset (posibles sesgos de ángulo, iluminación y distribución de clases).
- Riesgo de alucinación: no aplica en sentido generativo, pero puede producir clasificaciones erróneas fuera del dominio de vehículos.
- Limitaciones de contexto o idioma: no aplica, es un modelo de visión sin capacidades lingüísticas.
- Restricciones de licencia: la licencia es `dinov3` (etiquetada como `other` en Hugging Face); es necesario revisar los términos de la licencia DINOv3 antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face para descargar el modelo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- Tamaño del repo de 0.0 GB: no se han publicado pesos o estos son mínimos, lo que puede indicar que el modelo no está realmente disponible o que solo contiene metadatos.
- Uso en producción: no recomendado sin validación adicional, dado el carácter experimental (`probes`) y la falta de documentación.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-stanford-cars-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Stanford Cars (referencia del dataset): no disponible en la información proporcionada
- Paper de DINOv3: no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
