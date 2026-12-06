# lamao-ab/paligemma-blind-assist-lora-merged-v1

## Resumen

PaliGemma-BlindAssist es una adaptación del modelo visión-lenguaje `google/paligemma-3b-mix-224` de Google, publicada por el usuario lamao-ab, orientada a tareas de asistencia a personas ciegas y con baja visión. Concretamente, realiza respuesta visual a preguntas (VQA) y descripción de escenas (captioning) sobre imágenes tomadas por el propio usuario, un escenario característico del dataset VizWiz. El modelo se ha entrenado con LoRA (rank 8, alpha 16) sobre el modelo base y el adaptador se ha fusionado en un checkpoint autónomo en bfloat16, con 2.923.466.480 parámetros totales y un tamaño de repo de 5,9 GB.

La relevancia de esta ficha es doble. Por un lado, demuestra que un ajuste LoRA muy ligero (11,3 millones de parámetros entrenables, un 0,385 % del total) aplicado tanto al decodificador de lenguaje como al codificador visual SigLIP basta para mejorar de forma clara la tarea objetivo: el CIDEr-D en VizWiz-Captions test pasa de 60,17 a 104,37 y la precisión en VizWiz-VQA sube de 74,83 a 75,80. Por otro, el autor documenta con rigor el coste de esa especialización: una caída de 0,50 puntos en VQAv2 y de un 5 % relativo en COCO-Captions, además de un protocolo de evaluación con tres semillas y comparación frente a una variante QLoRA de 4 bits.

