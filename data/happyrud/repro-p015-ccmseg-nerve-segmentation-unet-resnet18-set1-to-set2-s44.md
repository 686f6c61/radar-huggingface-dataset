# happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set1-to-set2-s44

## Resumen

Este checkpoint es una reproducción independiente del modelo de segmentación de nervios en imágenes de microscopía confocal corneal (CCM) publicado en el artículo de Qiao, Cao y Hou, *An Annotated Corneal Confocal Microscopy Dataset for Nerve Segmentation and Clinical Characterization* (Scientific Data, 2026). Lo desarrolla el usuario happyRud y no procede de los autores originales del paper, sino de un reentrenamiento propio sobre el dataset público CCM-Seg (revisión 18779434, licencia CC BY 4.0), ya que ni el artículo ni el repositorio oficial proporcionan un checkpoint de segmentación público.

Técnicamente es una U-Net con encoder ResNet-18 inicializado con pesos de ImageNet, adaptada a una única entrada en escala de grises y una única clase de salida (nervio frente a fondo). El modelo tiene 14.333.521 parámetros y procesa imágenes de 384×384 píxeles. Su relevancia es acotada: sirve como referencia reproducible para quien quiera validar el pipeline de segmentación de CCM-Seg sin depender de un checkpoint oficial inexistente, y como punto de partida para tareas de segmentación de estructuras nerviosas en córnea.

El checkpoint corresponde al split Set1 → Set2 con semilla 44, y reporta un clDice medio de 0,906887 sobre las 200 imágenes del conjunto de test externo Set2 (54 participantes), frente al 0,9154 ± 0,0048 del paper. Es, por tanto, un modelo de investigación especializado, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-18 |
| Parámetros totales | 14.333.521 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 384×384) |
| Tipos de cuantización | no disponible (pesos en FP32 en safetensors) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una U-Net estándar de segmentation-models-pytorch con encoder ResNet-18. La entrada es una imagen en escala de grises de 384×384 píxeles normalizada a [0,1] y la salida es un mapa de una sola clase (nervio) tras aplicar una sigmoide con umbral estricto > 0,5. El encoder se inicializa con pesos de ImageNet y se adapta a un canal de entrada.

El entrenamiento se realizó sobre el split Set1 del dataset CCM-Seg, dividido a nivel de participante con la ratio de validación oficial de 0,1 y semilla de split 42. Se usaron 20 épocas, batch de 8, optimizador Adam con tasa 0,001, precisión FP32 y una función de pérdida que combina Dice y soft-clDice con pesos iguales. El checkpoint seleccionado minimiza la pérdida de validación. La reproducción usó semillas de entrenamiento 42–46 (la 44 es la de este checkpoint) porque las cinco semillas originales del paper no estaban disponibles, y se ejecutó en V100 con PyTorch 2.6.0, Lightning 2.6.6 y segmentation-models-pytorch 0.5.0, hardware y versiones distintas a las del artículo.

## Capacidades

- Segmentación binaria de nervios en imágenes de microscopía confocal corneal.
- Procesamiento de imágenes en escala de grises de 384×384 píxeles.
- Generación de máscaras de probabilidad por píxel con umbral configurable.
- Evaluación reproducible del pipeline CCM-Seg sobre el conjunto de test externo Set2.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni vídeo.

## Casos de uso

- Reproducción de resultados científicos: permite verificar el clDice reportado en el paper sobre Set2 sin depender de un checkpoint oficial, usando la misma partición y métrica.
- Segmentación de nervios en estudios de córnea: se puede aplicar a nuevas imágenes CCM para obtener máscaras de fibras nerviosas como paso previo a la caracterización clínica (densidad, longitud, tortuosidad).
- Baseline para comparación de arquitecturas: sirve como referencia U-Net/ResNet-18 frente a modelos más grandes o encoders más profundos en la misma tarea.
- Generación de datos anotados de forma asistida: las máscaras predichas pueden usarse como preanotación para revisión humana en nuevos lotes de imágenes.
- Validación de pipelines de preprocesado: al tener un umbral y una normalización documentados, permite comprobar que un pipeline de inferencia reproduce las métricas esperadas.
- Docencia e investigación en segmentación médica: ejemplo completo y reproducible de entrenamiento con segmentation-models-pytorch sobre un dataset público con licencia CC BY 4.0.

## Benchmarks y rendimiento

| Fuente | clDice medio | IC 95% |
|---|---:|---|
| Paper, cinco ejecuciones | 0,9154 ± 0,0048 SD | No reportado |
| Checkpoint oficial | No disponible | — |
| Reproducción independiente, semilla 44 | 0,906887 | [0,900682, 0,913284] |

La diferencia de esta semilla respecto al paper es de -0,008513. Se evaluaron las 200 imágenes de Set2 (54 participantes) una sola vez. El intervalo de confianza se calculó con 2.000 réplicas de bootstrap a nivel de participante y captura la variabilidad de muestreo del test condicionada a esta semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB en FP32 para un modelo de 14,3 M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se entrenó en V100, pero la inferencia funciona en RTX 3060, RTX 4090, T4, etc.
- Cabe en GPU consumer: sí, en cualquier modelo con 2 GB o más.
- Opciones de despliegue: PyTorch con segmentation-models-pytorch y safetensors; exportación a ONNX o TorchScript para servir; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | clDice (Set2) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este checkpoint (U-Net ResNet-18, semilla 44) | 14,3 M | 384×384 | 0,906887 | no disponible | Hugging Face |
| Reproducción del paper (cinco semillas) | no disponible | 384×384 | 0,9154 ± 0,0048 | no disponible | No publicado |
| Checkpoint oficial CCM-Seg | no disponible | no disponible | no disponible | no disponible | No disponible |

No se dispone de información sobre otros modelos comparables de segmentación de nervios en CCM en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo oficial: procede de un reentrenamiento independiente y no ha sido validado por los autores del paper.
- La licencia no está declarada en el repositorio; el dataset de origen es CC BY 4.0, pero la licencia de los pesos es incierta, lo que impide asumir uso comercial sin aclaración.
- Entrenado con hardware y versiones de software distintas a las del paper, y con semillas 42–46 en lugar de las originales, por lo que las diferencias de rendimiento pueden deberse a estos factores.
- El rendimiento se ha medido solo sobre el conjunto Set2 de CCM-Seg; la generalización a otros equipos, protocolos de captura o poblaciones no está evaluada.
- Riesgo de falsos negativos o positivos en imágenes con baja calidad, artefactos o iluminación no uniforme; el umbral fijo > 0,5 puede no ser óptimo para todos los lotes.
- No apto para uso clínico directo sin validación adicional y supervisión profesional.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/happyRud/repro-p015-ccmseg-nerve-segmentation-unet-resnet18-set1-to-set2-s44
- Paper: https://doi.org/10.1038/s41597-026-07418-6
- Repositorio oficial CCM-Seg: https://github.com/qlnfm/CCM-Seg
- Dataset CCM-Seg (revisión 18779434): no disponible enlace directo en la información proporcionada
