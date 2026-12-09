# mariambhd/drone-qwen2vl-2b-distilled-alpha05-lora-7class

## Resumen

El modelo `mariambhd/drone-qwen2vl-2b-distilled-alpha05-lora-7class` es un adaptador LoRA para el modelo base Qwen2-VL-2B-Instruct, desarrollado por el usuario mariambhd. No se trata de un modelo completo, sino de un ajuste fino mediante PEFT que especializa el modelo multimodal Qwen2-VL-2B en el reconocimiento de acciones humanas captadas desde drones, clasificando cada vídeo en una de siete categorías: atacar, golpear, patear, aplaudir, saludar con la mano, caminar y correr.

El adaptador se ha generado mediante destilación de conocimiento a nivel de respuesta (hard-label distillation) desde un modelo profesor de mayor tamaño, Qwen2.5-VL-3B, que a su vez incorpora otro adaptador LoRA del mismo autor. La pérdida combina la entropía cruzada contra la etiqueta real y contra la etiqueta del profesor con un factor alpha de 0,5. El resultado es un estudiante de 2B parámetros que hereda parte de la capacidad del profesor con un coste computacional menor.

La relevancia de esta ficha es acotada: se trata de un adaptador experimental con 9 descargas y sin licencia declarada, orientado a un dominio muy específico (vídeo aéreo de acciones humanas). Su interés reside en la técnica de destilación aplicada a modelos vision-language y en el pipeline de clasificación de vídeo con Qwen2-VL, más que en un uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer vision-language Qwen2-VL (adaptador PEFT) |
| Parametros totales | No disponible (el modelo base Qwen2-VL-2B tiene 2 000 millones; el adaptador LoRA no declara su recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (entrenado en fp16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen2-VL-2B-Instruct |
| Clases de salida | 7: attacking, hitting, kicking, clapping, waving, walking, running |
| Entrada de video | 16 frames para hitting/clapping/walking/running; 8 frames para kicking/attacking/waving; redimensionado a 448x252 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2-VL-2B-Instruct, un modelo vision-language que procesa imágenes y vídeo mediante un codificador visual conectado a un decoder de lenguaje. El ajuste es un LoRA en fp16, no un reentrenamiento completo, por lo que la arquitectura subyacente es la del modelo base y el adaptador solo modifica un subconjunto de pesos.

El entrenamiento emplea destilación de conocimiento a nivel de respuesta. El profesor es Qwen2.5-VL-3B con el adaptador `mariambhd/drone-qwen25vl-3b-lora-7class` en fp16, y el estudiante es Qwen2-VL-2B con LoRA. La función de pérdida es `(1 - alpha) * CE(etiqueta real) + alpha * CE(etiqueta del profesor)` con alpha = 0,5, es decir, un equilibrio a partes iguales entre supervisión dura real y supervisión del profesor. La mejor época según pérdida de validación fue la 1. La partición de datos sigue el fold 3 del profesor: sujetos de entrenamiento [1, 2, 5, 6, 7, 9, 10], validación [3] y test [4, 8], con los sujetos de test no vistos por ninguno de los dos modelos. No se especifica el número de tokens ni la composición completa del dataset de vídeo.

## Capacidades

- Clasificación de acciones humanas en vídeo aéreo (grabado con dron) en 7 categorías discretas.
- Procesamiento multimodal de vídeo: extracción de frames y razonamiento visual sobre ellos mediante el modelo base Qwen2-VL.
- Reconocimiento de acciones de interacción física (attacking, hitting, kicking) y de movimiento (walking, running) y gestos (clapping, waving).
- Inferencia con distinto número de frames según la clase (8 o 16 frames).
- Capacidades generales heredadas del modelo base Qwen2-VL-2B (descripción de imágenes, respuesta a prompts de texto), aunque el adaptador está especializado y puede degradar el comportamiento general.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento específico en el adaptador.

## Casos de uso

- Monitorización de seguridad en espacios con dron: el adaptador clasifica acciones como agresiones (attacking, hitting, kicking) en secuencias aéreas, útil para sistemas de alerta temprana en recintos vigilados.
- Análisis de comportamiento en eventos multitudinarios: detección de carreras, aglomeraciones o gestos (waving, clapping) para estimar el estado de una multitud desde una perspectiva aérea.
- Investigación en visión por computador aérea: base para experimentos de destilación de modelos vision-language en dominios de vídeo con pocos datos, comparando profesor de 3B frente a estudiante de 2B.
- Automatización de anotación de datasets de vídeo con dron: preetiquetado de clips en las 7 clases para reducir el trabajo manual de etiquetado antes de revisión humana.
- Vigilancia de perímetros industriales o agrícolas: clasificación de actividad humana (caminar, correr, gestos) en grabaciones de dron para detectar intrusiones o comportamientos anómalos.
- Prototipado de pipelines de vídeo-comprensión: al ser un adaptador ligero sobre un modelo de 2B, permite iterar rápidamente en entornos con recursos limitados antes de escalar a modelos mayores.
- Docencia y demostraciones de PEFT: ejemplo práctico de cómo aplicar LoRA y destilación hard-label sobre un modelo multimodal para una tarea de clasificación cerrada.

## Benchmarks y rendimiento

Resultados de test sobre los sujetos [4, 8] según la model card:

| Modelo | Accuracy | Macro F1 | Weighted F1 |
|---|---|---|---|
| Profesor (Qwen2.5-VL-3B + LoRA) | 95,00% | 96,43% | 95,00% |
| Estudiante (Qwen2-VL-2B + este adaptador) | 80,00% | 69,63% | 77,48% |

Tiempo medio de inferencia: 2,58 s por vídeo. El propio autor advierte que el conjunto de test es pequeño (2 sujetos), por lo que las diferencias no son estadísticamente fiables. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es mínimo; el coste real lo determina el modelo base Qwen2-VL-2B en fp16, que requiere aproximadamente 4-5 GB de VRAM para los pesos, más memoria para el procesador visual y los frames de vídeo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o RTX 4090 ofrecen margen amplio y mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en GPUs de 8 GB puede requerir cuantización o reducir el lote.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card), potencialmente vLLM o TGI si se fusiona el adaptador con el modelo base; llama.cpp/Ollama no están documentados para este adaptador.
- Latencia: 2,58 s por vídeo según la model card, medida en el entorno del autor (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2-VL-2B + LoRA) | 2B (base) | No disponible | 80,00% accuracy / 69,63% macro F1 | No disponible | Hugging Face, 9 descargas |
| Profesor Qwen2.5-VL-3B + LoRA `mariambhd/drone-qwen25vl-3b-lora-7class` | 3B (base) | No disponible | 95,00% accuracy / 96,43% macro F1 | No disponible | Hugging Face |
| Qwen2-VL-2B-Instruct (base, sin adaptador) | 2B | No disponible | No disponible | No disponible en esta ficha | Hugging Face (oficial Qwen) |

No se dispone de datos de otros modelos comparables de clasificación de acciones en vídeo aéreo en la información proporcionada.

## Limitaciones y advertencias

- Conjunto de test muy reducido (2 sujetos, [4, 8]); las métricas no son estadísticamente robustas y no deben extrapolarse sin validación adicional.
- Brecha notable entre profesor y estudiante (95% frente a 80% de accuracy; macro F1 cae de 96,43% a 69,63%), lo que sugiere desequilibrio entre clases en el estudiante.
- Solo 7 clases cerradas; no reconoce acciones fuera de ese conjunto y puede forzar una etiqueta incorrecta ante entradas fuera de distribución.
- El adaptador está especializado y puede degradar las capacidades generales del modelo base Qwen2-VL-2B.
- Requiere replicar exactamente el prompt, el número de frames (8 o 16 según clase) y el redimensionado a 448x252 del entrenamiento; desviarse de ello puede alterar los resultados.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y respetar la licencia del modelo base Qwen2-VL-2B.
- Riesgo de alucinación inherente a los modelos vision-language, especialmente con frames ambiguos o baja resolución aérea.
- Sin información sobre sesgos demográficos, condiciones de iluminación o tipos de dron empleados en el entrenamiento.
- El repositorio ocupa 0.0 GB según la plataforma, lo que puede indicar pesos no subidos o un tamaño mínimo; conviene verificar la integridad de los archivos antes de usarlo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mariambhd/drone-qwen2vl-2b-distilled-alpha05-lora-7class
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Adaptador profesor: https://huggingface.co/mariambhd/drone-qwen25vl-3b-lora-7class
- Repositorio del modelo profesor base (Qwen2.5-VL-3B): https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
