# FabianAimodel/brain-tumor-segresnet

## Resumen

`brain-tumor-segresnet` es un modelo de segmentación semántica 3D de tumores cerebrales en resonancia magnética (MRI) multimodal, publicado por el usuario FabianAimodel en Hugging Face. Implementa la arquitectura SegResNet (Myronenko, 2018) sobre MONAI 1.6: un encoder-decoder residual 3D con 4,7 millones de parámetros y pesos en float32 de 19 MB. Su tarea es predecir tres subregiones tumorales anidadas —tumor completo (WT), núcleo tumoral (TC) y tumor realzado (ET)— a partir de cuatro secuencias de MRI co-registradas y con skull-stripping (FLAIR, T1, T1c, T2).

El modelo se entrenó sobre los 484 casos etiquetados del Medical Segmentation Decathlon Task01_BrainTumour (derivado de BraTS 2016/2017), con un split a nivel de paciente y una evaluación externa posterior sobre datos de BraTS 2023. El checkpoint publicado corresponde a la época 190 de 200 de la ejecución `segresnet_baseline_v2`, seleccionado por el mayor Dice medio de validación (0,854).

Su relevancia es acotada y explícitamente declarada por el autor: se trata de un artefacto de investigación y portfolio, no de un dispositivo médico. Sirve como línea base reproducible de un pipeline completo de segmentación médica (preprocesado, entrenamiento, evaluación honesta y demo) y como referencia para comparar otros métodos sobre el mismo split. No está validado clínicamente ni aprobado por ningún regulador, y el propio autor prohíbe su uso clínico o cualquier decisión sobre pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegResNet (MONAI 1.6), encoder-decoder residual 3D; 16 filtros iniciales, bloques de encoder 1-2-2-4, bloques de decoder 1-1-1, dropout 0,2, GroupNorm |
| Parametros totales | 4,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D; entrada en parches de 128³ vóxeles con ventana deslizante y solape 0,5) |
| Tipos de cuantizacion | no disponible; pesos publicados en float32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 4.0 (pesos y casos de ejemplo); código MIT |
| Formato de pesos | `model.pt` (checkpoint PyTorch con tensores y ajustes de preprocesado, cargable con `torch.load(..., weights_only=True)`); casos de ejemplo en NIfTI (`.nii.gz`) |

## Arquitectura y entrenamiento

SegResNet es una red convolucional 3D con estructura encoder-decoder residual. El encoder reduce la resolución espacial en cuatro etapas con bloques residuales de 1, 2, 2 y 4 capas respectivamente, partiendo de 16 filtros iniciales; el decoder reconstruye la resolución con bloques de 1 capa cada uno. Se emplea GroupNorm en lugar de BatchNorm y un dropout de 0,2. La salida son tres canales sigmoideos independientes, umbralizados a 0,5, que representan WT, TC y ET; las regiones son anidadas pero se predicen de forma independiente. La inferencia usa ventana deslizante con parches de 128³ vóxeles, solape de 0,5 y mezcla gaussiana, sin test-time augmentation ni postprocesado.

El entrenamiento se realizó sobre el dataset Medical Segmentation Decathlon Task01_BrainTumour (484 casos etiquetados, derivados de BraTS 2016/2017, gliomas adultos de alto y bajo grado, multi-institución). El checkpoint publicado es el mejor de la ejecución `segresnet_baseline_v2` (época 190 de 200), seleccionado por el mayor Dice medio de validación (0,854), con split a nivel de paciente. La versión v1, con split con fuga de datos, fue sustituida. La evaluación externa se realizó sobre datos de BraTS 2023 el 14 de diciembre de 2026. No se documenta en la información disponible el número de tokens ni detalles de aumentación de datos, ni el uso de RLHF/DPO (no aplica a un modelo de segmentación).

## Capacidades

