# gatheluck/dinov3-7b-mit-indoor67-probes

## Resumen

DINOv3-7B MIT Indoor67 Probes es un conjunto de sondas lineales (linear probes) entrenadas sobre el modelo de visión DINOv3 ViT-7B/16 de Meta, concretamente sobre el checkpoint `facebook/dinov3-vit7b16-pretrain-lvd1689m`. Lo publica el usuario gatheluck dentro de una colección de baselines de clasificación de imágenes (`vision-model-baselines`), y su propósito es servir como referencia reproducible de rendimiento en el dataset MIT Indoor67, un benchmark de clasificación de escenas de interior con 67 categorías.

No se trata de un modelo generativo ni de un transformer de lenguaje: es un artefacto de evaluación que congela las representaciones del backbone DINOv3 de 7.000 millones de parámetros y entrena una cabeza lineal ligera encima para medir la calidad de los embeddings visuales. Su relevancia es metodológica: permite comparar de forma controlada la capacidad de representación de DINOv3 frente a otros backbones en una tarea concreta, sin reentrenar el modelo completo.

El repositorio tiene un tamaño declarado de 0,0 GB, cero descargas y cero likes, y está sujeto a acceso restringido (gated) en Hugging Face. La ficha se basa exclusivamente en los metadatos disponibles; no se han publicado resultados numéricos ni detalles de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-7B/16) DINOv3 con sonda lineal de clasificación |
| Parametros totales | 7B en el backbone ViT-7B/16 (parámetros de la sonda no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada 16 px por parche, resolución global no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | DINOv3 (etiqueta `dinov3`, categoría `other`) |
| Formato de pesos | no disponible (tamaño del repo declarado: 0,0 GB) |

## Arquitectura y entrenamiento

El backbone es DINOv3 ViT-7B/16, un Vision Transformer con parches de 16×16 y aproximadamente 7.000 millones de parámetros, preentrenado por Meta con el método DINOv3 (autosupervisado, sin etiquetas) sobre el corpus LVD-1689M. DINOv3 se caracteriza por producir representaciones densas de alta calidad que funcionan bien con cabezas ligeras congelando el backbone, lo que lo convierte en un extractor de características de referencia para tareas de visión densa y clasificación.

Sobre ese backbone congelado, este repositorio entrena sondas lineales para MIT Indoor67, un dataset de clasificación de escenas de interior con 67 clases. No se dispone de información sobre el número de épocas, hiperparámetros, aumentos de datos, composición exacta del conjunto de entrenamiento ni si se aplicó algún ajuste fino parcial. Tampoco hay datos sobre si se usaron múltiples capas del transformer para las sondas ni sobre la estrategia de agregación de tokens (CLS, pooling medio, etc.).

## Capacidades

- Extracción de características visuales de alta dimensión mediante el backbone DINOv3 ViT-7B/16.
- Clasificación de escenas de interior en 67 categorías (MIT Indoor67) mediante la sonda lineal incluida.
- Evaluación de la calidad de representaciones de DINOv3 como baseline reproducible.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No soporta visión-lenguaje ni descripción de imágenes: es un clasificador, no un modelo multimodal generativo.
- Capacidades multilingües: no aplica.
- No dispone de modo thinking ni de funcionalidades de razonamiento extendido.

## Casos de uso

- Benchmark de representaciones visuales: usar la sonda como referencia para comparar DINOv3 ViT-7B/16 con otros backbones (ViT-L, ViT-H, ConvNeXt) en la misma tarea y dataset, controlando la cabeza de clasificación.
- Investigación en aprendizaje autosupervisado: medir cuánta información semántica de escenas capturan los embeddings de DINOv3 sin ajuste fino del backbone.
- Selección de backbone para pipelines de visión: evaluar si DINOv3-7B merece el coste computacional frente a variantes más pequeñas antes de invertir en un fine-tuning completo para una tarea de interiorismo o robótica doméstica.
- Prototipado de clasificación de escenas: desplegar la sonda como clasificador rápido de imágenes de interiores en un sistema de etiquetado o moderación de contenido, siempre que se acepte la licencia y el acceso restringido.
- Reproducibilidad académica: servir como artefacto de referencia en publicaciones que comparen métodos de probing lineal sobre DINOv3.
- Evaluación de dominio: analizar la brecha entre el preentrenamiento genérico de DINOv3 y un dominio específico (interiores) para decidir si conviene un fine-tuning adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ViT-7B/16 en precisión completa requiere del orden de 28 GB solo para pesos (7B × 4 bytes), más activaciones; en fp16/bf16 bajaría a unos 14 GB, y en cuantización de 8 bits a unos 7 GB, aunque no se confirman formatos cuantizados para este repo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en fp16/bf16 sin cuantizar; GPUs consumer de 24 GB (RTX 3090/4090) podrían alojar el backbone en bf16 con batch pequeño, sujeto a prueba.
- Cabe en GPU consumer: probablemente en RTX 3090/4090 con bf16 y batch reducido; no confirmado por el autor.
- Opciones de despliegue: al ser un modelo de visión con pesos posiblemente en safetensors, se integraría vía `transformers` (clase de DINOv3) o `timm`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (orientados a LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/dinov3-7b-mit-indoor67-probes | 7B (backbone) | imagen 16 px/parche | Clasificación Indoor67 | DINOv3 (`other`) | Gated, 0 descargas |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | 7B | imagen 16 px/parche | Backbone autosupervisado | DINOv3 | Público en HF |
| Otras sondas de la colección vision-model-baselines | no disponible | no disponible | Clasificación | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia DINOv3 categorizada como `other`: conviene revisar los términos exactos antes de cualquier uso comercial, ya que pueden imponer restricciones.
- El repositorio declara 0,0 GB de tamaño, lo que sugiere que los pesos pueden no estar subidos o que los metadatos están incompletos; verificar antes de usarlo.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Es un clasificador de 67 clases de interiores; no generaliza a otras tareas sin reentrenar la sonda.
- Riesgo de sesgo heredado del dataset MIT Indoor67 y del corpus de preentrenamiento LVD-1689M (posible infrarrepresentación de ciertas culturas, estilos decorativos o condiciones de iluminación).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en escenas ambiguas o fuera de distribución.
- No hay información sobre calibración, umbrales de confianza ni métricas de error por clase.
- No apto para producción sin una evaluación propia en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-7b-mit-indoor67-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m
