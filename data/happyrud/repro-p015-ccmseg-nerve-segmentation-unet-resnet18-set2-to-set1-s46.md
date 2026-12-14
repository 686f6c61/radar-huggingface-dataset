# happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set2-to-set1-s46

## Resumen

Este repositorio contiene un checkpoint de segmentación de imágenes entrenado de forma independiente para la tarea de segmentación de nervios en microscopía confocal corneal (CCM, *corneal confocal microscopy*). Se trata de una reproducción del trabajo de Qiao, Cao y Hou, publicado en *Scientific Data* (2026), que introduce el conjunto de datos CCM-Seg y un protocolo de segmentación de fibras nerviosas. El autor del repositorio, happyRud, entrena un U-Net con encoder ResNet-18 sobre el subconjunto Set2 y lo evalúa sobre Set1, replicando el protocolo experimental del artículo original.

El modelo es una red U-Net estándar de *segmentation-models-pytorch*, con 14.333.521 parámetros y entrada en escala de grises de 384×384 píxeles. No es un modelo de lenguaje ni un modelo generativo: es un segmentador binario de píxeles de nervio, pensado para investigación biomédica y análisis de imágenes médicas. Su relevancia radica en que el artículo original no publica ningún checkpoint oficial, por lo que esta reproducción independiente cubre ese hueco y ofrece un punto de partida verificable para quien quiera reutilizar el protocolo CCM-Seg.

