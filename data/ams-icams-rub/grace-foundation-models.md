# AMS-ICAMS-RUB/grace-foundation-models

## Resumen

GRACE (Graph Atomic Cluster Expansion) es una familia de potenciales interatómicos de aprendizaje automático (machine-learning interatomic potentials, MLIP) distribuida por el grupo AMS-ICAMS-RUB, vinculado al ICAMS (Interdisciplinary Centre for Advanced Materials Simulation) de la Ruhr-Universität Bochum. No es un modelo de lenguaje: es un conjunto de potenciales preentrenados que predicen energías y fuerzas atómicas para simulaciones de dinámica molecular en ciencia de materiales, con cobertura sobre gran parte de la tabla periódica.

El repositorio agrupa tres linajes de modelos: SMAX (Maximum Entropy), entrenados sobre un dataset agnóstico en química generado por un protocolo de máxima entropía de información multicomponente; OMAT, entrenados sobre el dataset OMat24 de Meta FAIR; y OAM, preentrenados en OMat24 y afinados sobre sAlex y MPtraj. Los modelos se distribuyen en variantes de una capa (locales) y dos capas (semilocales), y en tamaños small, medium y large.

La relevancia actual radica en que estos potenciales pretenden sustituir a la DFT en simulaciones a gran escala con precisiones del orden de unas pocas decenas de meV/átomo (métrica κ_SRME entre 0,165 y 0,696 según modelo), manteniendo la capacidad de ejecutarse en LAMMPS con backend Kokkos. El repositorio ocupa 43 GB y se distribuye bajo Academic Software License, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Atomic Cluster Expansion (GRACE), potencial interatomico basado en cluster expansion atomica con representacion de grafo; variantes de una capa (local) y dos capas (semilocal) |
| Parametros totales | no disponible (se distribuyen por tamano small, medium y large; no se publica el numero de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; radio de corte de 5,0 a 7,5 Å dependiente del elemento en SMAX y de 6 Å fijo en OMAT y OAM |
| Tipos de cuantizacion | no disponible (no aplica cuantizacion de pesos neuronal; se distribuyen SavedModel y checkpoints) |
| Idiomas soportados | no aplica (modelo fisico-quimico, no linguistico) |
| Licencia | Academic Software License (ASL); enlace en https://github.com/ICAMS/grace-tensorpotential/blob/master/LICENSE.md |
| Formato de pesos | SavedModel de TensorFlow, checkpoints con `gmm_artifacts.npz` para cuantificacion de incertidumbre y `kokkos.npz` para despliegue en LAMMPS-Kokkos |

## Arquitectura y entrenamiento

GRACE se basa en la expansión de clústeres atómicos (Atomic Cluster Expansion) combinada con una representación de grafo del entorno atómico. Las variantes de una capa son locales (la predicción depende solo del entorno dentro del radio de corte), mientras que las de dos capas son semilocales y permiten propagar información más allá del vecindario inmediato. Los modelos SMAX emplean un radio de corte dependiente del elemento entre 5,0 y 7,5 Å; los OMAT y OAM usan un corte fijo de 6 Å.

El entrenamiento varía según el linaje. Los SMAX se entrenan sobre un dataset generado mediante un protocolo de máxima entropía de información multicomponente, diseñado para muestrear regiones amplias y diversas del espacio configuracional en lugar de limitarse a estructuras de equilibrio de baja energía, lo que proporciona un prior físico robusto para transformaciones de fase con gran deformación, defectos en aleaciones complejas y barreras de reacción en sistemas catalíticos. Los OMAT se entrenan sobre OMat24, y las variantes `-ft-E` se afinan con mayor énfasis en energías. Los OAM parten de OMat24 y se afinan sobre sAlex (10,4 millones de estructuras) y MPtraj (1,58 millones de estructuras). Algunos modelos incorporan una cabeza de cuantificación de incertidumbre (UQ).

## Capacidades

- Predicción de energías y fuerzas atómicas para dinámica molecular clásica en materiales.
- Modelado de transformaciones de fase con gran deformación (SMAX).
- Simulación de defectos en aleaciones complejas y sistemas multicomponente.
- Estimación de barreras de reacción en sistemas catalíticos.
- Cuantificación de incertidumbre en las predicciones (modelos marcados con UQ).
- Despliegue en LAMMPS con backend Kokkos (modelos marcados con Kokkos) y en ASE.
- Cobertura amplia de la tabla periódica en los modelos SMAX gracias al dataset agnóstico en química.
- Afinado específico en energías en las variantes `-ft-E` para aplicaciones sensibles a la energía total.

## Casos de uso

- Simulación de dinámica molecular a gran escala: sustituir la DFT en cálculos de propiedades termodinámicas y transporte en celdas de miles a millones de átomos, aprovechando el backend Kokkos de LAMMPS.
- Estudio de transformaciones de fase con gran deformación: los modelos SMAX, entrenados para muestrear regiones amplias del espacio configuracional, permiten explorar trayectorias de transformación que los datasets de equilibrio no cubren.
- Caracterización de defectos en aleaciones complejas: los modelos OAM, afinados sobre sAlex y MPtraj, ofrecen cobertura de estructuras fuera de equilibrio adecuada para energía de formación de vacantes, intersticiales y fronteras de grano.
- Cálculo de barreras de reacción en catálisis: la capacidad de los SMAX de modelar configuraciones de alta energía permite estimar energías de activación en superficies y clusters metálicos.
- Cribado de materiales a alto rendimiento: combinando la velocidad de un MLIP con la cuantificación de incertidumbre (UQ), se pueden filtrar candidatos y derivar solo los casos inciertos a DFT.
- Relajación estructural de bases de datos: los modelos OMAT ofrecen alta precisión en energía y fuerza (κ_SRME de 0,165 en GRACE-2L-OMAT-L-base) para relajar estructuras de OMat24 y comparar con cálculos de referencia.
- Estudios de estabilidad térmica: integración en LAMMPS para dinámica molecular a temperatura finita con potenciales validados frente a DFT.

## Benchmarks y rendimiento

Los autores publican la métrica κ_SRME (SRME relativo, menor es mejor) como indicador de precisión frente a DFT.

| Modelo | Tamano | κ_SRME | UQ | Kokkos |
|---|---|---|---|---|
| GRACE-1L-SMAX-L | large | 0,696 | no | si |
| GRACE-1L-SMAX-OMAT-L | large | 0,338 | no | si |
| GRACE-2L-SMAX-M | medium | 0,469 | no | si |
| GRACE-2L-SMAX-L | large | 0,444 | no | si |
| GRACE-2L-SMAX-OMAT-M | medium | 0,197 | no | si |
| GRACE-2L-SMAX-OMAT-L | large | 0,191 | no | si |
| GRACE-1L-OMAT | small | 0,398 | no | no |
| GRACE-1L-OMAT-M-base | medium | 0,380 | si | si |
| GRACE-1L-OMAT-M | medium | 0,417 | si | si |
| GRACE-1L-OMAT-L-base | large | 0,354 | si | si |
| GRACE-1L-OMAT-L | large | 0,383 | si | si |
| GRACE-2L-OMAT | small | 0,288 | no | no |
| GRACE-2L-OMAT-M-base | medium | 0,212 | si | si |
| GRACE-2L-OMAT-M | medium | 0,217 | si | si |
| GRACE-2L-OMAT-L-base | large | 0,165 | si | si |
| GRACE-2L-OMAT-L | large | 0,186 | si | si |
| GRACE-1L-OAM | small | 0,516 (F1 0,824) | no | no |
| GRACE-1L-OAM-M | medium | 0,411 (F1 0,800) | no | si |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MAE de energía, fuerza o tensión) ni comparaciones numéricas con otros potenciales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 43 GB, pero el tamaño de cada modelo individual no se detalla; los modelos small y medium son los más ligeros de la familia.
- GPU recomendadas: no disponible en la información proporcionada. El despliegue en LAMMPS-Kokkos sugiere soporte de aceleración por GPU, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; los modelos small y medium son los candidatos más plausibles por tamaño, pero no hay datos de VRAM.
- Opciones de despliegue: LAMMPS (con backend Kokkos cuando el modelo lo incluye), ASE mediante la librería `tensorpotential`, y el ecosistema GRACEmaker.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Desarrollador | Parametros | Contexto / corte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRACE (familia) | AMS-ICAMS-RUB | no disponible | 5,0-7,5 Å (SMAX), 6 Å (OMAT/OAM) | Academic Software License | Hugging Face, tensorpotential |
| Otros MLIP comparables (MACE, CHGNet, M3GNet, Orb) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numéricos de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia Academic Software License restringe el uso comercial; es imprescindible revisar los términos antes de integrar los modelos en productos o servicios.
- Los modelos SMAX usan radios de corte dependientes del elemento (5,0 a 7,5 Å), lo que puede complicar la configuración en LAMMPS y ASE en comparación con potenciales de corte fijo.
- Los modelos de una capa son locales y pueden no capturar efectos de largo alcance que sí recogen las variantes de dos capas.
- La precisión depende del régimen de configuración: los modelos OMAT están centrados en OMat24 y los OAM en sAlex/MPtraj, por lo que pueden degradarse fuera de su dominio de entrenamiento.
- No todos los modelos incluyen cabeza de cuantificación de incertidumbre (UQ); sin ella no hay señal de confianza en predicciones fuera de distribución.
- No todos los modelos incluyen artefactos Kokkos; verificar la columna correspondiente antes de desplegar en LAMMPS-Kokkos.
- No hay información publicada sobre sesgos, alucinación (concepto no aplicable a un potencial físico) ni cobertura de elementos específica más allá de la indicada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica adopción aún limitada y poca validación externa por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMS-ICAMS-RUB/grace-foundation-models
- Repositorio GRACEmaker / tensorpotential: https://github.com/ICAMS/grace-tensorpotential
- Documentación de modelos foundation: https://github.com/ICAMS/grace-tensorpotential/blob/master/docs/gracemaker/foundation.md
- Licencia ASL: https://github.com/ICAMS/grace-tensorpotential/blob/master/LICENSE.md
- Paper SMAX: https://arxiv.org/abs/2602.23489
- Paper OMAT/OAM: https://arxiv.org/abs/2508.17936
- Paper npj Computational Materials: https://www.nature.com/articles/s41524-026-01979-1
- Dataset OMat24: https://huggingface.co/datasets/fairchem/OMAT24
- Dataset MPtraj: https://figshare.com/articles/dataset/Materials_Project_Trjectory_MPtrj_Dataset/23713842?file=41619375
