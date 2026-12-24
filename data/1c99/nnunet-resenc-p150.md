# 1c99/nnunet-resenc-p150

## Resumen

`1c99/nnunet-resenc-p150` es un paquete de despliegue que empaqueta tres checkpoints públicos de nnU-Net v2 con arquitectura Residual Encoder (ResEnc) para segmentación de imagen médica 3D y los ejecuta sobre hardware Tenstorrent p150. No entrena pesos nuevos: reutiliza sin modificar los modelos publicados por la División de Informática de Imágenes Médicas del DKFZ (`MIC-DKFZ/nnUNet_msd-spleen`, `MIC-DKFZ/nnUNet_spider` y `MIC-DKFZ/nnUNet_isles2022`) y los expone mediante un servidor HTTP propio con endpoint `/predict`.

El problema que resuelve es la inferencia de segmentación 3D completa (lectura de NIfTI, normalización, remuestreo, ventana deslizante con mezcla gaussiana y exportación) sobre aceleradores Tenstorrent p150, con los kernels de las capas convolucionales y de normalización ejecutándose en dispositivo. Cada variante es una U-Net 3D `3d_fullres` con encoder residual de 5 o 7 etapas y entre 32 y 320 canales.

Es relevante para desarrolladores e investigadores que evalúan alternativas de hardware no NVIDIA en pipelines biomédicos: permite comparar la implementación en p150 con las rutas CPU y GPU de nnU-Net v2 usando los mismos pesos y las mismas funciones de preprocesado y postprocesado de la librería original (versión 2.8.1). El repositorio ocupa 4,2 GB y está publicado bajo licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D `3d_fullres` con encoder residual (ResEnc), InstanceNorm y LeakyReLU; 7 etapas y 32-320 canales en variante L (bloques BasicBlockD 1/3/4/6/6/6/6), 5 etapas en variante M (1/3/4/6/6) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana deslizante con parches de 80x256x256 (`msd-spleen`), 80x256x320 (`spider`) y 80x96x80 (`isles2022`) vóxeles; entrada limitada a 512x512 y espaciado de vóxel entre 0,05 y 50 mm |
| Tipos de cuantizacion | no disponible (perfiles de precisión bf16 para activaciones y pesos conv3d, acumulación fp32, HiFi2 o HiFi4 en matmuls) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | checkpoints nnU-Net v2 con `plans.json`; entrada y salida en NIfTI (`.nii` / `.nii.gz`) |

## Arquitectura y entrenamiento

Cada variante es una red de segmentación volumétrica 3D derivada de nnU-Net v2, configurada a partir de su propio `plans.json`. El encoder es residual, con InstanceNorm y activación LeakyReLU. La variante L (usada en `msd-spleen` y `spider`) tiene 7 etapas con 32 a 320 canales y 1/3/4/6/6/6/6 bloques BasicBlockD; la variante M (usada en `isles2022`) tiene 5 etapas con 1/3/4/6/6 bloques. Las tareas cubiertas son: bazo en TC (Medical Segmentation Decathlon Task09), columna lumbar en RM (SPIDER: 9 vértebras, 9 discos intervertebrales y canal espinal) y lesión isquémica de ictus a partir de ADC y DWI (ISLES 2022).

El entrenamiento no se ha realizado en este repositorio: se utilizan los pesos originales de DKFZ sin modificar. Los datos de entrenamiento, la validación cruzada y los resultados de referencia deben consultarse en las model cards de los checkpoints originales y en los artículos de Isensee et al. (Nature Methods 2021 y MICCAI 2024, arXiv:2404.09556, que introduce los presets Residual Encoder). El pipeline de inferencia usa las funciones propias de nnU-Net v2 2.8.1 para lectura, recorte, normalización, remuestreo, ventana deslizante con mezcla gaussiana y exportación, con test-time mirroring desactivado y `fold_all`; cada parche de red se ejecuta en el dispositivo Tenstorrent. El empaquetado se hizo con tt-model-manager 0.1.0 (esquema de manifiesto 5.1).

