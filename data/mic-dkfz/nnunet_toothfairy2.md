# MIC-DKFZ/nnUNet_toothfairy2

## Resumen

nnUNet_toothfairy2 es un modelo de segmentación semántica 3D para imagen médica, concretamente para tomografía computarizada de haz cónico (CBCT) maxilofacial. Lo desarrolla el grupo MIC-DKFZ (División de Imagen Médica Computacional del Centro Alemán de Investigación del Cáncer, Heidelberg) y se distribuye como un modelo nnU-Net v2 ya entrenado sobre el conjunto de datos del reto ToothFairy2 de MICCAI 2024. Resuelve la delineación automática de 42 estructuras anatómicas y odontológicas en volúmenes CBCT con resolución isotrópica de 0,3 mm y valores en unidades Hounsfield.

El modelo se apoya en el framework nnU-Net, que no es una arquitectura fija sino un sistema de autoconfiguración que deriva la topología de red, el preprocesado y el esquema de entrenamiento a partir de las propiedades del dataset. En este caso la configuración seleccionada es un U-Net residual 3D (ResEnc U-Net L) con entrenamiento full-resolution, entrenador `onlyMirror01_DASegOrd0` y agregación de las cinco particiones (fold_all) con test-time mirroring. El repositorio ocupa 3,2 GB y se publica bajo licencia CC-BY-SA-4.0.

Su relevancia práctica reside en que cubre de una sola pasada tanto estructuras óseas y de tejidos blandos (mandíbula, maxilar, canales alveolares inferiores, senos maxilares, faringe) como elementos protésicos y dentales individualizados (puentes, coronas, implantes y las 32 piezas dentales). Esto lo convierte en una herramienta lista para flujos de planificación implantológica, cirugía oral y ortodoncia sin necesidad de reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, ResEnc U-Net 3D (U-Net residual con planes L, `3d_fullres`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de volúmenes, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en precisión nativa de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo lingüístico; las etiquetas están en inglés) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | checkpoint nativo nnU-Net v2 (repositorio de 3,2 GB); entrada y salida en `.nii.gz` |

## Arquitectura y entrenamiento

El modelo emplea la configuración `nnUNetTrainer_onlyMirror01_DASegOrd0__nnUNetResEncUNetLPlans__3d_fullres`, es decir, un U-Net residual 3D con planes de tamaño L entrenado a resolución completa. El entrenador aplica únicamente aumentación por espejo en el eje izquierda-derecha (`onlyMirror01`), lo que evita invertir la lateralidad anatómica, y usa `DASegOrd0`, un esquema de muestreo de regiones y orden de clases orientado a mitigar el desbalance entre etiquetas grandes y raras. La inferencia se realiza con las cinco particiones agregadas (fold_all) y test-time mirroring.

El entrenamiento se hizo sobre los 480 volúmenes del reto ToothFairy2 (MICCAI 2024, Universidad de Módena y Reggio Emilia): 417 volúmenes del conjunto A con campo de visión reducido y 63 del conjunto B con campo de visión amplio. Los datos originales en formato MHA se convirtieron a NIfTI eliminando los identificadores FDI no utilizados para que las etiquetas quedaran consecutivas de 0 a 42. No se documentan en la información disponible el número de épocas, la composición exacta de aumentaciones más allá del espejo lateral ni si hubo refinamiento posterior; nnU-Net no emplea RLHF ni DPO, sino entrenamiento supervisado con pérdida Dice más entropía cruzada.

## Capacidades

