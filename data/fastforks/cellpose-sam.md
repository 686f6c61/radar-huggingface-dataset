# fastforks/cellpose-sam

## Resumen

Cellpose-SAM es un modelo de segmentación de instancias de células y núcleos en imágenes de microscopía 2D (fluorescencia, campo claro, contraste de fases, tejidos y bacterias). Lo desarrollan Pachitariu, Rariden y Stringer (MouseLand / HHMI Janelia, 2025) y esta ficha corresponde al paquete de distribución `fastforks/cellpose-sam`, que no aloja pesos propios sino que descarga los checkpoints originales de `mouseland/cellpose-sam` y los verifica con SHA-256.

El modelo emplea un codificador SAM ViT-L con parche de tamaño 8 que, sobre teselas de 256x256, predice flujos por píxel hacia el centro de cada célula junto con una probabilidad de célula; el agrupamiento siguiendo esos flujos produce las instancias finales. La principal novedad es que funciona como modelo generalista sin necesidad de configurar canales ni diámetro de célula, algo que en versiones anteriores de Cellpose requería ajuste manual.

Es relevante para pipelines de análisis de imágenes biomédicas que necesitan detección y máscaras de instancia listas para producción, con salidas en formato boxes, scores, labels y masks, y con backend acelerado (`kernels`) que reduce a la mitad el tiempo de inferencia respecto al backend portable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM ViT-L (parche 8) con cabeza de flujos por píxel y probabilidad de célula; agrupamiento por seguimiento de flujos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de cualquier tamaño H x W >= 32, rellenada a múltiplo de 32 (probado hasta 3000x4000 en fp16) |
| Tipos de cuantizacion | fp32 y fp16 (TensorRT en fp16); no se documentan cuantizaciones de menor precisión |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause (código y pesos); el conjunto de entrenamiento incluye datos no comerciales (LIVECell CC-BY-NC-4.0, TissueNet, Cellpose) |
| Formato de pesos | checkpoint original `cpsam` descargado de `mouseland/cellpose-sam` (no se alojan pesos en el repo); exportación a ONNX + engine TensorRT documentada |

## Arquitectura y entrenamiento

El modelo se basa en un codificador SAM ViT-L inicializado desde SAM (SA-1B) y adaptado a segmentación de células. Opera sobre teselas de 256x256 y predice, por cada píxel, un flujo vectorial hacia el centro de la célula y una probabilidad de pertenencia a célula. A partir de esos flujos se agrupan los píxeles en instancias, devolviendo máscaras a tamaño de entrada, cajas delimitadoras y la probabilidad media de célula como score. No requiere ajustar canales ni diámetro, a diferencia de versiones anteriores de Cellpose.

El conjunto de entrenamiento combina Cellpose (cyto2, nuclei), TissueNet, LIVECell, Omnipose, DeepBacs, YeaZ y el reto de segmentación celular de NeurIPS 2022 (Ma et al., 2024), con aproximadamente 22.000 imágenes. El paquete `fastforks` añade dos backends de ejecución (`portable` y `kernels`) con paridad numérica frente al código original: en CPU float32 la diferencia máxima es <= 0.002; en GPU fp16 se documenta paridad media. TensorRT falla en la exportación por una comparación dependiente de datos (`aten.equal.default`), por lo que no es una vía completa de despliegue.

## Capacidades

- Segmentación de instancias de células y núcleos en imágenes 2D de microscopía (fluorescencia, campo claro, contraste de fases, tejidos, bacterias).
- Detección con salidas `boxes`, `scores`, `labels` y `masks`.
- Generalista sin ajuste de canal ni diámetro de célula.
- Funciona con entradas de tamaño arbitrario H x W >= 32 (múltiplo de 32 tras padding).
- Ejecución en CUDA/PyTorch con backends `portable` y `kernels`.
- Exportación a ONNX y TensorRT parcial (no soporta exportación completa por operación dependiente de datos).
- No dispone de capacidades de texto, tool calling, agentes, visión general ni audio.

## Casos de uso

- Análisis de alto contenido en cribado de fármacos: procesar placas de microscopía y obtener conteos y máscaras por célula sin reentrenar, gracias al carácter generalista del modelo.
- Segmentación de núcleos en imágenes de fluorescencia DAPI: usar el modelo directamente sobre teselas 256x256 y agregar instancias para cuantificar densidad celular.
- Procesamiento de imágenes de tejido de gran tamaño: entradas probadas hasta 3000x4000 en fp16 con 4,1 GiB pico asignado, adecuado para biopsias digitalizadas.
- Segmentación de bacterias en campo claro o contraste de fases: el entrenamiento incluye DeepBacs, adecuado para microbiología con bajo contraste.
- Integración en pipelines de imagen biomédica con salida COCO-like: las salidas `boxes/scores/labels/masks` se evalúan con `pycocotools COCOeval`, facilitando la comparación con otros detectores.
- Despliegue en GPU de consumo: con un modelo de 8 páginas de benchmark en RTX 5060 Ti 16 GB el modelo cabe holgadamente; útil para laboratorios con estaciones individuales.
- Aceleración en producción con backend `kernels`: reduce el tiempo a 1244 ms frente a 2493 ms en 2048x2048, útil para lotes grandes en servidores.

