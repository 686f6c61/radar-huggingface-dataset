# gatheluck/raev2-k7-ade20k-lora

## Resumen

RAEv2-k7-ADE20K-LoRA es un adaptador LoRA para segmentación semántica de imágenes, construido sobre el backbone de visión facebook/dinov3-vitl16-pretrain-lvd1689m. Lo publica el usuario gatheluck dentro de la colección "vision-model-baselines" de Hugging Face, un conjunto de referencias para tareas estándar de visión por computador. El adaptador está afinado específicamente sobre el conjunto de datos ADE20K, el benchmark clásico de segmentación semántica de escenas con 150 categorías.

El modelo resuelve la tarea de segmentación semántica densa: asignar una etiqueta de clase a cada píxel de una imagen. En lugar de entrenar un decoder completo desde cero, emplea la técnica LoRA (Low-Rank Adaptation) sobre DINOv3 ViT-L/16, lo que permite reutilizar las representaciones auto-supervisadas del backbone con un coste de entrenamiento y almacenamiento muy reducido. El repositorio declarado ocupa 0.0 GB, coherente con un adaptador de bajo rango y no con pesos completos.

Es relevante como línea base reproducible: permite comparar el rendimiento de DINOv3 ViT-L/16 con adaptación ligera frente a arquitecturas de segmentación dedicadas, y sirve como punto de partida para quien quiera afinar el mismo backbone en dominios propios. El acceso está restringido (gated) y requiere aceptar la licencia DINOv3 en Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Vision Transformer DINOv3 ViT-L/16 (backbone) con cabeza de segmentación semántica |
| Parametros totales | no disponible (adaptador LoRA; el backbone ViT-L/16 ronda los 300 M, dato no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin componente lingüístico) |
| Licencia | dinov3-license (acceso restringido, requiere aceptación) |
| Formato de pesos | no disponible (repo de 0.0 GB; presumiblemente safetensors del adaptador) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se acopla a facebook/dinov3-vitl16-pretrain-lvd1689m, un Vision Transformer con parches de 16x16 y escala "large" (ViT-L/16) preentrenado de forma auto-supervisada por Meta AI sobre el corpus LVD-1689M. Sobre ese backbone se añade una cabeza de segmentación semántica y se entrena con ADE20K, el dataset de escenas interiores y exteriores con 150 clases y anotaciones densas a nivel de píxel.

La innovación técnica reside en el uso de LoRA: en lugar de reentrenar los pesos del ViT, se insertan matrices de bajo rango en las capas de atención (y presumiblemente en las proyecciones), de modo que solo se optimiza un subconjunto pequeño de parámetros. Esto reduce drásticamente el coste de entrenamiento y el tamaño del artefacto, y facilita el intercambio de adaptadores sobre un mismo backbone. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de ADE20K, ni sobre el uso de RLHF/DPO (irrelevante en una tarea de segmentación). Tampoco se detalla la resolución de entrenamiento ni la estrategia de aumento de datos.

## Capacidades

- Segmentación semántica densa de imágenes: asigna una clase de las 150 de ADE20K a cada píxel.
- Aprovechamiento de representaciones auto-supervisadas de DINOv3 ViT-L/16, que aportan buena transferibilidad a dominios visuales variados.
- Adaptación ligera vía LoRA: el adaptador es pequeño y se puede combinar con el backbone sin duplicar los pesos completos.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente visual y discriminativo.
- Sin capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión generativa ni audio.
- Tarea limitada al conjunto de clases de ADE20K; no es un modelo abierto de segmentación zero-shot.

## Casos de uso

