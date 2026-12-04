# gatheluck/raev2-k7-nyuv2-lora

## Resumen

RAEv2 K7 LoRA para estimación de profundidad métrica en NYUv2 es un conjunto de adaptadores LoRA publicados por el equipo Vision Model Baselines (cuenta `gatheluck`) como material reproducible del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*. No es un modelo generativo ni un transformer de lenguaje: es un adaptador de estimación de profundidad construido sobre un encoder DINOv3-L/16 fijo (pesos LVD-1689M), con un cabezal de profundidad y 96 matrices LoRA de rango 16 (alpha 16) sin fusionar.

El paquete contiene tres semillas de entrenamiento (seed 0, 1 y 2), cada una en un fichero safetensors independiente con 98 tensores: las 96 matrices LoRA y dos parámetros del cabezal de profundidad. El encoder lee las salidas de los bloques 11, 13, 15, 17, 19, 21 y 23 (lectura K7), lo que permite agregar características de múltiples profundidades de la red sin reentrenar el backbone.

Su relevancia es acotada pero clara: sirve como referencia reproducible para evaluar baselines de visión en la era del deep learning, y como ejemplo práctico de adaptación LoRA sobre DINOv3 para una tarea densa de regresión (profundidad métrica). El modelo base DINOv3-L/16 debe descargarse por separado y la licencia aplicable es la DINOv3 License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DINOv3-L/16 (ViT) con lectura K7 de bloques 11, 13, 15, 17, 19, 21 y 23 + cabezal de profundidad; adaptadores LoRA de rango 16 (alpha 16) |
| Parametros totales | No disponible (el repo pesa 0.0 GB; el backbone DINOv3-L/16 se distribuye aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen 224 × 224 según la evaluación reportada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | No disponible (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3-license) |
| Formato de pesos | safetensors (tres ficheros: `weights/seed-0.safetensors`, `seed-1.safetensors`, `seed-2.safetensors`) |

## Arquitectura y entrenamiento

El sistema combina un ViT DINOv3-L/16 preentrenado (LVD-1689M) congelado con un cabezal de profundidad y adaptadores LoRA de rango 16 insertados en el encoder. La lectura K7 toma las representaciones de siete bloques (11, 13, 15, 17, 19, 21 y 23) y las agrega antes del cabezal, de modo que el modelo explota características de varias etapas sin modificar los pesos del backbone. Cada checkpoint contiene 96 matrices LoRA no fusionadas más dos parámetros del cabezal, y se debe usar una semilla a la vez.

El entrenamiento se realizó sobre NYUv2 (Silberman et al., ECCV 2012) para profundidad métrica, con tres semillas independientes para estimar la variabilidad. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica a una tarea de regresión densa). La evaluación reportada es un RMSE de profundidad no alineada de 0,472 ± 0,002 m (media ± desviación estándar muestral entre las tres semillas) sobre las 654 imágenes originales de NYUv2; cada checkpoint empaquetado reprodujo cada píxel del mapa de profundidad nativo de 224 × 224 en tres imágenes reales de test, aunque la evaluación completa no se repitió para esta conversión.

## Capacidades

- Estimación de profundidad métrica densa a partir de una imagen RGB (salida de mapa de profundidad de 224 × 224 en la configuración evaluada).
- Lectura multi-bloque (K7) que combina características de siete capas del encoder DINOv3.
- Adaptación paramétrica eficiente: solo se entrenan los adaptadores LoRA y el cabezal, manteniendo el backbone congelado.
- Reproducibilidad multi-semilla: tres checkpoints independientes para medir varianza de entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni modo thinking; es un modelo puramente visual.
- No incluye visión general (detección, segmentación, VQA): la tarea es exclusivamente profundidad.

## Casos de uso

