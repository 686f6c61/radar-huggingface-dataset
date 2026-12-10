# fastforks/totalsegmentator

## Resumen

TotalSegmentator es un sistema de segmentación semántica 3D de imágenes médicas, concretamente tomografías computarizadas (TC), desarrollado originalmente por Wasserthal et al. y publicado en *Radiology: Artificial Intelligence* en 2023. El modelo segmenta 117 estructuras anatómicas (órganos, huesos, músculos y vasos) a partir de un volumen TC expresado en unidades Hounsfield, devolviendo un volumen de etiquetas enteras sobre la misma rejilla del volumen de entrada. Esta ficha corresponde al repositorio `fastforks/totalsegmentator`, que es una tarjeta de modelo sin pesos propios: actúa como envoltorio que descarga los pesos de los autores originales y los verifica mediante SHA-256.

La arquitectura subyacente no es un transformer de lenguaje, sino una colección de redes U-Net 3D entrenadas con el framework nnU-Net v2. Existen varias variantes: `total` fusiona cinco redes parciales a resolución de 1,5 mm, `total-3mm` es una única red rápida a 3 mm, y las variantes v3 introducen etiquetas anatómicas revisadas (L6 separada y S1 incluida en el sacro), además de `v3-total-single`, la red única de 1,5 mm que TotalSegmentator 3.1 usa por defecto.

Su relevancia actual radica en que estandariza una tarea crítica en imagen médica (la segmentación de órganos en TC) con una licencia mixta por variante, un formato de salida reproducible y una integración ligera mediante la librería `fastforks`. El repositorio se marca explícitamente como de nivel experimental y su uso comercial depende de la variante concreta de pesos empleada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net v2, U-Net 3D (una o varias redes según variante) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada volumétrica 3D `[D, H, W]`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | mixta, ver tabla de variantes (`mixed-see-variant-table`) |
| Formato de pesos | checkpoints PyTorch `.pth` (nnU-Net), descargados de los enlaces de los autores |
| Tarea | segmentación de volúmenes (`volume`) |
| Número de estructuras | 117 |
| Resoluciones disponibles | 1,5 mm, 3 mm y 6 mm según variante |
| Entrada | volumen TC `[D, H, W]` en unidades Hounsfield + espaciado de vóxel en mm |
| Salida | índice de clase por vóxel `[D, H, W]` (0 = fondo) + nombres de etiquetas |
| Backends | `portable`, `kernels` |
| Nivel de madurez | experimental |

## Arquitectura y entrenamiento

El modelo se basa en nnU-Net v2, un framework de auto-configuración que genera pipelines de U-Net 3D adaptados al dataset. Cada red es una U-Net 3D completa entrenada con el esquema `nnUNetTrainerNoMirroring` y planes `3d_fullres`. La variante `total` combina cinco redes parciales entrenadas sobre subconjuntos anatómicos distintos (órganos, vértebras, cardíaco, músculos y costillas), cada uno con sus propios datasets (291 a 295) y volúmenes de entrenamiento que oscilan entre 1532 y 1559 sujetos. La variante `v3-total-single` corresponde al dataset 839 y es la red única de 1,5 mm usada por defecto en TotalSegmentator 3.1.

El entrenamiento se realizó sobre TC con anotaciones anatómicas densas; la model card no detalla el número total de tokens ni composición exacta del dataset más allá de los recuentos de sujetos por subconjunto. No se menciona uso de RLHF ni DPO, algo esperable en un modelo de segmentación. La innovación destacable es la fusión de redes parciales para cubrir 117 estructuras manteniendo resoluciones finas, junto con la verificación criptográfica de pesos (SHA-256) que aporta el envoltorio `fastforks`.

## Capacidades