- Segmentación semántica 3D completa de CBCT maxilofacial en una sola pasada, con 42 clases de salida.
- Delineación ósea: mandíbula inferior, maxilar superior, canales alveolares inferiores izquierdo y derecho, senos maxilares y faringe.
- Identificación individualizada de las 32 piezas dentales con nomenclatura anatómica completa (incisivos, caninos, premolares y molares, incluidos terceros molares).
- Detección de elementos protésicos y restauradores: puentes, coronas e implantes.
- Manejo de dos campos de visión distintos (conjuntos A y B), lo que permite procesar volúmenes con cobertura parcial o ampliada.
- Entrada estandarizada en NIfTI (`.nii.gz`) con un único canal de imagen CT en unidades Hounsfield.
- Integración mediante CLI (`nnUNetv2_hub predict toothfairy2`) y API de Python (`from nnunetv2.hub import load`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión médica.

## Casos de uso

- Planificación de implantes dentales: el modelo delimita simultáneamente el hueso maxilar y mandibular, los canales alveolares inferiores y los implantes ya presentes, lo que permite al cirujano evaluar densidad ósea, distancia a estructuras nerviosas y posición de prótesis existentes antes de la intervención.
- Cirugía oral y maxilofacial: la segmentación de los canales alveolares inferiores y de los senos maxilares facilita la evaluación preoperatoria del riesgo de lesión nerviosa o de comunicación sinusal en extracciones y osteotomías.
- Ortodoncia y análisis dental automatizado: la identificación individual de las 32 piezas dentales permite calcular apiñamientos, rotaciones y extracciones de forma reproducible sobre grandes cohortes.
- Odontología forense y estudios poblacionales: la clasificación pieza a pieza y la detección de coronas, puentes e implantes posibilitan análisis estadísticos de salud bucodental a escala de cientos de volúmenes CBCT.
- Docencia y validación de segmentaciones manuales: al ser un modelo de referencia del reto ToothFairy2, sirve como anotador automático de partida que el especialista corrige, reduciendo el tiempo de etiquetado manual.
- Investigación en imagen médica: el repositorio incluye predicciones de validación cruzada de las cinco particiones, lo que permite reproducir experimentos y comparar variantes del propio framework (planes L, M y por defecto) con métricas homogéneas.
- Preprocesado para pipelines de fabricación digital: la salida NIfTI con etiquetas anatómicas puede alimentar la generación de guías quirúrgicas o modelos de impresión 3D.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de validación cruzada interna, no del conjunto de test del reto. La métrica CV Dice agrega las predicciones de las cinco particiones y promedia por etiqueta, de modo que las etiquetas pequeñas y raras pesan igual que las grandes; no es directamente comparable con la métrica del reto ToothFairy2.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer_onlyMirror01_DASegOrd0__nnUNetResEncUNetLPlans__3d_fullres` (por defecto) | 0,7654 | sí |
| `nnUNetTrainer_onlyMirror01_DASegOrd0__nnUNetResEncUNetMPlans__3d_fullres` | 0,7576 | sí |
| `nnUNetTrainer_onlyMirror01_DASegOrd0__nnUNetPlans__3d_fullres` | 0,7546 | sí |

Con la definición del reto (una etiqueta ausente tanto en referencia como en predicción cuenta como Dice 1), la variante por defecto alcanza un Dice medio de 0,8612 sobre los 480 casos y de 0,9086 sobre los 63 casos del conjunto F. Estos valores coinciden con la configuración nnU-Net ResEnc L sin espejo izquierda-derecha de la tabla 1 del artículo *Scaling nnU-Net for CBCT Segmentation* (0,8610 y 0,9083). No se han publicado resultados por etiqueta ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento a resolución completa en 3D con planes L sobre volúmenes CBCT de 0,3 mm es intensivo en memoria, por lo que se recomienda GPU de centro de datos con al menos 24-40 GB para volúmenes completos.
- GPU recomendadas: A100 (40/80 GB) o H100 para procesar volúmenes completos sin dividir; RTX 4090 (24 GB) puede ser suficiente con división en ventanas o reducción del tamaño de parche.
- GPU de consumo: posible en RTX 3090/4090 con gestión de memoria mediante inferencia por parches; en tarjetas de 8-12 GB el proceso será lento y requerirá troceado agresivo.
- Opciones de despliegue: nnU-Net v2 nativo (CLI `nnUNetv2_hub` y API `nnunetv2.hub.load`); no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_toothfairy2 (este) | nnU-Net ResEnc U-Net 3D | 42 | CBCT 0,3 mm, volúmenes NIfTI | CC-BY-SA-4.0 | Hugging Face (MIC-DKFZ) |
| Variante M del mismo entrenador | nnU-Net ResEnc U-Net 3D | 42 | CBCT 0,3 mm | CC-BY-SA-4.0 | Incluida en el mismo repositorio |
| Variante por defecto (`nnUNetPlans`) | nnU-Net U-Net 3D | 42 | CBCT 0,3 mm | CC-BY-SA-4.0 | Incluida en el mismo repositorio |

No se dispone en la información proporcionada de comparativas con otros modelos de segmentación dental o maxilofacial de terceros; no disponible.

## Limitaciones y advertencias

- El CV Dice bajo (0,7654) refleja que muchas etiquetas están ausentes en la mayoría de los casos; los falsos positivos en etiquetas raras (puentes, coronas, implantes, senos maxilares) penalizan fuertemente la métrica. En producción conviene filtrar por presencia anatómica esperada.
- El modelo se entrenó con los 480 volúmenes del reto; los resultados de validación cruzada son internos y pueden sobreestimar el rendimiento en datos de otras instituciones, escáneres o protocolos de adquisición.
- La cobertura anatómica depende del campo de visión: en volúmenes del conjunto A (campo reducido) el maxilar superior y los senos maxilares pueden quedar fuera de la imagen, lo que genera ausencias y posibles confusiones.
- No se documentan análisis de sesgo demográfico ni de equidad; la variabilidad en edad, etnia y estado dental de la cohorte de entrenamiento es desconocida.
- Riesgo de alucinación en sentido figurado: el modelo puede predecir estructuras inexistentes (por ejemplo, un implante o un tercer molar ausente) en casos límite; toda salida debe ser revisada por un profesional cualificado.
- La licencia CC-BY-SA-4.0 permite uso comercial pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- No es un dispositivo médico certificado; su uso en diagnóstico o planificación clínica requiere validación local y cumplimiento normativo.
- El modelo no procesa texto ni lenguaje natural: no admite instrucciones, tool calling ni razonamiento; solo acepta volúmenes de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_toothfairy2
- Artículo *Scaling nnU-Net for CBCT Segmentation* (Isensee, Kirchhoff et al., 2024): https://arxiv.org/abs/2411.17213
- Repositorio nnU-Net v2: https://github.com/MIC-DKFZ/nnUNet
- Reto ToothFairy2 (MICCAI 2024): no disponible en la información proporcionada
- Organización MIC-DKFZ en Hugging Face: https://huggingface.co/MIC-DKFZ
