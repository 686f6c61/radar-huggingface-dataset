# gatheluck/raev2-k7-sun397-probes

## Resumen

`gatheluck/raev2-k7-sun397-probes` es un conjunto de sondas de clasificación de imágenes (probes) publicadas por el usuario gatheluck sobre el modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m`, un ViT-L/16 de DINOv3 preentrenado por Meta. El sufijo "k7" indica que se trata de la variante con k=7 (siete sondas o cabezales), y "sun397" hace referencia al conjunto de datos SUN397, un benchmark estándar de clasificación de escenas con 397 categorías.

El repositorio no contiene un modelo generativo ni un modelo de lenguaje: es un artefacto de evaluación con cabezales de clasificación lineal o MLP entrenados sobre las representaciones congeladas de DINOv3 ViT-L/16 para medir la calidad de las features en la tarea SUN397. Su relevancia es metodológica: permite reproducir y comparar la capacidad de representación de DINOv3 en clasificación de escenas sin reentrenar el backbone.

El tamaño del repositorio es de 0,0 GB (prácticamente vacío en el momento de la consulta), el acceso está restringido (gated) y no cuenta con descargas ni likes. La información disponible es mínima y muchos campos técnicos no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT-L/16 (DINOv3) con cabezales de sonda para clasificacion; arquitectura exacta de las sondas no disponible |
| Parametros totales | No disponible (el backbone DINOv3 ViT-L/16 ronda los 300M, pero el repo no lo declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | dinov3 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | No disponible (repo de 0,0 GB) |

## Arquitectura y entrenamiento

El modelo base es `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer grande con parches de 16x16 de la familia DINOv3, preentrenado de forma auto-supervisada por Meta. DINOv3 se entrena con objetivos de destilación self-supervised sobre grandes volúmenes de imágenes y produce representaciones densas de alta calidad que se evalúan habitualmente con sondas lineales o MLP sobre las features congeladas.

Las "probes" de este repositorio son cabezales de clasificación entrenados sobre las representaciones del backbone para la tarea SUN397 (397 clases de escenas). No se dispone de información sobre el número de épocas, hiperparámetros, composición del dataset de entrenamiento de las sondas ni si se aplicó algún tipo de regularización o aumento de datos. El sufijo "k7" sugiere siete sondas o siete semillas, pero este detalle no está documentado en la información proporcionada.

## Capacidades

- Clasificación de imágenes de escenas en 397 categorías (SUN397).
- Extracción de representaciones congeladas mediante el backbone DINOv3 ViT-L/16.
- Evaluación de la calidad de features de DINOv3 en tareas de clasificación.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No incluye modo de razonamiento, visión generativa ni audio.

## Casos de uso

- Evaluación de representaciones: usar las sondas para medir la calidad de las features de DINOv3 ViT-L/16 en SUN397 y comparar con otras variantes del backbone sin reentrenar.
- Reproducción de benchmarks: replicar resultados publicados de DINOv3 en clasificación de escenas para validar pipelines de evaluación propios.
- Selección de backbone: comparar DINOv3 ViT-L/16 frente a otros modelos de visión en una tarea concreta antes de decidir qué encoder usar en producción.
- Clasificación de escenas en prototipos: emplear las sondas como cabezales listos para clasificar imágenes de escenas en 397 clases en un entorno de investigación.
- Estudio de transferencia lineal: analizar cómo varía el rendimiento de las sondas según la capa o la semilla utilizada (si "k7" implica múltiples sondas).
- Base para fine-tuning: partir de las representaciones de DINOv3 y reentrenar sondas propias sobre dominios específicos de escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el backbone DINOv3 ViT-L/16 requiere típicamente entre 2 y 4 GB en fp16 para una imagen, pero este dato no está confirmado en el repo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un ViT-L/16 suele caber en GPUs de consumo con 8-12 GB, pero no hay datos en la ficha.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-sun397-probes | No disponible | No aplica | Clasificacion SUN397 | dinov3 | Gated |
| facebook/dinov3-vitl16-pretrain-lvd1689m | No disponible | No aplica | Vision self-supervised | dinov3 | Publico |
| Otros probes SUN397 sobre DINOv2 | No disponible | No aplica | Clasificacion SUN397 | variable | variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio está vacío (0,0 GB) en el momento de la consulta, por lo que los pesos pueden no estar disponibles.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia "dinov3" etiquetada como "other": es necesario revisar los términos de DINOv3 antes de cualquier uso comercial.
- No es un modelo de lenguaje: no debe usarse para generación de texto, agentes ni razonamiento.
- No hay información sobre sesgos, alucinación (no aplica en clasificación) ni limitaciones de idioma.
- El significado exacto de "k7" no está documentado; podría referirse a número de sondas, semillas o capas, pero no se confirma.
- No se han publicado métricas de rendimiento, por lo que no se puede evaluar su calidad sin ejecutarlo.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-sun397-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