- Segmentación semántica 3D de 117 estructuras anatómicas en TC (órganos, huesos, músculos y vasos).
- Producción de un volumen de etiquetas enteras alineado con la rejilla de entrada.
- Soporte de múltiples variantes de resolución: 1,5 mm, 3 mm y 6 mm.
- Etiquetado anatómico revisado en v3: L6 separada y S1 incluida en el sacro.
- Modelos encoder (nnFoundation) que aceptan TC o RM y devuelven mapas de características del encoder.
- Lectura directa de NIfTI mediante `volume.read_nifti`, que extrae volumen y espaciado.
- Ejecución sobre dos backends: `portable` y `kernels`.
- No soporta tool calling, agentes, texto ni capacidades multilingües; es un modelo puramente de imagen.

## Casos de uso

- Segmentación de órganos en TC abdominales: el modelo recibe el volumen en unidades Hounsfield y devuelve una máscara por órgano, útil para volumetría hepática o renal en estudios clínicos retrospectivos.
- Planificación quirúrgica: la segmentación de vasos y huesos a 1,5 mm permite delimitar estructuras de riesgo antes de una intervención, usando la variante `total` o `v3-total-single`.
- Análisis de composición corporal: las redes de músculos y huesos permiten cuantificar masa muscular y densidad ósea en cohortes de investigación.
- Segmentación cardiaca: la red parcial cardíaca (dataset 293) aísla cámaras y estructuras del corazón para estudios de función ventricular.
- Etiquetado de vértebras y sacro: la variante v3 con L6 separada y S1 en el sacro facilita la estadificación y el análisis de columna en TC.
- Preprocesado para pipelines de radiómica: las máscaras generadas sirven como entrada para la extracción de características de textura y forma en modelos posteriores.
- Prototipado rápido con `total-3mm`: cuando la latencia importa más que la resolución fina, la red única a 3 mm reduce el coste computacional en exploraciones de cribado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende de la variante y del tamaño del volumen de entrada.
- GPU recomendadas: no disponible; los tags indican soporte CUDA y PyTorch, sin modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; la viabilidad depende del volumen y de la resolución (1,5 mm frente a 3 mm o 6 mm).
- Opciones de despliegue: librería `fastforks` con backends `portable` y `kernels`; el código original de TotalSegmentator (repositorio de Wasserthal) y nnU-Net v2 como base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Estructuras | Resoluciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TotalSegmentator (este repo) | nnU-Net v2, U-Net 3D | 117 | 1,5 / 3 / 6 mm | mixta por variante | pesos de los autores vía `fastforks` |
| nnU-Net v2 genérico | framework U-Net 3D | según dataset | configurable | open source | pip / GitHub |
| Modelos nnFoundation (encoder) | encoder de imagen médica | no aplica | no disponible | no disponible | referenciados en la model card |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sin pesos: solo contiene la tarjeta; los pesos se descargan de enlaces externos de los autores y se verifican por SHA-256.
- Nivel experimental: la propia model card lo etiqueta como `experimental`, por lo que no debe asumirse estabilidad para producción clínica.
- Licencia mixta: el uso comercial depende de la variante concreta de pesos; hay que consultar la tabla de variantes y la licencia del repositorio original.
- Dominio restringido: entrenado para TC; el uso con RM solo se contempla en los modelos encoder nnFoundation.
- Sin benchmarks publicados en la información disponible: no hay métricas de Dice ni comparativas cuantitativas que permitan validar el rendimiento.
- Riesgo de error anatómico en volúmenes atípicos, con contraste o con artefactos, no cuantificado en la información disponible.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; cualquier expectativa en ese sentido es inaplicable.
- Dependencia de la resolución: las variantes a 3 mm y 6 mm sacrifican detalle anatómico frente a la de 1,5 mm.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/totalsegmentator
- Código de `fastforks`: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de TotalSegmentator: https://github.com/wasserth/TotalSegmentator
- Licencia original (commit referenciado): https://github.com/wasserth/TotalSegmentator/blob/184fa4765456492b2ab81a981cc387465906b003/LICENSE
- Pesos v2.0.0 (releases de los autores): https://github.com/wasserth/TotalSegmentator/releases/download/v2.0.0-weights/
- `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/volume/models/totalsegmentator/card.toml
