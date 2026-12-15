# Levi980623/GazeWorld

## Resumen

GazeWorld es un modelo de representación de imágenes médicas desarrollado por Yiwei Li y colaboradores, presentado en el artículo "A World Model of Radiologist Reading for Medical Image Representation Learning" (arXiv:2605.23992). El modelo trata una radiografía de tórax como un "mundo" y la secuencia de fijaciones del radiólogo como una trayectoria a través de él: un predictor autorregresivo pronostica la representación latente del siguiente parche fijado a partir de los ya visitados, y una rama de completado espacial predice las representaciones de los parches no visitados. En inferencia solo necesita la imagen, sin datos de seguimiento ocular.

El repositorio incluye dos componentes diferenciados: el modelo del mundo de etapa 1 (`gazeworld_stage1.pth`), entrenado sobre datos de mirada de MIMIC-EYE, y tres decodificadores de scanpath de GazeSearch con distintos backbones (DenseNet121 de torchxrayvision, ResNet50-FPN de torchvision y Swin-T de MedCLIP). El modelo está orientado a extracción de características y clasificación diagnóstica mediante sondas lineales o zero-shot a través del codificador de texto de MedCLIP, no a generación de texto.

Es relevante porque propone un paradigma de aprendizaje de representaciones médicas guiado por la atención visual de expertos, con resultados de AUROC competitivos en CheXpert, RSNA y SIIM-ACR usando etiquetas escasas (1 % y 10 %), y sin requerir datos de mirada en el momento de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo con codificador MedCLIP Swin-T (224², 49 parches, d=768), predictor causal de 8 capas y decodificador de completado espacial con objetivo EMA; los decodificadores de scanpath son Transformers causales de 6 capas (d=512, 8 cabezas) sobre rejilla 14×14 a 448² |
| Parametros totales | No disponible (tamaño del repositorio: 1,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la secuencia de fijaciones está acotada por `max_fixations`; el decodificador de scanpath predice 7 fijaciones por tarea) |
| Tipos de cuantizacion | No disponible (pesos en `torch.save` con clave `"model"`) |
| Idiomas soportados | No disponible (modelo de visión, no multilingüe) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoints de PyTorch) |

## Arquitectura y entrenamiento

El componente principal (etapa 1) combina un codificador MedCLIP Swin-T que procesa la radiografía a 224² en 49 parches de dimensión 768, un predictor causal autorregresivo de 8 capas que modela la secuencia de fijaciones y un decodificador de completado espacial que predice las representaciones de los parches no visitados. Se emplea un objetivo EMA (exponential moving average) sobre el objetivo de representación, en línea con el paradigma JEPA (Joint Embedding Predictive Architecture) aplicado al dominio médico. La salida de características es un vector de 1536 dimensiones (token de lectura concatenado con el mean-pooling de parches).

La etapa 1 se entrenó con datos de mirada de radiólogos de MIMIC-EYE (REFLACX / EGD sobre MIMIC-CXR), que son datos con credenciales de PhysioNet y no se redistribuyen en el repositorio. Los decodificadores de scanpath de GazeSearch se entrenaron sobre 3.870 trayectorias de scanpath y predicen 7 fijaciones por tarea de búsqueda en 13 categorías de hallazgo, con cabezas espaciales (196 vías), de duración y de terminación. Las anotaciones de GazeSearch están replicadas en el dataset `Levi980623/GazeWorld-data`.

## Capacidades

- Extracción de características de radiografías de tórax (vector de 1536 dimensiones por imagen).
- Clasificación diagnóstica mediante sonda de regresión logística ℓ2 sobre características congeladas (sin cabeza de clasificación dedicada).
- Clasificación zero-shot a través del codificador de texto de MedCLIP.
- Predicción de scanpath (secuencia de fijaciones) con decodificadores específicos para tres backbones.
- Modelado autorregresivo de trayectorias de atención visual sobre una rejilla espacial.
- Completado espacial de representaciones de parches no visitados.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de patologías torácicas con etiquetas escasas: usando las características congeladas de etapa 1 y una sonda logística, se obtienen AUROC de 78,37 % en CheXpert con solo el 1 % de las etiquetas, lo que permite entrenar clasificadores en escenarios con anotación limitada.
- Clasificación zero-shot de hallazgos: aprovechando el codificador de texto de MedCLIP, el modelo puede asignar etiquetas diagnósticas sin ejemplos etiquetados (AUROC 58,13 % en CheXpert, 62,84 % en RSNA, 64,29 % en SIIM-ACR).
- Análisis de patrones de lectura radiológica: los decodificadores de scanpath predicen la secuencia de fijaciones de un radiólogo (7 fijaciones por tarea), útil para estudiar estrategias de búsqueda y formación de residentes.
- Evaluación de sistemas de lectura asistida: comparar el scanpath predicho con el real (métricas SM, SED, STDE, Vec, Dir, Pos) para detectar desviaciones en protocolos de lectura.
- Investigación en representaciones guiadas por atención: el modelo sirve como base para estudiar cómo la atención experta mejora las representaciones visuales en imágenes médicas, replicando el paradigma JEPA.
- Preentrenamiento de clasificadores médicos con datos limitados: las características de 1536 dimensiones pueden alimentar clasificadores ligeros en pipelines de cribado de tórax con presupuesto de anotación reducido.
- Estudio de trayectorias de búsqueda en tareas de detección: el decodificador predice fijaciones condicionadas a 13 categorías de hallazgo, aplicable a simulaciones de búsqueda visual en entornos de formación.

