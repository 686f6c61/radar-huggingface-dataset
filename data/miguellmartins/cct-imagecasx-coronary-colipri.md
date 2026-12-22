# miguellmartins/cct-imagecasx-coronary-colipri

## Resumen

COLIPRI fine-tuned for coronary artery segmentation (ImageCAS-X) es un modelo de segmentación binaria de las arterias coronarias en angiografías por tomografía computarizada (CCTA). Lo desarrolla miguellmartins y se distribuye como un repositorio de nnU-Net listo para inferencia, con scripts de predicción y visualización incluidos. El modelo parte del codificador de imagen de microsoft/colipri, un Primus-M ViT de 144 millones de parámetros preentrenado en TC de tórax, al que se le ha añadido un decodificador nuevo y se ha ajustado de extremo a extremo.

El ajuste se realizó sobre ImageCAS-X, con máscaras binarias de arterias coronarias sobre los escaneos de ImageCAS, usando el split oficial y el fold 0 (560 escaneos de entrenamiento y 80 de validación). El resultado publicado es un Dice de test de 0,918 sobre los 160 escaneos de test de ese split. Es relevante porque demuestra que un codificador fundacional de TC preentrenado puede transferirse con éxito a una tarea clínica concreta de segmentación vascular, y porque el paquete incluye el flujo completo de preparación de datos, inferencia y visualización.

La licencia es restrictiva para uso comercial: los pesos preentrenados son MIT, pero los datos de entrenamiento provienen de ImageCAS (CC BY-NC 4.0), por lo que el modelo queda limitado a investigación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Primus-M ViT (codificador de imagen de microsoft/colipri) con decodificador nuevo; red completa ajustada con nnU-Net |
| Parametros totales | 144M en el codificador ViT; total de la red (codificador + decodificador) no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; parches de 160³ vóxeles en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen médica, sin componente de texto) |
| Licencia | other: pesos preentrenados MIT; datos ImageCAS CC BY-NC 4.0 e ImageCAS-X CC BY 4.0; solo investigación no comercial |
| Formato de pesos | checkpoint de nnU-Net (`checkpoint_final`, pesos de codificador y decodificador sin estado del optimizador); repositorio de 0,6 GB |

## Arquitectura y entrenamiento

El modelo es una red de segmentación binaria construida sobre el codificador de imagen de microsoft/colipri, un Primus-M ViT de 144M de parámetros preentrenado en TC de tórax. Sobre ese codificador se añadió un decodificador nuevo y se ajustó la red completa con el COLIPRITrainer del proyecto, que sigue la receta Primus de nnssl: optimizador AdamW con tasa de aprendizaje 1e-4, 50 épocas de warm-up y 1000 épocas totales, parches de 160³ vóxeles y función de pérdida combinada de Dice y entropía cruzada.

El entrenamiento utilizó ImageCAS-X, con máscaras binarias de arterias coronarias sobre los escaneos de ImageCAS, en el split oficial y el fold 0 (560 escaneos de entrenamiento y 80 de validación). El checkpoint publicado es `checkpoint_final`, correspondiente a la época 1000, con los pesos de codificador y decodificador sin el estado del optimizador. Para cargarlo es necesario el nnU-Net del proyecto (versión 2.9.0) y sus trainers personalizados, disponibles en cct-ai-benchmark (`src/cct_ai_fm_benchmark/nnunet_trainers.py`).

## Capacidades

- Segmentación binaria de arterias coronarias en angiografías por TC (CCTA), con salida de máscara NIfTI donde 1 indica arteria coronaria.
- Inferencia sobre carpetas o archivos ZIP de escaneos en formato NIfTI, con salida por caso en `<output folder>/<model>/<case>.nii.gz`.
- Ejecución conjunta de varios modelos con la opción `--models nnFoundationViT COLIPRI`, útil para comparación.
- Visualización integrada de predicciones: genera imágenes e `index.html` en `<output folder>/figures/`.
- Comprobación previa de idoneidad de los escaneos mediante `prepare_ct.py check`, que valida unidades Hounsfield y formato.
- No dispone de capacidades de texto, visión general, tool calling, agentes ni multilingüismo; es un modelo exclusivamente de imagen médica.

## Casos de uso