El checkpoint reporta un clDice medio de 0,872031 (IC 95% [0,862952, 0,879935]) sobre las 210 imágenes de Set1, frente al 0,8884 ± 0,0048 del artículo. La diferencia de -0,016369 respecto a la media publicada se explica por el uso de semillas distintas (42–46 en lugar de las originales, no disponibles) y de hardware y versiones de software diferentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-18 (segmentation-models-pytorch) |
| Parametros totales | 14.333.521 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 384×384 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32) |
| Idiomas soportados | no aplica (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | no disponible (el repositorio original no especifica licencia de software en el commit fijado) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una U-Net clásica con encoder ResNet-18 inicializado con pesos de ImageNet, adaptada a una única canal de entrada (escala de grises) y una única clase de salida (nervio). La entrada son imágenes de 384×384 píxeles normalizadas a [0,1] y la inferencia aplica un umbral sigmoide estricto > 0,5 para decidir píxel de nervio. La función de pérdida combina Dice y soft-clDice con pesos iguales, una elección habitual en segmentación de estructuras tubulares finas como las fibras nerviosas.

El entrenamiento se realizó sobre el subconjunto Set2 del dataset CCM-Seg (revisión 18779434, licencia CC BY 4.0), con un split a nivel de participante usando la ratio de validación oficial de 0,1 y semilla de split 42. Se entrenaron 20 épocas con batch 8, optimizador Adam a 0,001 y precisión FP32, seleccionando el checkpoint que minimiza la pérdida de validación. El hardware fue una V100 con PyTorch 2.6.0, Lightning 2.6.6 y segmentation-models-pytorch 0.5.0. No se aplicaron técnicas de RLHF ni ajuste por preferencias, al no tratarse de un modelo generativo.

## Capacidades

- Segmentación binaria de fibras nerviosas en imágenes de microscopía confocal corneal en escala de grises.
- Entrada de imagen de 384×384 píxeles, un solo canal, salida de máscara de una clase.
- Inferencia determinista mediante umbral sigmoide > 0,5.
- Evaluación con métricas de segmentación tubular (clDice) y métricas estándar de segmentación (Dice, IoU, precisión, recall), aunque solo se reporta clDice en la model card.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo *thinking*, visión general, audio ni otras modalidades.

## Casos de uso

- Investigación en segmentación de nervios corneales: el checkpoint sirve como referencia reproducible del protocolo CCM-Seg para comparar nuevas arquitecturas o funciones de pérdida sobre el mismo split Set2 → Set1.
- Análisis cuantitativo de densidad y longitud de fibras nerviosas: a partir de la máscara predicha se pueden calcular métricas morfológicas (longitud total, densidad por área, tortuosidad) útiles en estudios de neuropatía diabética.
- Validación de pipelines de imagen médica: al ser un modelo pequeño (14,3 M de parámetros) y con entrada fija de 384×384, es adecuado para probar preprocesado, normalización y umbralización en un entorno controlado antes de escalar a modelos mayores.
- Docencia y reproducibilidad: sirve como ejemplo mínimo y ejecutable de entrenamiento con segmentation-models-pytorch y Lightning sobre un dataset público con licencia CC BY 4.0.
- Baseline en competiciones o retos internos de segmentación médica: su clDice de 0,872 sobre Set1 permite fijar una cota inferior realista para propuestas alternativas.
- Integración en herramientas de anotación asistida: el modelo puede predecir máscaras iniciales que un especialista revise y corrija, reduciendo el coste de anotación de nuevas imágenes CCM.
- Despliegue en entornos con recursos limitados: por tamaño y resolución de entrada, cabe en GPUs de gama media e incluso en CPU para inferencia por lotes pequeños.

## Benchmarks y rendimiento

| Fuente | clDice medio en Set1 | IC 95% |
|---|---:|---|
| Artículo, cinco ejecuciones | 0,8884 ± 0,0048 (SD) | No reportado |
| Checkpoint oficial | No disponible | — |
| Reproducción independiente, semilla 46 | 0,872031 | [0,862952, 0,879935] |

La diferencia respecto a la media del artículo para esta semilla es de -0,016369. La evaluación cubre las 210 imágenes de Set1 de 34 participantes, cada una probada una vez, con intervalos de confianza calculados mediante 2.000 réplicas de bootstrap a nivel de participante. No se reportan otros benchmarks (Dice, IoU, precisión, recall) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (14,3 M de parámetros, ~57 MB de pesos) más el *footprint* de activaciones a 384×384, holgadamente por debajo de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento original usó una V100, pero la inferencia es viable en GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con safetensors y segmentation-models-pytorch; exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Tarea | clDice Set1 | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| Este checkpoint (U-Net ResNet-18) | 14,3 M | 384×384, 1 canal | Segmentación de nervio CCM | 0,872031 | no disponible | Hugging Face |
| Modelo del artículo CCM-Seg (Qiao et al.) | no disponible | no disponible | Segmentación de nervio CCM | 0,8884 ± 0,0048 | no disponible | Sin checkpoint oficial |
| U-Net ResNet-34 / ResNet-50 (segmentation-models-pytorch) | mayor | configurable | Segmentación médica genérica | no disponible | MIT (librería) | Disponible vía librería |
| SAM / SAM 2 (Segment Anything) | cientos de millones | 1024×1024, RGB | Segmentación promptable general | no evaluado en CCM | Apache 2.0 / permisiva | Disponible |

La comparación directa solo es posible con el modelo del artículo, ya que no se han publicado resultados de clDice sobre Set1 para las alternativas genéricas en la información disponible. SAM requeriría adaptación y prompts específicos y no está evaluado en este *benchmark*.

## Limitaciones y advertencias

- No se especifica licencia para los pesos ni para el código de este repositorio; el repositorio original de GitHub tampoco declaraba licencia de software en el commit fijado. Antes de uso comercial es imprescindible aclarar la situación legal con el autor y con los términos del dataset CCM-Seg (CC BY 4.0).
- El modelo se entrenó con una única semilla (46) y no se dispone de variabilidad entre semillas, por lo que la robustez del rendimiento no está caracterizada.
- El intervalo de confianza reportado captura variabilidad de muestreo del test condicionada a esta semilla, no variabilidad de entrenamiento.
- Es un modelo específico de dominio: no generaliza a otras modalidades de imagen ni a otros tejidos sin reentrenamiento.
- Entrada fija en escala de grises y 384×384 píxeles; imágenes de otra resolución o con otro preprocesado requieren adaptación y pueden degradar el rendimiento.
- Riesgo de falsos negativos en fibras finas o de bajo contraste, habitual en segmentación de estructuras tubulares; el umbral estricto > 0,5 puede infra-segmentar en imágenes ruidosas.
- No se reportan análisis de sesgo por subgrupos (edad, etnia, equipo de captura), por lo que se desconoce su comportamiento fuera de la distribución del dataset CCM-Seg.
- No apto para diagnóstico clínico autónomo: es una reproducción de investigación sin validación regulatoria.
- Diferencias de hardware y versiones de software respecto al artículo original pueden afectar a la reproducibilidad exacta de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set2-to-set1-s46
- Artículo original: https://doi.org/10.1038/s41597-026-07418-6
- Repositorio de código del artículo: https://github.com/qlnfm/CCM-Seg (commit b1581f375a0cffd97293e93885bad108f4619da5)
- Dataset CCM-Seg (revisión 18779434, CC BY 4.0): referenciado en la model card, sin URL directa en la información disponible
- Librería segmentation-models-pytorch: no se proporciona URL en la información disponible
