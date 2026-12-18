# DKAI-Tech/DKAI-BreastSeg-FTV-v1

## Resumen

DKAI-BreastSeg-FTV-v1 es un modelo de segmentación 3D de volúmenes tumorales funcionales (FTV, por sus siglas en inglés) en imágenes de resonancia magnética mamaria con contraste dinámico (DCE-MRI) de pacientes en tratamiento previo. Lo desarrolla DKAI-Tech y está construido sobre nnU-Net v2 (`PlainConvUNet`), con 30.704.074 parámetros entrenables y un tamaño de parche de `[56, 192, 192]` vóxeles.

El modelo resuelve una tarea muy concreta: generar una máscara binaria 3D de la región con realce temprano significativo (≥70 % dentro de un volumen de interés definido manualmente), que es la definición de FTV empleada en el corpus BreastDCEDL de I-SPY2 (ACRIN-6698). No reproduce contornos anatómicos de tumor completo (STV), una distinción crítica para interpretar correctamente sus métricas.

Su relevancia radica en que ofrece un punto de partida reproducible y con protocolo de inferencia congelado para investigadores que comparan líneas base de nnU-Net sobre DCE-MRI mamaria. La licencia CC-BY-4.0 permite uso en investigación con atribución, aunque el autor restringe explícitamente su uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `PlainConvUNet` de nnU-Net v2 (6 etapas, características `[32, 64, 128, 256, 320, 320]`, `InstanceNorm3d`) |
| Parametros totales | 30.704.074 entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentación de imagen 3D); parche de entrada `[56, 192, 192]` vóxeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (etiqueta de idioma del repositorio); la tarea es de imagen, no lingüística |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `checkpoint_final.pth` (PyTorch, incluido en el zip de exportación) |
| Modalidales de entrada | 3 canales DCE-MRI: precontraste, postcontraste temprano y sustracción positiva |
| Espaciado objetivo | `[2.0, 0.6836, 0.6836]` mm (tras transposición de ejes de nnU-Net) |
| Stack | `nnunetv2==2.8.1`, `torch==2.8.0+cu128`, `dynamic-network-architectures==0.4.4` |
| Dataset ID | `Dataset010_BreastTumor_ISPY2_Commercial` |
| SHA-256 | `c9afe7f8614192b4e50e2e2b47a7b44c8c7d1736dcf757dad6fd4e8a6df46eeb` |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La red es una U-Net convolucional 3D completa (`PlainConvUNet`) con seis etapas y supervisión profunda activada únicamente durante el entrenamiento. La normalización es z-score por canal con `use_mask_for_norm=False`, y la inicialización es aleatoria, sin pesos preentrenados de ImageNet ni externos. El optimizador es SGD con momento 0,99 y Nesterov, tasa de aprendizaje 0,01 y planificador `PolyLR` con exponente 0,9; la función de pérdida combina Dice y entropía cruzada, más la supervisión profunda.

El entrenamiento se realizó sobre 784 casos oficiales de entrenamiento de I-SPY2 (BreastDCEDL) durante 1000 épocas, aproximadamente 30 horas en una única NVIDIA L4. La selección del checkpoint se hizo con 99 pacientes de validación del fold 0. El autor publica los pesos finales (`checkpoint_final.pth`) en lugar del mejor checkpoint porque la validación avanzada mostró un Dice de volumen completo de 0,822 para el modelo final frente a 0,818 para el mejor checkpoint. No se emplea ensamblado de 5 folds ni EMA.

El protocolo de inferencia está congelado para garantizar paridad con los benchmarks: configuración `3d_fullres`, fold 0, `tile_step_size` de 0,5, mezcla gaussiana activada, TTA con espejo activada y sin postprocesado.

## Capacidades

- Segmentación binaria 3D de regiones FTV (realce temprano ≥70 % dentro de un VOI) sobre DCE-MRI mamaria pretratamiento.
- Entrada multimodal de tres canales: precontraste, postcontraste temprano y sustracción positiva (`float32 max(ch1 − ch0, 0)`).
- Salida de máscara binaria en la misma rejilla de vóxeles que la entrada, con cálculo directo de volumen en mililitros a partir de los zooms del encabezado.
- Inferencia por ventana deslizante con mezcla gaussiana y TTA de espejo, adecuada para volúmenes 3D completos.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni soporte multilingüe: es exclusivamente un modelo de imagen.
- No incorpora modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en segmentación FTV sobre I-SPY2: el modelo sirve como línea base reproducible con protocolo de inferencia congelado para comparar variantes de nnU-Net o arquitecturas alternativas sobre entradas DCE de tres canales.
- Validación de pipelines de preprocesado DICOM a NIfTI: al exigir una geometría concreta (matriz de cosenos identidad, eje 0 como pila axial, espaciado correcto), el modelo permite comprobar si la conversión de DICOM reproduce el diseño de la rejilla de entrenamiento.
- Cuantificación de volumen tumoral funcional en estudios retrospectivos: la fórmula `volumen_mL = vóxeles × (sx × sy × sz) / 1000` permite obtener medidas de FTV para análisis de respuesta en cohortes de investigación.
- Comparación de métricas FTV frente a STV: útil para equipos que quieran cuantificar la diferencia entre contornos funcionales y anatómicos y evitar mezclar métricas de I-SPY2 e I-SPY1.
- Desarrollo de herramientas de anotación asistida en investigación: la máscara predicha puede servir como inicialización para revisión experta en conjuntos de datos propios, siempre con validación local.
- Auditoría de generalización entre sitios: al estar entrenado solo en I-SPY2, permite medir la degradación al aplicar el modelo a escáneres con tiempos de contraste o geometrías distintos, como paso previo a cualquier reentrenamiento.
- Docencia y reproducción metodológica: el repositorio documenta hiperparámetros, pérdidas y selección de checkpoint, lo que facilita replicar el flujo completo de nnU-Net v2 en un caso real.

