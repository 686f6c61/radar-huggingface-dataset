# happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set2-to-set1-s42

## Resumen

Este repositorio contiene un checkpoint de segmentación de imágenes obtenido en una reproducción independiente del trabajo de Qiao, Cao y Hou, publicado en *Scientific Data* (2026) bajo el título *An Annotated Corneal Confocal Microscopy Dataset for Nerve Segmentation and Clinical Characterization*. Se trata de una U-Net con encoder ResNet-18 inicializado con pesos de ImageNet, entrenada para segmentar fibras nerviosas en imágenes de microscopía confocal corneal (CCM). El autor del checkpoint, happyRud, no tiene relación con los autores originales del dataset ni del artículo.

El interés del modelo es metodológico más que de producto: los autores del paper no publicaron ningún checkpoint oficial, y este repositorio ofrece una reproducción entrenada de forma independiente con semilla 42, evaluada sobre el conjunto de test externo Set1 completo (210 imágenes de 34 participantes). El resultado reportado es un clDice medio de 0,877168 con intervalo de confianza del 95 % [0,867692, 0,885986], frente al 0,8884 ± 0,0048 del artículo, lo que supone una diferencia de −0,011232 para esta semilla.

El modelo es de propósito muy específico: entrada en escala de grises de 384×384 píxeles, salida binaria de segmentación de nervio, 14.333.521 parámetros y un tamaño de repositorio de 0,1 GB. No es un modelo de lenguaje ni un modelo multimodal general; su relevancia radica en servir como referencia reproducible para quien quiera validar o comparar pipelines de segmentación sobre el dataset CCM-Seg.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-18 (segmentation-models-pytorch) |
| Parametros totales | 14.333.521 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 384×384 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de segmentación de imágenes) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Canales de entrada | 1 (escala de grises) |
| Canales de salida | 1 (máscara binaria de nervio) |
| Resolucion de entrada | 384×384 |
| Umbral de inferencia | sigmoide estricto > 0,5 |

## Arquitectura y entrenamiento

La arquitectura es una U-Net estándar con encoder ResNet-18 inicializado con pesos de ImageNet, adaptada a una única canal de entrada (`in_channels=1`) y una única clase de salida (`classes=1`). La implementación proviene de la librería `segmentation-models-pytorch` versión 0.5.0. El checkpoint se carga con `strict=True` sobre el estado del diccionario exportado en safetensors.

El entrenamiento se realizó sobre el split Set2 del dataset CCM-Seg (revisión 18779434, licencia CC BY 4.0), dividido a nivel de participante con la ratio de validación oficial de 0,1 y semilla de split 42. Se usaron 20 épocas, batch de 8, optimizador Adam con tasa de aprendizaje 0,001, precisión FP32 y una función de pérdida que combina Dice y soft-clDice con pesos iguales. El checkpoint seleccionado es el que minimiza la pérdida de validación. El entrenamiento se ejecutó en una V100 con PyTorch 2.6.0 y Lightning 2.6.6. El autor indica que las semillas originales del paper no estaban disponibles y que se eligieron las semillas 42–46 como sustituto; este checkpoint corresponde a la semilla 42.

La inferencia se realiza sobre imágenes en escala de grises de 384×384 reescaladas a [0,1], aplicando un umbral sigmoide estricto mayor que 0,5 para decidir los píxeles de nervio. El autor advierte que el hardware y el software difieren de los del artículo original, lo que puede introducir variaciones respecto a los resultados publicados.

## Capacidades

- Segmentación binaria de fibras nerviosas en imágenes de microscopía confocal corneal.
- Procesamiento de imágenes en escala de grises a resolución fija de 384×384.
- Salida de máscara de probabilidad por píxel, binarizable con umbral 0,5.
- Evaluación reproductible sobre el conjunto de test externo Set1 (210 imágenes, 34 participantes).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento explícito, visión general, audio ni otras modalidades.

## Casos de uso