## Capacidades

- Segmentación 3D de imágenes médicas por volumen, con salida de mapa de etiquetas `uint8` en la geometría de la entrada y recuento de vóxeles por clase.
- Variante `msd-spleen` (por defecto): segmentación del bazo en TC en unidades Hounsfield, ResEnc L.
- Variante `spider`: segmentación de 9 vértebras, 9 discos intervertebrales y canal espinal en RM sagital lumbar (T1, T2 o T2-SPACE), ResEnc L.
- Variante `isles2022`: segmentación de lesión isquémica de ictus a partir de dos canales, ADC y DWI, ResEnc M.
- Entrada multimodal hasta 4 canales NIfTI, todos sobre la misma rejilla.
- Servidor HTTP propio con `POST /predict` (cuerpo JSON con imágenes en base64), `GET /health` y `GET /info` (estado, perfil de precisión y variantes con sus canales); `GET /v1/models` es solo un stub.
- Dos perfiles de servicio seleccionables con `--profile`: `accurate` (por defecto, matmuls HiFi4) y `fast` (HiFi2), ambos con activaciones y pesos conv3d en bf16, InstanceNorm fusionada con estadísticas fp32 y acumulación fp32.
- Cliente de referencia en `code/tt_nnunet_resenc/server/client.py` (solo biblioteca estándar) para construir peticiones desde ficheros `.nii`/`.nii.gz` por canal y guardar el mapa de etiquetas.
- Capacidad de ventana deslizante incorporada mediante las funciones de nnU-Net v2, con mezcla gaussiana entre parches.

## Casos de uso

- Procesamiento por lotes de conjuntos de investigación: el servidor `/predict` acepta volúmenes NIfTI y devuelve mapas de etiquetas, lo que permite recorrer un directorio de estudios con el cliente incluido y obtener recuentos de vóxeles por clase sin escribir el pipeline de preprocesado.
- Comparación de la ruta Tenstorrent frente a CPU y GPU: al usar los mismos pesos y las mismas funciones de nnU-Net v2.8.1, los resultados son directamente comparables con la implementación de referencia para validar precisión y tiempos.
- Segmentación de órganos en TC abdominal (bazo) en estudios del Medical Segmentation Decathlon: la variante `msd-spleen` es la predeterminada y su checkpoint se descarga al arrancar el servicio.
- Análisis de RM de columna lumbar: la variante `spider` segmenta vértebras, discos y canal espinal a partir de una única secuencia T1, T2 o T2-SPACE, útil en estudios de cohortes de patología raquídea.
- Delimitación de lesión isquémica en ictus: la variante `isles2022` consume ADC y DWI como dos canales y devuelve la máscara de lesión en la geometría original.
- Prototipado de servicios de inferencia médica sobre hardware no NVIDIA: el despliegue con `tt serve` levanta un contenedor Docker con servidor HTTP en el puerto 20000, lo que sirve de base para integraciones con orquestadores propios.
- Extracción de métricas de volumen: la respuesta incluye recuento de vóxeles por clase, aprovechable para calcular volúmenes aproximados en estudios longitudinales una vez aplicado el espaciado del NIfTI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las model cards originales de `MIC-DKFZ/nnUNet_msd-spleen`, `MIC-DKFZ/nnUNet_spider` y `MIC-DKFZ/nnUNet_isles2022` para los datos de validación cruzada.

## Requisitos de hardware

