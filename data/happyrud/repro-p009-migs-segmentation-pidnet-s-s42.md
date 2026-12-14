# happyRud/repro-p009-migs-segmentation-pidnet-s-s42

## Resumen

Este repositorio contiene un checkpoint de segmentación de imágenes basado en la arquitectura PIDNet-S, entrenado por el usuario happyRud como reproducción independiente del trabajo de Wang et al. sobre segmentación de vídeo quirúrgico en cirugía de glaucoma mínimamente invasiva (MIGS), publicado en Scientific Data en 2026. El objetivo del autor es replicar los resultados del artículo original sobre el subconjunto público del dataset alojado en Zenodo, ante la ausencia de pesos oficiales publicados por los autores del paper.

El modelo es una red neuronal convolucional de segmentación semántica en tiempo real (familia PIDNet, variante pequeña "S"), inicializada desde cero y entrenada durante ocho épocas en FP32 sobre 120 fotogramas de entrenamiento. El rendimiento reportado es muy bajo (macro IoU del 4,64 % en validación), lo que el propio autor atribuye a la falta de una leyenda confirmada de intensidades a clases y a la ausencia del split de benchmark original.

Se trata, por tanto, de un artefacto de investigación reproducible, no de un modelo listo para producción ni con validación clínica. Su interés es metodológico: documenta un intento de reproducción fallido y las causas probables (protocolo de etiquetas ambiguo, dataset reducido, divergencia respecto al benchmark del paper).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PIDNet-S (red convolucional de segmentación en tiempo real con ramas P, I y D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (checkpoint entrenado en FP32) |
| Idiomas soportados | no aplica (segmentación de imágenes) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,0 GB; presumiblemente PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

PIDNet es una arquitectura de segmentación semántica en tiempo real que combina tres ramas: una rama de detalle (P), una rama de contexto (I) con atención tipo pagoda, y una rama de frontera (D) que refina los límites. La variante S es la de menor coste computacional de la familia. El código empleado es el repositorio oficial de PIDNet con licencia MIT, en la revisión 4c158cf24ce432f0a8cb43364fae38d93cee0dc3.

El entrenamiento se realizó con inicialización desde cero (sin pesos preentrenados), semilla 42, ocho épocas en FP32, batch de 2, optimizador SGD con learning rate 0,01, momento 0,9 y weight decay 0,0005. Se usaron pérdidas auxiliares semántica y de frontera. La resolución de entrenamiento fue de 1536 × 1024 píxeles. Los subconjuntos separados por prefijo de vídeo contienen 120/40/35 fotogramas de 24/8/7 prefijos respectivamente. La selección de época se hizo por macro IoU de validación, resultando la época 4. El código de intensidad 1 se trató como fondo por prevalencia y el resto como etiquetas numéricas, ante la falta de una leyenda confirmada de intensidad a clase.

## Capacidades

- Segmentación semántica de imágenes de vídeo quirúrgico MIGS a resolución 1536 × 1024.
- Producción de máscaras por píxel con etiquetas numéricas derivadas de los códigos de intensidad originales.
- Evaluación con métricas de solapamiento (macro IoU, Dice, recall, precisión) sobre subconjuntos separados por prefijo de vídeo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo de razonamiento.
- No incluye visión general: está especializado en un único dominio (cirugía de glaucoma).

## Casos de uso

- Reproducción de investigación: sirve como referencia documentada de un intento de replicar el benchmark de Wang et al., útil para investigadores que quieran identificar dónde falla el protocolo de etiquetas.
- Análisis de protocolos de etiquetado: permite estudiar el impacto de tratar el código de intensidad 1 como fondo frente a otras convenciones, comparando métricas resultantes.
- Auditoría de datasets quirúrgicos: el checkpoint y sus métricas ayudan a cuantificar la ambigüedad del subconjunto público de Zenodo 19438128 antes de usarlo en nuevos experimentos.
- Baseline negativo: sirve como cota inferior de rendimiento para comparar futuros entrenamientos con pesos preentrenados o con una leyenda de clases corregida.
- Estudio de sensibilidad a datos: con solo 120 fotogramas de entrenamiento, es útil para analizar cómo escala (o no) PIDNet-S con datos escasos en dominio médico.
- Docencia y formación: ejemplo práctico de pipeline de segmentación en PyTorch con pérdidas auxiliares y partición por prefijo de vídeo para evitar fuga de información.
- No es adecuado para uso clínico, diagnóstico ni asistencia intraoperatoria real.

## Benchmarks y rendimiento

| Metrica (held-out) | Reproduccion | IC 95 % bootstrap por video | Test externo del paper | Reproduccion con pesos oficiales |
|---|---:|---:|---:|---:|
| Macro IoU | 4,64 % | 3,56–7,17 % | 79,4 % | no disponible |
| Dice | 6,04 % | 5,17–8,75 % | 87,8 % | no disponible |
| Recall | 7,95 % | 7,03–12,18 % | 86,6 % | no disponible |
| Precision | 11,20 % | 7,53–21,43 % | 89,7 % | no disponible |

La enorme brecha entre la reproducción (4,64 % macro IoU) y el test externo del paper (79,4 %) refleja, según el autor, diferencias en el protocolo de datos y etiquetas, no una comparación directa de la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; PIDNet-S es una red ligera, pero el repositorio no publica pesos ni mediciones.
- GPU recomendadas: no disponible. Por la resolución de entrada (1536 × 1024) y el carácter en tiempo real de PIDNet-S, se requeriría al menos una GPU de gama media-alta, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; el tamaño del repo es de 0,0 GB, lo que sugiere que los pesos podrían no estar subidos.
- Opciones de despliegue: no disponible; al ser un modelo PyTorch de segmentación, el despliegue habitual sería con PyTorch/TorchScript/ONNX, pero no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PIDNet-S (este repo) | no disponible | 1536 × 1024 | Macro IoU 4,64 % (held-out propio) | MIT | Checkpoint en HF (repo 0,0 GB) |
| PIDNet-S oficial (Xu et al.) | ~7,6 M (variante S, referencia general) | imágenes de segmentación urbana | SOTA en Cityscapes/ADE20K en su clase | MIT | Código y pesos públicos |
| Segment Anything (SAM) | 632 M (ViT-H) | imágenes generales | no comparable en dominio quirúrgico sin fine-tuning | Apache 2.0 | Pesos públicos |
| DeepLabv3+ (ResNet-50) | ~26 M | imágenes generales | no disponible en este dominio | BSD-3 | Pesos públicos |

La comparación directa con el PIDNet-S oficial no es válida porque este checkpoint se ha entrenado sobre un dataset quirúrgico distinto y con un protocolo de etiquetas ambiguo. SAM y DeepLabv3+ se incluyen solo como referencia de categoría; no hay resultados publicados de ellos sobre este subconjunto MIGS.

## Limitaciones y advertencias

- Rendimiento muy bajo (macro IoU 4,64 %, Dice 6,04 %) y sin validación clínica; no debe usarse en entornos médicos reales.
- El propio autor reconoce que el release carece de una leyenda confirmada de intensidad a clase y del split de benchmark original, lo que invalida la comparación con el paper.
- El código de intensidad 1 se trata como fondo por convención de prevalencia, no por una definición oficial; esto puede introducir sesgo sistemático en las máscaras.
- Entrenamiento desde cero con solo 120 fotogramas y 8 épocas: alta probabilidad de infraajuste y de sobreajuste a los prefijos de vídeo de entrenamiento.
- Licencia MIT permite uso comercial del código y pesos, pero el dataset de origen (Zenodo 19438128) es CC BY 4.0 y debe atribuirse.
- El repositorio ocupa 0,0 GB, por lo que no está claro que los pesos estén realmente disponibles para descarga.
- No hay información sobre sesgos demográficos, de iluminación o de instrumental quirúrgico; el dominio es extremadamente estrecho.
- Riesgo de alucinación no aplica (no genera texto), pero sí de falsos positivos y negativos en la segmentación con métricas muy pobres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/happyRud/repro-p009-migs-segmentation-pidnet-s-s42
- Paper original (Wang et al., Scientific Data 13, 1257, 2026): DOI 10.1038/s41597-026-07535-2
- Dataset en Zenodo: https://zenodo.org/records/19438128 (CC BY 4.0)
- Código PIDNet (revisión 4c158cf24ce432f0a8cb43364fae38d93cee0dc3): repositorio oficial de PIDNet con licencia MIT