## Benchmarks y rendimiento

| Metrica | Original fp32 | Original fp16 | Portable | Portable fp32 |
|---|---|---|---|---|
| 2018 Data Science Bowl nuclei, AP@0.5 (%) | 85,0 | 85,0 | 85,8 | 85,8 |
| AP@0,75 (%) | 66,8 | 66,8 | 66,8 | 66,8 |
| AP@0,9 (%) | 29,0 | 29,2 | 29,4 | 29,4 |
| AP media 0,5-0,95 (%) | 60,9 | 60,9 | 61,3 | 61,2 |

Rendimiento (detección sintética, RTX 5060 Ti 16 GB, sm_120):

| Entrada | Original fp32 | Portable | Kernels | Aceleración kernels vs portable | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|
| 2048x2048 | – | 2493 ms | 1244 ms | 2,0x | 1029 / 1098 | 940 / 1044 |
| 383x512 | – | 166 ms | 78,3 ms | – | 800 / 854 | 735 / 798 |

Startup y primera llamada: carga 0,31 s en 383x512 (portable y kernels) frente a 2,13 s del original en 2048x2048; primera llamada 0,59 s portable y 0,48 s kernels en 383x512. Con `torch.compile` en 383x512 se obtiene 144 ms frente a 166 ms portable; en 2048x2048, 2319 ms frente a 2493 ms.

## Requisitos de hardware

- VRAM estimada: 1029 MiB asignados y 1098 reservados en 2048x2048 con backend portable; 940/1044 con kernels. En 3000x4000, 4,1 GiB pico asignado y 5,4 GiB reservado (portable fp16).
- GPU recomendadas: RTX 5060 Ti 16 GB (referencia de benchmarks); cualquier GPU CUDA con >= 6-8 GB para teselas 2048x2048 y >= 8 GB para imágenes grandes tipo 3000x4000.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB y presumiblemente en modelos con >= 8 GB; no se documentan pruebas en GPUs de menos VRAM.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`), PyTorch + CUDA, exportación a ONNX y TensorRT parcial (falla la exportación completa por `DataDependentOutputException`).
- Latencia: 1244 ms con kernels en 2048x2048; 78,3 ms en 383x512; primera llamada < 0,6 s tras carga de 0,31 s.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Notas |
|---|---|---|---|---|---|
| Cellpose-SAM (este) | Segmentación de instancias 2D | no disponible (SAM ViT-L) | Cualquier HxW >= 32 | BSD-3-Clause (datos de entrenamiento con componentes no comerciales) | Generalista sin ajuste de canal/diámetro |
| Cellpose (versiones previas) | Segmentación de instancias 2D | no disponible | Requiere parámetros de canal y diámetro | BSD-3-Clause | Requiere configuración por imagen |
| SAM (Segment Anything) | Segmentación promptable general | ViT-L disponible | Imagen + prompts | Apache-2.0 (según versión) | No especializado en células |
| StarDist | Detección de núcleos | no disponible | Imagen 2D | BSD-3-Clause | Específico de núcleos, no generalista |

No se dispone de benchmarks comparativos publicados en la información proporcionada frente a estos modelos.

## Limitaciones y advertencias

- La licencia BSD-3-Clause permite uso comercial del código y los pesos, pero el conjunto de entrenamiento incluye datos no comerciales (LIVECell CC-BY-NC-4.0, TissueNet, Cellpose); es necesario evaluar si afecta al uso previsto.
- El paquete `fastforks` está marcado como tier experimental.
- El repositorio no aloja pesos: requiere descarga de `mouseland/cellpose-sam` y verificación SHA-256.
- TensorRT no es una vía de despliegue completa: la exportación falla en `aten.equal.default` por una operación dependiente de datos.
- No se documentan sesgos, tasas de alucinación ni evaluaciones multilingües (no aplica al ser modelo de visión).
- Rendimiento medido únicamente en RTX 5060 Ti 16 GB; no hay datos para otras arquitecturas.
- La precisión cae notablemente a IoU 0,9 (AP 29,4% en Data Science Bowl), lo que limita aplicaciones que exijan máscaras muy ajustadas.
- No hay información sobre latencia en CPU ni en GPU de gama baja.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/cellpose-sam
- Pesos originales: https://huggingface.co/mouseland/cellpose-sam
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Código original Cellpose (commit 9a86c9a448a3): https://github.com/MouseLand/cellpose
- Licencia Cellpose: https://github.com/MouseLand/cellpose/blob/a54cb48849b7e225a81e8e43dcb042d42427f543/LICENSE
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Configuración del modelo: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/cellpose_sam/card.toml
