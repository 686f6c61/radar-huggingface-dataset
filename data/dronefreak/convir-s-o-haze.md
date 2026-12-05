# dronefreak/convir-s-o-haze

## Resumen

ConvIR-S entrenado sobre O-Haze es un checkpoint de restauración de imagen especializado en eliminación de niebla (dehazing) de una sola imagen. Forma parte de la familia ConvIR, presentada en el artículo "Revitalizing Convolutional Network for Image Restoration" (IEEE TPAMI 2024) por Yuning Cui y colaboradores. Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que redistribuye los pesos oficiales sin modificarlos, añadiendo una copia en safetensors, un `config.json` y una evaluación independiente reproducible.

El modelo resuelve el problema de recuperar una escena limpia a partir de una imagen degradada por niebla real, un caso especialmente difícil porque la niebla atmosférica no sigue un modelo físico simple y varía con la profundidad. Con solo 5,53 millones de parámetros, ConvIR-S es un modelo pequeño y puramente convolucional pensado para despliegue en producción con requisitos de cómputo modestos, en contraste con los enfoques basados en transformers o difusión que dominan la restauración de imagen actual.

Su relevancia radica en que demuestra que una arquitectura convolucional bien diseñada, con atención multi-escala sobre características agrupadas, puede igualar o superar a modelos mucho más grandes en tareas de restauración. El checkpoint está entrenado específicamente sobre el conjunto O-Haze (NTIRE 2018), compuesto por 45 pares reales de imágenes con y sin niebla capturadas con una máquina de niebla, lo que limita su generalización pero lo hace muy adecuado para ese dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-S (U-Net convolucional de tres escalas, multi-input multi-output) |
| Parametros totales | 5.533.097 (5,53 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en FP32; admite cuantizacion estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint original PyTorch (`ohaze-small.pkl`) |

## Arquitectura y entrenamiento

ConvIR-S es una red puramente convolucional con estructura de U-Net a tres escalas. La imagen de entrada se procesa simultáneamente a resolución completa, a 1/2 y a 1/4, y la red predice un residuo en cada escala, devolviendo tres salidas (la última es la de resolución completa). El último bloque residual de cada etapa incorpora una capa de agrupación profunda: las características se agrupan por factores de 8, 4 y 2 y pasan por kernels de forma múltiple que combinan filtros cuadrados dependientes de la entrada con atención en franjas horizontales y verticales, separando contenido de baja y alta frecuencia. La variante small usa 4 bloques residuales por etapa, frente a 8 en base y 16 en large.

El entrenamiento se realizó sobre O-Haze (NTIRE 2018), un conjunto de 45 pares reales de imágenes con y sin niebla generadas con una máquina de niebla, reservando las imágenes 41 a 45 como conjunto de test. No se documenta en la información disponible el número de tokens ni la composición exacta del dataset más allá de esos 45 pares, ni si hubo fases de refinamiento posteriores. La innovación técnica principal es el mecanismo de pooling multi-forma con atención por franjas, que permite al modelo capturar dependencias de largo alcance sin recurrir a self-attention cuadrática.

## Capacidades

- Eliminación de niebla en imágenes individuales (single image dehazing) a resolución completa.
- Restauración de imagen de tipo image-to-image con salida a tres escalas (1/4, 1/2 y resolución completa).
- Procesamiento de imágenes de gran tamaño (el conjunto de test ronda los 4.600 x 3.000 píxeles) mediante padding reflectante a múltiplos de 32.
- No soporta tool calling ni function calling: es un modelo de visión puro, sin interfaz de texto.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües: no procesa lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades más allá del dehazing.

## Casos de uso

- Restauración de fotografías aéreas y de dron: el modelo está entrenado sobre imágenes de escenas reales con niebla y puede limpiar capturas de UAV para fotogrametría o inspección, donde la niebla degrada la calidad de la reconstrucción 3D.
- Preprocesado en pipelines de visión por computador: aplicar dehazing antes de detección de objetos o segmentación mejora la precisión de modelos downstream en condiciones de baja visibilidad.
- Vigilancia y monitorización remota: limpiar imágenes de cámaras de tráfico o seguridad en días con niebla para facilitar la lectura de matrículas o la identificación de incidentes.
- Restauración fotográfica de paisajes: mejorar fotografías de exterior tomadas con niebla real para uso editorial o archivo, aprovechando que el modelo preserva detalle a resolución completa.
- Investigación en restauración de imagen: servir como baseline reproducible y ligero (5,53 M de parámetros) para comparar nuevas arquitecturas de dehazing con las métricas oficiales ya replicadas.
- Despliegue en dispositivos con recursos limitados: al ser un modelo convolucional pequeño, puede ejecutarse en GPUs de consumo o incluso en CPU para procesamiento por lotes de imágenes de tamaño moderado.
- Generación de datos sintéticos controlados: usar la salida limpia como referencia para estudiar el efecto de la niebla en algoritmos de percepción.

## Benchmarks y rendimiento

Resultados sobre las imágenes 41-45 de O-Haze (5 pares, resolución completa), según la evaluación independiente del espejo:

| Metrica | Valor reportado en README oficial | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 25,25 | 25,25 |
| SSIM | 0,784 | 0,937 (con average-pooling de `eval.py`); 0,79 a resolución completa |

El PSNR coincide con el README oficial. La discrepancia en SSIM se debe a que el `eval.py` oficial aplica average-pooling a las imágenes (de unos 4.600 x 3.000) antes de calcular SSIM, mientras que el valor del README parece provenir de una configuración distinta. No se han publicado en la información disponible resultados comparativos con otros modelos en esta misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para imágenes de tamaño moderado en FP32; para imágenes de ~4.600 x 3.000 el consumo crece por las activaciones intermedias a varias escalas, aunque sigue siendo manejable en GPUs de 8 GB o más.
- GPU recomendadas: cualquier GPU moderna con al menos 4-8 GB de VRAM; A100, H100, RTX 4090, RTX 3090 o RTX 3060 son suficientes. También funciona en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más, dado el reducido número de parámetros.
- Opciones de despliegue: PyTorch nativo (código oficial de ConvIR); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | PSNR O-Haze | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvIR-S (este) | 5,53 M | Dehazing imagen | 25,25 dB | MIT | Hugging Face (espejo) |
| ConvIR-B | no disponible | Dehazing imagen | no disponible | MIT | Repositorio oficial |
| ConvIR-L | no disponible | Dehazing imagen | no disponible | MIT | Repositorio oficial |
| Otros modelos de dehazing (p. ej. basados en transformers) | no disponible | Dehazing imagen | no disponible | variable | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos sobre O-Haze para establecer una comparación cuantitativa fiable. Las variantes base y large de ConvIR existen en el repositorio oficial, pero sus métricas no se detallan aquí.

## Limitaciones y advertencias

- Generalización limitada: O-Haze contiene solo 45 pares de una única configuración de máquina de niebla, por lo que el rendimiento puede degradarse con otros tipos de niebla (nocturna, densa, industrial o sintética).
- Riesgo de artefactos y alucinación visual: como todo modelo de restauración, puede inventar texturas o colores plausibles en regiones muy degradadas donde la información original se ha perdido.
- Sesgo de dominio: entrenado sobre escenas diurnas de exterior; su comportamiento en interiores, retratos o imágenes nocturnas no está validado.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación, pero el espejo no es oficial y no ofrece garantías del autor original.
- Dependencia del código externo: requiere clonar el repositorio oficial de ConvIR para cargar la arquitectura; el espejo solo distribuye pesos, no código de inferencia.
- Tamaño de entrada: las dimensiones deben rellenarse a múltiplos de 32 con padding reflectante, lo que exige pasos de pre y postprocesado manuales.
- Sin soporte de texto ni agentes: no es adecuado para tareas de lenguaje, tool calling o razonamiento multi-paso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/convir-s-o-haze
- Código oficial de ConvIR: https://github.com/c-yn/ConvIR
- Artículo (IEEE TPAMI 2024): https://ieeexplore.ieee.org/abstract/document/10571568
- Dataset O-Haze en el Hub: https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Espejo ConvIR-S RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S CSD: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S Dense-Haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Librería pytorch-msssim: https://github.com/VainF/pytorch-msssim
