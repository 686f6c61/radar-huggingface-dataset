# gatheluck/dinov3-7b-ucf101-probes

## Resumen

`gatheluck/dinov3-7b-ucf101-probes` es un conjunto de sondas (probes) de clasificación de vídeo publicadas por el usuario gatheluck sobre el modelo base `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un ViT de aproximadamente 7.000 millones de parámetros de la familia DINOv3 de Meta. El repositorio se etiqueta con el pipeline `video-classification` y está orientado a la evaluación de modelos de visión sobre el conjunto de datos UCF101, un benchmark clásico de reconocimiento de acciones humanas en vídeo.

El interés de esta publicación es metodológico más que de producto: se trata de un artefacto de *baseline* para medir la calidad de las representaciones visuales de DINOv3 cuando se aplican a tareas de vídeo mediante sondas lineales o cabezales ligeros sobre características congeladas del backbone. No es un modelo generativo ni un asistente conversacional, sino una evaluación de *probing*.

La ficha se redacta con la información disponible en la model card pública, que es muy escasa: el repositorio figura con 0 GB de tamaño, 0 descargas y 0 likes, acceso restringido (gated) y sin datos de idiomas ni de entrenamiento detallados. Cualquier cifra no presente en la información proporcionada se marca como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de la familia DINOv3, variante ViT-7B/16 (parche de 16x16), usada como backbone congelado para sondas de clasificación de vídeo |
| Parámetros totales | Aproximadamente 7.000 millones (según el identificador `vit7b16` del modelo base) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión; no tiene ventana de contexto textual) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | `dinov3` (etiquetada como `other` en Hugging Face; acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | No disponible (el tamaño del repositorio figura como 0.0 GB) |

## Arquitectura y entrenamiento

El modelo base es `facebook/dinov3-vit7b16-pretrain-lvd1689m`, un Vision Transformer de la tercera generación de DINOv3 preentrenado por Meta con el corpus LVD-1689M. DINOv3 se entrena con objetivos de auto-supervisión (destilación de características y pérdidas tipo DINO/iBOT) sobre imágenes, y produce representaciones densas de alta calidad que se transfieren bien a tareas downstream con poca adaptación. La variante ViT-7B/16 divide la imagen en parches de 16x16 píxeles y procesa la secuencia resultante con un transformer de gran profundidad y anchura.

Sobre ese backbone, el repositorio `dinov3-7b-ucf101-probes` contiene sondas de clasificación entrenadas para UCF101, un dataset de 101 clases de acciones humanas en vídeo (13.320 clips de entrenamiento y 3.783 de test en su partición estándar). El pipeline declarado es `video-classification`, lo que implica que las características del backbone se extraen por fotograma o por clip y se agregan para predecir la acción. No se dispone de información sobre el número de tokens de entrenamiento de las sondas, la composición del dataset, el uso de RLHF/DPO (no aplica en visión) ni innovaciones técnicas específicas de este repositorio.

## Capacidades

- Clasificación de acciones humanas en vídeo sobre las 101 clases de UCF101.
- Extracción de características visuales densas mediante el backbone DINOv3 ViT-7B/16.
- Evaluación de *probing* lineal o con cabezales ligeros sobre representaciones congeladas.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un modelo puramente visual).
- No dispone de modo *thinking*, audio ni otras modalidades.

## Casos de uso

- Evaluación de baselines de visión: usar las sondas como referencia para comparar la calidad de representaciones de DINOv3 frente a otros backbones (CLIP, SigLIP, ViT clásicos) en tareas de reconocimiento de acciones.
- Investigación en transferencia visual: medir cuánto rinde un backbone preentrenado en imágenes cuando se aplica a vídeo sin fine-tuning completo, solo con sondas.
- Selección de backbone para pipelines de vídeo: comprobar empíricamente si ViT-7B/16 justifica su coste computacional frente a variantes más pequeñas antes de integrarlo en un sistema de análisis de vídeo.
- Reproducibilidad académica: replicar resultados de UCF101 con un backbone concreto y unas sondas públicas, útil para artículos que comparan métodos de *probing*.
- Prototipado de clasificación de acciones: servir como punto de partida para afinar las sondas en dominios propios (vigilancia, deporte, industria) antes de entrenar un modelo específico.
- Benchmarking de infraestructura: al tratarse de un ViT de 7B, permite medir throughput y latencia de extracción de características en GPUs concretas para planificar despliegues de visión a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general, un ViT de 7B en precisión FP16 requiere del orden de 14 GB solo para pesos, más activaciones; en cuantización de 8 bits rondaría los 7-8 GB, y en 4 bits los 4-5 GB, pero estos valores son estimaciones genéricas y no datos del repositorio.
- GPU recomendadas: no disponible. Por tamaño, un ViT-7B encaja con ventaja en A100 40/80 GB, H100 y L40S; en GPUs de consumo solo sería viable con cuantización agresiva.
- ¿Cabe en GPU de consumo? No disponible como dato del repositorio; previsiblemente sí en RTX 4090 (24 GB) en FP16 para inferencia por lotes pequeños, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: no disponible. Al ser un modelo de visión basado en transformers, sería desplegable con frameworks estándar (PyTorch, ONNX Runtime, TensorRT), pero el repositorio no documenta ninguna.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gatheluck/dinov3-7b-ucf101-probes` | ~7B (backbone) | No aplica (visión) | No disponible | `dinov3` (other), gated | Hugging Face, acceso restringido |
| `facebook/dinov3-vit7b16-pretrain-lvd1689m` | ~7B | No aplica (visión) | No disponible en esta ficha | DINOv3 (other) | Hugging Face |
| Otras sondas UCF101 sobre backbones ViT | No disponible | No aplica | No disponible | Variable | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio figura con 0.0 GB de tamaño y 0 descargas; es posible que los pesos de las sondas no estén publicados o que el artefacto esté incompleto.
- Acceso restringido (gated): es necesario aceptar las condiciones de la licencia DINOv3 en Hugging Face antes de descargar.
- La licencia `dinov3` (etiquetada como `other`) impone condiciones específicas de uso; conviene revisar los términos antes de cualquier uso comercial.
- Es un artefacto de *probing* sobre UCF101, no un modelo generalista: no debe esperarse buen rendimiento fuera de las 101 clases de ese dataset sin reentrenar las sondas.
- No hay información sobre sesgos, riesgo de alucinación (no aplica en clasificación), limitaciones de idioma (no aplica) ni caveats de producción documentados.
- Al ser un modelo de visión, no procesa texto ni audio; cualquier uso conversacional o multimodal queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-ucf101-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
