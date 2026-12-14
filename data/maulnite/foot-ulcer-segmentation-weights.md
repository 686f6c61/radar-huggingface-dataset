# maulnite/foot-ulcer-segmentation-weights

## Resumen

El repositorio `maulnite/foot-ulcer-segmentation-weights` es un archivo de investigación publicado por el usuario maulnite que recopila 171 rutas de checkpoint (141 archivos únicos, 119,52 GiB lógicos, 108,3 GB de repositorio) correspondientes a experimentos de segmentación de úlceras del pie. No es un modelo único entrenado y publicado como artefacto final, sino un volcado íntegro de pesos de múltiples ejecuciones: 134 checkpoints de la línea Orie (CP1 y CP2) y 37 de la línea Ganta (FUSeg 2021 y Chronic Wound), sin reentrenamiento, conversión de pesos ni reselección de modelo.

La arquitectura subyacente es FUSegNet, una red de segmentación semántica construida sobre un backbone EfficientNet, orientada a la delimitación de úlceras del pie en imágenes clínicas. El repositorio se publica con el pipeline `image-segmentation` de Hugging Face y la librería PyTorch, e incluye código fuente, lockfiles, índices legibles por máquina (`model-index.json`), sumas SHA256 y distintos informes de resultados para permitir la reproducción de los experimentos.