## Benchmarks y rendimiento

Sonda lineal, AUROC (%) con 1 % / 10 % / 100 % de etiquetas:

| Modelo | CheXpert | RSNA | SIIM-ACR |
|---|---|---|---|
| GazeWorld | 78,37 / 83,41 / 87,61 | 83,27 / 85,75 / 90,15 | 87,85 / 90,48 / 94,27 |

Zero-shot, AUROC / Acc / F1 (%):

| Modelo | CheXpert 5×200 | RSNA | SIIM-ACR |
|---|---|---|---|
| GazeWorld | 58,13 / 59,42 / 56,85 | 62,84 / 70,18 / 47,31 | 64,29 / 66,59 / 63,26 |

Predicción de scanpath en GazeSearch (test, 488 muestras):

| Modelo | SM ↑ | SED ↓ | STDE ↑ | Vec ↑ | Dir ↑ | Pos ↑ |
|---|---|---|---|---|---|---|
| Ours (MedCLIP) | 0,479 | 3,74 | 0,909 | 0,941 | 0,649 | 0,837 |
| Ours (Res) | 0,484 | 3,66 | 0,912 | 0,966 | 0,678 | 0,917 |
| Ours (CheX) | 0,489 | 3,63 | 0,911 | 0,966 | 0,686 | 0,915 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 1,3 GB en total, lo que sugiere que el checkpoint de etapa 1 cabe en GPUs consumer de gama media-alta (8-12 GB) en precisión FP32/FP16.
- GPU recomendadas: no disponible; por el tamaño del codificador Swin-T (224², 49 parches, d=768) es viable en RTX 3090/4090 y en GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: probablemente sí (el codificador Swin-T es de tamaño moderado), aunque no se especifica VRAM exacta.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `torch.save` con clave `"model"`), con scripts de evaluación en el repositorio de GitHub (`scripts/benchmark_v4b.py`, `scanpath/scripts/eval_scanpath_v5*.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GazeWorld | No disponible (repo 1,3 GB) | No disponible | AUROC 78,37-94,27 % (sonda lineal); SM 0,479-0,489 en scanpath | MIT | Hugging Face (Levi980623/GazeWorld) |
| MedCLIP (referencia del backbone) | No disponible | No disponible | No disponible en la información | No disponible | No disponible |
| torchxrayvision DenseNet121 | No disponible | No disponible | No disponible en la información | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento de etapa 1 (MIMIC-EYE: REFLACX / EGD sobre MIMIC-CXR) son datos con credenciales de PhysioNet y no se redistribuyen; su uso requiere acceso acreditado.
- El modelo está especializado en radiografías de tórax; no es un modelo generalista de visión ni de texto.
- No incluye cabeza de clasificación: la clasificación requiere ajustar una sonda logística o usar el codificador de texto de MedCLIP, lo que introduce dependencia de esos componentes.
- El rendimiento zero-shot es modesto (AUROC 58-64 %), por lo que no es adecuado como clasificador autónomo sin ajuste.
- La evaluación de scanpath se limita a 7 fijaciones por tarea y 13 categorías de hallazgo; no cubre lecturas más largas ni otras modalidades.
- Riesgo de sesgo por la composición de los datasets de mirada (MIMIC-CXR, GazeSearch), no documentado en la información disponible.
- Licencia MIT permite uso comercial, pero las restricciones de los datos de entrenamiento (PhysioNet) pueden condicionar el despliegue en producción.
- No se han publicado datos de latencia, throughput ni requisitos exactos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Levi980623/GazeWorld
- Dataset: https://huggingface.co/datasets/Levi980623/GazeWorld-data
- Paper: https://arxiv.org/abs/2605.23992
- Código: https://github.com/levyisthebest/gazeworld
- Página del proyecto: https://levyisthebest.github.io/gazeworld/
