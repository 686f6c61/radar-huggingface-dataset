# 1c99/nnunet-resenc-p150

## Resumen

`1c99/nnunet-resenc-p150` es un paquete de despliegue para Tenstorrent p150 que empaqueta tres checkpoints públicos de nnU-Net v2 con encoder residual (ResEnc) del German Cancer Research Center (DKFZ): `msd-spleen` (bazo en TC, preset ResEnc L), `spider` (columna lumbar en RM, ResEnc L) e `isles2022` (ictus isquémico a partir de ADC y DWI, ResEnc M). Los pesos no se modifican: el repositorio los descarga en tiempo de servicio desde los repositorios originales de MIC-DKFZ y añade el servidor HTTP, la compilación de kernels y la lógica de inferencia sobre el acelerador.

El modelo resuelve segmentación 3D de imágenes médicas en formato NIfTI, con lectura, normalización, remuestreo, ventana deslizante con mezcla gaussiana y exportación delegados en las funciones propias de nnU-Net v2 (versión 2.8.1, sin test-time mirroring, `fold_all`). Es relevante porque permite ejecutar una referencia consolidada de segmentación médica 3D sobre hardware Tenstorrent en lugar de CPU o GPU convencional, con dos perfiles de precisión (`fast` y `accurate`).

No es un modelo de lenguaje: no hay arquitectura transformer generativa, ni contexto en tokens, ni capacidades de chat. El pipeline declarado es `image-segmentation` y la licencia es CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D completa (`3d_fullres`) con encoder residual (ResEnc), InstanceNorm y LeakyReLU; bloques BasicBlockD |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; se procesan volúmenes 3D con ventana deslizante (tiles de 80 x 256 x 256, 80 x 256 x 320 y 80 x 96 x 80 vóxeles según variante) |
| Tipos de cuantizacion | no disponible; perfiles de precisión bf16 con acumulación fp32 y matmuls HiFi2 (`fast`) o HiFi4 (`accurate`) |
| Idiomas soportados | no aplica (entrada de imagen médica, no texto) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | checkpoints nnU-Net v2 descargados de los repositorios MIC-DKFZ (no incluidos en la imagen Docker); entrada y salida en NIfTI (`.nii` / `.nii.gz`) |
| Hardware objetivo | Tenstorrent p150 (mesh P150) |
| Variantes incluidas | `msd-spleen` (ResEnc L, TC, 1 canal), `spider` (ResEnc L, RM lumbar, T1/T2/T2-SPACE), `isles2022` (ResEnc M, ADC + DWI) |
| Tamano del repo | 1.1 GB |
| Empaquetado | tt-model-manager 0.1.0, esquema de manifiesto 5.1 |

## Arquitectura y entrenamiento

Cada variante es una U-Net 3D `3d_fullres` con encoder residual construida a partir del `plans.json` del checkpoint original. La variante L tiene 7 etapas con 32 a 320 canales y 1/3/4/6/6/6/6 bloques BasicBlockD; la variante M tiene 5 etapas con 1/3/4/6/6 bloques. La normalización es InstanceNorm con LeakyReLU. En el perfil `accurate` (por defecto) la InstanceNorm está fusionada con estadísticas en fp32 y escala y desplazamiento en bf16; el perfil `fast` usa estadísticas fp32 con escala y desplazamiento bf16 y matmuls HiFi2.

No se ha realizado entrenamiento adicional: los pesos son los checkpoints públicos de nnU-Net v2 Hub de DKFZ, sin modificar. Los datos de entrenamiento, la composición de los datasets y los resultados de validación cruzada deben consultarse en las model cards originales de `MIC-DKFZ/nnUNet_msd-spleen`, `MIC-DKFZ/nnUNet_spider` y `MIC-DKFZ/nnUNet_isles2022`. La metodología subyacente está descrita en Isensee et al., *Nature Methods* 2021, y en la revisión de nnU-Net con presets ResEnc presentada en MICCAI 2024 (arXiv:2404.09556). La inferencia replica el pipeline de nnU-Net v2: recorte, normalización, remuestreo, ventana deslizante con mezcla gaussiana y exportación, ejecutando cada tile de red en el dispositivo.