- Segmentación de escenas interiores y exteriores: útil para etiquetar imágenes de entornos urbanos o domésticos con las 150 clases de ADE20K, por ejemplo en proyectos de robótica móvil que necesitan distinguir suelo, pared, mobiliario o vegetación.
- Línea base para investigación en segmentación: sirve para comparar el rendimiento de un backbone DINOv3 con adaptación LoRA frente a arquitecturas dedicadas como SegFormer o Mask2Former, con un coste de entrenamiento mucho menor.
- Preetiquetado semi-automático de datasets: el adaptador puede generar máscaras iniciales que un humano revisa y corrige, acelerando la anotación de nuevos conjuntos con clases compatibles con ADE20K.
- Prototipado rápido de pipelines de visión: al ser un adaptador pequeño sobre un backbone estándar, se integra fácilmente en flujos de Hugging Face Transformers para experimentar con segmentación sin entrenar desde cero.
- Evaluación de la transferibilidad de DINOv3: permite medir cuánto rendimiento se obtiene con una adaptación de bajo rango frente a un afinado completo, informando decisiones de arquitectura en proyectos propios.
- Docencia y reproducción de experimentos: como referencia reproducible de la colección "vision-model-baselines", facilita prácticas sobre segmentación semántica y sobre técnicas de adaptación eficiente de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un ViT-L/16 en fp16 requiere del orden de 1-2 GB para el backbone, más el adaptador y las activaciones de la imagen de entrada. Cifra orientativa, no confirmada en la información.
- GPU recomendadas: no disponible. Por el tamaño del backbone, cabría en GPUs consumer de gama media-alta (RTX 3060 en adelante) en fp16, aunque no hay datos oficiales.
- ¿Cabe en GPU consumer? Presumiblemente sí, dado que es un ViT-L/16 con adaptador LoRA, pero no se dispone de confirmación.
- Opciones de despliegue: Hugging Face Transformers (pipeline image-segmentation) es la vía natural; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAEv2-k7-ADE20K-LoRA (este) | LoRA sobre DINOv3 ViT-L/16 | Adaptador pequeño + backbone ViT-L/16 | no disponible | dinov3-license (gated) | Hugging Face, acceso restringido |
| SegFormer (ADE20K) | Transformer de segmentación dedicado | ~3.7 M a 84 M según variante | Resolución variable | Apache 2.0 / MIT según variante | Hugging Face, abierto |
| Mask2Former (ADE20K) | Transformer con atención enmascarada | ~47 M (Swin-T) a ~216 M (Swin-L) | Resolución variable | Attribution-NonCommercial / MIT según variante | Hugging Face, abierto |
| DINOv3 ViT-L/16 (backbone base) | Vision Transformer auto-supervisado | ~300 M | no disponible | dinov3-license | Hugging Face, gated |

No se dispone de datos de rendimiento comparativo (mIoU) para este adaptador en la información proporcionada, por lo que la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ADE20K, hereda los sesgos de ese dataset (predominio de escenas interiores y exteriores de ciertos países, clases sobrerrepresentadas como pared o suelo, infrarrepresentación de ciertas categorías).
- Riesgo de alucinación: en segmentación, el equivalente es asignar clases incorrectas a regiones ambiguas u objetos fuera del vocabulario de ADE20K; el modelo no puede etiquetar clases no vistas.
- Limitaciones de contexto o idioma: no aplica idioma, pero la tarea está acotada a las 150 clases de ADE20K; no es un modelo de segmentación abierta (open-vocabulary) ni zero-shot.
- Restricciones de licencia: la licencia dinov3-license impone condiciones específicas de uso (habitualmente con restricciones comerciales y de atribución). El acceso es gated y requiere aceptar los términos en Hugging Face; conviene revisar la licencia antes de cualquier uso en producción.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación externa; no se han publicado métricas de calidad (mIoU) ni detalles de entrenamiento, lo que dificulta evaluar su robustez.
- Al ser un adaptador LoRA, requiere cargar el backbone DINOv3 ViT-L/16 por separado, lo que añade dependencias y peso en el despliegue.
- No se documentan limitaciones de resolución de entrada ni comportamiento con imágenes de distinta relación de aspecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-ade20k-lora
- Backbone base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Colección "vision-model-baselines" (referenciada en los tags): https://huggingface.co/collections (no se dispone de URL exacta)
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/ (referencia; no confirmada en la información)
- Dataset ADE20K: https://huggingface.co/datasets (no se dispone de URL exacta en la información)
