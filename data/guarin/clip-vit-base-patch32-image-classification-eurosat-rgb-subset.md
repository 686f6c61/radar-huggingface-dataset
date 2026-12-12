# guarin/clip-vit-base-patch32-image-classification-eurosat-rgb-subset

## Resumen

El modelo `guarin/clip-vit-base-patch32-image-classification-eurosat-rgb-subset` es un ajuste fino (fine-tuning) del conocido CLIP ViT-B/32 de OpenAI, especializado en clasificación de imágenes de satélite. Lo publica el usuario de Hugging Face "guarin" y está pensado para la tarea de clasificación de escenas en el conjunto de datos EuroSAT en su variante RGB, un benchmark habitual de teledetección con diez clases de cobertura del suelo (bosque, cultivo, urbano, etc.).

Arquitectura y tamano son los del CLIP ViT-B/32 original: un transformer de vision con parches de 32x32 y aproximadamente 87,5 millones de parametros totales, acoplado a un codificador de texto. El ajuste se ha realizado con Hugging Face Jobs sobre hardware `a10g-small` durante 500 pasos, con una tasa de aprendizaje de 5e-5, optimizador AdamW y scheduler coseno, según los hiperparámetros declarados en la model card.

Su relevancia es acotada y practica: demuestra un flujo de trabajo de fine-tuning rápido sobre un modelo base abierto, alcanzando un 97,65 % de accuracy en el conjunto de evaluación. No obstante, la información publicada es muy escasa (sin dataset especificado, sin licencia, sin idiomas, sin benchmarks formales), por lo que debe tratarse como un modelo experimental o de referencia más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (transformer de vision con patch de 32x32 + codificador de texto) |
| Parametros totales | 87.463.690 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica contexto de texto largo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion a 8/4 bits mediante herramientas externas, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura CLIP ViT-B/32 de OpenAI: un Vision Transformer de base con parches de 32x32 píxeles que proyecta la imagen a un espacio embedding de dimensión 512, alineado con un codificador de texto mediante aprendizaje contrastivo. En este caso, el fine-tuning se ha orientado a la clasificación supervisada de imágenes, no a la recuperación imagen-texto, por lo que la cabeza de clasificación se ha adaptado al conjunto EuroSAT RGB.

El entrenamiento se realizó con Hugging Face Jobs sobre hardware `a10g-small`, con los siguientes hiperparámetros: learning rate 5e-5, batch de entrenamiento 64, batch de evaluación 128, semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8, scheduler coseno con warmup del 10 %, y 500 pasos totales. La model card no especifica el número de tokens ni la composición del dataset de entrenamiento, y no menciona el uso de RLHF, DPO ni técnicas de alineación adicionales. Tampoco se documenta ninguna innovación técnica más allá del fine-tuning estándar.

## Capacidades

- Clasificación de imágenes de satélite en las diez clases de EuroSAT (variante RGB).
- Extracción de características visuales mediante el codificador ViT-B/32, reutilizable para otras tareas de visión.
- Capacidad de zero-shot y few-shot heredada del CLIP base, aunque no evaluada ni documentada por el autor.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni de generación de texto.
- No se documenta modo "thinking", visión de vídeo, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de cobertura del suelo en imágenes Sentinel-2: el modelo puede etiquetar escenas en las diez categorías de EuroSAT, útil para estudios de cambio de uso del suelo a pequeña escala.
- Prototipado rápido de pipelines de teledetección: al ser un fine-tuning ligero sobre CLIP ViT-B/32, sirve como línea base para comparar con modelos más grandes o especializados.
- Etiquetado asistido de imágenes satelitales: puede pre-etiquetar grandes lotes de imágenes para revisión humana posterior, reduciendo el coste de anotación.
- Monitorización agrícola: clasificación de cultivos frente a otras coberturas en imágenes RGB, como primer filtro en sistemas de seguimiento de parcelas.
- Docencia y experimentación: ejemplo reproducible de fine-tuning con Hugging Face Jobs y `Trainer`, útil para aprender el flujo completo de entrenamiento y evaluación.
- Integración en demos de Hugging Face Spaces: el modelo es compatible con `endpoints_compatible` y puede desplegarse como endpoint de inferencia para pruebas de clasificación de imágenes.
- Evaluación comparativa de modelos de visión: sirve como referencia de accuracy (97,65 %) frente a otros fine-tunings de CLIP sobre EuroSAT.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación, extraídos de la tabla de entrenamiento:

| Metrica | Valor |
|---|---|
| Loss de evaluacion | 0,0770 |
| Accuracy de evaluacion | 0,9765 (97,65 %) |

Evolución durante el entrenamiento (selección de pasos):

| Paso | Loss de validacion | Accuracy |
|---|---|---|
| 50 | 0,3002 | 0,9125 |
| 100 | 0,2235 | 0,9280 |
| 200 | 0,1100 | 0,9655 |
| 300 | 0,1261 | 0,9605 |
| 400 | 0,0820 | 0,9750 |
| 500 | 0,0770 | 0,9765 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones formales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 350 MB en fp32 (87,5 M de parámetros), alrededor de 175 MB en fp16 y unos 90 MB en int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una `a10g-small` (24 GB), pero la inferencia no requiere ese nivel.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, endpoints de Hugging Face (el modelo es `endpoints_compatible`), y exportación a ONNX o TorchScript para servir con FastAPI o similar. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en EuroSAT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| guarin/clip-vit-base-patch32-image-classification-eurosat-rgb-subset | 87,5 M | no aplica | 97,65 % (eval. del autor) | no disponible | Hugging Face |
| openai/clip-vit-base-patch32 (base) | 87,5 M | no aplica | no disponible (zero-shot, sin fine-tuning) | MIT (según el modelo base) | Hugging Face |
| Otros fine-tunings de CLIP sobre EuroSAT | variable | no aplica | no disponible | variable | Hugging Face |

La comparación cuantitativa con alternativas no es posible con la información disponible, ya que el autor no publica comparaciones ni el dataset exacto de evaluación. El modelo base CLIP ViT-B/32 de OpenAI es la referencia natural, pero sus resultados en EuroSAT dependen del protocolo de evaluación y no se documentan aquí.

## Limitaciones y advertencias

- La model card no especifica el dataset de entrenamiento ni el de evaluación, por lo que no se puede verificar que la accuracy del 97,65 % sea representativa de un conjunto independiente.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de usarlo en producción.
- No se documentan sesgos conocidos, pero al ser un fine-tuning sobre EuroSAT RGB, hereda los sesgos de ese dataset (predominantemente europeo y con condiciones de iluminación concretas).
- Riesgo de alucinación: en clasificación de imágenes, el equivalente es la asignación segura de una clase incorrecta; sin calibración documentada, no se recomienda usar las probabilidades como medida de confianza.
- Limitaciones de idioma: no aplica, ya que el modelo no genera texto; el codificador de texto heredado de CLIP está entrenado principalmente en inglés.
- Limitaciones de contexto: no aplica contexto de texto, pero el modelo está especializado en imágenes de 224x224 píxeles y en las diez clases de EuroSAT; su rendimiento fuera de ese dominio no está evaluado.
- Caveat para producción: el modelo se entrenó con solo 500 pasos y sin documentación del dataset; conviene validarlo en el dominio objetivo antes de desplegarlo.
- La información de la model card es auto-generada y el autor no ha completado las secciones de descripción, usos previstos ni datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guarin/clip-vit-base-patch32-image-classification-eurosat-rgb-subset
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch32
- Paper de CLIP: https://arxiv.org/abs/2103.00020
- Dataset EuroSAT: https://arxiv.org/abs/1709.00029
- Documentación de Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
- Documentación de Transformers para clasificación de imágenes: https://huggingface.co/docs/transformers/tasks/image_classification
