# Mohith202/brain-mri-uad-diffusion-repair

## Resumen

Brain-mri-uad-diffusion-repair es un conjunto de checkpoints para un sistema de detección no supervisada de anomalías en resonancia magnética cerebral (MRI) T1. Lo desarrolla Mohith202 en el contexto del proyecto "Unsupervised brain MRI anomaly segmentation with diffusion repairs", y su enfoque es generativo: se entrena un modelo de difusión únicamente con cerebros sanos y, en inferencia, se corrompe la imagen con ruido y se "repara"; los vóxeles donde la reparación difiere del original se puntúan como anómalos. La segmentación final combina el residuo SSIM, una máscara cerebral y un filtro de mediana 3D.

El repositorio no contiene un único modelo, sino cinco generadores: dos DDPM condicionales (68,7 M de parámetros, uno con lesiones sintéticas y otro sin ellas), dos generadores tipo Schroedinger bridge (7,3 M de parámetros, con y sin lesiones sintéticas) y un codificador SparK ResNet-50 (38,1 M) que sirve para inicializar el codificador de condición de los cDDPM. Cada uno se distribuye en tres puntos de entrenamiento (1200, 1600 y 2000 épocas), lo que permite comparar recetas y formulaciones.

Es relevante ahora porque cuantifica de forma controlada qué parte del rendimiento proviene de la formulación generativa y cuál del entrenamiento con lesiones sintéticas: según la propia model card, la mejora principal la aporta el entrenamiento con lesiones sintéticas, no el uso de bridges. El modelo es de investigación, opera solo con T1 y no está validado como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDPM condicional (UNet de OpenAI + codificador de condición SparK ResNet-50) y Schroedinger bridge image-to-image; inferencia 2D por cortes |
| Parametros totales | cDDPM: 68,7 M; SB: 7,3 M; codificador SparK: 38,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 96x96x50 vóxeles a 2 mm) |
| Tipos de cuantizacion | no disponible (checkpoints fp16 en PyTorch) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | cc-by-sa-3.0 |
| Formato de pesos | checkpoints PyTorch (.ckpt con state_dict, epoch, global_step, pytorch-lightning_version); tamaño del repo 2,0 GB |

## Arquitectura y entrenamiento

Los cDDPM usan una UNet de OpenAI que predice la imagen limpia con pérdida L1, condicionada por un codificador SparK ResNet-50 preentrenado con enmascaramiento (masked modelling). Los bridges son generadores image-to-image pequeños (7,3 M) que permiten uno o cuatro pasos de muestreo, lo que reduce mucho el coste de inferencia frente a los 1000 pasos de difusión del DDPM. El entrenamiento se hizo con cortes 2D, batch 32 (16 x 2 con acumulación de gradiente), Adam, learning rate 1e-4, fp16, semilla 3141, 1000 pasos de difusión y ruido simplex.

Los datos de entrenamiento son únicamente exploraciones T1 de sujetos sanos del dataset IXI (fold 0), con recorte 192x192x100 a 1 mm, remuestreo a 96x96x50 a 2 mm e intensidades reescaladas a 0-1 dentro de la máscara cerebral. Los modelos marcados como *fake* ven durante el entrenamiento cortes sanos con lesiones sintéticas pegadas. Hay una sola ejecución de entrenamiento y un solo fold por modelo. La innovación metodológica es el uso de la reparación generativa como señal de anomalía, con puntuación por residuo SSIM, máscara cerebral y filtro de mediana 3D, más el análisis de la dispersión de reparaciones (media de 10 muestras en cDDPM, una en bridges).

## Capacidades

- Segmentación no supervisada de anomalías en MRI cerebral T1: detecta tumores, infartos, lesiones de esclerosis múltiple e hiperintensidades de sustancia blanca sin haber visto patologías durante el entrenamiento.
- Reparación image-to-image de cortes 2D de cerebro: reconstruye la apariencia esperada de un cerebro sano a partir de una entrada ruidosa.
- Puntuación de anomalía por residuo SSIM entre la reparación y la entrada, con máscara cerebral y filtro de mediana 3D.
- Muestreo eficiente con Schroedinger bridge: uno o cuatro pasos de muestreo frente a los 1000 del DDPM.
- Entrenamiento con lesiones sintéticas como supervisión auxiliar, que mejora la detección de lesiones reales.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (modelo de imagen).
- Capacidades especiales: checkpoint por épocas (1200, 1600, 2000) para estudiar la evolución del rendimiento; verificación de integridad mediante SHA256SUMS y manifest.json.

## Casos de uso

- Investigación en detección no supervisada de anomalías: sirve como línea base reproducible para comparar recetas generativas (DDPM frente a bridges) y el efecto de las lesiones sintéticas, con checkpoints a tres épocas distintas.
- Preprocesado en pipelines de neuroimagen: el modelo puede generar mapas de anomalía sobre T1 como paso previo a la revisión radiológica, usando el residuo SSIM como puntuación por vóxel.
- Evaluación de técnicas de reparación generativa: al comparar la imagen reparada con la original se puede medir la dispersión de reparaciones y estudiar la incertidumbre del generador.
- Experimentos con datos escasos de patología: al entrenar solo con sanos, permite evaluar la generalización a BraTS21, ATLAS v2, MSLUB y WMH sin depender de anotaciones de lesión.
- Docencia y prototipado en IA médica: el tamaño reducido de los bridges (7,3 M, 29 MB por archivo) permite ejecutar experimentos en hardware modesto y entender el flujo completo de puntuación.
- Comparación de coste computacional: los bridges con un paso de muestreo ofrecen una alternativa ligera a los DDPM de 1000 pasos para estudiar el compromiso entre calidad de segmentación y latencia.
- Auditoría de sesgos y robustez: los checkpoints permiten reproducir los resultados publicados y analizar diferencias por conjunto de test y por época de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card: Dice (%) medio sobre los escaneos de test, con umbral elegido en una partición de validación de BraTS. Bridges con un paso de muestreo. Se muestra el valor a 1200 épocas y, tras la flecha, a 2000 épocas.

