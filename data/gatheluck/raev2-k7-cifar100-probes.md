# gatheluck/raev2-k7-cifar100-probes

## Resumen

`gatheluck/raev2-k7-cifar100-probes` es un conjunto de sondas de clasificación (probes) entrenadas sobre representaciones congeladas del modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer grande (ViT-L/16) de la familia DINOv3. El autor del repositorio es el usuario `gatheluck` y el artefacto se enmarca en la línea de trabajo "vision-model-baselines", orientada a establecer referencias reproducibles de clasificación de imágenes sobre CIFAR-100. No se trata de un modelo generativo ni de un modelo de lenguaje: es un cabezal lineal (o conjunto de cabezales) que evalúa la calidad de las representaciones del backbone DINOv3 sin reentrenarlo.

El nombre "raev2-k7" sugiere una variante de evaluación concreto (posiblemente una versión de un método tipo RAE y una configuración k=7), aunque la información pública disponible no detalla su significado exacto. El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y está sujeto a acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es acotada y de carácter metodológico: sirve como referencia de baseline para comparar la calidad de embeddings de DINOv3 en CIFAR-100 frente a otras configuraciones, y no está pensado como modelo de producción para tareas generales de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de clasificación sobre backbone Vision Transformer (DINOv3 ViT-L/16); arquitectura exacta de las sondas no disponible |
| Parametros totales | No disponible (el backbone DINOv3 ViT-L/16 es grande; el tamaño de las sondas no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de imágenes, sin componente lingüístico) |
| Licencia | dinov3 (etiquetada como "other"; requiere aceptar condiciones) |
| Formato de pesos | No disponible |
| Modelo base | facebook/dinov3-vitl16-pretrain-lvd1689m |
| Pipeline | image-classification |
| Dataset de evaluación | CIFAR-100 |
| Acceso | Restringido (gated) |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El artefacto se construye sobre `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de escala L con parches de 16x16 preentrenado por Meta con el método DINOv3 sobre el corpus LVD-1689M. DINOv3 es un método de aprendizaje autosupervisado que produce representaciones densas de alta calidad sin necesidad de etiquetas, y se usa habitualmente como extractor de características congelado. Sobre esas representaciones, este repositorio entrena sondas de clasificación para CIFAR-100, siguiendo la práctica estándar de evaluación lineal o de sondas ligeras para medir la calidad de los embeddings.

No se dispone de información sobre el número de tokens de entrenamiento de las sondas, la composición del dataset más allá de CIFAR-100, ni si se aplicaron técnicas de aumento de datos, regularización o ajuste fino parcial. Tampoco se documenta si el backbone se mantuvo totalmente congelado o si se descongelaron capas. La etiqueta `base_model:finetune` indica que el modelo base aparece como fine-tune, pero no se especifica el alcance del ajuste. No hay información sobre RLHF, DPO ni innovaciones de decodificación, ya que no es un modelo generativo.

## Capacidades

- Clasificación de imágenes en las 100 clases de CIFAR-100 mediante sondas entrenadas sobre embeddings de DINOv3.
- Extracción de representaciones visuales a través del backbone DINOv3 ViT-L/16 subyacente.
- Evaluación de la calidad de embeddings congelados como baseline metodológico.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa lenguaje).
- Sin modo de razonamiento (thinking), visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Baseline de evaluación de representaciones: usar las sondas para medir la precisión de clasificación de DINOv3 ViT-L/16 en CIFAR-100 y compararla con otras variantes del backbone o con otros métodos autosupervisados.
- Reproducibilidad de experimentos: servir como referencia fija en estudios que comparan estrategias de probing (lineal, MLP, atención) sobre el mismo backbone.
- Selección de backbone para visión: emplear los resultados de las sondas como indicador de la calidad de las características de DINOv3 antes de invertir en ajuste fino completo para una tarea downstream.
- Docencia e investigación en aprendizaje autosupervisado: ilustrar cómo se evalúan embeddings congelados sin reentrenar el modelo base.
- Prototipado rápido de clasificación de imágenes de bajo coste: si el dominio se aproxima a CIFAR-100, las sondas pueden dar una primera señal antes de entrenar un clasificador específico.
- Auditoría de sesgos visuales: analizar el comportamiento del clasificador por clase en CIFAR-100 para detectar desequilibrios en las representaciones del backbone.
- Comparación entre checkpoints de DINOv3: usar el mismo protocolo de sondas para decidir qué checkpoint conservar en un pipeline de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el backbone DINOv3 ViT-L/16 requiere varios GB de VRAM en FP16 (orden de magnitud de 1-2 GB solo para pesos del ViT-L, más activaciones), pero el tamaño real de las sondas no se especifica.
- GPU recomendadas: no disponible. Para el backbone subyacente, una GPU con al menos 8-16 GB de VRAM es razonable en FP16; para entrenamiento de sondas sobre características congeladas, una GPU consumer moderna puede ser suficiente.
- Cabe en GPU consumer: probablemente sí para inferencia del backbone en cuantización o FP16 en GPUs de 8 GB o más, pero no confirmado por el autor.
- Opciones de despliegue: no disponible. Al ser un artefacto de clasificación con acceso restringido, se desplegaría mediante la librería `transformers` o `timm` si los pesos son compatibles, pero no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-cifar100-probes | No disponible (sondas sobre ViT-L/16) | No aplica | Clasificación CIFAR-100 | dinov3 (other) | Gated, 0 descargas |
| facebook/dinov3-vitl16-pretrain-lvd1689m | ViT-L/16 (aprox. 300M) | No aplica | Backbone visual autosupervisado | DINOv3 | Público en HF |
| Sondas lineales estándar sobre DINOv2/DINOv3 | Depende del cabezal | No aplica | Clasificación de imágenes | Variable | Repositorios de investigación |
| CLIP ViT-L/14 | Aprox. 428M | 77 tokens de texto | Visión-lenguaje | MIT/Apache según variante | Público |

La comparación directa es limitada porque este repositorio no es un modelo independiente sino un conjunto de sondas sobre un backbone concreto. No se dispone de métricas propias para comparar rendimiento con las alternativas listadas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Licencia "dinov3" etiquetada como "other": es imprescindible revisar los términos del modelo base DINOv3 antes de cualquier uso comercial.
- Ámbito muy estrecho: solo clasifica las 100 clases de CIFAR-100; no generaliza a otras tareas sin reentrenar las sondas.
- Sin documentación: no hay model card detallada, ni métricas, ni instrucciones de uso; el riesgo de malinterpretar el artefacto es alto.
- Cero adopción: 0 descargas y 0 likes implican ausencia de validación comunitaria.
- Riesgo de sesgo heredado: las representaciones de DINOv3 pueden arrastrar sesgos del corpus LVD-1689M y de CIFAR-100, con posible infrarepresentación de ciertas clases.
- Alucinación: no aplica en sentido generativo, pero un clasificador puede producir etiquetas erróneas con alta confianza en imágenes fuera de distribución.
- Sin soporte multilingüe ni de texto: no debe usarse en pipelines que requieran entrada o salida lingüística.
- Repositorio de 0,0 GB: conviene verificar que los pesos de las sondas están realmente incluidos y no solo referenciados.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-cifar100-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- DINOv3 (Meta AI): no disponible en la información proporcionada
- Paper de DINOv3: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
