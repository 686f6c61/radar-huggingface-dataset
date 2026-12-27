# 1c99/nnunet-resenc-p150

## Resumen
`1c99/nnunet-resenc-p150` es un paquete de despliegue que adapta tres checkpoints públicos de nnU-Net v2 (variantes con encoder residual, ResEnc) para ejecutarlos en aceleradores Tenstorrent p150. Los pesos provienen sin modificar de los repositorios Hub del German Cancer Research Center (DKFZ): `MIC-DKFZ/nnUNet_msd-spleen` (bazo en CT), `MIC-DKFZ/nnUNet_spider` (columna lumbar en RM: 9 vértebras, 9 discos intervertebrales y canal espinal) e `MIC-DKFZ/nnUNet_isles2022` (lesión de ictus isquémico en RM ADC/DWI). El problema que resuelve es la portabilidad de un pipeline segmentación 3D médico a hardware no NVIDIA, manteniendo el pre y postprocesado oficiales de nnU-Net v2 (2.8.1).

El repositorio no contiene un modelo entrenado desde cero, sino un contenedor de servicio con servidor HTTP propio (`POST /predict`) que recibe uno o cuatro volúmenes NIfTI codificados en base64 y devuelve un mapa de etiquetas `uint8` en la geometría del volumen de entrada, junto a conteos de vóxeles por clase. La relevancia actual radica en que ejemplifica el patrón de empaquetado multiplataforma de modelos de imagen médica con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1), un mecanismo creciente para evaluar inferencia en silicio alternativo.

La arquitectura subyacente es una U-Net 3D completa (`3d_fullres`) con encoder residual, construida dinámicamente a partir del `plans.json` de cada checkpoint: 7 etapas y 32 a 320 canales con bloques 1/3/4/6/6/6/6 `BasicBlockD` para los ResEnc L (`msd-spleen`, `spider`) y 5 etapas con 1/3/4/6/6 bloques para el ResEnc M (`isles2022`). No hay información de parámetros totales ni de longitud de contexto en el sentido de modelos de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net 3D (`3d_fullres`) con encoder residual (nnU-Net v2 ResEnc), InstanceNorm y LeakyReLU, construida desde el `plans.json` de cada checkpoint |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana deslizante con mezcla gaussiana y teselas de 80 × 256 × 256 (`msd-spleen`), 80 × 256 × 320 (`spider`) y 80 × 96 × 80 (`isles2022`) vóxeles) |
| Tipos de cuantización | bf16 para activaciones y pesos conv3d, con estadísticas fp32 en InstanceNorm y acumulación fp32 (perfiles `fast` con HiFi2 y `accurate` con HiFi4); no se listan formatos cuantizados int8/int4 |
| Idiomas soportados | no aplica / no disponibles |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | checkpoints nnU-Net v2 (`.pth`/NIfTI `plans.json` asociados); repo de 4,2 GB |
| Hardware objetivo | Tenstorrent p150 (malla P150) |
| Pipeline | image-segmentation |
| Variantes incluidas | `msd-spleen` (por defecto), `spider`, `isles2022` |
| Entrada | 1–4 volúmenes NIfTI (`.nii`/`.nii.gz`) en base64, un canal por fichero; todos en la misma rejilla; espaciado de vóxel de 0,05 a 50 mm; máximo 512 × 512 |
| Salida | mapa de etiquetas `uint8` en la geometría de entrada (NIfTI) y conteos de vóxeles por clase |
| Ejes y canales por variante | `msd-spleen`: CT (HU); `spider`: RM sagital lumbar (T1, T2 o T2-SPACE); `isles2022`: ADC y luego DWI |

## Arquitectura y entrenamiento
Cada variante es una U-Net 3D completa con encoder residual de nnU-Net v2. Los preset ResEnc L (`msd-spleen`, `spider`) tienen 7 etapas de resolución con anchuras de 32 a 320 canales y 1/3/4/6/6/6/6 bloques `BasicBlockD`; los ResEnc M (`isles2022`) tienen 5 etapas con 1/3/4/6/6 bloques. La normalización es InstanceNorm con LeakyReLU como activación no lineal. La inferencia utiliza los propios funciones de nnU-Net v2.8.1: lectura, recorte, normalización, remuestreo, ventana deslizante con blending gaussiano, exportación, modo `fold_all` y test-time mirroring desactivado, mientras que el cómputo de cada tesela se ejecuta íntegramente en el dispositivo Tenstorrent.

