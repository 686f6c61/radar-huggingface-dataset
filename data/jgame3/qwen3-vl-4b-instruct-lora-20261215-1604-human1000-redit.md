# JGame3/qwen3-vl-4b-instruct-lora-20261215-1604-human1000-redit

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-VL-4B-Instruct`, un modelo multimodal de visión y lenguaje de 4.000 millones de parámetros desarrollado por Alibaba Qwen. El adaptador ha sido creado por el usuario JGame3 y está orientado a una tarea muy concreta: la evaluación crítica de gráficos estadísticos, generando comentarios en alemán sobre defectos de diseño, etiquetado, escalas y legibilidad de visualizaciones de datos.

El adaptador se entrenó con un conjunto de datos propio compuesto por anotaciones humanas (`human-label-graphs-generated-1` y `human-label-graphs-redit-1`), con 1.229 ejemplos de entrenamiento, 217 de validación y 165 de test, durante 3 épocas y 231 pasos. El resultado es un ajuste fino ligero (0,3 GB de pesos) que especializa al modelo base para emitir críticas concisas sobre gráficos, sin modificar la arquitectura del modelo subyacente.

Su relevancia es acotada: no es un modelo generalista, sino un experimento de ajuste fino con fines de investigación o demostración. La ausencia de licencia declarada, de idiomas especificados y de benchmarks públicos limita su uso en producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (adaptador LoRA sobre Qwen3-VL-4B-Instruct) |
| Parametros totales | 4.000 millones en el modelo base; el adaptador LoRA ocupa 0,3 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; el adaptador puede combinarse con el base en bf16) |
| Idiomas soportados | No disponibles oficialmente; las evaluaciones muestran respuestas en alemán |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-VL-4B-Instruct`, un transformer multimodal de la familia Qwen3-VL que procesa entradas de imagen y texto. El ajuste fino emplea LoRA con rango 32, alpha 64 y dropout 0,05, en precisión bf16, con tasa de aprendizaje 0,0002 y programación coseno. El entrenamiento se realizó con tamaño de lote efectivo 16 (2 × 8 de acumulación en una sola GPU) durante 3 épocas y 231 pasos, con una duración total de 0,77 horas.

Los datos de entrenamiento provienen de anotaciones humanas sobre gráficos: 1.229 ejemplos de entrenamiento, 217 de validación y 165 de test, con particiones de validación y test del 10 % cada una. El mejor checkpoint (paso 160) alcanzó un eval-loss de 1,4603 y una token-accuracy de 0,6668; el último paso registró un eval-loss de 1,5034 y una token-accuracy de 0,6700. El train-loss promedio fue de 1,2997 y el último valor registrado, 0,8817. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Evaluación crítica de gráficos estadísticos: identifica defectos como ejes invertidos, escalas no lineales, leyendas recortadas, títulos ausentes, unidades faltantes y problemas de legibilidad.
- Generación de texto en alemán: las respuestas de evaluación están redactadas en alemán.
- Comprensión de imágenes: hereda las capacidades de visión del modelo base Qwen3-VL-4B-Instruct.
- Razonamiento multimodal de un solo turno: las evaluaciones muestran respuestas directas y concisas, sin cadenas de razonamiento extensas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no documentadas; las únicas evidencias son respuestas en alemán.
- Modo de pensamiento (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Control de calidad editorial de visualizaciones: el adaptador puede revisar automáticamente gráficos antes de su publicación, señalando ejes invertidos, leyendas recortadas o unidades ausentes, como se observa en las evaluaciones con imágenes de test.
- Asistencia a redactores de datos: un periodista o analista puede subir un gráfico y recibir una lista breve de problemas de diseño, acelerando la revisión antes de publicar.
- Auditoría de informes corporativos: en un entorno empresarial, el modelo puede revisar gráficos de informes financieros o de sostenibilidad para detectar escalas engañosas o etiquetado ambiguo.
- Educación en visualización de datos: el adaptador puede usarse como herramienta docente para que estudiantes reciban comentarios automáticos sobre sus gráficos y aprendan buenas prácticas.
- Filtrado previo en pipelines de datos: integrado en un flujo de ingesta de informes, el modelo puede marcar gráficos problemáticos para revisión humana, reduciendo el volumen de revisión manual.
- Investigación sobre evaluación automática de gráficos: el adaptador sirve como punto de partida para experimentos de fine-tuning sobre tareas de crítica visual, dado que el repositorio documenta hiperparámetros y resultados de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son las métricas de entrenamiento y evaluación del adaptador:

| Metrica | Valor |
|---|---|
| Eval-loss (mejor checkpoint, paso 160) | 1,4603 |
| Eval-loss (último paso) | 1,5034 |
| Eval token-accuracy (último paso) | 0,6700 |
| Train-loss (promedio) | 1,2997 |
| Train-loss (último log) | 0,8817 |
| Epocas / pasos | 3,00 / 231 |
| Duracion del entrenamiento | 0,77 h |
| Tamano del dataset (train/val/test) | 1229 / 217 / 165 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-VL-4B-Instruct en bf16 requiere aproximadamente 8-10 GB de VRAM; con cuantización de 4 bits, alrededor de 3-4 GB. El adaptador LoRA añade una sobrecarga mínima (0,3 GB en disco).
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para inferencia en bf16 sin cuantizar; RTX 3090, RTX 4080 o GPUs con 8-12 GB de VRAM para cuantización en 4 bits.
- Cabe en GPU de consumo: sí, en GPUs con al menos 8 GB de VRAM en bf16 o 4 GB en cuantización de 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles con el modelo base; el adaptador PEFT puede cargarse con la librería `peft` o fusionarse con los pesos base antes de desplegar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JGame3/qwen3-vl-4b-instruct-lora-20261215-1604-human1000-redit | 4B (base) + LoRA | No disponible | Eval-loss 1,4603; token-accuracy 0,6700 | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-VL-4B-Instruct | 4B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base oficial) |
| Alternativas de 4B multimodales (p. ej., Llama 3.2 11B Vision, Phi-3.5 Vision) | 4-11B | Variable | No comparable sin datos | Variable | Hugging Face |

No se dispone de datos de benchmarks públicos para comparar este adaptador con alternativas de la misma categoría. La comparación se limita al modelo base y a alternativas multimodales de tamaño similar, sin métricas homogéneas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento con anotaciones humanas en alemán puede introducir sesgos culturales o de estilo editorial específicos del conjunto de datos.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje; las evaluaciones muestran respuestas que a veces no coinciden con la referencia (por ejemplo, en el caso `00129_curated_01915`, el modelo señala un eje invertido que la referencia no menciona).
- Limitaciones de contexto o idioma: el idioma de entrenamiento es el alemán; no hay evidencia de soporte multilingüe. La longitud de contexto no está documentada.
- Restricciones de licencia para uso comercial: la licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad. La evaluación se basa en 10 imágenes de test con decodificación greedy, una muestra pequeña. El adaptador está especializado en una tarea muy concreta (crítica de gráficos en alemán) y no debe usarse como modelo generalista.
- Dependencia del modelo base: el adaptador requiere cargar `Qwen/Qwen3-VL-4B-Instruct`; cualquier cambio en el modelo base o en su licencia afecta al uso del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/JGame3/qwen3-vl-4b-instruct-lora-20261215-1604-human1000-redit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de anotaciones humanas: https://huggingface.co/datasets/JGame3/human-label-graphs-generated-1
- Dataset de anotaciones redit: https://huggingface.co/datasets/JGame3/human-label-graphs-redit-1