- Reproducción de baselines académicos: usar los tres checkpoints para replicar la Figura 3 del artículo y medir la varianza entre semillas en RMSE de profundidad sobre NYUv2.
- Evaluación comparativa de encoders: servir como referencia LoRA sobre DINOv3-L/16 frente a otros backbones (ViT, ConvNeXt) en tareas densas de interior.
- Prototipado de percepción 3D en interiores: estimar profundidad métrica en escenas indoor para robótica móvil o navegación asistida, usando el checkpoint de una semilla como punto de partida.
- Aumento de datos con profundidad: generar mapas de profundidad aproximados para imágenes RGB en pipelines de aumento o preentrenamiento de otros modelos.
- Investigación en adaptación eficiente: estudiar el efecto del rango LoRA (16) y la lectura K7 sobre el rendimiento en regresión densa, comparando con adaptadores de otro rango.
- Docencia y divulgación: ejemplo mínimo y reproducible de cómo cargar tensores safetensors, construir el adaptador y el cabezal, y evaluar una tarea de visión con licencia DINOv3.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| RMSE de profundidad no alineada | 0,472 ± 0,002 m | Media ± desviación estándar muestral entre tres semillas, NYUv2 original (654 imágenes) |
| Reproducción de píxeles | Cada píxel del mapa 224 × 224 nativo reproducido en 3 imágenes de test | Conversión empaquetada, no reevaluación completa |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del backbone DINOv3-L/16 (ViT grande) más los adaptadores LoRA y el cabezal.
- GPU recomendadas: no disponible; por el tamaño del backbone se espera que requiera GPU con memoria suficiente para un ViT-L, pero no se confirma en la información.
- ¿Cabe en GPU consumer? No disponible; no se especifica.
- Opciones de despliegue: carga manual con `safetensors.torch.load_file` y construcción del adaptador y cabezal según `task_config.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAEv2 K7 LoRA (este) | No disponible (backbone DINOv3-L/16 + LoRA r16) | Imagen 224 × 224 | Profundidad métrica | DINOv3 License | Hugging Face, 3 semillas |
| DINOv3-L/16 base (LVD-1689M) | No disponible en la información | No disponible | Representaciones visuales generales | DINOv3 License | Pesos separados (enlace en la model card) |
| Otros baselines de visión del artículo | No disponible | No disponible | Tareas densas de visión | No disponible | No disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas; la información proporcionada solo menciona el backbone DINOv3 y el artículo de referencia.

## Limitaciones y advertencias

- Licencia DINOv3: el uso comercial y la redistribución están sujetos a los términos de la DINOv3 License; revisar `LICENSE` y `NOTICE` antes de producción.
- Requiere descargar por separado el backbone DINOv3-L/16 fijo (LVD-1689M); el repo no incluye los pesos del encoder.
- Los adaptadores están sin fusionar: hay que construir el adaptador y el cabezal antes de asignar los parámetros entrenables, y usar una sola semilla a la vez.
- Evaluación limitada: el RMSE reportado proviene de la Figura 3 del artículo y no se reevaluó la conversión completa; solo se verificó la reproducción de píxeles en tres imágenes.
- Dominio restringido: entrenado y evaluado en NYUv2 (interiores); el rendimiento fuera de ese dominio no está caracterizado.
- Sin capacidades de lenguaje, tool calling ni agentes; no es adecuado para tareas de texto.
- Riesgo de sesgo y alucinación en el sentido de predicciones de profundidad erróneas en escenas fuera de distribución; no hay análisis de sesgos publicado en la información disponible.
- Resolución de salida fija de 224 × 224 en la configuración evaluada; puede requerir interpolación para otras resoluciones.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-nyuv2-lora
- Backbone DINOv3-L/16 LVD-1689M: https://huggingface.co/nyu-visionx/RAEv2-models/blob/213e3f0c7b94a496c29c6b385effd1b8fa47642b/encoders/dinov3/dinov3_vitl16_pretrain_lvd1689m-8aa4cbdd.pth
- Guía de evaluación: https://github.com/gatheluck/VisionModelBaselines/blob/main/docs/CVPR_ADAPTATION.md
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
- Licencia DINOv3 (referenciada en el repo como `LICENSE`): https://huggingface.co/gatheluck/raev2-k7-nyuv2-lora/blob/main/LICENSE
- Avisos de atribución (referenciado como `NOTICE`): https://huggingface.co/gatheluck/raev2-k7-nyuv2-lora/blob/main/NOTICE
