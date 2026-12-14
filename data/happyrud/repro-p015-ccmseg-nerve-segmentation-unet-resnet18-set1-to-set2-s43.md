# happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set1-to-set2-s43

## Resumen

Este repositorio contiene un checkpoint de segmentación de imágenes entrenado de forma independiente para la tarea de segmentación de nervios en imágenes de microscopía confocal corneal (CCM). Lo publica el usuario happyRud como parte de una reproducción independiente del artículo de Qiao, Cao y Hou, *An Annotated Corneal Confocal Microscopy Dataset for Nerve Segmentation and Clinical Characterization* (Scientific Data, 2026). El modelo reproduce el protocolo experimental de los autores originales, que no publicaron ningún checkpoint oficial.

Se trata de una U-Net con encoder ResNet-18 inicializado con pesos de ImageNet, implementada con la librería segmentation-models-pytorch. El checkpoint tiene 14.333.521 parámetros y un tamaño de repositorio de 0,1 GB. El modelo opera sobre entradas de un solo canal en escala de grises de 384×384 píxeles y genera una máscara binaria de nervio mediante un umbral sigmoide estricto mayor que 0,5.

Su relevancia es acotada y muy específica: sirve como referencia reproducible para investigadores que trabajan en segmentación de córnea confocal y necesitan un punto de comparación verificable frente a los resultados del artículo original. No es un modelo de propósito general ni está pensado para despliegue en producción fuera de este dominio clínico concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-18 (segmentation-models-pytorch) |
| Parámetros totales | 14.333.521 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 384×384 píxeles) |
| Tipos de cuantización | no disponible (pesos en FP32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una U-Net estándar con encoder ResNet-18 preentrenado en ImageNet, adaptada a una entrada de un solo canal (in_channels=1) y una salida de una clase (classes=1). El entrenamiento se realizó sobre el conjunto Set1 del dataset CCM-Seg (revisión 18779434, licencia CC BY 4.0), con una partición a nivel de participante usando la ratio de validación oficial de 0,1 y semilla de partición 42. Se entrenaron 20 épocas con batch de 8, optimizador Adam con tasa de aprendizaje 0,001, precisión FP32 y una función de pérdida que combina Dice y soft-clDice con pesos iguales. El checkpoint seleccionado minimiza la pérdida de validación.

La inferencia usa imágenes en escala de grises de 384×384 normalizadas al rango [0,1] y aplica un umbral sigmoide estricto mayor que 0,5 para decidir los píxeles de nervio. El entrenamiento se ejecutó en una GPU V100 con PyTorch 2.6.0, Lightning 2.6.6 y segmentation-models-pytorch 0.5.0, hardware y versiones de software distintas de las del artículo original. Como las cinco semillas del paper no estaban disponibles, la reproducción empleó las semillas 42 a 46; este checkpoint corresponde a la semilla 43.

## Capacidades

- Segmentación binaria de nervios en imágenes de microscopía confocal corneal.
- Procesamiento de imágenes de un solo canal en escala de grises a resolución 384×384.
- Generación de máscaras de probabilidad por píxel mediante salida sigmoide.
- Evaluación reproductible con métrica clDice sobre el conjunto de test externo Set2.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Reproducción de resultados científicos: sirve para verificar de forma independiente las cifras de clDice reportadas en el artículo de CCM-Seg, comparando la métrica del checkpoint con la media de cinco ejecuciones del paper (0,9154 ± 0,0048).
- Evaluación comparativa de segmentadores: permite contrastar nuevas propuestas de segmentación de nervios contra una referencia reproducible con intervalo de confianza bootstrap a nivel de participante.
- Análisis de densidad de fibras nerviosas: en un pipeline de investigación clínica, el modelo puede generar máscaras de nervio que alimenten el cálculo de métricas morfológicas de la córnea.
- Docencia y formación en segmentación médica: útil como ejemplo funcional y ligero (0,1 GB, 14M de parámetros) para ilustrar el flujo completo de entrenamiento e inferencia con segmentation-models-pytorch.
- Validación de protocolos de partición de datos: el checkpoint documenta la partición a nivel de participante con semilla 42, lo que permite auditar cómo afecta la partición a los resultados en estudios de reproducibilidad.
- Punto de partida para fine-tuning: al ser un ResNet-18 U-Net de tamaño reducido, puede servir como inicialización para tareas relacionadas de segmentación de estructuras en imágenes de microscopía.

## Benchmarks y rendimiento

| Fuente | clDice medio en Set2 | IC 95% |
|---|---:|---|
| Paper, cinco ejecuciones | 0,9154 ± 0,0048 DE | No reportado |
| Checkpoint oficial | No disponible | — |
| Reproducción independiente, semilla 43 | 0,918439 | [0,912820, 0,923914] |

La diferencia para esta semilla respecto a la media del paper es de +0,003039. Se evaluaron las 200 imágenes de Set2 de 54 participantes, una vez cada una. El intervalo de confianza se calculó con 2.000 réplicas bootstrap a nivel de participante y captura la variabilidad de muestreo del test condicionada a esta semilla. No se reportan otras métricas (Dice, IoU, precisión, recall) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 14,3M de parámetros en FP32 el modelo ocupa aproximadamente 57 MB en memoria, por lo que cabe holgadamente en cualquier GPU consumer con más de 1 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizó en una V100; para inferencia basta una GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: PyTorch nativo con segmentation-models-pytorch y safetensors; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | clDice en Set2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (semilla 43) | 14.333.521 | 384×384, 1 canal | 0,918439 | no disponible | Hugging Face |
| Media del paper CCM-Seg (5 ejecuciones) | no disponible | 384×384, 1 canal | 0,9154 ± 0,0048 | no disponible | Sin checkpoint oficial |
| Checkpoint oficial del paper | no disponible | no disponible | no disponible | no disponible | No publicado |

No se dispone de información sobre otros modelos comparables de segmentación de nervios en CCM en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para segmentación de nervios en microscopía confocal corneal; no generaliza a otras modalidades de imagen ni a otras tareas de segmentación sin reentrenamiento.
- La licencia no está especificada, ni en el repositorio de Hugging Face ni en el repositorio GitHub original en la revisión fijada, lo que impide confirmar si el uso comercial está permitido.
- El checkpoint corresponde a una única semilla (43) de las cinco empleadas en la reproducción; los resultados pueden variar entre semillas.
- El intervalo de confianza reportado captura solo la variabilidad de muestreo del test, no la variabilidad de entrenamiento entre semillas.
- Las condiciones de hardware y software difieren de las del paper original (V100, PyTorch 2.6.0, Lightning 2.6.6, segmentation-models-pytorch 0.5.0), lo que puede introducir diferencias numéricas menores.
- No se reportan métricas adicionales como Dice, IoU, precisión o recall, lo que limita una evaluación completa del rendimiento.
- El umbral de decisión es fijo (sigmoide mayor que 0,5); no se documenta calibración ni sensibilidad del umbral.
- No hay información sobre sesgos demográficos del dataset de entrenamiento ni sobre su composición por participantes.
- No apto para uso clínico directo sin validación adicional y sin aprobación regulatoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set1-to-set2-s43
- Artículo original: https://doi.org/10.1038/s41597-026-07418-6
- Repositorio de código de los autores: https://github.com/qlnfm/CCM-Seg
