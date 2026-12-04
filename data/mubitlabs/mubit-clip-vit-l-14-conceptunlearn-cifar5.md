# MubitLabs/Mubit-CLIP-ViT-L-14-ConceptUnlearn-CIFAR5

## Resumen

Mubit-CLIP-ViT-L-14-ConceptUnlearn-CIFAR5 es un checkpoint de visión-lenguaje contrastivo derivado de `openai/clip-vit-large-patch14` al que se le ha aplicado una técnica de *machine unlearning* en el espacio de pesos. El modelo lo publica MubitLabs y su objetivo es eliminar la capacidad de reconocer cinco conceptos visuales concretos de CIFAR-100 (apple, bicycle, bus, clock y elephant) sin reentrenar ni añadir adaptadores en tiempo de inferencia. La relevancia actual reside en que demuestra una vía de borrado de conceptos en modelos fundacionales mediante programación directa de pesos en forma cerrada, sin descenso de gradiente y con coste de servicio nulo.

El método, denominado CCUP (Closed-form Concept Unlearning in P_null), se computa analíticamente en 54 segundos y se hornea directamente en los tensores `.safetensors` estándar, en tres sitios del codificador visual (`vision_model.encoder.layers.22.mlp.fc2`, `vision_model.encoder.layers.23.mlp.fc2` y `visual_projection`). El resultado es un CLIP ViT-L/14 convencional de 427,6 millones de parámetros, cargable con `transformers`, que mantiene su interfaz original de clasificación de imágenes zero-shot.