- Reproducción y verificación de resultados científicos: sirve para contrastar el clDice reportado en el paper original con una implementación independiente, usando el mismo split y protocolo de evaluación, lo que permite auditar la robustez del método.
- Investigación en segmentación de imágenes médicas: el checkpoint puede utilizarse como línea base para experimentar con variantes de arquitectura, funciones de pérdida o aumentos de datos sobre el dataset CCM-Seg.
- Análisis de densidad de fibras nerviosas: la máscara binaria generada permite calcular métricas morfológicas (longitud, densidad, ramificaciones) sobre imágenes CCM, un paso previo habitual en estudios clínicos de neuropatía corneal.
- Docencia y formación en pipelines de segmentación: al ser un modelo pequeño (14,3 M de parámetros) y con un script de carga mínimo, resulta adecuado para demostrar el flujo completo de carga, inferencia y evaluación en un entorno controlado.
- Comparación de estrategias de inicialización: al usar pesos de ImageNet sobre un encoder ResNet-18, permite estudiar el impacto del preentrenamiento natural frente a entrenamiento desde cero en un dominio médico muy alejado del natural.
- Validación de infraestructura de despliegue: su reducido tamaño y su formato safetensors lo hacen útil para probar pipelines de inferencia por lotes en GPUs modestas antes de escalar a modelos mayores.
- Análisis de variabilidad entre semillas: junto con los checkpoints de las semillas 43–46 (si se publican), permite estimar la dispersión de resultados atribuible a la inicialización y al orden de los datos.

## Benchmarks y rendimiento

| Fuente | clDice medio | IC 95 % | Diferencia respecto al paper |
|---|---:|---|---:|
| Paper, cinco ejecuciones | 0,8884 ± 0,0048 (DE) | no reportado | — |
| Checkpoint oficial | no disponible | — | — |
| Reproducción independiente, semilla 42 | 0,877168 | [0,867692, 0,885986] | −0,011232 |

El intervalo de confianza se calculó con 2.000 réplicas de bootstrap a nivel de participante y captura la variabilidad de muestreo del test condicionada a esta semilla. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (14,3 M de parámetros, unos 57 MB de pesos); el pico real depende del tamaño de lote y de las activaciones intermedias a 384×384.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en una V100, pero la inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: PyTorch nativo con `segmentation-models-pytorch`, exportación a ONNX o TorchScript para servir con ONNX Runtime o Triton; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | clDice en Set1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este checkpoint (U-Net ResNet-18, semilla 42) | 14,3 M | 384×384, 1 canal | 0,877168 | no disponible | Hugging Face |
| Reproducción del paper (5 semillas) | no disponible | 384×384, 1 canal | 0,8884 ± 0,0048 | no disponible | Solo resultados, sin checkpoint |
| Checkpoint oficial de los autores | no disponible | no disponible | no disponible | no disponible | No publicado |
| Otras arquitecturas de segmentación (U-Net, DeepLabV3+, SegFormer) sobre CCM-Seg | no disponible | variable | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de alternativas comparables sobre el mismo conjunto de test en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: solo segmenta fibras nerviosas en imágenes CCM en escala de grises a 384×384; no es transferible directamente a otras modalidades de imagen sin reentrenamiento.
- Reproducción independiente, no oficial: el autor no tiene relación con los autores del paper ni del dataset, y el resultado difiere del publicado en −0,011232 para esta semilla.
- Semillas no equivalentes: las semillas originales del paper no estaban disponibles y se sustituyeron por 42–46, por lo que la comparación no es exactamente equivalente.
- Diferencias de hardware y software respecto al artículo original (V100, PyTorch 2.6.0, Lightning 2.6.6, smp 0.5.0), lo que puede afectar a la reproducibilidad exacta.
- Licencia no disponible: no se especifica licencia para los pesos, lo que impide confirmar si el uso comercial está permitido; el dataset subyacente es CC BY 4.0, pero la licencia del código original no estaba declarada en la revisión fijada.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de falsos positivos y falsos negativos en la máscara, especialmente en imágenes con artefactos, baja calidad o fuera de distribución.
- Umbral fijo de 0,5: no se documenta calibración ni sensibilidad al umbral, lo que puede afectar a métricas aguas abajo.
- Sesgos potenciales derivados de la composición del dataset (34 participantes en Set1, origen clínico concreto) que pueden no representar otras poblaciones o equipos de captura.
- Sin garantías de mantenimiento ni soporte por parte del autor.
- No apto para uso clínico directo sin validación externa adicional.

## Enlaces

- Hugging Face: https://huggingface.co/happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set2-to-set1-s42
- Paper original: https://doi.org/10.1038/s41597-026-07418-6
- Repositorio de los autores: https://github.com/qlnfm/CCM-Seg
- Commit fijado del repositorio: b1581f375a0cffd97293e93885bad108f4619da5
- Dataset CCM-Seg (revisión 18779434): no disponible como enlace directo en la información proporcionada
- Librería segmentation-models-pytorch: no disponible como enlace directo en la información proporcionada
