# ClementP/OCTVideoRegistration

## Resumen

OCTVideoRegistration es un modelo de registro de imagen (image registration) desarrollado por ClementP para vídeos de tomografía de coherencia óptica (OCT) de B-scans, donde una misma localización retiniana se imagea repetidamente a lo largo del tiempo. El modelo predice el movimiento de cada fotograma respecto a un fotograma de referencia, estimando un desplazamiento lateral (`dx`) por fotograma y un desplazamiento axial por columna de A-scan (`dy(x)`). Es la segunda etapa del pipeline OcularRigidity, que segmenta la coroides, registra el vídeo y analiza la pulsación para medir el cambio pulsátil de grosor coroideo.

La particularidad arquitectónica es que el modelo no tiene codificador de imagen propio: opera sobre las características del codificador congelado del modelo de segmentación de coroides ChoroidSegmentationModule (SegFormer MiT-B2). Ambos modelos deben usarse juntos, en revisiones concretas y compatibles. El registro es completamente no supervisado: no se emplean desplazamientos de referencia ni objetivos de registro clásicos durante el entrenamiento.

El modelo tiene 4,5 millones de parámetros propios (más los 24,7 millones del modelo de segmentación congelado) y trabaja con fotogramas uint8 de 1536 × 1024 píxeles en la rejilla del PLEX Elite. Es relevante para investigación en oftología cuantitativa, donde la corrección de movimiento es un paso previo imprescindible para medir cambios micrométricos de grosor coroideo con precisión subpíxel.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cascada de etapas de correlación sobre pirámide de características del codificador SegFormer MiT-B2 congelado |
| Parámetros totales | 4,5 M propios + 24,7 M del modelo de segmentación congelado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (pytorch_model_hub_mixin / model_hub_mixin) |
| Entrada | Pirámides de características del codificador (canales [64, 128, 320, 512]) de un fotograma fijo y uno móvil |
| Formato de fotograma | uint8, 1536 filas × 1024 columnas, tamaño de píxel PLEX Elite (1,95 µm axial × 5,9 µm lateral) |
| Salida | `dx` (B,) y `dy` (B, W), en píxeles del fotograma de entrada |
| Checkpoint | época 10 de 10, paso 81.680 (mejor objetivo de validación) |

## Arquitectura y entrenamiento

El modelo es una cascada de una etapa por nivel del codificador, de grueso a fino. Cada etapa construye un volumen de correlación local (±6 px axiales, ±10 pasos de 8,0 px laterales) y refina el `dx` global y el `dy` por columna. El `dy` se descompone en un desplazamiento masivo más un residuo de media cero. El entrenamiento emplea además un calendario de progresión de grueso a fino.

El entrenamiento es completamente no supervisado, sin desplazamientos de verdad ni objetivos de registro clásicos. Los datos son 1.200 vídeos y 48.000 fotogramas: 400 vídeos de mácula PLEX Elite 9000 (338 pacientes), 400 de cabeza del nervio óptico PLEX Elite 9000 (362 pacientes) y 400 de mácula Heidelberg Spectralis (400 pacientes), con fotogramas Spectralis remuestreados a la rejilla PLEX. Cada vídeo aporta 40 fotogramas muestreados sin reemplazo con semilla reproducible; en PLEX se excluyen los primeros 20 y los últimos 10 fotogramas. La validación es el 5 % de los vídeos, dividida por paciente, con 40 pares por vídeo.

El objetivo combina varios términos ponderados: similitud de características del codificador congelado (1,0), correlación cruzada normalizada local multiescala (1,0), alineación lateral (1,0), distancia entre la línea de membrana de Bruch fija y la deformada analíticamente (0,1), suavidad de `dy(x)` (0,05), curvatura de `dy(x)` (0,02), cobertura del interior del fotograma (0,5), consistencia de ciclo en tripletes (0,3) y equivarianza a desplazamientos sintéticos (1,0). Las líneas de membrana de Bruch provienen del modelo de segmentación, ejecutado una vez sobre cada fotograma completo sin aumentos y almacenado con el conjunto de datos. La optimización usa AdamW con tasa de aprendizaje 0,0005 y decaimiento de peso 0,0001, lotes de 8 por GPU, 10 épocas, 2 GPU con PyTorch Lightning DDP y codificador en bf16.

## Capacidades

