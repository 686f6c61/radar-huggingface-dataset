# dronefreak/oknet-dense-haze

## Resumen

OKNet dense-haze es un checkpoint de restauración de imagen especializado en deshazing (eliminación de niebla) sobre el conjunto Dense-Haze (NTIRE 2019). Se trata de un espejo no oficial de los pesos originales del repositorio c-yn/OKNet, publicado por el usuario dronefreak. El modelo implementa la arquitectura Omni-Kernel Network (OKNet), presentada en el paper "Omni-Kernel Network for Image Restoration" (AAAI 2024), una red convolucional tipo U-Net a tres escalas con un módulo de núcleos ómnibus en el cuello de botella.

Con solo 4,72 millones de parámetros, el modelo logra un campo receptivo amplio gracias a la combinación de convoluciones depthwise de gran tamaño (63x63, 1x63 y 63x1) en la resolución más baja, una rama global que repondera características en el dominio de la frecuencia mediante FFT y una rama local 1x1. Está entrenado específicamente sobre las 55 parejas de imágenes reales con niebla del dataset Dense-Haze, generadas con máquina de niebla, reservando las imágenes 51-55 para evaluación.

El interés de este checkpoint radica en su tamaño reducido (4,72 M de parámetros, repo de 0,0 GB) y su licencia MIT, que lo hacen adecuado para experimentación e integración en pipelines de restauración de imagen con requisitos de cómputo muy bajos. No obstante, su entrenamiento sobre un único conjunto de datos muy pequeño limita su generalización a otros tipos de niebla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OKNet (Omni-Kernel Network), CNN tipo U-Net a tres escalas con módulo omni-kernel en el cuello de botella |
| Parametros totales | 4.722.857 (4,72 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y checkpoint original densehaze.pkl (state_dict en formato PyTorch) |

## Arquitectura y entrenamiento

OKNet es una red convolucional con estructura de U-Net de tres escalas, en estilo multi-entrada y multi-salida, que devuelve salidas a resolución 1/4, 1/2 y completa (siendo la última el resultado final). El componente distintivo es el módulo omni-kernel, situado en el cuello de botella a la resolución más baja, que integra tres ramas: una rama de núcleos grandes con convoluciones depthwise de 63x63, 1x63 y 63x1; una rama global que repondera las características en el dominio de la frecuencia mediante atención de canal basada en FFT y una etapa de gating frecuencial; y una rama local 1x1. Mantener los núcleos grandes en el cuello de botella permite obtener un campo receptivo amplio con solo 4,72 M de parámetros.

El entrenamiento se realizó sobre Dense-Haze (NTIRE 2019), un conjunto de 55 parejas de imágenes reales con y sin niebla capturadas con una máquina de niebla, reservando las imágenes 51-55 como conjunto de test. No se documenta en la información disponible el número de tokens ni la composición detallada del dataset más allá de esta descripción, ni si se emplearon técnicas de RLHF/DPO (no aplicables a un modelo de restauración de imagen). La evaluación del espejo se realizó con el código oficial: padding reflectivo a múltiplos de 4, recorte de la salida a resolución completa, PSNR calculado como 10*log10(1/MSE) sobre la salida recortada y SSIM con pytorch-msssim sobre imágenes promediadas por pooling.

## Capacidades

- Restauración de imagen: eliminación de niebla (dehazing) en imágenes individuales.
- Salida a resolución completa a partir de entrada RGB, con salidas intermedias a 1/4 y 1/2 de resolución.
- Procesamiento de imágenes de cualquier tamaño (con padding reflectivo a múltiplos de 4).
- Inferencia en CPU o GPU con un coste computacional muy bajo (4,72 M de parámetros).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües ni de texto.
- Sin modo de razonamiento (thinking), visión general, audio ni otras capacidades especiales más allá del dehazing.

## Casos de uso

- Restauración de imágenes aéreas o de drones: el modelo está entrenado sobre Dense-Haze, un dataset de escenas reales con niebla densa, por lo que puede aplicarse a la mejora de imágenes capturadas por UAV en condiciones de baja visibilidad, integrándose en un pipeline de preprocesado antes de tareas de detección o segmentación.
- Preprocesado en sistemas de vigilancia: eliminación de niebla en flujos de vídeo o imágenes fijas de cámaras de tráfico o seguridad para mejorar la visibilidad antes de un módulo de reconocimiento, dado el bajo coste de inferencia del modelo.
- Investigación en restauración de imagen: servir como baseline reproducible para comparar arquitecturas de dehazing, ya que el espejo incluye código de evaluación independiente y resultados medidos (PSNR 16,92, SSIM 0,643 en Dense-Haze 51-55).
- Prototipado rápido en entornos con recursos limitados: al tener 4,72 M de parámetros y licencia MIT, puede desplegarse en CPU o en GPUs de gama baja para experimentos de laboratorio o demos.
- Integración en pipelines de fotografía computacional: corrección de imágenes con niebla densa en aplicaciones de postprocesado, usando la salida a resolución completa del modelo.
- Docencia y formación: ejemplo didáctico de arquitectura CNN con módulo omni-kernel y evaluación PSNR/SSIM, reproducible con el código oficial y los pesos publicados.

## Benchmarks y rendimiento

| Conjunto de test | PSNR (dB) | SSIM | Fuente |
|---|---|---|---|
| Dense-Haze imágenes 51-55 (5 pares, resolución completa) | 16,92 | 0,643 | Medición del espejo con código oficial |

El README oficial no lista resultados por dataset (se encuentran en el paper AAAI, no transcritos en la model card). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para imágenes de tamaño moderado, dado el reducido número de parámetros (4,72 M) y la ausencia de atención de contexto largo.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el modelo con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (código oficial en github.com/c-yn/OKNet); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de imagen de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Test | PSNR / SSIM | Licencia |
|---|---|---|---|---|---|
| OKNet dense-haze (este) | 4,72 M | Dehazing | Dense-Haze | 16,92 / 0,643 | MIT |
| ConvIR-S dense-haze | 5,53 M | Dehazing | Dense-Haze | 17,45 / 0,648 | no disponible en la información |
| ConvIR-S NH-Haze | 5,53 M | Dehazing | NH-Haze | 20,65 / 0,806 | no disponible en la información |
| ConvIR-S I-Haze | 5,53 M | Dehazing | I-Haze | 21,95 / 0,888 | no disponible en la información |

Los datos de ConvIR-S provienen de la tabla de espejos del mismo autor (dronefreak), medidos con el código de evaluación de los autores originales. No se dispone de comparación con otros modelos de dehazing en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un único conjunto de datos (Dense-Haze, 55 pares de una sola configuración de máquina de niebla), por lo que se espera una generalización limitada a otros tipos de niebla.
- Riesgo de artefactos o resultados pobres fuera del dominio de entrenamiento (niebla sintética, escenas nocturnas, otros climas).
- El PSNR medido (16,92 dB) es bajo en términos absolutos, reflejo de la dificultad del conjunto Dense-Haze; no debe interpretarse como un modelo de propósito general.
- No se documentan sesgos específicos, pero al ser un modelo de imagen entrenado con datos limitados puede heredar sesgos de las escenas del dataset.
- Licencia MIT: permite uso comercial, pero el autor del espejo advierte que es un espejo no oficial; conviene verificar la procedencia de los pesos originales.
- No es un modelo de texto ni multimodal: no soporta idiomas, tool calling ni agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/oknet-dense-haze
- Repositorio oficial de código: https://github.com/c-yn/OKNet
- Paper (AAAI 2024): https://ojs.aaai.org/index.php/AAAI/article/view/27907
- Dataset Dense-Haze (espejo): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- pytorch-msssim: https://github.com/VainF/pytorch-msssim