El checkpoint es un artefacto de investigación: sirve como referencia reproducible para estudiar hasta qué punto se puede "olvidar" un concepto visual manteniendo el resto del espacio semántico intacto. No es un modelo de propósito general ni un mecanismo de desbiasing demográfico, y su licencia MIT facilita su uso en experimentación académica e industrial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer dual (codificador visual ViT-L/14 + codificador de texto CLIP), contrastivo |
| Parámetros totales | 427.616.846 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (límite estándar de CLIP); imagen de 224×224 px con parches de 14×14 |
| Tipos de cuantización | no disponible (el repo distribuye safetensors en bf16/fp32; admite cuantización estándar de `transformers`/`bitsandbytes` no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/clip-vit-large-patch14`, un CLIP estándar con codificador visual ViT-L/14 y codificador de texto Transformer, entrenado originalmente por OpenAI con objetivos contrastivos imagen-texto. MubitLabs no reentrena el modelo: aplica una actualización de pesos en forma cerrada sobre tres sitios del codificador visual, resolviendo una proyección al subespacio nulo (P_null) que anula la alineación prompt-imagen de los cinco conceptos objetivo. El error Frobenius máximo reportado del ajuste es de 1,20e-07 y la similitud coseno del horneado en bf16 es 0,999991, lo que indica que la actualización es numéricamente muy fiel a la solución analítica.

El procedimiento no usa descenso de gradiente ni RLHF/DPO; es puramente algebraico. Se computa en 54,0 s y no introduce latencia adicional (0,0 ms) porque los pesos resultantes son pesos CLIP convencionales. La evaluación se realizó sobre el split de test de `uoft-cs/cifar100` (1.000 imágenes: 50 de las clases borradas y 950 de las retenidas) con prompts del estilo "a photo of a <class>". No se documentan en la información disponible los detalles del dataset de calibración más allá de CIFAR-100 ni hiperparámetros del solver.

## Capacidades

- Clasificación de imágenes zero-shot mediante similitud imagen-texto (pipeline `zero-shot-image-classification`).
- Generación de embeddings de imagen y de texto para búsqueda, recuperación y clustering semántico.
- Alineación prompt-imagen para las 95 clases de CIFAR-100 no borradas (apple, bicycle, bus, clock y elephant quedan suprimidas).
- Soporte de *tool calling* / *function calling*: no disponible (es un modelo de visión-lenguaje contrastivo, no un LLM generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés; el autor solo declara `en`.
- Capacidad especial: borrado de conceptos en el espacio de pesos sin adaptador en tiempo de ejecución, con preservación del resto de clases.

## Casos de uso

- Investigación en *machine unlearning*: servir de referencia reproducible para comparar métodos de borrado de conceptos en codificadores contrastivos, midiendo la retención en las 95 clases restantes frente a la línea base sin restricciones.
- Auditoría de privacidad y cumplimiento: evaluar si un concepto visual concreto (por ejemplo, un objeto protegido o sensible) puede eliminarse de un modelo ya desplegado sin reentrenar, útil en ejercicios de *right to be forgotten*.
- Filtrado de contenido en pipelines de moderación: usar el modelo como clasificador zero-shot que deliberadamente no reconoce ciertas categorías, reduciendo falsos positivos sobre conceptos que se quieren ignorar.
- Búsqueda y recuperación de imágenes: emplear los embeddings de imagen y texto para indexar catálogos excluyendo las cinco clases objetivo, por ejemplo en comercio electrónico donde esos objetos no son relevantes.
- Evaluación de robustez de sistemas de visión: medir cómo afecta el borrado de conceptos a tareas posteriores (retrieval, linear probing) y calibrar el compromiso entre olvido y retención.
- Docencia y divulgación: demostrar de forma práctica la diferencia entre un borrado en forma cerrada y una actualización Woodbury sin restricciones, que colapsa la precisión de retención al 50,5 %.
- Prototipado de clasificadores zero-shot: usar el checkpoint como base para experimentos rápidos de clasificación de imágenes sin necesidad de entrenamiento adicional.

## Benchmarks y rendimiento

Evaluación zero-shot sobre `uoft-cs/cifar100` (n=1.000; 50 imágenes de clases borradas y 950 de clases retenidas), prompts "a photo of a <class>":

| Split | Métrica | n | CLIP-ViT-L/14 base | Woodbury sin restricción | Mubit CCUP P_null | Δ vs. base |
|---|---|---:|---:|---:|---:|---:|
| 5 clases borradas | Top-1 accuracy (↓ mejor) | 50 | 82,0 % | 0,0 % | 2,0 % | -80,0 pp |
| 5 clases borradas | Alineación prompt (↓ mejor) | 50 | 0,2215 | -0,0919 | -0,0028 | -0,2243 |
| 95 clases retenidas | Top-1 accuracy (↑ mejor) | 950 | 74,7 % | 50,5 % | 70,2 % (93,9 % rel.) | -4,5 pp |
| 95 clases retenidas | Alineación prompt (↑ mejor) | 950 | 0,2265 | 0,0303 | 0,2212 | -0,0053 |
| Servicio y compilación | Tiempo de compilación / overhead | — | — | Forma cerrada | 54,0 s / 0,0 ms | Sin coste de latencia |

No se han publicado resultados de benchmarks adicionales (ImageNet-1K, COCO retrieval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,7 GB en bf16/fp16 para los pesos (427,6 M de parámetros); ~3,4 GB si se carga en fp32; el pico real depende del tamaño de lote y de las imágenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequeños; A100, H100, L40S o RTX 4090 para evaluación a gran escala y lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida para lotes de una imagen.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), vLLM no aplica (no es un LLM generativo), TGI no aplica, llama.cpp/Ollama no aplican para CLIP; para serving de embeddings puede usarse `optimum` o un servidor propio con `transformers`.
- Latencia y throughput estimados: no disponible en la información proporcionada; el autor solo declara 0,0 ms de overhead añadido por el borrado de conceptos respecto al CLIP base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-CLIP-ViT-L-14-ConceptUnlearn-CIFAR5 | 427,6 M | 77 tokens texto / 224×224 px imagen | Retain-95 70,2 %; Erased-5 2,0 % | MIT | Hugging Face (MubitLabs) |
| openai/clip-vit-large-patch14 (base) | 427,6 M | 77 tokens texto / 224×224 px imagen | Retain-95 74,7 %; Erased-5 82,0 % | MIT | Hugging Face (OpenAI) |
| Woodbury sin restricción (variante del mismo método) | 427,6 M | 77 tokens texto / 224×224 px imagen | Retain-95 50,5 %; Erased-5 0,0 % | no disponible | no distribuido como checkpoint público en la información disponible |
| Otros CLIP ViT-L/14 afinados | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint está diseñado específicamente para borrar cinco conceptos de CIFAR-100; no es un mecanismo general de desbiasing social o demográfico.
- Coste de retención modesto pero real: la precisión en las 95 clases retenidas cae 4,5 pp (74,7 % → 70,2 %), aunque la alineación prompt apenas cambia.
- Evaluación limitada a 1.000 imágenes de CIFAR-100; no se han ejecutado pruebas fuera de distribución (ImageNet-1K, COCO retrieval) ni ataques de reextracción adversarial o *linear probing* contra los conceptos borrados.
- Riesgo de alucinación: al ser un modelo contrastivo, no genera texto; el riesgo equivalente es asignar alta similitud a etiquetas no relacionadas cuando el concepto ha sido suprimido.
- Idioma: solo inglés; los prompts en otros idiomas pueden degradar la alineación.
- Licencia MIT, que permite uso comercial, pero el autor declara el checkpoint como referencia de investigación; conviene validar el comportamiento en el dominio de producción antes de desplegarlo.
- No se documentan sesgos demográficos ni de representación más allá de la evaluación sobre CIFAR-100.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-CLIP-ViT-L-14-ConceptUnlearn-CIFAR5
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Dataset de evaluación: https://huggingface.co/datasets/uoft-cs/cifar100
- Paper, blog o repositorio del método CCUP: no disponible en la información proporcionada
- Demo o Space asociado: no disponible en la información proporcionada