## Capacidades

- Segmentación 3D de bazo en TC (variante `msd-spleen`, Medical Segmentation Decathlon Task09).
- Segmentación de columna lumbar en RM sagital: 9 vértebras, 9 discos intervertebrales y canal espinal (variante `spider`).
- Segmentación de lesión de ictus isquémico a partir de ADC y DWI (variante `isles2022`).
- Entrada de 1 a 4 canales NIfTI en una misma rejilla, con espaciado de vóxel entre 0,05 y 50 mm y hasta 512 x 512 x 2048 vóxeles.
- Salida de mapa de etiquetas `uint8` en la geometría del volumen de entrada, como archivo NIfTI, junto con recuentos de vóxeles por clase.
- Servidor HTTP propio en el puerto 20000 con `POST /predict`, `GET /health`, `GET /info` y un `GET /v1/models` de relleno.
- No expone API compatible con OpenAI ni capacidades de chat, tool calling, agentes o razonamiento multi-paso.
- Sin capacidades multilingües ni de texto: la modalidad es exclusivamente imagen médica 3D.

## Casos de uso

- Procesamiento por lotes de datasets de investigación: el servidor acepta un caso 3D por petición y devuelve el mapa de etiquetas, por lo que se puede recorrer un directorio de volúmenes NIfTI con el cliente `server/client.py` incluido y almacenar las segmentaciones para análisis posterior.
- Comparación con la implementación upstream en CPU o GPU: al mantener los pesos sin modificar y usar las funciones de nnU-Net v2.8.1, los resultados son directamente comparables con la ejecución de referencia, lo que permite medir diferencias numéricas entre el acelerador y la implementación original.
- Prototipado de pipelines de segmentación médica sobre Tenstorrent: el paquete permite validar la integración de un modelo 3D real en el stack `tt-model-manager` antes de invertir en portar modelos propios.
- Evaluación de precisión numérica: los perfiles `fast` y `accurate` permiten cuantificar el impacto de HiFi2 frente a HiFi4 y de la fusión de InstanceNorm en la calidad de la segmentación, manteniendo el mismo checkpoint.
- Extracción de volúmenes de interés en estudios de columna: la variante `spider` devuelve etiquetas separadas para vértebras, discos y canal espinal, útiles para medir alturas discales o contar vértebras de forma automática en lotes de RM.
- Caracterización de lesiones en estudios de ictus: la variante `isles2022` consume ADC y DWI y devuelve la máscara de lesión con recuento de vóxeles, lo que facilita el cálculo de volúmenes lesionados en series de investigación.
- Validación de infraestructura de despliegue: el flujo `tt serve 1c99/nnunet-resenc-p150` y la petición `curl` de ejemplo sirven como prueba de humo para verificar que el hardware p150, Docker y la compilación de kernels funcionan correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las model cards originales de `MIC-DKFZ/nnUNet_msd-spleen`, `MIC-DKFZ/nnUNet_spider` y `MIC-DKFZ/nnUNet_isles2022` para los resultados de validación cruzada. Tampoco se proporcionan cifras de latencia ni de throughput en el acelerador.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (mesh P150). No se documenta soporte para GPU convencional ni CPU en este paquete.
- Espacio en disco: aproximadamente 0,3 GB libres para el checkpoint `msd-spleen` (descargado en tiempo de servicio); `spider` ocupa 0,3 GB e `isles2022` 0,1 GB y se descargan en la primera petición. El repositorio en sí ocupa 1,1 GB.
- Software: CLI de Tenstorrent (`uv tool install tenstorrent`) o `tt-model`, más Docker.
- Despliegue: `tt serve 1c99/nnunet-resenc-p150` o, sin la CLI, `tt-model serve 1c99/nnunet-resenc-p150`. El servidor escucha en el puerto 20000 o en el siguiente libre.
- Arranque: la primera ejecución compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- VRAM estimada, GPU recomendadas, latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/nnunet-resenc-p150` | no disponible | Volúmenes 3D NIfTI, hasta 512 x 512 x 2048 vóxeles | no disponible | cc-by-sa-4.0 | Hugging Face; requiere Tenstorrent p150 |
| `MIC-DKFZ/nnUNet_msd-spleen` | no disponible | Volúmenes 3D NIfTI (TC) | Resultados en su model card | no disponible en la información proporcionada | Hugging Face; ejecución en CPU/GPU con nnU-Net v2 |
| `MIC-DKFZ/nnUNet_spider` | no disponible | Volúmenes 3D NIfTI (RM lumbar) | Resultados en su model card | no disponible en la información proporcionada | Hugging Face; ejecución en CPU/GPU con nnU-Net v2 |
| `MIC-DKFZ/nnUNet_isles2022` | no disponible | Volúmenes 3D NIfTI (ADC + DWI) | Resultados en su model card | no disponible en la información proporcionada | Hugging Face; ejecución en CPU/GPU con nnU-Net v2 |

La comparación relevante es frente a los checkpoints originales de DKFZ, de los que este paquete deriva sin modificar los pesos: la diferencia está en el entorno de ejecución (Tenstorrent p150 con perfiles bf16/HiFi2/HiFi4 frente a CPU o GPU con nnU-Net v2) y en el empaquetado como servidor HTTP.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación: la model card indica explícitamente que no es para uso clínico.
- Licencia CC-BY-SA-4.0: impone atribución y compartir igual; cualquier trabajo derivado debe publicarse bajo la misma licencia, lo que condiciona el uso comercial y la distribución de productos derivados.
- Dependencia de hardware propietario: solo funciona en Tenstorrent p150; no hay ruta documentada para GPU o CPU en este paquete.
- Los pesos no están incluidos en la imagen Docker: se descargan de los repositorios de MIC-DKFZ en tiempo de servicio, por lo que el despliegue requiere acceso a Hugging Face.
- Primera ejecución lenta por compilación de kernels, de varios minutos.
- Sin API compatible con OpenAI: la integración debe adaptarse al esquema de petición y respuesta propio del servidor (`images` en base64, salida con `segmentation` y `voxel_counts`).
- Límites de entrada: como máximo 4 canales, todos en la misma rejilla, espaciado entre 0,05 y 50 mm y hasta 512 x 512 x 2048 vóxeles.
- Inferencia con `fold_all` y sin test-time mirroring: los resultados pueden diferir de configuraciones de nnU-Net con mirroring activado.
- Sesgos y riesgo de alucinación: no aplican en el sentido habitual de modelos generativos, pero la calidad de la segmentación depende de la distribución de los datos de entrenamiento originales de cada checkpoint y de la adherencia de la imagen de entrada al protocolo esperado (por ejemplo, TC en unidades Hounsfield para `msd-spleen`).
- Número de descargas y likes del repositorio: 0 en el momento de la consulta, lo que indica ausencia de validación comunitaria publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1c99/nnunet-resenc-p150
- Checkpoint base `msd-spleen`: https://huggingface.co/MIC-DKFZ/nnUNet_msd-spleen
- Checkpoint base `spider`: https://huggingface.co/MIC-DKFZ/nnUNet_spider
- Checkpoint base `isles2022`: https://huggingface.co/MIC-DKFZ/nnUNet_isles2022
- Paper nnU-Net (Nature Methods 2021): https://doi.org/10.1038/s41592-020-01008-z
- Paper nnU-Net Revisited (MICCAI 2024): https://arxiv.org/abs/2404.09556
- Herramienta de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Muestra de TC incluida en el repositorio: https://huggingface.co/1c99/nnunet-resenc-p150/resolve/main/code/tt_nnunet_resenc/samples/msd_spleen_10_crop.nii.gz
