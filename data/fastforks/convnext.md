# fastforks/convnext

## Resumen

ConvNeXt es una familia de redes neuronales convolucionales puras presentada por Liu et al. en 2022, dentro del ecosistema de investigación de Meta AI. El modelo moderniza la arquitectura ResNet incorporando decisiones de diseño tomadas de los Vision Transformers (parches de 7x7 con convolución depthwise, LayerNorm en lugar de BatchNorm, activación GELU, menos capas de normalización y un ratio de expansión 4 en el MLP). El resultado es una CNN competitiva con ViT en tareas de clasificación de imagen, manteniendo la simplicidad y la eficiencia de inferencia propias de una red convolucional.

El repositorio `fastforks/convnext` no contiene pesos: es una model card de integración para la librería fastforks, que descarga los checkpoints originales publicados por `timm` en Hugging Face y verifica su integridad mediante SHA-256. Cubre doce variantes que combinan cuatro tamaños (tiny, small, base, large) con tres regímenes de entrenamiento (ImageNet-1k, preentrenamiento en ImageNet-22k con fine-tuning en ImageNet-1k, y la variante de este último a resolución 384x384). La tarea soportada es clasificación de imágenes en las 1000 clases de ImageNet-1k.

La relevancia actual del modelo reside en su condición de línea base sólida y bien documentada para visión por computador: licencia Apache-2.0 en pesos y código, disponibilidad de checkpoints verificados y una arquitectura que se despliega con facilidad en GPUs de consumo. Es una opción habitual como extractor de características o cabecera de clasificación en pipelines de producción que no requieren un transformer multimodal.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pura (ConvNeXt): bloques de convolución depthwise 7x7 + LayerNorm + MLP con ratio de expansión 4 |
| Parametros totales | no disponible en la informacion proporcionada (depende de la variante: tiny, small, base, large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen fija de 224x224 o 384x384 según variante) |
| Tipos de cuantizacion | no disponible; el autor reporta pruebas en fp16 sobre RTX 5060 Ti 16 GB |
| Idiomas soportados | no disponible (modelo de clasificación de imagen, sin capacidades de texto) |
| Licencia | Apache-2.0 (código y pesos de todas las variantes; uso comercial permitido) |
| Formato de pesos | safetensors (archivos alojados en los repos de `timm`) |

## Arquitectura y entrenamiento

ConvNeXt sigue el diseño de un transformer visual pero sustituye la atención por convoluciones. Cada bloque aplica una convolución depthwise de kernel 7x7, seguida de LayerNorm, una capa lineal de expansión, activación GELU y una proyección de vuelta al tamaño original. La red usa una estructura en cuatro etapas con downsampling progresivo, normalización por capas en lugar de por lotes, y un stem inicial de parche 4x4 con stride 4. Esta combinación imita el campo receptivo y la proporción de parámetros de un ViT sin renunciar a la localidad inductiva de las convoluciones.

El entrenamiento se realizó en dos fases según la variante: los checkpoints `fb_in1k` se entrenan directamente sobre ImageNet-1k (ILSVRC 2012, 1000 clases), mientras que los `fb_in22k_ft_in1k` se preentrenan en ImageNet-22k (versión completa de ImageNet, release de otoño de 2011) y después se ajustan finamente en ImageNet-1k. Las variantes `_384` repiten ese proceso con resolución de entrada de 384x384. La model card no detalla el número exacto de tokens vistos, la composición del dataset más allá de ImageNet, ni si se aplicaron técnicas de aumento de datos específicas o regularización concreto; esa información no está disponible en la documentación proporcionada.

La innovación técnica principal es demostrar que una CNN bien diseñada, con los mismos trucos de entrenamiento que los ViT, iguala o supera a los transformers visuales en precisión por parámetro, manteniendo la eficiencia de las convoluciones en inferencia. La integración en fastforks añade verificación criptográfica de pesos y dos backends de ejecución: `portable` (PyTorch estándar) y `kernels` (kernels optimizados publicados en `fastforks/kernels`).

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k, con salida de logits por clase.
- Extracción de características visuales de las cuatro etapas de la red, útil para transfer learning y tareas aguas abajo.
- Inferencia en fp16 validada por el autor hasta resolución 224x224 en una RTX 5060 Ti de 16 GB (variante `convnext_base.fb_in1k`).
- Soporte de dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels optimizados).
- Verificación de integridad de pesos mediante SHA-256 antes de la carga.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni vídeo.
- No dispone de modo thinking ni de etiquetas think: es un modelo puramente discriminativo de visión.

## Casos de uso

