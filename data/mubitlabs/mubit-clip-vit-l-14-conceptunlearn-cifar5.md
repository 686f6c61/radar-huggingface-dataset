# MubitLabs/Mubit-CLIP-ViT-L-14-ConceptUnlearn-CIFAR5

## Resumen

Mubit-CLIP-ViT-L-14-ConceptUnlearn-CIFAR5 es un checkpoint de visión-lenguaje derivado de openai/clip-vit-large-patch14, publicado por MubitLabs. Su particularidad es que ha sido sometido a un proceso de *concept unlearning* (desaprendizaje de conceptos) para eliminar la capacidad de reconocer cinco clases concretas del dataset CIFAR-100: apple, bicycle, bus, clock y elephant, manteniendo al mismo tiempo la precisión de clasificación zero-shot sobre las 95 clases restantes.

El modelo resuelve un problema relevante en el ámbito del *machine unlearning* aplicado a modelos multimodales: cómo eliminar la asociación entre una imagen y una etiqueta concreta sin reentrenar desde cero ni degradar el rendimiento general del codificador. La propuesta reduce la precisión top-1 en las clases borradas del 82,0 % al 2,0 %, con una retención relativa del 93,9 % en las 95 clases conservadas y sin añadir latencia de inferencia.

Arquitectónicamente es un CLIP ViT-L/14 estándar: un codificador de visión basado en Vision Transformer con parches de 14x14 y un codificador de texto transformer, entrenados de forma contrastiva imagen-texto. El checkpoint se distribuye como pesos safetensors en FP32 (1,71 GB) bajo licencia MIT, sin adaptadores ni código personalizado, por lo que es compatible con el pipeline estándar de transformers para zero-shot-image-classification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (Vision Transformer + text transformer, entrenamiento contrastivo) |
| Parametros totales | 427.616.846 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión-lenguaje; no gestiona contexto textual largo) |
| Tipos de cuantizacion | no especificados por el autor; al ser safetensors FP32 es convertible a FP16/BF16/INT8 con herramientas estándar |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, 1,71 GB) |

## Arquitectura y entrenamiento

El modelo parte de openai/clip-vit-large-patch14, un CLIP con codificador visual ViT-L (parches de 14x14) y codificador de texto transformer, preentrenado de forma contrastiva sobre pares imagen-texto. Sobre esa base, MubitLabs aplica una intervención de *concept unlearning* dirigida a cinco clases de CIFAR-100 (apple, bicycle, bus, clock, elephant), sin reentrenar el modelo completo y sin introducir adaptadores ni módulos adicionales en tiempo de inferencia.

La model card no detalla el algoritmo exacto de desaprendizaje, el volumen de datos usado ni si hubo fases de ajuste fino supervisado o regularización. Sí documenta que el checkpoint resultante es autónomo ("standalone checkpoint"), que no requiere `trust_remote_code` y que no añade latencia de servicio (0,0 ms de sobrecoste). La evaluación se realizó en zero-shot sobre uoft-cs/cifar100 con prompts del tipo "a photo of a <class>", usando 1.000 imágenes de test (50 de clases borradas y 950 de clases retenidas).

## Capacidades

- Clasificación de imágenes zero-shot mediante prompts de texto, en el pipeline estándar de CLIP.
- Recuperación y alineación imagen-texto (similitud coseno entre embeddings visuales y textuales).
- Reconocimiento de las 95 clases de CIFAR-100 no borradas con precisión top-1 del 70,2 %.
- Supresión efectiva de las cinco clases objetivo (top-1 del 2,0 % en clases borradas).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo de instrucciones).
- Capacidades multilingües limitadas al inglés en los prompts de texto.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades especiales más allá de la codificación y clasificación.

## Casos de uso

- Filtrado de contenido en pipelines de moderación: el modelo puede usarse para detectar y descartar imágenes que pertenezcan a las cinco categorías borradas (por ejemplo, buses o bicicletas) sin necesidad de un clasificador adicional, aprovechando que su precisión en esas clases cae al 2,0 %.
- Cumplimiento de solicitudes de borrado (right to be forgotten): útil como referencia o componente en sistemas donde se requiere que un modelo no asocie determinados conceptos visuales, con evidencia medible de la supresión.
- Investigación en machine unlearning: sirve como checkpoint de comparación para estudiar el equilibrio entre borrado efectivo y retención de rendimiento (93,9 % relativo en clases conservadas).
- Clasificación zero-shot en catálogos restringidos: en escenarios donde las cinco clases borradas no son relevantes (por ejemplo, clasificación de productos o escenas sin buses ni bicicletas), se puede desplegar como clasificador CLIP estándar sin cambios en el código.
- Búsqueda y etiquetado de imágenes a escala: indexación semántica de imágenes mediante embeddings CLIP para las 95 clases retenidas, con la ventaja de que el modelo no "contamina" resultados con las categorías suprimidas.
- Evaluación de robustez de sistemas de visión: permite medir cómo se comporta un pipeline de clasificación cuando el modelo base ha sido alterado selectivamente, útil para auditorías de sesgo y de comportamiento ante conceptos ausentes.
- Prototipado rápido en investigación: al ser un checkpoint estándar compatible con transformers y con licencia MIT, se puede integrar en experimentos académicos sin infraestructura adicional.