| Modelo | BraTS21 (1151 escaneos) | ATLAS v2 (480) | WMH (45) |
|---|---|---|---|
| cDDPM base | 56,9 -> 58,9 | 20,5 -> 24,1 | 17,0 -> 18,1 |
| cDDPM + lesiones sintéticas | 58,7 -> 60,5 | 34,7 -> 36,0 | 18,9 -> 18,8 |
| SB-fake | 61,9 -> 61,3 | 28,6 -> 34,6 | 11,2 -> 14,9 |
| SB-noise | 46,7 -> 48,6 | 13,4 -> 15,7 | 14,7 -> 16,8 |

La model card indica que las diferencias pareadas por escaneo con intervalos de confianza y el resto de métricas (Best Dice, AUPRC, MSSEG-2016 multianotador) están en el informe del repositorio de GitHub. También señala que el entrenamiento con lesiones sintéticas, y no la formulación bridge, es el principal motor de las ganancias.

## Requisitos de hardware

- VRAM estimada para inferencia: los bridges (7,3 M de parámetros, 29 MB por archivo) caben holgadamente en cualquier GPU consumer; los cDDPM (68,7 M, 275 MB por archivo) también, pero requieren 1000 pasos de difusión por muestra, lo que eleva el coste de cómputo más que el de memoria.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, una RTX 4090, RTX 3090 o incluso GPUs con 8-12 GB deberían bastar para inferencia; para entrenamiento conviene una A100 o H100 por el procesamiento de volúmenes y las 2000 épocas.
- Cabe en GPU consumer: sí, tanto los bridges como los cDDPM, dado el reducido número de parámetros.
- Opciones de despliegue: el código de referencia usa PyTorch con PyTorch Lightning e Hydra (`run.py` con archivos de experimento); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles de forma numérica; cualitativamente, los bridges con un paso de muestreo son mucho más rápidos que los cDDPM con 1000 pasos y 10 muestras Monte Carlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Dice BraTS21 (2000 épocas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cDDPM + lesiones sintéticas (este repo) | 68,7 M | 96x96x50 vóxeles, 2 mm | 60,5 | cc-by-sa-3.0 | Hugging Face |
| SB-fake (este repo) | 7,3 M | 96x96x50 vóxeles, 2 mm | 61,3 | cc-by-sa-3.0 | Hugging Face |
| cDDPM base (este repo) | 68,7 M | 96x96x50 vóxeles, 2 mm | 58,9 | cc-by-sa-3.0 | Hugging Face |
| SB-noise (este repo) | 7,3 M | 96x96x50 vóxeles, 2 mm | 48,6 | cc-by-sa-3.0 | Hugging Face |

No se dispone en la información proporcionada de resultados de modelos externos comparables (por ejemplo, enfoques de reconstrucción con autoencoders o métodos supervisados) para establecer una comparación cruzada. La model card solo compara las cuatro variantes internas entre sí.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no es un dispositivo médico y no está validado para decisiones clínicas.
- Solo admite imágenes T1; no se ha entrenado ni evaluado con otras modalidades (T2, FLAIR, difusión).
- Entrenado únicamente con el dataset IXI (sujetos sanos, fold 0), con una sola ejecución de entrenamiento y un solo fold, lo que limita la estimación de variabilidad.
- El rendimiento cae mucho fuera de BraTS21: en ATLAS v2 y WMH los Dice son bajos (por ejemplo, 14,9 en WMH para SB-fake a 2000 épocas), lo que indica poca generalización a algunas patologías.
- Riesgo de falsos positivos y de alucinación en la reparación: la puntuación depende de que el generador reconstruya bien el cerebro sano, y artefactos o diferencias de adquisición pueden puntuarse como anomalía.
- Los checkpoints no incluyen estado del optimizador ni hiperparámetros de entrenamiento, por lo que sirven para inferencia y evaluación, no para reanudar el entrenamiento.
- Licencia cc-by-sa-3.0: permite uso comercial con atribución y obligación de compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en productos.
- El umbral de segmentación se elige en una partición de validación de BraTS, lo que puede introducir un sesgo hacia ese dominio.
- No se han publicado datos de sesgo demográfico ni de equidad entre poblaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohith202/brain-mri-uad-diffusion-repair
- Repositorio de código, configuraciones e instrucciones de reproducción: https://github.com/Topics-in-AI-for-Healthcare-2K26/Uncertainty-aware-refinement-for-unsupervised-anomaly-detection-in-brain-MRI
- Dataset IXI (entrenamiento): https://brain-development.org/ixi-dataset/
- BraTS21 (test): http://braintumorsegmentation.org/
- ATLAS v2 (test): https://fcon_1000.projects.nitrc.org/indi/retro/atlas.html
- MSLUB (test): https://lit.fe.uni-lj.si/en/research/resources/3D-MR-MS/
- WMH (test): https://dataverse.nl/dataset.xhtml?persistentId=doi:10.34894/AECRSD
- Referencia arXiv citada en los tags: arxiv:2407.12474
