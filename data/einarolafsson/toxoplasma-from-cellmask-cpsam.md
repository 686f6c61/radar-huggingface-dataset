# einarolafsson/toxoplasma-from-cellmask-cpsam

## Resumen

Toxoplasma from Cell Mask es un modelo de segmentación de imágenes de microscopía desarrollado por einarolafsson y distribuido a través del Model Zoo del paquete spaCR. Su particularidad es que segmenta vacuolas parasitóforas de *Toxoplasma gondii* utilizando únicamente el canal de la máscara de la célula huésped, sin necesidad de una tinción específica del parásito. Se trata, por tanto, de un modelo cross-channel: recibe la imagen de la célula huésped y predice la localización de los parásitos en su interior.

El modelo se construye sobre la arquitectura Cellpose-SAM (cpsam_v2), un modelo de segmentación de propósito general para imágenes de microscopía, y se ha afinado específicamente para esta tarea. El checkpoint se identifica como `toxoplasma_from_cellmask_pv` y la clave en el Model Zoo es `toxoplasma_from_cellmask_v1`. El repositorio ocupa 1,2 GB y se distribuye con licencia MIT.

La relevancia de este modelo radica en su enfoque: elimina la dependencia de tinciones parasitarias específicas, lo que simplifica los flujos de trabajo experimentales y reduce costes. Los resultados publicados muestran una mejora sustancial frente al modelo base sin afinar, aunque con una limitación clara de exhaustividad (recall bajo) que conviene tener en cuenta en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (cpsam_v2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoint Cellpose distribuido vía spaCR Model Zoo) |

## Arquitectura y entrenamiento

El modelo parte de Cellpose-SAM (cpsam_v2), un segmentador de imágenes de microscopía basado en SAM adaptado al dominio celular. Sobre esta base se realizó un ajuste fino supervisado para la tarea concreta de predecir vacuolas parasitóforas a partir del canal de máscara de la célula huésped. El entrenamiento utilizó 2.567 imágenes con 31.637 objetos anotados y se evaluó sobre un conjunto de test de 463 imágenes con 6.116 objetos, empleando una partición agrupada por pocillo (well-grouped) que garantiza que ningún pocillo aparece simultáneamente en entrenamiento y test.

El modelo se entrenó durante 100 épocas, alcanzando una pérdida final de entrenamiento de 0,0072 y de validación de 0,0099, con una diferencia val-train de +0,0028, lo que indica ausencia de sobreajuste significativo según las curvas publicadas. No se dispone de información sobre la composición exacta del dataset, el número de tokens (no aplica) ni sobre el uso de técnicas de RLHF o DPO, que no tienen sentido en este dominio. La innovación principal es el enfoque cross-channel: el modelo aprende a inferir la posición de los parásitos a partir de la morfología de la célula huésped, sin señal directa del parásito.

## Capacidades

- Segmentación de vacuolas parasitóforas de *Toxoplasma gondii* a partir del canal de máscara de la célula huésped.
- Funcionamiento sin tinción específica del parásito (cross-channel).
- Integración con el paquete spaCR para análisis de fenotipos espaciales en cribados CRISPR y microscopía.
- Generación de máscaras mediante la función `preprocess_generate_masks` y el módulo `spacr_cellpose`.
- Descarga y verificación de integridad (SHA-256) a través del Model Zoo de spaCR, tanto por GUI como por API de Python.
- Evaluación publicada sobre múltiples líneas celulares huésped (HFF, HeLa, THP1).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo de segmentación de imágenes.

## Casos de uso

- Cribados de fármacos anti-Toxoplasma: el modelo permite cuantificar la carga parasitaria en pocillos tratados sin necesidad de tinción específica, agilizando la lectura de placas y reduciendo el coste de reactivos.
- Análisis de imágenes de microscopía de alto contenido: integrado en spaCR, permite procesar lotes de imágenes de células huésped y generar máscaras de vacuolas para análisis fenotípico espacial posterior.
- Estudios de interacción huésped-patógeno: al predecir parásitos a partir de la morfología celular, facilita el análisis de cómo distintas líneas celulares (HFF, HeLa, THP1) responden a la infección.
- Automatización de pipelines de microscopía en laboratorio: mediante la API de spaCR, el modelo se puede encadenar con etapas de preprocesado, segmentación y extracción de características en flujos reproducibles.
- Investigación en líneas celulares con alta tasa de infección: el modelo muestra mejor rendimiento en HeLa (F1 0,7105), por lo que es adecuado para experimentos centrados en esa línea.
- Docencia y formación en análisis de imagen biomédica: el modelo sirve como ejemplo práctico de segmentación cross-channel y de integración de modelos en un ecosistema open source (spaCR).
- Validación de hipótesis en estudios de replicación parasitaria: la segmentación de vacuolas permite medir tamaño y número de vacuolas por célula, indicadores de replicación.

## Benchmarks y rendimiento

Resultados sobre partición agrupada por pocillo (well-grouped), incluyendo campos sin parásitos:

| Modelo | Train obj. | Test obj. | F1 @ IoU 0,5 | AJI | Dice | Pérdida val final |
|---|---|---|---|---|---|---|
| cpsam_v2 sin afinar | — | 6.116 | 0,0215 | 0,0080 | 0,0201 | — |
| Este modelo | 31.637 | 6.116 | 0,6058 | 0,4939 | 0,6096 | 0,0099 |

Rendimiento por línea celular huésped:

| Huésped | n | F1 | AJI |
|---|---|---|---|
| HFF | 159 | 0,5568 | 0,5649 |
| HeLa | 151 | 0,7105 | 0,5963 |
| THP1 | 153 | 0,4652 | 0,3191 |

Reevaluación sobre campos no vistos con verdad terreno curada manualmente (2026-11-10, n = 80 campos, 1.332 objetos):

| Métrica | Este modelo (IC 95%) | cpsam_v2 sin afinar (IC 95%) | Diferencia (IC 95%) |
|---|---|---|---|
| F1 de objeto | 0,355 (0,300–0,411) | 0,012 (0,009–0,016) | 0,342 (0,287–0,399) |
| F1 de contorno (2 px) | 0,298 (0,251–0,345) | 0,023 (0,017–0,029) | 0,275 (0,229–0,321) |
| Precisión | 0,683 (0,616–0,743) | 0,007 (0,005–0,010) | 0,676 (0,610–0,737) |
| Recall | 0,239 (0,196–0,286) | 0,042 (0,031–0,054) | 0,197 (0,152–0,247) |
| AJI | 0,220 (0,178–0,264) | 0,008 (0,006–0,010) | 0,212 (0,170–0,257) |
| Dice | 0,387 (0,324–0,450) | 0,027 (0,019–0,036) | 0,360 (0,298–0,422) |

En esta reevaluación el modelo reportó 467 objetos: 319 coincidentes, 148 falsos positivos y 1.013 objetos curados no detectados. El modelo base reportó 7.665 objetos con solo 56 coincidencias. En los mismos 80 campos, `toxoplasma_from_hoechst_v1` obtiene un F1 de objeto de 0,551.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,2 GB, lo que sugiere que el checkpoint es manejable en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible. Por la arquitectura Cellpose-SAM, es probable que funcione en GPU consumer, pero no hay datos oficiales.
- ¿Cabe en GPU de consumo? No confirmado en la documentación.
- Opciones de despliegue: paquete spaCR (pip install spacr), con GUI (`spacr`) y API de Python (`spacr.core.preprocess_generate_masks`, `spacr.spacr_cellpose.generate_masks_from_imgs`). El Model Zoo verifica SHA-256 tras la descarga.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | F1 objeto (campos no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | Cellpose-SAM afinado | Toxoplasma desde máscara de célula | 0,355 | MIT | Hugging Face / spaCR Model Zoo |
| cpsam_v2 sin afinar | Cellpose-SAM | Segmentación general | 0,012 | no disponible | Cellpose |
| toxoplasma_from_hoechst_v1 | Cellpose-SAM afinado | Toxoplasma desde tinción Hoechst | 0,551 | no disponible | spaCR Model Zoo |

## Limitaciones y advertencias

- Recall bajo en la reevaluación con verdad terreno curada: detectó 319 de 1.332 vacuolas (recall 0,239), por lo que subestima sistemáticamente la carga parasitaria. La precisión es aceptable (0,683), pero la exhaustividad es limitada.
- Todos los campos de la reevaluación provienen de una única adquisición (`anuRep Replication09182026-plate1`), por lo que los resultados no son extrapolables a otros huéspedes, tinciones o condiciones de imagen.
- Rendimiento desigual por línea celular: THP1 muestra un F1 de 0,4652 y un AJI de 0,3191, notablemente inferior a HeLa (0,7105) y HFF (0,5568).
- El modelo depende del canal de máscara de la célula huésped; si la segmentación de la célula huésped es deficiente, la predicción de parásitos se verá afectada.
- Riesgo de falsos positivos en campos sin parásitos: aunque el entrenamiento incluyó campos sin parásitos, la reevaluación incluyó solo 2 campos sin vacuola de 80, lo que limita la caracterización de este comportamiento.
- Licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento ni sobre el modelo base Cellpose-SAM.
- No hay información sobre sesgos demográficos o de otro tipo, al tratarse de un modelo de imagen biológica.
- No se dispone de información sobre cuantización ni formatos alternativos de pesos, lo que puede limitar el despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-from-cellmask-cpsam
- Curvas de entrenamiento: https://huggingface.co/einarolafsson/toxoplasma-from-cellmask-cpsam/resolve/main/training/curves.png
- Paquete spaCR (pip): https://pypi.org/project/spacr/
- Repositorio spaCR (referenciado en la model card, ruta del recibo de reevaluación: `features/data/model_rescore_unseen_20261110/receipt.json`): no se proporciona URL directa en la información disponible.