- Segmentación semántica 3D de subregiones tumorales en MRI cerebral multimodal (FLAIR, T1, T1c, T2).
- Predicción independiente de tres regiones anidadas: tumor completo (WT), núcleo tumoral (TC) y tumor realzado (ET).
- Preprocesado integrado en la clase `Segmenter`: remuestreo a 1 mm, recorte al cerebro y z-score por secuencia sobre vóxeles cerebrales.
- Inferencia por ventana deslizante con parches de 128³ y mezcla gaussiana.
- Cálculo de volúmenes en mililitros por región (`result.volumes_ml()`).
- Ejecución en CPU por defecto y en GPU NVIDIA con build CUDA (`uv sync --extra cu134`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de razonamiento (thinking) ni capacidades de visión 2D genéricas más allá de la segmentación 3D descrita.

## Casos de uso

- Línea base de investigación en segmentación médica: el modelo sirve como referencia reproducible para comparar nuevos métodos sobre el mismo split de MSD Task01_BrainTumour, con métricas Dice ya documentadas (0,854 de validación) y evaluación externa en BraTS 2023.
- Docencia y formación en pipelines de imagen médica: permite mostrar de extremo a extremo el flujo completo (descarga de datos, preprocesado, entrenamiento, evaluación honesta y demo) con un modelo de solo 4,7 M de parámetros y 19 MB de pesos, ejecutable en CPU.
- Prototipado de herramientas de visualización: la salida en tres máscaras 3D y los volúmenes en mL facilitan construir visores o dashboards de investigación para explorar segmentaciones sobre casos de ejemplo (BRATS_131, BRATS_459).
- Evaluación de robustez y generalización: al haberse probado en datos externos de BraTS 2023, puede usarse para estudiar la degradación del rendimiento fuera de la distribución de entrenamiento.
- Benchmarking de eficiencia computacional: su tamaño reducido permite medir latencia y throughput de inferencia 3D en distintas GPU y comparar con arquitecturas más grandes.
- Reproducibilidad de artefactos: el checkpoint incluye los ajustes de preprocesado y se carga con `weights_only=True`, lo que facilita auditorías de reproducibilidad en trabajos académicos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dice medio de validación (mejor checkpoint, época 190/200) | 0,854 |
| Evaluación externa en BraTS 2023 | realizada el 14 de diciembre de 2026; cifras no disponibles en la información proporcionada |

No se han publicado resultados de benchmarks adicionales (por ejemplo, Dice por región WT/TC/ET, HD95 o comparativas con otros modelos) en la información disponible. El autor remite a `RESULTS.md` en el repositorio de GitHub para las figuras y el análisis por caso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 4,7 M de parámetros y pesos float32 de 19 MB, el modelo cabe holgadamente en cualquier GPU consumer, aunque la inferencia por ventana deslizante sobre volúmenes 3D de 128³ requiere memoria adicional para los tensores intermedios.
- GPU recomendadas: no disponibles en la información; el autor documenta ejecución en CPU por defecto y build CUDA para GPU NVIDIA (`uv sync --extra cu134`).
- Cabe en GPU consumer: sí, por tamaño de pesos (19 MB), aunque no se especifican modelos concretos.
- Opciones de despliegue: script de demo (`python -m brats_seg.app`) y uso programático mediante la clase `Segmenter` del paquete `brats_seg`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia contextual, la arquitectura SegResNet original (Myronenko, 2018) se presentó en el contexto de BraTS 2018, pero no se dispone de cifras comparativas en esta ficha.

## Limitaciones y advertencias

- No es un dispositivo médico: no ha sido validado clínicamente ni aprobado por ningún regulador; el autor prohíbe explícitamente su uso para diagnóstico, planificación de tratamiento, contorneo de radioterapia, planificación quirúrgica, seguimiento de volumen tumoral, triaje o segunda lectura.
- Fuera de alcance: escaneos sin skull-stripping, no co-registrados, con alguna secuencia ausente, de patología no glioma, pediátricos o postoperatorios; el modelo no se entrenó ni evaluó en ellos.
- Riesgo de alucinación en el sentido de falsos positivos/negativos en la segmentación: las tres regiones se predicen de forma independiente y pueden no ser coherentes entre sí pese a ser anidadas.
- Sesgos conocidos: el entrenamiento se limita a gliomas adultos de alto y bajo grado de BraTS 2016/2017 (multi-institución), por lo que la generalización a otras poblaciones o protocolos de adquisición es incierta.
- Restricciones de licencia: CC BY-SA 4.0 para pesos y casos de ejemplo; si se adapta o comparte el modelo, deben mantenerse la atribución y la misma licencia. El código del repositorio es MIT.
- Caveat de producción: el repo de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB según la API, lo que sugiere un artefacto muy reciente o poco difundido; conviene verificar la integridad de los archivos antes de usarlo.
- Sin garantía: el modelo se proporciona "tal cual", según la licencia; ni los creadores del dataset ni los organizadores de BraTS lo respaldan.

## Enlaces

- Hugging Face: https://huggingface.co/FabianAimodel/brain-tumor-segresnet
- Repositorio de código (MIT): https://github.com/FabianHaxhiaj22/BrainTumor-Segmentation
- Resultados detallados: https://github.com/FabianHaxhiaj22/BrainTumor-Segmentation/blob/main/docs/RESULTS.md
- Configuración de entrenamiento: https://github.com/FabianHaxhiaj22/BrainTumor-Segmentation/blob/main/configs/segresnet_baseline.yaml
- Código fuente: https://github.com/FabianHaxhiaj22/BrainTumor-Segmentation/tree/main/src/brats_seg
- Documentación de licencia y demo: https://github.com/FabianHaxhiaj22/BrainTumor-Segmentation/blob/main/docs/DEMO.md
- Paper SegResNet (Myronenko, 2018): https://arxiv.org/abs/1810.11654
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Referencias citadas en los tags: arxiv:1902.09063, arxiv:2107.02314
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