- Hardware: Tenstorrent p150 obligatorio (perfil de malla P150); no se documenta ejecución en GPU NVIDIA, AMD ni CPU dentro de este paquete.
- VRAM: no disponible; el paquete no publica requisitos de memoria del dispositivo.
- GPU consumer: no disponible; el paquete no está pensado para GPU de consumo.
- Disco: unos 0,3 GB libres para el checkpoint `msd-spleen` (por defecto), 0,3 GB para `spider` y 0,1 GB para `isles2022`, descargados al servir o en la primera petición; el repositorio completo ocupa 4,2 GB.
- Software: Docker y la CLI de Tenstorrent (`uv tool install tenstorrent`) o, alternativamente, `tt-model serve`; empaquetado con tt-model-manager 0.1.0.
- Despliegue: `tt serve 1c99/nnunet-resenc-p150` arranca el servidor en el puerto 20000 (o el siguiente libre); la primera puesta en marcha compila kernels para el dispositivo y tarda varios minutos.
- Latencia y throughput: no disponibles; no se publican tiempos por volumen.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto / parche | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/nnunet-resenc-p150` | Segmentación 3D (bazo TC, columna RM, ictus) | nnU-Net v2 ResEnc L y M, empaquetado para Tenstorrent p150 | Parches de 80x256x256, 80x256x320 y 80x96x80; entrada hasta 512x512 | cc-by-sa-4.0 | Hugging Face, requirere hardware p150 |
| `MIC-DKFZ/nnUNet_msd-spleen` | Bazo en TC | nnU-Net v2 ResEnc L | Según `plans.json` del checkpoint | Ver model card original | Hugging Face |
| `MIC-DKFZ/nnUNet_spider` | Vértebras, discos y canal espinal en RM | nnU-Net v2 ResEnc L | Según `plans.json` del checkpoint | Ver model card original | Hugging Face |
| `MIC-DKFZ/nnUNet_isles2022` | Lesión isquémica (ADC + DWI) | nnU-Net v2 ResEnc M | Según `plans.json` del checkpoint | Ver model card original | Hugging Face |

Frente a los checkpoints originales, este paquete no cambia los pesos ni el pipeline: aporta la compilación de kernels y el servidor HTTP para p150. Datos cuantitativos de rendimiento comparado no disponibles.

## Limitaciones y advertencias

- Uso no clínico: la model card lo restringe a investigación, procesamiento por lotes de conjuntos públicos, comparación con la implementación de referencia y prototipado; no está validado para diagnóstico ni decisiones clínicas.
- Dependencia de hardware propietario: solo Tenstorrent p150; no se documentan rutas alternativas de ejecución para este paquete.
- Licencia CC-BY-SA-4.0: obliga a atribución y a compartir derivados bajo la misma licencia; revisar las condiciones de los checkpoints originales de DKFZ antes de uso comercial.
- Riesgo de alucinación de bordes: como cualquier red de segmentación, puede producir máscaras plausibles pero incorrectas en anatomías atípicas, artefactos o intensidades fuera de rango; no se publican umbrales de confianza.
- Limitaciones de entrada: máximo 512x512 píxeles, espaciado de vóxel entre 0,05 y 50 mm, y de 1 a 4 canales; los estudios fuera de esos límites requieren remuestreo previo.
- No es una API compatible con OpenAI: el servidor expone formas de petición y respuesta propias; `GET /v1/models` es un stub y no hay soporte de chat, tool calling ni agentes.
- Primer arranque lento: la compilación de kernels para el dispositivo tarda varios minutos y el checkpoint no va incluido en la imagen Docker.
- Sesgos y composición de datos: no se detallan en esta model card; deben consultarse en las fichas originales de cada checkpoint.
- Idiomas: no aplica; el artefacto solo procesa imagen médica.
- Idiomas/documentación: la documentación del servidor y del cliente está en inglés dentro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1c99/nnunet-resenc-p150
- Checkpoint base `msd-spleen`: https://huggingface.co/MIC-DKFZ/nnUNet_msd-spleen
- Checkpoint base `spider`: https://huggingface.co/MIC-DKFZ/nnUNet_spider
- Checkpoint base `isles2022`: https://huggingface.co/MIC-DKFZ/nnUNet_isles2022
- Artículo nnU-Net (Nature Methods 2021): https://doi.org/10.1038/s41592-020-01008-z
- Artículo nnU-Net Revisited (MICCAI 2024): https://arxiv.org/abs/2404.09556
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