Los pesos no han sido reentrenados ni ajustados: se importan sin modificar de los checkpoints públicos de DKFZ (`MIC-DKFZ/nnUNet_msd-spleen`, `MIC-DKFZ/nnUNet_spider`, `MIC-DKFZ/nnUNet_isles2022`). Los datos de entrenamiento, la composición de los datasets y los resultados de validación cruzada son los descritos en las model cards originales de cada checkpoint y en los artículos de referencia: Isensee et al., Nature Methods 2021 (nnU-Net) e Isensee et al., MICCAI 2024 (nnU-Net Revisited, que introduce los preset lo partir de los cuales se definen los preset ResEnc). No se documenta uso de RLHF/DPO (no aplica a segmentación) ni detalles de composición del dataset más allá de las citas a los artículos.

## Capacidades
- Segmentación 3D de bazo en CT de cuerpo entero (Medical Segmentation Decathlon, Task09) con la variante `msd-spleen`.
- Segmentación multiestructura de columna lumbar en RM (9 vértebras, 9 discos intervertebrales y canal espinal) con la variante `spider`.
- Segmentación de lesión de ictus isquémico a partir de RM ADC y DWI con la variante `isles2022`.
- Procesado por lotes de estudios 3D completos mediante ventana deslizante con blending gaussiano (teselas de 80 × 256 × 256, 80 × 256 × 320 y 80 × 96 × 80 vóxeles según variante).
- Entrada multimodal por canal: 1 a 4 volúmenes NIfTI (uno por canal) en la misma rejilla.
- Salida estructurada: mapa de etiquetas `uint8` en la geometría original más conteos de vóxeles por clase.
- Servidor HTTP propio con `/predict`, `/health`, `/info` y un `/v1/models` de marcador (stub).
- Dos perfiles de servicio (`fast` y `accurate`) que ajustan la precisión de las matmuls (HiFi2 frente a HiFi4).
- No dispone de chat, generación de texto, tool calling, capacidades de agentes ni soporte multilingüe: no es un modelo de lenguaje.

## Casos de uso
- Procesado por lotes de estudios de TC abdominales en investigación: la variante `msd-spleen` segmenta el bazo a partir de un solo canal CT (HU) y devuelve el mapa de etiquetas y el volumen en vóxeles, utilizable para estudios volumétricos comparativos.
- Evaluación de columna lumbar en RM: la variante `spider` admite T1, T2 o T2-SPACE y segmenta vértebras, discos y canal espinal, lo que permite extraer métricas morfológicas en cohortes de investigación.
- Análisis de ictus isquémico con ADC/DWI: la variante `isles2022` combina dos canales de RM para segmentar la lesión y permite comparar los resultados con la implementación CPU/GPU de referencia.
- Benchmarking de hardware Tenstorrent p150: la comparación directa contra los resultados de nnU-Net v2.8.1 en CPU/GPU sirve para medir la fidelidad numérica y el rendimiento de las conv3d en el acelerador.
- Prototipado de servicios de segmentación 3D: el servidor HTTP (`POST /predict` con JSON y base64) permite integrar la segmentación en pipelines de investigación sin, pero no como API compatible con OpenAI, sino con el contrato propio del modelo.
- Investigación de precisión mixta: alternando los perfiles `fast` (HiFi2) y `accurate` (HiFi4) se puede estudiar el impacto de la precisión de las matmuls en la calidad de la segmentación.
- Reproducibilidad de resultados publicados: al cargar los checkpoint sin modificar de DKFZ y respetar el pre/postprocesado oficial, es posible reproducir cifras de validación cruzada de los artículos citados en un hardware distinto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a las model cards originales (`MIC-DKFZ/nnUNet_msd-spleen`, `MIC-DKFZ/nnUNet_spider`, `MIC-DKFZ/nnUNet_isles2022`) para los resultados de validación cruzada y a los artículos citados para el detalle experimental.