Su relevancia es acotada y de carácter metodológico: no existe una model card de un modelo concreto con métricas consolidadas, ni una licencia declarada, ni validación clínica. El propio autor advierte que los protocolos de entrenamiento difieren entre subconjuntos (CP2 usa train671/validation118/test261 agrupados por RGB idéntico, no por paciente) y que el archivo no debe clasificarse como un único benchmark. Es material útil para investigadores que quieran auditar o reproducir experimentos de segmentación de heridas, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FUSegNet sobre backbone EfficientNet (red de segmentación semántica) |
| Parametros totales | no disponible (depende de la variante B1/B2 y del checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (solo se publican pesos originales en PyTorch) |
| Idiomas soportados | en, id (etiquetas de idioma del repositorio; el modelo no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | `.pth` / `.pt` (state_dict de PyTorch, con posibles optimizer, scheduler, RNG e historial) |

## Arquitectura y entrenamiento

FUSegNet es una red de segmentación binaria de heridas que combina un encoder EfficientNet con un decoder de segmentación, implementada sobre Segmentation Models PyTorch (SMP). El repositorio aloja variantes con backbone B1 y configuraciones tipo cascada: en Ganta existe un esquema de dos etapas (`stage1_coarse.pth` + `stage2_refiner.pth`) que debe usarse conjuntamente, y en CP2 una cascada compuesta por un coarse B1 más un refiner CP2. Los cinco folds de x-FUSegNet se conservan por separado, sin fusionar en un ensemble.

Los datos de entrenamiento corresponden a conjuntos de úlceras del pie y heridas crónicas (FUSeg 2021 y Chronic Wound), con protocolos distintos por línea experimental. CP2 emplea 671 imágenes de entrenamiento, 118 de validación y 261 de test, agrupadas por similitud RGB idéntica en lugar de por paciente, lo que introduce riesgo de fuga entre particiones. Los entornos también difieren: Orie CP2 se ejecutó con torch 1.11.0+cu113 y un fork propio de SMP, mientras que Ganta usa otra implementación. No se documentan número de tokens, composición exacta del dataset ni fases de RLHF o DPO, por tratarse de un modelo de visión supervisado.

## Capacidades

- Segmentación de imágenes: genera máscaras de región de úlcera del pie a partir de fotografías clínicas.
- Segmentación en cascada: modo coarse-to-fine con refiner para refinar bordes de la lesión.
- Segmentación de heridas crónicas: variante Ganta entrenada sobre el conjunto Chronic Wound.
- Validación cruzada: cinco folds independientes de x-FUSegNet disponibles para evaluación.
- Reproducibilidad: incluye código fuente, lockfiles, `model-index.json`, `SHA256SUMS.txt` y recetas (`RECIPES.md`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Investigación en segmentación médica: servir como punto de partida reproducible para comparar variantes de FUSegNet con backbone EfficientNet B1 sobre el conjunto FUSeg 2021, usando los checkpoints `best.pth` de cada fold.
- Auditoría de experimentos: reconstruir ejecuciones históricas a partir de los snapshots de código y los lockfiles incluidos, verificando la integridad de los pesos con `SHA256SUMS.txt`.
- Estudio de cascadas coarse-to-fine: evaluar el impacto del refiner de Ganta o del refiner CP2 frente a un modelo de una sola etapa, cargando `stage1_coarse.pth` y `stage2_refiner.pth` de forma conjunta.
- Análisis de fuga de datos: utilizar el particionado por RGB idéntico de CP2 como caso de estudio sobre cómo la agrupación por similitud visual afecta a las métricas de test en imágenes médicas.
- Benchmark interno de segmentación de heridas: comparar los cinco folds de x-FUSegNet entre sí para estimar la varianza entre particiones, sin tratarlos como un ensemble.
- Docencia y formación: emplear los checkpoints etiquetados como smoke o initializer (45 y 11 respectivamente) para ilustrar el ciclo de entrenamiento sin necesidad de ejecutar un entrenamiento completo.
- Reproducción de resultados publicados: contrastar los informes en `evidence/orie/reports` y `evidence/ganta` con los pesos archivados para verificar las cifras reportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los informes en `evidence/orie/reports` y `evidence/ganta`, pero no incluye cifras de Dice, IoU ni métricas equivalentes en el texto proporcionado, y advierte explícitamente que no debe clasificarse todo el archivo como un único benchmark por la disparidad de protocolos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de una red EfficientNet B1 con decoder de segmentación, la inferencia es ligera en comparación con modelos generativos, pero el tamaño exacto depende de la variante y de la resolución de entrada.
- GPU recomendadas: no disponible en la información proporcionada; por la familia arquitectónica, una GPU consumer moderna sería suficiente para inferencia, aunque no se confirma en la documentación.
- Cabe en GPU consumer: probablemente sí para inferencia, pero no confirmado por el autor.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(..., map_location='cpu')` sobre archivos de confianza) y uso de los contenedores descritos en `model-index.json`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| maulnite/foot-ulcer-segmentation-weights | FUSegNet + EfficientNet | Imagen (resolución no especificada) | no disponible | Pesos en HF, 171 checkpoints |
| FUSegNet original (mrinal054) | FUSegNet | Imagen | según repositorio original | Código en GitHub, pesos según autor |
| Otros segmentadores SMP (p. ej. U-Net, DeepLabV3+) | CNN encoder-decoder | Imagen | según implementación | Amplia en SMP y torchvision |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada, por lo que la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin licencia declarada: el repositorio no establece una licencia nueva para los pesos ni para los datasets; debe respetarse la normativa de las fuentes originales (FUSegNet, SMP, EfficientNet).
- Sin validación clínica: el autor indica explícitamente que no existe ninguna afirmación de validación clínica; no debe usarse en diagnóstico ni en decisiones médicas.
- Protocolo de partición con fuga potencial: CP2 agrupa train/validation/test por RGB idéntico y no por paciente, lo que puede inflar las métricas de test.
- Cohorte de confirmación agotada: los conjuntos de test y externos ya explorados no constituyen una cohorte confirmatoria intacta.
- Heterogeneidad interna: CP1-matched, x-FUSegNet y los experimentos de Ganta usan protocolos distintos; el archivo no es un benchmark único y no debe rankearse como tal.
- Checkpoints no equivalentes a modelos finales: 45 checkpoints smoke y 11 initializers están etiquetados como no evaluados; `last.pth` es el estado final de entrenamiento, no necesariamente la mejor elección.
- Riesgo de ejecución de código: el autor advierte de no importar los entrypoints de entrenamiento para inferencia, ya que pueden disparar un entrenamiento; usar `torch.load` solo con archivos de confianza.
- Dependencias históricas frágiles: los checkpoints de optimizer/resume se conservan byte a byte, pero no se garantiza la reconstrucción completa de las dependencias de entrenamiento.
- Convenciones de epoch inconsistentes entre runners: no deben interpretarse los epochs de forma directa; hay que usar los informes asociados.
- Idiomas: las etiquetas en/id se refieren a la documentación, no a capacidad multilingüe del modelo.
- Sin datos de sesgo, alucinación o robustez fuera de dominio publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maulnite/foot-ulcer-segmentation-weights
- Repositorio de investigación: https://github.com/maulnite/foot-ulcer-segmentation
- Paper FUSegNet: https://arxiv.org/abs/2305.02961
- Código original FUSegNet: https://github.com/mrinal054/FUSegNet
- Catálogo de checkpoints: https://huggingface.co/maulnite/foot-ulcer-segmentation-weights/blob/main/CATALOG.md
- Índice legible por máquina: https://huggingface.co/maulnite/foot-ulcer-segmentation-weights/blob/main/model-index.json
- Sumas SHA256: https://huggingface.co/maulnite/foot-ulcer-segmentation-weights/blob/main/SHA256SUMS.txt
- Recetas: https://huggingface.co/maulnite/foot-ulcer-segmentation-weights/blob/main/RECIPES.md
- Código y configuración de Orie: https://huggingface.co/maulnite/foot-ulcer-segmentation-weights/tree/main/reproducibility/orie
- Código de Ganta: https://huggingface.co/maulnite/foot-ulcer-segmentation-weights/tree/main/reproducibility/ganta/notebook/scripts
- Informes de Orie: https://huggingface.co/maulnite/foot-ulcer-segmentation-weights/tree/main/evidence/orie/reports
- Resultados y auditoría de Ganta: https://huggingface.co/maulnite/foot-ulcer-segmentation-weights/tree/main/evidence/ganta
