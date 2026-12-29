# NairaHealth/TotalSegmentator-MR-mirror

## Resumen

NairaHealth/TotalSegmentator-MR-mirror es un espejo del repositorio de pesos del modelo TotalSegmentator MR, desarrollado originalmente por el grupo de la Universidad de Basilea (wasserth/TotalSegmentator). No se trata de un modelo de lenguaje, sino de una coleccion de redes neuronales de segmentacion de estructuras anatomicas en imagenes de resonancia magnetica (MRI), independiente de la secuencia de adquisicion.

El modelo resuelve el problema de la segmentacion automatica multiorgano en MRI, una tarea con alta variabilidad entre secuencias (T1, T2, FLAIR, etc.) y sin el contraste estandarizado de la tomografia computarizada. Los pesos se entrenaron sobre 1088 sujetos (datasets 850 a 853 en formato nnU-Net) y cubren organos, musculos y un modelo agregado disponible en resoluciones de 3 mm y 6 mm.

Es relevante ahora porque ofrece una solucion reproducible y de codigo abierto (Apache-2.0) para pipelines de analisis de imagen medica, y este repositorio concreto actua como copia de respaldo con archivos identificados por su hash SHA-256, garantizando la integridad de los pesos. El tamano total del repositorio es de aproximadamente 0,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (red neuronal convolucional de segmentacion volumetrica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen medica) |
| Licencia | Apache-2.0 |
| Formato de pesos | archivos zip con pesos nnU-Net identificados por SHA-256 |

## Arquitectura y entrenamiento

TotalSegmentator MR se basa en nnU-Net, un framework de segmentacion volumetrica que configura automaticamente la arquitectura (tipo U-Net 3D), el preprocesado y las estrategias de aumento de datos segun las caracteristicas del dataset. El modelo es robusto a distintas secuencias de MRI, lo que evita la necesidad de seleccionar un modelo especifico por secuencia de adquisicion.

El entrenamiento emplea 1088 sujetos organizados en cuatro datasets: Dataset850 (organos, parte 1), Dataset851 (musculos, parte 2), Dataset852 (modelo total a 3 mm) y Dataset853 (modelo total a 6 mm). No se han proporcionado en la informacion disponible el numero de tokens (no aplica), la composicion exacta del dataset ni detalles sobre tecnicas de refinamiento como RLHF o DPO (no aplicables a un modelo de segmentacion). La innovacion principal documentada por los autores es la segmentacion multiorgano robusta e independiente de la secuencia en MRI.

## Capacidades

- Segmentacion volumetrica multiorgano en imagenes de resonancia magnetica.
- Segmentacion de estructuras musculares y organos abdominales y toracicos (segun los datasets 850 y 851).
- Modelos agregados "total" a resoluciones de 3 mm y 6 mm para segmentacion general.
- Independencia de la secuencia de MRI (T1, T2, FLAIR, etc.).
- Integracion en pipelines de imagen medica mediante el paquete TotalSegmentator.
- No es un modelo de generacion de texto, por lo que no soporta tool calling, agentes, capacidades multilingues ni modos de razonamiento textual.

## Casos de uso

- Segmentacion automatica de organos en estudios de investigacion con MRI abdominal: el modelo puede procesar volumenes de distintos protocolos sin necesidad de reentrenamiento, gracias a su robustez a la secuencia.
- Analisis morfometrico de musculos en cohortes: con el modelo de musculos (Dataset851) se pueden extraer areas y volumenes musculares de forma reproducible en estudios longitudinales.
- Uso como referencia de integridad en despliegues reproducibles: los archivos estan nombrados por su SHA-256, lo que permite verificar que los pesos instalados coinciden con la publicacion original.
- Preprocesado para pipelines de radioterapia o planificacion quirurgica en investigacion: el modelo de 3 mm ofrece un balance adecuado entre resolucion y coste computacional.
- Segmentacion rapida de cribado con el modelo de 6 mm: util en entornos con recursos limitados donde se requiere una primera aproximacion de las estructuras.
- Reproduccion de resultados cientificos: al ser un espejo exacto de los pesos publicados, permite replicar los experimentos descritos en la publicacion de Radiology (2025).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Los modelos nnU-Net 3D de este tipo suelen requerir varios GB de VRAM para inferencia volumetrica, pero no se ha detallado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el paquete TotalSegmentator (https://github.com/wasserth/TotalSegmentator) y Naira (https://github.com/amlarraz/Naira).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Otras herramientas de segmentacion MRI (por ejemplo, MONAI o SAM adaptado a imagen medica) no aparecen referenciadas en la model card, por lo que no se puede realizar una comparativa con datos.

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TotalSegmentator-MR-mirror | nnU-Net | no aplica | Apache-2.0 | Hugging Face (espejo) |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo para investigacion: la model card indica explicitamente que no son dispositivos medicos ("For research only: they are not medical devices").
- No es un modelo de lenguaje: no dispone de capacidades de texto, contexto, idiomas ni tool calling.
- Sesgos conocidos: no disponibles en la informacion proporcionada; dependen de la composicion del dataset de 1088 sujetos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la segmentacion puede producir errores en anatomia atipica o fuera de distribucion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso clinico/diagnostico requiere autorizaciones regulatorias adicionales que este modelo no posee.
- Este repositorio es un espejo de terceros (NairaHealth) y no el origen oficial; los autores originales publican en el repositorio de GitHub de TotalSegmentator.
- El tamano del repositorio (0,6 GB) corresponde a los cuatro archivos zip de pesos; su descompresion puede requerir mas espacio en disco.

## Enlaces

- Hugging Face: https://huggingface.co/NairaHealth/TotalSegmentator-MR-mirror
- Proyecto original de los autores: https://github.com/wasserth/TotalSegmentator
- Publicacion (Radiology, 2025): https://doi.org/10.1148/radiol.241613
- Repositorio Naira: https://github.com/amlarraz/Naira
- Pesos Dataset850 (organos): https://github.com/wasserth/TotalSegmentator/releases/download/v2.5.0-weights/Dataset850_TotalSegMRI_part1_organs_1088subj.zip
- Pesos Dataset851 (musculos): https://github.com/wasserth/TotalSegmentator/releases/download/v2.5.0-weights/Dataset851_TotalSegMRI_part2_muscles_1088subj.zip
- Pesos Dataset852 (total 3 mm): https://github.com/wasserth/TotalSegmentator/releases/download/v2.5.0-weights/Dataset852_TotalSegMRI_total_3mm_1088subj.zip
- Pesos Dataset853 (total 6 mm): https://github.com/wasserth/TotalSegmentator/releases/download/v2.5.0-weights/Dataset853_TotalSegMRI_total_6mm_1088subj.zip