- Registro de movimiento en vídeos OCT de B-scan: estimación de desplazamiento lateral `dx` por fotograma y axial `dy(x)` por columna de A-scan.
- Corrección de movimiento no supervisada sin necesidad de anotaciones ni desplazamientos de verdad.
- Segmentación de coroides acoplada mediante el codificador compartido del modelo ChoroidSegmentationModule.
- Generación de fotogramas registrados y máscaras de coroides registradas a partir de un vídeo de entrada.
- Selección automática del fotograma de referencia (el más cercano al área coroidea mediana y luego el medoide de movimiento), con opción de fijarlo manualmente.
- Procesamiento por lotes de fotogramas (dimensión B) con salidas vectoriales y matriciales.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.

## Casos de uso

- Análisis de pulsación coroidea: el registro alinea los fotogramas de un vídeo temporal para medir el cambio pulsátil de grosor coroideo con precisión subpíxel, ya que el error de línea de membrana de Bruch tras el registro es de 0,71 px (aproximadamente 1,4 µm).
- Corrección de movimiento en estudios OCT longitudinales: se usa para estabilizar series de B-scans repetidos en una misma localización y eliminar el movimiento ocular y del paciente antes de cualquier análisis cuantitativo.
- Preprocesado en pipelines de investigación oftalmológica: integrado en OcularRigidity, ejecuta una pasada fusionada que comparte el codificador entre segmentación y registro, reduciendo el coste computacional.
- Segmentación coroidea con máscaras alineadas: el modelo devuelve `registered_masks`, útiles para comparar el área y grosor coroideo entre fotogramas tras compensar el movimiento.
- Validación de calidad de adquisición: los valores de `dx` y `dy(x)` permiten detectar vídeos con movimiento excesivo o deriva y descartarlos o marcarlos en estudios clínicos.
- Investigación en imagen médica no supervisada: sirve como referencia metodológica para registro aprendido sin etiquetas en modalidades de imagen médica con estructura laminar.

## Benchmarks y rendimiento

Objetivo de validación no supervisado sobre pacientes no vistos, en el checkpoint publicado:

| Métrica | Valor |
|---|---|
| Objetivo total | 2,086 |
| Error de línea de membrana de Bruch tras deformación | 0,71 px (aproximadamente 1,4 µm) |
| Inconsistencia de ciclo | 0,14 px |
| Error ante desplazamiento sintético | 0,17 px |

No se han publicado resultados comparativos con otros modelos de registro en la información disponible. El objetivo total y el error de membrana de Bruch dependen del modelo de segmentación empleado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4,5 M de parámetros propios más 24,7 M congelados, el modelo es muy ligero y cabe holgadamente en GPU de consumo, aunque el coste real lo domina el procesamiento de fotogramas de 1536 × 1024.
- GPU recomendadas: cualquier GPU con soporte CUDA; el entrenamiento se realizó con 2 GPU en bf16 (modelo no especificado). Para inferencia, una RTX 4090 o superior ofrece margen amplio; también es viable en GPUs de gama media.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; verificar memoria para lotes grandes de fotogramas de alta resolución.
- Opciones de despliegue: PyTorch nativo a través del paquete OcularRigidity (`segment_and_register`), con `from_pretrained` y `.cuda()`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de registro de OCT ni con alternativas de registro de imagen médica.

## Limitaciones y advertencias

- Dependencia estricta del modelo de segmentación ChoroidSegmentationModule en la revisión `version-4.0.0` y del checkpoint `reg_segformer_mit_b2_bmlines`; usar otras revisiones puede romper la compatibilidad.
- Entrenado exclusivamente con dispositivos Zeiss PLEX Elite 9000 y Heidelberg Spectralis; el rendimiento en otros dispositivos o protocolos de adquisición no está documentado.
- Requiere fotogramas en la rejilla PLEX Elite (1536 × 1024, píxel de 1,95 µm axial × 5,9 µm lateral); los fotogramas Spectralis deben remuestrearse y rellenarse a esa rejilla.
- El objetivo total y el error de membrana de Bruch dependen del modelo de segmentación, por lo que errores de segmentación se propagan al registro.
- Licencia no disponible: no se puede confirmar el uso comercial; verificar antes de cualquier despliegue en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de desplazamientos espurios en vídeos con movimiento extremo o mala calidad de imagen.
- Modelo de investigación médica: no está validado como dispositivo médico ni para diagnóstico clínico.
- Solo procesa imágenes OCT de B-scan monocanal; no admite texto, audio ni otras modalidades.

## Enlaces

- Hugging Face: https://huggingface.co/ClementP/OCTVideoRegistration
- Modelo de segmentación asociado: https://huggingface.co/ClementP/ChoroidSegmentationModule/tree/version-4.0.0