Se trata, por tanto, de un modelo de nicho (accesibilidad visual) con licencia Gemma, precisiones bfloat16 y una variante QLoRA pensada para despliegue en dispositivo. No es un modelo de propósito general ni compite en razonamiento o código: es un especialista de 3B parámetros con contexto visual de 224x224 píxeles y una ventana de secuencia de entrenamiento de 512 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (SigLIP como codificador de imagen + decodificador de lenguaje Gemma), adaptada con LoRA y fusionada |
| Parámetros totales | 2.923.466.480 (2,92 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana de inferencia; la secuencia máxima de entrenamiento fue de 512 tokens |
| Tipos de cuantización | El checkpoint publicado está en bfloat16; existe una variante QLoRA de 4 bits del mismo autor |
| Idiomas soportados | no disponible (la model card no los detalla; el modelo base PaliGemma está orientado principalmente al inglés) |
| Licencia | Gemma (términos de Google: https://ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/paligemma-3b-mix-224`, un vision-language transformer que combina un codificador de imagen SigLIP con un decodificador de lenguaje de la familia Gemma. Sobre esa base se aplicó un adaptador LoRA de rank 8, alpha 16 y dropout 0,05, con 11.298.816 parámetros entrenables (0,385 % del total). El adaptador no se limitó al decodificador: se aplicó a 126 módulos del modelo de lenguaje (`q/k/v/o_proj` y `gate/up/down_proj`, 9.805.824 parámetros) y también a 81 módulos del codificador visual (proyecciones `q/k/v` de SigLIP, 1.492.992 parámetros), lo que permite adaptar la representación visual a la tarea de accesibilidad. Tras el entrenamiento, el adaptador se fusionó en los pesos base, dando un checkpoint autónomo en bfloat16.

El entrenamiento usó los datasets VizWiz, con 137.678 ejemplos de entrenamiento y 27.569 de validación (semilla 123). La programación fue de 3 épocas (3.228 pasos), batch efectivo de 128 (16 x 8 de acumulación de gradientes), secuencia máxima de 512 tokens y optimizador `adamw_torch_fused` con LR 2e-4 y schedule coseno con warmup de 0,03. Se seleccionó el checkpoint 2152 (final de la época 2) por pérdida de validación. El pico de VRAM durante el entrenamiento fue de 53,1 GB. No se documentan fases de RLHF o DPO; el ajuste es supervisado sobre pares imagen-pregunta-respuesta y imagen-descripción. La innovación destacable es metodológica: el autor compara recetas LoRA y QLoRA con tres semillas y reporta intervalos pareados, además de distinguir explícitamente entre medidas de retención (COCO) y tests no usados en selección.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imágenes cotidianas, incluyendo preguntas de sí/no, numéricas y de otro tipo, con manejo explícito de preguntas sin respuesta posible (clase "unanswerable").
- Descripción de escenas (captioning) orientada a usuarios ciegos y con baja visión, con descripciones más largas y detalladas que el modelo base (10,19 palabras de media frente a 5,00).
- Procesamiento de imágenes de 224x224 píxeles, el tamaño nativo del modelo base.
- Comprensión de preguntas en lenguaje natural formuladas por el usuario, con un prompt de accesibilidad específico usado en la evaluación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües; el modelo base está orientado al inglés.
- No se documentan modos especiales como thinking mode, audio o vídeo.

## Casos de uso

- Asistencia a personas ciegas mediante descripción de escenas: el modelo genera descripciones de 10-11 palabras de media sobre una foto tomada por el usuario, un formato más informativo que el del modelo base y alineado con el estilo de referencia de VizWiz. Es adecuado porque se ha entrenado específicamente con imágenes y descripciones de ese dominio.
- Respuesta a preguntas sobre el entorno inmediato: un usuario fotografía un producto, un cartel o un obstáculo y pregunta "¿qué es esto?" o "¿cuántos hay?"; el modelo responde con la clase adecuada (sí/no, número u otro) y con un 97,73 % de acierto en preguntas sin respuesta en el conjunto de test, lo que reduce respuestas inventadas.
- Lectura asistida de documentos y etiquetas: aunque el modelo no es un OCR dedicado, puede responder preguntas sobre texto visible en la imagen dentro de los límites de resolución de 224x224; útil para etiquetas grandes y contextos controlados.
- Aplicaciones móviles de accesibilidad con backend remoto: al ser un checkpoint bfloat16 de 5,45 GB en memoria, se puede servir desde una GPU en la nube mediante Text Generation Inference o transformers, y la app móvil solo envía la imagen y la pregunta.
- Investigación en adaptación eficiente de modelos visión-lenguaje: el repositorio documenta con detalle la receta LoRA (módulos objetivo, rank, semillas, selección de checkpoint) y sirve como referencia reproducible para adaptar PaliGemma a dominios verticales con un 0,385 % de parámetros entrenables.
- Despliegue en dispositivo con la variante QLoRA: el autor indica que la versión de 4 bits es la pensada para ejecución local, mientras que este checkpoint bfloat16 no cabe en una Jetson Orin Nano de 8 GB (error de memoria al cargar); para hardware embebido debe usarse la variante QLoRA.
- Evaluación comparativa de recetas de ajuste: útil para equipos que quieran medir el compromiso entre especialización (mejora de +0,97 puntos en VizWiz-VQA y +44,2 CIDEr-D en captioning) y pérdida de rendimiento general (0,50 puntos en VQAv2 y 5 % relativo en COCO-Caps).

## Benchmarks y rendimiento

VizWiz-VQA (test):

| Modelo | Overall | Yes/No | Number | Other | Unans. |
|---|---|---|---|---|---|
| Base (prompt genérico) | 73,95 | 88,71 | 66,10 | 66,10 | 91,67 |
| Base (prompt de accesibilidad) | 74,83 | 87,16 | 64,63 | 66,40 | 94,52 |
| LoRA (media de 3 semillas) | 75,80 ±0,21 | 86,55 | 67,56 | 66,54 | 97,73 |
| Este checkpoint (semilla 123) | 76,05 | 85,44 | 65,77 | 66,89 | 98,05 |

VizWiz-Captions (test):

| Modelo | CIDEr-D | BLEU-4 | METEOR | ROUGE-L | Longitud |
|---|---|---|---|---|---|
| Base (prompt genérico) | 60,17 | 12,53 | 14,22 | 29,40 | 5,00 |
| Base (prompt de accesibilidad) | 25,01 | 0,48 | 7,00 | 15,67 | 1,83 |
| LoRA (media de 3 semillas) | 104,37 ±1,36 | 31,70 ±0,20 | 23,82 ±0,31 | 50,63 ±0,41 | 10,19 |
| Este checkpoint (semilla 123) | 105,37 | 31,80 | 24,09 | 50,93 | 10,31 |

VizWiz-Captions (validación):

| Modelo | CIDEr-D | BLEU-4 | METEOR | ROUGE-L | Longitud |
|---|---|---|---|---|---|
| Base (prompt genérico) | 55,31 | 12,07 | 14,08 | 28,76 | 5,03 |
| LoRA (media de 3 semillas) | 98,08 ±1,51 | 30,77 ±0,36 | 23,45 ±0,31 | 49,54 ±0,47 | 10,30 |
| Este checkpoint (semilla 123) | 99,16 | no disponible | no disponible | no disponible | no disponible |

VQAv2 (test-standard, prompt genérico):

| Modelo | Overall | Yes/No | Number | Other |
|---|---|---|---|---|
| Base | 81,65 | 94,74 | 67,53 | 73,49 |
| LoRA | 81,15 ±0,04 | 94,57 | 66,38 | 72,85 |

COCO-Captions (val2014, medida de retención, no test reservado):

| Modelo | CIDEr-D | BLEU-4 | METEOR | ROUGE-L | Longitud |
|---|---|---|---|---|---|
| Base | 131,21 | 31,96 | 30,62 | 59,17 | 12,40 |
| LoRA | 124,54 ±1,36 | 34,58 ±0,39 | 30,63 ±0,06 | 58,62 ±0,19 | 11,20 |

El autor señala que la diferencia entre las recetas LoRA y QLoRA es de 0,09 puntos en VizWiz-VQA (intervalo pareado del 95 % de -0,38 a +0,19) y de 1,35 CIDEr-D en VizWiz-Captions test, con QLoRA por debajo en todas las semillas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5,45 GB solo para los pesos, más memoria para activaciones y caché KV; en la práctica se recomienda al menos 8-10 GB de VRAM.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para servir el checkpoint bfloat16 con holgura; una RTX 3090 o 4080 también puede alojar los pesos, con menor margen.
- En GPU de consumo: cabe en tarjetas de 12 GB o más en bfloat16; en tarjetas de 8 GB conviene usar la variante QLoRA de 4 bits. El autor confirma que este checkpoint bfloat16 provoca error de memoria en una Jetson Orin Nano de 8 GB.
- Opciones de despliegue: transformers (librería declarada), Text Generation Inference (el repo está marcado como compatible con endpoints) y, para la variante cuantizada, llama.cpp u Ollama si se generan pesos GGUF (no se documenta su disponibilidad en la información proporcionada).
- Latencia y throughput: no disponibles en la información proporcionada.
- Entrenamiento: el pico de VRAM documentado fue de 53,1 GB, por lo que reproducir el ajuste requiere una GPU de 80 GB o configuraciones multi-GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaliGemma-BlindAssist (este) | 2,92 B | secuencia de entrenamiento 512 tokens | VQA y captioning de accesibilidad (VizWiz) | Gemma | Hugging Face, 63 descargas |
| google/paligemma-3b-mix-224 (base) | ~3 B | no disponible en la información | visión-lenguaje general | Gemma | Hugging Face |
| PaliGemma-BlindAssist QLoRA (mismo autor) | 2,92 B (4 bits) | igual que el base | misma tarea, pensado para dispositivo | Gemma | Hugging Face |

Frente al modelo base, este checkpoint mejora la tarea objetivo (VizWiz-VQA de 74,83 a 75,80 y CIDEr-D de 60,17 a 104,37 con prompt genérico) a costa de una ligera pérdida general (VQAv2 de 81,65 a 81,15 y COCO-Caps de 131,21 a 124,54). Frente a la variante QLoRA, las diferencias son pequeñas y dentro de la variabilidad entre semillas, pero QLoRA es la opción práctica para hardware embebido. No se dispone de comparación con otros modelos de accesibilidad en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre VizWiz, hereda la distribución de ese dataset (imágenes tomadas por usuarios ciegos, a menudo de baja calidad, desenfocadas o mal encuadradas).
- Alucinación: el modelo puede generar respuestas o descripciones incorrectas; la clase "unanswerable" alcanza un 98,05 % en este checkpoint, pero el 1,95 % restante de preguntas sin respuesta se responde de forma incorrecta, lo que en un contexto de accesibilidad es crítico.
- Contexto e idioma: la secuencia de entrenamiento es de 512 tokens y la imagen se procesa a 224x224, lo que limita la lectura de texto pequeño y escenas muy detalladas. No se documentan idiomas soportados; el base está orientado al inglés.
- Licencia: se rige por los términos de Gemma, que imponen restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de un despliegue en producción.
- Pérdida de rendimiento general: la especialización reduce VQAv2 en 0,50 puntos y COCO-Caps en un 5 % relativo; no es adecuado como modelo generalista.
- Métricas de retención: el autor advierte que COCO val2014 no es un test reservado (el 75,3 % son imágenes restval incluidas en los datos de entrenamiento del base), por lo que esa cifra no debe interpretarse como generalización pura.
- Hardware: el checkpoint bfloat16 no cabe en dispositivos de 8 GB como la Jetson Orin Nano; para despliegue embebido debe usarse la variante QLoRA.
- Madurez: el modelo tiene 63 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lamao-ab/paligemma-blind-assist-lora-merged-v1
- Modelo base: https://huggingface.co/google/paligemma-3b-mix-224
- Variante QLoRA del mismo autor: https://huggingface.co/lamao-ab/paligemma-blind-assist-qlora-merged-v1
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Dataset VizWiz: https://vizwiz.org/
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