- Clasificación de imágenes en producción: desplegar `convnext_base.fb_in22k_ft_in1k` como cabecera de clasificación en un servicio de inferencia; su licencia Apache-2.0 y sus pesos verificados por SHA-256 simplifican la auditoría en entornos regulados.
- Etiquetado automático de catálogos de producto: usar `convnext_small.fb_in22k_ft_in1k` para asignar categorías ImageNet a fotos de inventario en pipelines de ingesta, con un coste de cómputo bajo en GPU de consumo.
- Extracción de características para búsqueda visual: congelar las etapas intermedias de `convnext_large.fb_in22k_ft_in1k` y alimentar un índice vectorial para recuperación de imágenes similares en un motor de búsqueda interno.
- Filtrado de contenido en plataformas: clasificar imágenes subidas por usuarios con `convnext_base.fb_in1k` para detectar categorías sensibles antes de la moderación humana, aprovechando la latencia baja de una CNN.
- Preentrenamiento para dominios específicos: partir de `convnext_tiny.fb_in22k_ft_in1k` y hacer fine-tuning sobre un dataset médico o industrial reducido, dado que el backbone ya ha visto ImageNet-22k completo.
- Validación de pipelines de visión: usar las doce variantes como suite de referencia para comprobar que un nuevo runtime (por ejemplo, el backend `kernels`) produce logits equivalentes a los del backend `portable`.
- Clasificación en el borde: desplegar `convnext_tiny.fb_in1k` en dispositivos con GPU limitada, ya que es la variante más pequeña de la familia y mantiene la arquitectura completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de precisión top-1/top-5, latencia ni throughput para ninguna de las doce variantes; solo menciona que `convnext_base.fb_in1k` a 224x224 se probó en fp16 sobre una RTX 5060 Ti de 16 GB, sin cifras de rendimiento asociadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor valida `convnext_base.fb_in1k` en fp16 sobre una RTX 5060 Ti de 16 GB, lo que sugiere que la variante base cabe holgadamente en 16 GB. Las variantes tiny y small deberían caber en GPUs de 4-8 GB, y large en 8-16 GB, pero estas cifras no están confirmadas en la documentación.
- GPU recomendadas: RTX 5060 Ti 16 GB (validada por el autor); por tamaño, una RTX 4090, A100 o H100 son sobradas para cualquier variante. Para tiny/small basta una GPU de consumo de gama media.
- Cabe en GPU de consumo: sí, al menos la variante base en fp16 según la prueba del autor; las variantes tiny y small son las más indicadas para hardware limitado.
- Opciones de despliegue: la librería fastforks (backends `portable` y `kernels`), PyTorch estándar y `timm` (repositorio original de los pesos). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt (esta ficha) | CNN pura | no disponible por variante | 224x224 o 384x384 | Apache-2.0 | Pesos en `timm`, card en fastforks |
| ResNet-50 (referencia clásica) | CNN con conexiones residuales | ~25,6 M | 224x224 | BSD-3 / Apache-2.0 según implementación | Amplia en torchvision y timm |
| ViT-B/16 | Transformer visual | ~86 M | 224x224 | Apache-2.0 en variantes timm | Pesos en timm y HF |
| DeiT-B | Transformer visual con destilación | ~86 M | 224x224 | Apache-2.0 | Pesos en timm y HF |

La comparación cuantitativa de precisión y latencia no está disponible en la información proporcionada; los datos de parámetros de las alternativas son valores de referencia de la literatura y no se han verificado contra la model card de este repositorio.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una model card de integración; la disponibilidad real depende de que los repos de `timm` sigan accesibles.
- Solo clasifica en las 1000 clases de ImageNet-1k; no es un modelo generativo ni multimodal, y no admite prompts, texto ni instrucciones.
- Entrada de imagen fija: 224x224 o 384x384 según variante, con resize del lado corto y recorte central; imágenes con relaciones de aspecto extremas pueden perder información.
- Riesgo de sesgo heredado del dataset: ImageNet contiene anotaciones ruidosas y desequilibrios de clase que se propagan a las predicciones.
- Riesgo de error fuera de dominio: al ser un clasificador cerrado, asignará una de las 1000 clases incluso a imágenes que no pertenecen a ninguna, sin señal de confianza calibrada.
- La model card advierte de que las cadenas de licencia originales se registran tal cual y deben revisarse antes de otros usos; aunque la tabla indica Apache-2.0 y uso comercial permitido para todas las variantes, conviene verificar la evidencia enlazada.
- No se documentan límites de contexto ni idioma porque no aplican; cualquier uso que requiera comprensión semántica o generación de texto queda fuera del alcance del modelo.
- No hay datos publicados de benchmarks, calibración ni robustez frente a perturbaciones adversariales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/convnext
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original (timm): https://github.com/huggingface/pytorch-image-models (commit `0df212b369a5`)
- Pesos `convnext_base.fb_in1k`: https://huggingface.co/timm/convnext_base.fb_in1k
- Pesos `convnext_base.fb_in22k_ft_in1k`: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k
- Pesos `convnext_base.fb_in22k_ft_in1k_384`: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k_384
- Pesos `convnext_large.fb_in1k`: https://huggingface.co/timm/convnext_large.fb_in1k
- Pesos `convnext_large.fb_in22k_ft_in1k`: https://huggingface.co/timm/convnext_large.fb_in22k_ft_in1k
- Pesos `convnext_large.fb_in22k_ft_in1k_384`: https://huggingface.co/timm/convnext_large.fb_in22k_ft_in1k_384
- Pesos `convnext_small.fb_in1k`: https://huggingface.co/timm/convnext_small.fb_in1k
- Pesos `convnext_small.fb_in22k_ft_in1k`: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k
- Pesos `convnext_small.fb_in22k_ft_in1k_384`: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k_384
- Pesos `convnext_tiny.fb_in1k`: https://huggingface.co/timm/convnext_tiny.fb_in1k
- Pesos `convnext_tiny.fb_in22k_ft_in1k`: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k
- Pesos `convnext_tiny.fb_in22k_ft_in1k_384`: https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k_384
- Evidencia de licencia: https://huggingface.co/timm/convnext_base.fb_in22k_ft_in1k/blob/67758fcbcf9f007ec7630bf8636b74a8f24e52a0/README.md
- Definición de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/convnext/card.toml
