# happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set1-to-set2-s42

## Resumen

Este repositorio contiene un checkpoint de segmentación de imágenes entrenado de forma independiente para la tarea de segmentación de nervios en microscopía confocal corneal (CCM). Se trata de una reproducción del trabajo de Qiao, Cao y Hou, publicado en *Scientific Data* (2026), que introduce el conjunto de datos CCM-Seg para segmentación de nervios y caracterización clínica. El autor del checkpoint, happyRud, entrena un U-Net con encoder ResNet-18 sobre el split Set1 y evalúa sobre Set2, replicando la metodología del paper ante la ausencia de pesos oficiales públicos.

El modelo es un U-Net estándar de la librería segmentation-models-pytorch, con 14.333.521 parámetros y entrada en escala de grises de 384×384 píxeles. No es un modelo de lenguaje ni un modelo generativo: es un segmentador binario de imágenes médicas que produce una máscara de píxeles de nervio mediante umbral sigmoide estricto (> 0.5).

Su relevancia es acotada y de carácter reproductivo: sirve como referencia verificable para investigadores que trabajen con CCM-Seg y necesiten un punto de partida con métricas reportadas (clDice medio de 0,917775 con IC del 95 % [0,913005, 0,922353] sobre las 200 imágenes de Set2). No está pensado para uso clínico ni para despliegue en producción sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-18 (segmentation-models-pytorch) |
| Parametros totales | 14.333.521 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 384×384 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en FP32; safetensors) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Canales de entrada | 1 (escala de grises) |
| Canales de salida | 1 (máscara binaria de nervio) |
| Resolucion de entrada | 384×384 |
| Umbral de inferencia | sigmoide estricto > 0.5 |

## Arquitectura y entrenamiento

La arquitectura es un U-Net con encoder ResNet-18 inicializado con pesos de ImageNet, adaptado a una única entrada en escala de grises y una única salida (segmentación binaria). La implementación usa segmentation-models-pytorch 0.5.0 y PyTorch 2.6.0 con Lightning 2.6.6. El modelo se entrenó sobre el split Set1 del conjunto CCM-Seg (revisión 18779434, licencia CC BY 4.0), con división a nivel de participante usando la ratio de validación oficial de 0,1 y semilla de split 42.

El entrenamiento consistió en 20 épocas, batch de 8, optimizador Adam con tasa de aprendizaje 0,001 y precisión FP32. La función de pérdida combina Dice y soft-clDice con pesos iguales. El checkpoint seleccionado minimiza la pérdida de validación. La inferencia se realiza sobre entradas en escala de grises de 384×384 normalizadas a [0,1] y aplica un umbral sigmoide estricto de 0,5. El autor indica que el hardware y el software difieren del paper original (se usó V100) y que las semillas de entrenamiento 42–46 fueron elegidas por el reproductor ante la indisponibilidad de las semillas originales.

## Capacidades

- Segmentación binaria de nervios en imágenes de microscopía confocal corneal.
- Generación de máscaras de píxeles con umbral sigmoide estricto (> 0.5).
- Procesamiento de imágenes en escala de grises de 384×384 píxeles.
- Evaluación reproductible con métrica clDice y bootstrap a nivel de participante.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Reproducción de resultados científicos: sirve como checkpoint de referencia para verificar la métrica clDice reportada en el paper CCM-Seg sobre Set2, con IC del 95 % calculado por bootstrap de participantes.
- Punto de partida para fine-tuning: investigadores que trabajen con CCM-Seg pueden partir de estos pesos (14,3 M de parámetros) en lugar de entrenar desde cero, reduciendo coste computacional.
- Comparación de métodos de segmentación: permite contrastar arquitecturas alternativas (otros encoders, pérdidas o aumentos de datos) contra una línea base reproducible con semilla fija 42.
- Validación de pipelines de imagen médica: útil para probar infraestructura de inferencia (carga de safetensors, preprocesado 384×384, umbralizado) antes de escalar a modelos mayores.
- Docencia y formación: ejemplo completo y ligero de un flujo de segmentación médica con segmentation-models-pytorch, adecuado para entornos con recursos limitados.
- Investigación en segmentación de estructuras finas: la pérdida soft-clDice y la métrica clDice son relevantes para tareas con estructuras tubulares o de pequeño grosor, y este checkpoint sirve como caso de estudio.
- Análisis exploratorio de imágenes CCM: extracción de máscaras de nervio para estudios preliminares de morfología corneal, siempre con validación experta y sin uso clínico.

## Benchmarks y rendimiento

| Fuente | clDice medio en Set2 | IC 95 % |
|---|---:|---|
| Paper, cinco ejecuciones | 0,9154 ± 0,0048 SD | No reportado |
| Checkpoint oficial | No disponible | — |
| Reproducción independiente, semilla 42 | 0,917775 | [0,913005, 0,922353] |

La diferencia para esta semilla es de +0,002375 respecto a la media del paper. Se evaluaron las 200 imágenes de Set2 de 54 participantes una sola vez. El intervalo de confianza se calculó con 2.000 réplicas de bootstrap a nivel de participante y captura la variabilidad de muestreo del test condicionada a esta semilla. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para el modelo (14,3 M de parámetros, ~57 MB de pesos), más el espacio de activaciones para entradas 384×384, que es reducido.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento original usó V100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050 Ti en adelante, RTX 20/30/40, etc.).
- Opciones de despliegue: PyTorch nativo con safetensors, segmentation-models-pytorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (U-Net ResNet-18) | 14,3 M | 384×384, 1 canal | clDice 0,917775 en Set2 | No disponible | Pesos públicos en HF |
| Checkpoint oficial CCM-Seg | no disponible | no disponible | no disponible | no disponible | No publicado |
| Otros segmentadores CCM | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de segmentación de nervios en CCM con pesos públicos y métricas reportadas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: el repositorio no especifica licencia, y el repositorio original de GitHub tampoco la declaraba en la revisión fijada; el uso comercial queda en situación jurídica incierta.
- No es un dispositivo médico: no ha sido validado clínicamente y no debe usarse para diagnóstico ni decisiones sanitarias.
- Sesgos de datos: entrenado únicamente con Set1 de CCM-Seg; puede generalizar mal a otras poblaciones, equipos de microscopía o protocolos de captura.
- Riesgo de falsos positivos y negativos en la máscara: el umbral estricto > 0.5 puede descartar nervios finos o de bajo contraste.
- Dependencia de la resolución: la entrada debe ser 384×384 en escala de grises normalizada a [0,1]; otras resoluciones o canales requieren preprocesado adicional.
- Reproducción parcial: las semillas originales no estaban disponibles y el hardware/software difieren del paper, por lo que la equivalencia exacta no está garantizada.
- Sin soporte multilingüe, texto ni agentes: no es aplicable a tareas de NLP.
- Sin benchmarks adicionales: solo se reporta clDice en Set2; no hay métricas de Dice, IoU u otras en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set1-to-set2-s42
- Paper de referencia: https://doi.org/10.1038/s41597-026-07418-6
- Repositorio oficial del paper: https://github.com/qlnfm/CCM-Seg
- Librería segmentation-models-pytorch: https://github.com/qubvel-org/segmentation_models.pytorch
- Conjunto de datos CCM-Seg (revisión 18779434, CC BY 4.0): no disponible como enlace directo en la información proporcionada