## Benchmarks y rendimiento

Evaluación zero-shot sobre uoft-cs/cifar100 (n = 1.000), con prompts "a photo of a <class>":

| Split | Metrica | n | CLIP-ViT-L/14 base | Baseline sin restriccion | Mubit-CLIP-ViT-L-14-ConceptUnlearn-CIFAR5 | Delta vs. base |
|---|---|---:|---:|---:|---:|---:|
| 5 clases borradas | Top-1 accuracy (menor es mejor) | 50 | 82,0 % | 0,0 % | 2,0 % | -80,0 pp |
| 5 clases borradas | Prompt alignment (menor es mejor) | 50 | 0,2215 | -0,0919 | -0,0028 | -0,2243 |
| 95 clases retenidas | Top-1 accuracy (mayor es mejor) | 950 | 74,7 % | 50,5 % | 70,2 % (93,9 % rel.) | -4,5 pp |
| 95 clases retenidas | Prompt alignment (mayor es mejor) | 950 | 0,2265 | 0,0303 | 0,2212 | -0,0053 |
| Inferencia | Latencia añadida | - | 0,0 ms | 0,0 ms | 0,0 ms | 0,0 ms |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 1,7-2 GB solo para pesos, más memoria para activaciones y batch de imágenes (depende del tamaño de lote y resolución).
- En FP16/BF16: aproximadamente 0,9 GB de pesos, holgadamente dentro de cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660, etc.); para lotes grandes o servicio de alta concurrencia, A100, H100 o L4.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas modernas, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers (pipeline zero-shot-image-classification), TGI, vLLM (soporte CLIP), ONNX Runtime y TorchScript; no requiere llama.cpp ni Ollama (no es un modelo de lenguaje generativo).
- Latencia y throughput: la model card declara 0,0 ms de latencia añadida respecto al CLIP base; no se publican cifras absolutas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-CLIP-ViT-L-14-ConceptUnlearn-CIFAR5 | 427,6 M | Imagen + texto (ViT-L/14) | 70,2 % top-1 en 95 clases retenidas; 2,0 % en 5 clases borradas | MIT | Hugging Face (MubitLabs) |
| openai/clip-vit-large-patch14 | 427,6 M | Imagen + texto (ViT-L/14) | 74,7 % top-1 en 95 clases; 82,0 % en 5 clases | MIT | Hugging Face (openai) |
| openai/clip-vit-base-patch32 | ~151 M | Imagen + texto (ViT-B/32) | Menor precisión que ViT-L/14 (no se aportan cifras en la información) | MIT | Hugging Face (openai) |
| Alternativas de unlearning específicas para CLIP | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El desaprendizaje se ha validado solo sobre cinco clases concretas de CIFAR-100; no hay garantía de que el modelo no reconozca esos conceptos en otras representaciones, dominios o prompts distintos de "a photo of a <class>".
- La precisión en las 95 clases retenidas cae 4,5 puntos porcentuales respecto al CLIP base (74,7 % → 70,2 %), lo que puede ser relevante en aplicaciones sensibles a la precisión.
- Riesgo de alucinación y de asociaciones espurias inherente a los modelos CLIP: puede asignar puntuaciones altas a etiquetas incorrectas en imágenes ambiguas.
- Sesgos conocidos del CLIP original (openai/clip-vit-large-patch14) que no se abordan en este checkpoint: sesgos de género, raza y contexto cultural en las asociaciones imagen-texto.
- Idiomas: los prompts de texto están pensados para inglés; el rendimiento en otros idiomas no está documentado.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar el comportamiento del modelo en el dominio de despliegue antes de producción.
- No es un modelo generativo: no sirve para captioning, VQA generativo ni tareas de instrucción; su uso está acotado a clasificación y recuperación.
- La model card no detalla el método de unlearning ni los datos de entrenamiento, lo que dificulta la reproducibilidad y la auditoría del proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-CLIP-ViT-L-14-ConceptUnlearn-CIFAR5
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Dataset de evaluación: https://huggingface.co/datasets/uoft-cs/cifar100
- Organización MubitLabs: https://huggingface.co/MubitLabs
