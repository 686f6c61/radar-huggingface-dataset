# MIC-DKFZ/nnUNet_aeropath

## Resumen

nnUNet_aeropath es un modelo de segmentación semántica 3D de imágenes médicas publicado por MIC-DKFZ (División de Imágenes Médicas Computacionales del German Cancer Research Center, DKFZ). Se trata de un modelo nnU-Net entrenado sobre el conjunto de datos AeroPath para segmentar pulmones y el árbol traqueobronquial en tomografías computarizadas (TC) de tórax. El modelo resuelve la tarea de delinear automáticamente estas estructuras en pacientes con patologías que afectan a la vía aérea, desde enfisema hasta tumores de gran tamaño, un escenario especialmente difícil para los métodos de segmentación convencionales.

A diferencia de los modelos de lenguaje, este es un modelo puramente de visión por computador médica: recibe un volumen de TC en formato NIfTI (`.nii.gz`) y devuelve un mapa de etiquetas con tres clases (fondo, pulmones y vía aérea). La arquitectura subyacente es `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres`, la variante con encoder residual de nnU-Net y planes de configuración M, ejecutada en modo 3D completo.

El modelo resulta relevante para investigación y aplicaciones clínicas de segmentación pulmonar y de vía aérea, y su publicación en el Hub de Hugging Face con la librería `nnunetv2.hub` facilita su uso reproducible mediante una única llamada de predicción. El repositorio ocupa 2,9 GB e incluye los pesos, las predicciones de validación cruzada de las 5 particiones y los ficheros `summary.json` por caso y por etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net con encoder residual (`nnUNetResEncUNetMPlans`), U-Net 3D completa (`3d_fullres`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imágenes; entrada = volumen 3D de TC) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en el formato nativo de nnU-Net) |
| Idiomas soportados | no aplica (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos nativos de nnU-Net (checkpoint de PyTorch); entrada/salida en `.nii.gz` |

## Arquitectura y entrenamiento

El modelo sigue la metodología nnU-Net, un sistema auto-configurable de segmentación biomédica que deriva automáticamente la arquitectura, el preprocesado y el esquema de entrenamiento a partir de las propiedades del conjunto de datos. En concreto, se emplea el plan `nnUNetResEncUNetMPlans` con configuración `3d_fullres`, es decir, una U-Net 3D que procesa el volumen completo a resolución nativa con un encoder de bloques residuales. La predicción final se obtiene con `fold_all` y test-time mirroring (aumento de datos en inferencia mediante espejado).

El entrenamiento se realizó sobre el conjunto AeroPath, compuesto por TC de tórax de 27 pacientes con patologías que afectan a la vía aérea (enfisema hasta tumores de gran tamaño). El autor fusionó las dos máscaras originales de AeroPath (pulmones y vía aérea) en un único mapa de etiquetas, de modo que los vóxeles de vía aérea sobrescriben a los de pulmón. No se especifican en la información disponible el número de épocas, la composición exacta del dataset más allá de los 27 pacientes ni si se aplicaron técnicas de refinamiento posteriores. El repositorio incluye las particiones (splits) y las predicciones de validación de las 5 particiones, lo que permite reproducir la validación cruzada.

## Capacidades

- Segmentación semántica 3D de TC de tórax en tres clases: fondo (0), pulmones (1) y vía aérea, es decir, tráquea y bronquios (2).
- Procesamiento de volúmenes completos en formato NIfTI (`.nii.gz`) con un único canal de entrada (TC).
- Manejo de anatomía patológica: el conjunto de entrenamiento incluye enfisema y tumores grandes que deforman o comprimen la vía aérea.
- Predicción con test-time mirroring y modelo `fold_all` para mayor robustez.
- Integración con la librería `nnunetv2.hub` mediante CLI (`nnUNetv2_hub predict aeropath`) y API de Python (`load('aeropath')`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de segmentación de imagen.

## Casos de uso

- Planificación quirúrgica torácica: el modelo delimita pulmones y árbol bronquial en TC preoperatorios, lo que permite a los cirujanos visualizar la relación entre la lesión y las estructuras aeríferas antes de una resección.
- Broncología y navegación endoscópica: la segmentación de tráquea y bronquios sirve como base para sistemas de navegación virtual durante broncoscopias, especialmente en pacientes con patología que distorsiona la anatomía.
- Cuantificación de volúmenes pulmonares: al separar pulmón y vía aérea, permite calcular volúmenes y ratios en estudios de enfisema o EPOC de forma automatizada.
- Investigación en segmentación de vía aérea: el repositorio incluye predicciones de validación cruzada y `summary.json`, lo que lo convierte en una línea base reproducible para comparar nuevos métodos sobre AeroPath.
- Docencia y validación de pipelines: al estar disponible vía `nnunetv2.hub`, se puede desplegar en un flujo de pruebas para verificar la integración de nnU-Net en infraestructuras hospitalarias o de investigación.
- Análisis retrospectivo de cohortes: procesamiento por lotes de estudios de TC archivados para generar máscaras de pulmón y vía aérea que alimenten estudios poblacionales o modelos posteriores.
- Preprocesado para modelos aguas abajo: las máscaras generadas pueden usarse para enmascarar regiones de interés antes de entrenar clasificadores o detectores de nódulos y lesiones.

## Benchmarks y rendimiento

Los resultados publicados corresponden al Dice de validación cruzada (CV Dice) de nnU-Net, calculado agrupando las predicciones de las 5 particiones y promediando por etiqueta y por caso. No es comparable con métricas de reto como el Dice por lesión.

| Variante | CV Dice | fold_all |
|---|---|---|
| `nnUNetTrainer__nnUNetResEncUNetMPlans__3d_fullres` (por defecto) | 0,9509 | sí |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | 0,9469 | sí |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | 0,9448 | sí |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser una U-Net 3D a resolución completa sobre volúmenes de TC, el consumo depende del tamaño del volumen de entrada y del parche de inferencia. En la práctica, la inferencia 3D completa de nnU-Net suele requerir GPUs con al menos 8-16 GB de VRAM para volúmenes torácicos habituales.
- GPU recomendadas: no especificadas por el autor. Por la naturaleza del modelo, son adecuadas GPUs de datacenter como A100 o H100 para procesamiento por lotes, y GPUs de consumo como RTX 3090 o RTX 4090 para casos individuales.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; probablemente sí para volúmenes individuales en GPUs con 12-24 GB de VRAM, pero no se aporta una cifra oficial.
- Opciones de despliegue: librería `nnunetv2.hub` (CLI y API de Python), y el ecosistema estándar de nnU-Net v2 (entrenamiento e inferencia con `nnUNetv2_predict`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nnUNet_aeropath (este modelo) | nnU-Net ResEnc M, 3D fullres | AeroPath (27 TC de tórax) | Volumen TC `.nii.gz` | CC-BY-4.0 | Hugging Face (`MIC-DKFZ/nnUNet_aeropath`) |
| `nnUNetTrainer__nnUNetResEncUNetLPlans__3d_fullres` | nnU-Net ResEnc L, 3D fullres | AeroPath | Volumen TC `.nii.gz` | CC-BY-4.0 (según repo) | Mismo repositorio, variante |
| `nnUNetTrainer__nnUNetPlans__3d_fullres` | nnU-Net estándar, 3D fullres | AeroPath | Volumen TC `.nii.gz` | CC-BY-4.0 (según repo) | Mismo repositorio, variante |
| Baseline AeroPath (método del paper) | Método de referencia del benchmark | AeroPath | Volumen TC | según paper | GitHub `raidionics/AeroPath` |

Las tres variantes de nnU-Net comparten datos y licencia; la diferencia está en la configuración de planes y en el CV Dice (0,9509 frente a 0,9469 y 0,9448). No se dispone en la información proporcionada de una comparación con métodos externos al ecosistema nnU-Net más allá del baseline del paper de AeroPath.

## Limitaciones y advertencias

- El entrenamiento se realizó con solo 27 pacientes, por lo que la generalización a cohortes más amplias, a otros escáneres o a protocolos de adquisición distintos no está garantizada.
- El CV Dice elevado (0,9509) se calcula con la métrica propia de nnU-Net, que promedia por etiqueta y por caso y no es comparable con métricas de reto como el Dice por lesión; no debe interpretarse como rendimiento clínico validado.
- El modelo segmenta únicamente pulmones y vía aérea (tráquea y bronquios); no detecta lesiones, tumores ni otras estructuras, pese a que el dataset incluye pacientes con patología.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento, y no tiene capacidades multilingües.
- Riesgo de alucinación en sentido figurado: puede generar segmentaciones plausibles pero incorrectas en anatomías muy deformadas o en vía aérea distal de pequeño calibre, donde la clase vía aérea puede quedar infrarrepresentada.
- Restricciones de licencia: los pesos y los datos se distribuyen bajo CC-BY-4.0, que permite uso comercial con atribución; es necesario citar nnU-Net y AeroPath según indica la model card.
- No se especifican requisitos de hardware ni límites de uso clínico; cualquier aplicación en diagnóstico o planificación real requiere validación local y supervisión profesional.
- El modelo no sustituye el criterio médico: los resultados deben revisarse por personal cualificado antes de cualquier decisión clínica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MIC-DKFZ/nnUNet_aeropath
- Repositorio AeroPath (GitHub): https://github.com/raidionics/AeroPath
- Dataset AeroPath en Zenodo: https://doi.org/10.5281/zenodo.10069289
- Paper AeroPath (PLOS ONE, 2024): https://doi.org/10.1371/journal.pone.0311416
- Paper nnU-Net (Nature Methods, 2021): Isensee et al., Nature Methods 18(2), 203-211
- Paper nnU-Net Revisited (MICCAI 2024): Isensee et al.