## Benchmarks y rendimiento

| Cohorte | n | Metrica | Valor |
|---|---|---|---|
| Validación de desarrollo (fold 0) | 99 | Dice de volumen completo, checkpoint final | 0,822 |
| Validación de desarrollo (fold 0) | 99 | Dice de volumen completo, mejor checkpoint | 0,818 |
| Holdout bloqueado | 99 | Dice medio | 0,804 |
| Holdout bloqueado | 99 | Dice mediano | No disponible en la información proporcionada |
| Test externo I-SPY1 | No realizado | — | No disponible |

Las métricas siguen un plan de análisis congelado con bootstrap a nivel de paciente (2000 remuestreos, semilla `20261130`, intervalo de confianza percentil del 95 %). El autor advierte explícitamente de que el pseudo-Dice EMA de parche de entrenamiento (~0,87) no debe citarse como rendimiento de validación, porque es optimista frente a la evaluación de volumen completo por ventana deslizante. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otras arquitecturas) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 30,7 millones de parámetros y parches de `[56, 192, 192]`, el requisito es moderado, pero el consumo real depende del tamaño del volumen y de la ventana deslizante.
- GPU de entrenamiento de referencia: una NVIDIA L4, con ~30 horas para 1000 épocas sobre 784 casos.
- GPU recomendadas para inferencia: cualquier GPU con soporte CUDA compatible con `torch==2.8.0+cu128`; una L4 o superior (A100, H100, RTX 4090) ofrece margen sobrado.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8-16 GB de VRAM, aunque no se publica una cifra verificada.
- Opciones de despliegue: nnU-Net v2 (`nnunetv2==2.8.1`) como vía oficial; no se documentan exportaciones a ONNX, TensorRT, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / parche | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DKAI-BreastSeg-FTV-v1 | 30.704.074 | Parche `[56, 192, 192]` vóxeles | Dice 0,804 en holdout I-SPY2 (n=99) | CC-BY-4.0 | Hugging Face |
| nnU-Net v2 genérico (línea base del autor) | No disponible | Configurable | No disponible | Apache-2.0 (software) | Repositorio oficial |
| Otros modelos de segmentación mamaria en DCE-MRI | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de modelos comparables en la información proporcionada; la única referencia directa es la propia línea base de nnU-Net v2 empleada por el autor.

## Limitaciones y advertencias

- Uso exclusivo en investigación: el autor prohíbe explícitamente el uso en diagnóstico clínico, decisiones de tratamiento y despliegue regulatorio.
- Evaluación limitada a I-SPY2: el holdout bloqueado tiene 99 casos y no se realizó test externo en I-SPY1, por lo que la generalización a otras cohortes no está demostrada.
- Un solo fold: no hay ensamblado de 5 folds y los pesos liberados son los finales, no los de mejor Dice de parche.
- Confusión FTV/STV: las etiquetas son funcionales (realce temprano ≥70 % dentro de un VOI), no contornos anatómicos manuales de tumor completo; no deben compararse con métricas STV de I-SPY1.
- Riesgo en tumores FTV muy pequeños: el rendimiento cae en el tercil de menor tamaño tumoral, según el propio autor.
- Contrato geométrico estricto: la conversión desde DICOM debe reproducir la disposición de ejes (eje 0 como pila axial) y el espaciado; asumir LPS/RAS sin mapeo puede invalidar los resultados.
- Lateralidad no verificada: la orientación izquierda/derecha y el volteo en el plano no se comprobaron completamente desde DICOM en el corpus de entrenamiento, lo que supone un riesgo fuera de dominio.
- Sensibilidad al protocolo de contraste: escáneres con tiempos de contraste o geometrías muy distintas requieren validación local.
- Sin cuantización documentada: no se publican pesos en GGUF ni versiones cuantizadas, lo que limita el despliegue en entornos con recursos muy restringidos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero las restricciones clínicas del autor prevalecen como advertencia de responsabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DKAI-Tech/DKAI-BreastSeg-FTV-v1
- Organización DKAI-Tech: https://huggingface.co/DKAI-Tech
- nnU-Net v2 (repositorio oficial): https://github.com/MIC-DKFZ/nnUNet
- BreastDCEDL (conjunto de datos I-SPY2/ACRIN-6698): no se proporciona URL en la información disponible
- I-SPY2 / ACRIN-6698: no se proporciona URL en la información disponible