- Segmentación automática de arterias coronarias en estudios de CCTA: el modelo genera máscaras binarias por caso a partir de escaneos NIfTI en unidades Hounsfield, con un Dice de test de 0,918, lo que permite obtener contornos vasculares sin anotación manual.
- Apoyo a la cuantificación de calcio y estenosis: las máscaras de arteria coronaria sirven como base para medir volumen vascular, longitud de segmentos y localizar regiones de interés antes de análisis adicionales.
- Investigación en imagen cardiovascular: el paquete nnU-Net con scripts de predicción y visualización facilita reproducir experimentos y comparar el modelo con alternativas como nnFoundationViT en el mismo conjunto de datos.
- Preprocesado de pipelines clínicos de investigación: `prepare_ct.py` convierte DICOM a NIfTI y descarta escaneos no aptos, integrándose en flujos de procesamiento por lotes de estudios coronarios.
- Evaluación de modelos fundacionales de TC: al estar construido sobre el codificador de microsoft/colipri, sirve como referencia para medir cuánto aporta el preentrenamiento en tórax frente a entrenar desde cero en una tarea vascular concreta.
- Docencia y validación de segmentación: la salida visual con `index.html` y figuras permite revisar cualitativamente las predicciones caso por caso en entornos académicos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Dice de test | 0,918 | Media sobre los 160 escaneos de test del fold 0 del split oficial de ImageCAS-X |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos o métricas de sensibilidad y especificidad) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,6 GB y el codificador tiene 144M de parámetros, pero no se especifica el consumo de memoria en inferencia.
- GPU recomendadas: no disponible; el autor indica únicamente que se necesita un equipo con GPU NVIDIA y Python 3.12.
- Compatibilidad con GPU de consumo: no disponible; no se confirma ni descarta el funcionamiento en tarjetas como RTX 4090.
- Opciones de despliegue: nnU-Net 2.9.0 con PyTorch y huggingface_hub, mediante los scripts `predict_hf.py` y `visualize_predictions.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COLIPRI fine-tuned (ImageCAS-X) | 144M en codificador ViT | no disponible (imagen, parches 160³) | Dice 0,918 en test del fold 0 | other (MIT + CC BY-NC 4.0), solo investigación no comercial | Hugging Face, repo de 0,6 GB |
| nnFoundationViT | no disponible | no disponible | no disponible | no disponible | mencionado en los scripts del proyecto para ejecución conjunta con `--models nnFoundationViT COLIPRI` |
| microsoft/colipri (base) | 144M (Primus-M ViT) | no disponible | no disponible | MIT (pesos preentrenados) | Hugging Face |

No se dispone de datos de rendimiento de nnFoundationViT ni de microsoft/colipri en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia restrictiva para uso comercial: aunque los pesos preentrenados son MIT, los escaneos de ImageCAS están bajo CC BY-NC 4.0 y las etiquetas de ImageCAS-X bajo CC BY 4.0; el uso queda limitado a investigación no comercial y debe revisarse antes de redistribuir.
- Dependencia de un nnU-Net modificado: el checkpoint requiere la versión 2.9.0 del proyecto y trainers personalizados de cct-ai-benchmark para cargarse; no funciona con un nnU-Net estándar.
- Requisitos de entrada estrictos: los escaneos deben ser CCTA en unidades Hounsfield y en formato NIfTI; hay que consultar `PREPARING_CTS.md` para convertir DICOM y conocer qué escaneos no son aptos.
- Rendimiento reportado en un único fold: el Dice de 0,918 corresponde al fold 0 del split oficial de ImageCAS-X; no se han publicado resultados en otros folds ni en conjuntos externos.
- Sin información sobre sesgos, robustez frente a distintos escáneres o protocolos de adquisición, ni sobre comportamiento en poblaciones diversas.
- Riesgo de alucinación no aplicable en el sentido de texto, pero sí existe riesgo de falsos positivos y negativos en la segmentación vascular, por lo que no debe usarse como única fuente en decisiones clínicas.
- No se especifican limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/miguellmartins/cct-imagecasx-coronary-colipri
- Codificador base: https://huggingface.co/microsoft/colipri
- Proyecto de trainers nnU-Net (cct-ai-benchmark, ruta `src/cct_ai_fm_benchmark/nnunet_trainers.py`): no disponible como URL en la información proporcionada
- Documentación de preparación de escaneos: `PREPARING_CTS.md` dentro del repositorio de Hugging Face
