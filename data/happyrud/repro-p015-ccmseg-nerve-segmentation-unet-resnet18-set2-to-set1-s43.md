# happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set2-to-set1-s43

## Resumen

Este repositorio contiene un checkpoint de segmentación de imágenes desarrollado por el usuario happyRud como reproducción independiente del trabajo de Qiao, Cao y Hou, publicado en *Scientific Data* (2026) bajo el título *An Annotated Corneal Confocal Microscopy Dataset for Nerve Segmentation and Clinical Characterization*. El modelo resuelve la segmentación semántica de fibras nerviosas en imágenes de microscopía confocal corneal (CCM), una tarea clave para la caracterización clínica de neuropatías como la diabetes.

Se trata de una U-Net con encoder ResNet-18 preentrenado en ImageNet y adaptado a entrada monocanal (1 canal de entrada, 1 clase de salida). El checkpoint se entrenó sobre el conjunto Set2 del dataset CCM-Seg y se evalúa sobre Set1, siguiendo un protocolo de partición a nivel de participante. Cuenta con 14.333.521 parámetros y un tamaño de repositorio de 0,1 GB.

Es relevante porque el paper original no publica un checkpoint oficial de segmentación, de modo que esta reproducción independiente proporciona un punto de partida verificable para investigadores que quieran replicar o reutilizar el pipeline sin entrenar desde cero. El resultado reportado (clDice medio 0,8943 sobre las 210 imágenes de Set1) es consistente con el del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-18 (segmentation-models-pytorch) |
| Parametros totales | 14.333.521 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 384×384 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de segmentación de imágenes) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una U-Net clásica con encoder ResNet-18 inicializado con pesos de ImageNet, adaptada a `in_channels=1` y `classes=1`. La entrada de inferencia son imágenes en escala de grises de 384×384 píxeles reescaladas a [0,1], y la salida se binariza con un umbral sigmoide estricto de 0,5 para identificar píxeles de nervio.

El entrenamiento se realizó sobre el split Set2 del dataset CCM-Seg, particionado a nivel de participante con la ratio de validación oficial de 0,1 y semilla de partición 42. Se usaron 20 épocas, batch de 8, optimizador Adam con tasa 0,001, precisión FP32 y una función de pérdida combinada a partes iguales entre Dice y soft-clDice. El checkpoint seleccionado minimiza la pérdida de validación. La ejecución empleó V100, PyTorch 2.6.0, Lightning 2.6.6 y segmentation-models-pytorch 0.5.0, con semillas de entrenamiento 42–46 al no estar disponibles las cinco semillas del paper original.

## Capacidades

- Segmentación binaria de fibras nerviosas en imágenes de microscopía confocal corneal.
- Procesamiento de imágenes monocanal en escala de grises a resolución 384×384.
- Inferencia determinista con umbral sigmoide fijo (0,5).
- Replicación de un protocolo experimental concreto (Set2 → Set1, semilla 43).
- Carga directa mediante `safetensors` y `segmentation_models_pytorch`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Reproducción de resultados científicos: sirve como referencia para validar la implementación del pipeline CCM-Seg del paper original, ya que no existe checkpoint oficial publicado.
- Investigación en segmentación de nervios corneales: permite a grupos de oftalmología obtener una línea base entrenada sin necesidad de reentrenar desde cero sobre Set2.
- Comparación de arquitecturas: al ser una U-Net ResNet-18 estándar, se puede usar como baseline frente a variantes más grandes o modernas en la misma tarea.
- Desarrollo de herramientas de análisis clínico: integrado en un pipeline que cuantifique densidad o longitud de fibras nerviosas a partir de imágenes CCM.
- Docencia y formación: ejemplo reproducible de segmentación médica con segmentation-models-pytorch y pesos en safetensors.
- Validación de protocolos de partición: útil para estudiar el efecto de particiones a nivel de participante y semillas en métricas de segmentación.
- Pruebas de robustez ante cambios de dominio: al haberse entrenado en Set2 y evaluado en Set1, sirve para experimentos de generalización entre subconjuntos.

## Benchmarks y rendimiento

| Fuente | clDice medio | IC 95% |
|---|---:|---|
| Paper, cinco ejecuciones | 0,8884 ± 0,0048 SD | No reportado |
| Checkpoint oficial | No disponible | — |
| Reproducción independiente, semilla 43 | 0,894315 | [0,886993, 0,902073] |

Diferencia para esta semilla: +0,005915. Se evaluaron las 210 imágenes de Set1 de 34 participantes, con 2.000 réplicas de bootstrap a nivel de participante. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de segmentación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una sola imagen de 384×384 (modelo de ~14,3 M de parámetros).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en V100.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: PyTorch + segmentation-models-pytorch (vía `safetensors`), exportación a ONNX o TorchScript para servicios de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo pequeño, se espera latencia de milisegundos por imagen en GPU moderna, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (U-Net ResNet-18) | 14,3 M | 384×384 px, 1 canal | Segmentación de nervios CCM | no disponible | Hugging Face |
| U-Net ResNet-34 (segmentation-models-pytorch) | ~24 M (aprox.) | flexible | Segmentación médica genérica | MIT (librería) | Público |
| nnU-Net (variante 2D) | variable | variable | Segmentación médica | Apache 2.0 | Público |

No se dispone de comparativas publicadas específicas para la tarea CCM-Seg más allá del propio paper original, cuyo checkpoint oficial no está disponible.

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia para el checkpoint, lo que impide asumir uso comercial sin consultar al autor.
- El repositorio original del paper no especificaba licencia de software en la revisión fijada, lo que añade incertidumbre legal sobre el pipeline.
- Modelo entrenado únicamente sobre Set2 de CCM-Seg; su generalización a otras poblaciones, equipos de microscopía o protocolos de captura no está validada.
- Entrada restringida a imágenes monocanal de 384×384; no admite otras resoluciones o canales sin reentrenamiento.
- Riesgo de falsos positivos/negativos en imágenes con artefactos o baja calidad, no cuantificado en la información disponible.
- No es un dispositivo médico: no debe usarse para diagnóstico clínico sin validación regulatoria.
- Reproducción con semillas distintas a las del paper original (42–46 frente a las cinco no disponibles), lo que limita la comparación exacta.
- Diferencias de hardware y software respecto al paper pueden introducir variaciones no controladas.

## Enlaces

- Hugging Face: https://huggingface.co/happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set2-to-set1-s43
- Paper: https://doi.org/10.1038/s41597-026-07418-6
- Repositorio del paper: https://github.com/qlnfm/CCM-Seg
- Dataset CCM-Seg (revisión 18779434): no disponible como enlace directo en la información proporcionada