## Requisitos de hardware
- Acelerador Tenstorrent p150 (malla P150); es el único hardware declarado como objetivo. No hay datos de VRAM porque la inferencia corre en el dispositivo Tenstorrent.
- No se documenta compatibilidad con GPU NVIDIA, CPU ni Apple Silicon para esta versión empaquetada.
- Almacenamiento: aproximadamente 0,3 GB libres para el checkpoint por defecto `msd-spleen` (descargado en el arranque); `spider` (0,3 GB) e `isles2022` (0,1 GB) se descargan en la primera solicitud. El tamaño total del repositorio es de 4,2 GB.
- Software: CLI de Tenstorrent (`tt`, instalable con `uv tool install tenstorrent`) o `tt-model`, además de Docker. Despliegue mediante `tt serve 1c99/nnunet-resenc-p150` o `tt-model serve 1c99/nnunet-resenc-p150`.
- El primer arranque compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando el registro muestra `Application startup complete`.
- Servidor escuchando en el puerto 20000 (o el siguiente libre). Latencia y throughput no disponibles.
- No hay soporte de despliegue mediante vLLM, llama.cpp, Ollama o TGI: el modelo no es un modelo de lenguaje y el servidor expone el contrato propio del modelo, no una API compatible con OpenAI.

## Comparativa con modelos similares

| Modelo | Tipo | Variante arquitectónica | Canales de entrada | Licencia | Hardware/ejecución |
|---|---|---|---|---|---|
| `1c99/nnunet-resenc-p150` | Paquete de inferencia | ResEnc L (`msd-spleen`, `spider`) y ResEnc M (`isles2022`) | 1 (CT), 1 (RM lumbar), 2 (ADC+DWI) | cc-by-sa-4.0 | Tenstorrent p150, servidor HTTP propio |
| `MIC-DKFZ/nnUNet_msd-spleen` | Checkpoint original | nnU-Net v2 (ResEnc L) | 1 (CT, HU) | no disponible en la información | CPU/GPU con nnU-Net v2 |
| `MIC-DKFZ/nnUNet_spider` | Checkpoint original | nnU-Net v2 (ResEnc L) | 1 (RM T1/T2/T2-SPACE) | no disponible en la información | CPU/GPU con nnU-Net v2 |
| `MIC-DKFZ/nnUNet_isles2022` | Checkpoint original | nnU-Net v2 (ResEnc M) | 2 (ADC, DWI) | no disponible en la información | CPU/GPU con nnU-Net v2 |

La diferencia principal frente a los repositorios originales es el contenedor de servicio y el destino de ejecución (Tenstorrent p150), no la arquitectura ni los pesos: estos son idénticos y la licencia del paquete es cc-by-sa-4.0.

## Limitaciones y advertencias
- Uso previsto exclusivamente de investigación (procesado por lotes de datasets públicos, comparación con la implementación CPU/GPU y prototipado); la model card indica explícitamente que no es apto para uso clínico.
- Licencia cc-by-sa-4.0: permite uso comercial, pero obliga a compartir a la misma licencia las obras derivadas y a atribuir; conviene revisar la licencia de los checkpoints originales de DKFZ, no detallada en la información disponible.
- Al ser pesos de segmentación de estructuras específicas (bazo, columna lumbar, lesión de ictus), el modelo no generaliza a otras estructuras ni modalidades fuera de aquellas para las que se entrenó cada checkpoint.
- Restricciones de entrada: entre 1 y 4 canales por NIfTI, todos en la misma rejilla, espaciado de vóxel de 0,05 a 50 mm y dimensiones máximas de 512 × 512.
- El servidor no implementa una API compatible con OpenAI; `/v1/models` es un marcador (stub) y el cliente debe respetar el formato JSON de `/predict`.
- Dependencia estricta de hardware Tenstorrent p150 y de Docker: no hay rutas de ejecución alternativas documentadas en este repositorio.
- Riesgo de alucinación estructural: no aplica en el sentido de un modelo de lenguaje, pero los errores de segmentación en fragmentos pequeños o límites de tejido pueden producir métricas erróneas si no se validan contra anotaciones expertas.
- Sesgos conocidos no disponibles: no hay información sobre sesgos, desbalance de clases ni subgrupos demográficos en la model card.
- El primer arranque requiere compilación de kernels y puede tardar varios minutos; los repositorios base se descargan bajo demanda, por lo que la disponibilidad en red afecta al arranque.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/1c99/nnunet-resenc-p150
- Checkpoint base bazo CT: https://huggingface.co/MIC-DKFZ/nnUNet_msd-spleen
- Checkpoint base columna lumbar RM: https://huggingface.co/MIC-DKFZ/nnUNet_spider
- Checkpoint base ictus isquémico: https://huggingface.co/MIC-DKFZ/nnUNet_isles2022
- Artículo nnU-Net (Nature Methods 2021): https://doi.org/10.1038/s41592-020-01008-z
- Artículo nnU-Net Revisited (MICCAI 2024, arXiv:2404.09556): https://arxiv.org/abs/2404.09556
- Gestor de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
