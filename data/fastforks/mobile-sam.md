# fastforks/mobile-sam

## Resumen

MobileSAM es un modelo de segmentación promptable publicado por Zhang et al. (Kyung Hee University) en 2023 y empaquetado aquí por el autor fastforks bajo el identificador `fastforks/mobile-sam`. Sustituye el codificador de imagen ViT-H de Segment Anything (SAM) por un TinyViT-5M destilado del original: una etapa basada en MBConv seguida de atención por ventanas con convoluciones *depthwise*. El codificador de prompts y el decodificador de máscaras son los de SAM, por lo que la interfaz de puntos, cajas y logits de máscara se mantiene idéntica a la de SAM.

El problema que resuelve es el coste computacional de SAM: al reducir el codificador de imagen de ViT-H a aproximadamente 5 millones de parámetros, MobileSAM permite segmentación de alta calidad en hardware muy modesto. Según las mediciones del repositorio sobre una RTX 5060 Ti de 16 GB, el modelo portable en fp16 tarda 9,54 ms por inferencia a 1024x1024 con un pico de 163 MiB asignados, y la variante con kernels propios baja a 4,07 ms.

Este repositorio es solo una model card: no aloja pesos. fastforks descarga los archivos del autor original y los verifica contra un SHA-256 recogido en la card. El tier indicado por el autor es experimental, con dos backends disponibles (`portable` y `kernels`) y soporte de CUDA y PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT-5M (MBConv + atencion por ventanas con convs depthwise) como codificador de imagen; codificador de prompts y decodificador de mascaras de SAM |
| Parametros totales | ~5M en el codificador de imagen; parametros totales del conjunto no disponibles |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen redimensionada a 1024x1024; entrada de imagen H x W >= 1) |
| Tipos de cuantizacion | fp16 y fp32; no se documentan otros esquemas |
| Idiomas soportados | No disponible (tarea de vision) |
| Licencia | Apache-2.0 (codigo: Apache-2.0 AND MIT); pesos Apache-2.0 segun la evidencia recogida; TinyViT bajo su propia licencia |
| Formato de pesos | `mobile_sam.pt` (PyTorch); variantes exportables a ONNX y engine de TensorRT |

## Arquitectura y entrenamiento

El codificador de imagen es un TinyViT-5M compuesto por una etapa inicial de bloques MBConv seguida de bloques de atención por ventanas con convoluciones *depthwise*, que se destila a partir del codificador ViT-H de SAM. El codificador de prompts y el decodificador de máscaras son los de SAM sin modificación, de modo que el modelo acepta los mismos tipos de prompt (punto, caja, texto) y produce `pred_masks` junto con `iou_scores`.

El entrenamiento sigue el esquema de destilación descrito en el README y el artículo original: el codificador de imagen se destila de SAM ViT-H sobre el 1 % de SA-1B (aproximadamente 100.000 imágenes), mientras que el codificador de prompts y el decodificador de máscaras proceden del SAM original, entrenado sobre SA-1B completo (11 millones de imágenes con licencia y 1.100 millones de máscaras generadas automáticamente). El conjunto de datos SA-1B queda bajo su propia licencia de uso en investigación. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo de visión de este tipo.

## Capacidades

- Segmentación promptable: genera máscaras a partir de un punto, una caja o un prompt de texto sobre una imagen.
- Salida con puntuación de calidad: devuelve `pred_masks` e `iou_scores`, lo que permite elegir entre varias máscaras candidatas (la evaluación compara la mejor de 3 frente a la máscara única).
- Segmentación de instancia única por prompt en el protocolo evaluado (un punto interior por instancia no *crowd*).
- Compatible con la interfaz de SAM: codificador de prompts y decodificador sin cambios respecto al original.
- Backends de ejecución `portable` y `kernels`, con exportación a ONNX y a engine de TensorRT (fp16).
- Entrada de imagen de cualquier tamaño H x W >= 1, redimensionada internamente a 1024x1024.
- Soporte de `torch.compile` para acelerar la inferencia.

## Casos de uso

- Anotación semiautomática de datasets: con un punto por objeto se obtienen máscaras con 51,5 % de mIoU en COCO val2017 (mejor de 3 máscaras) usando hardware muy modesto, lo que reduce el tiempo de etiquetado de equipos de investigación.
- Segmentación interactiva en herramientas web: los 9,54 ms por inferencia en portable fp16 permiten respuestas en tiempo real al mover el puntero sobre una imagen en un servidor pequeño.
- Preprocesado en pipelines de visión por computador: extraer máscaras de objetos antes de tareas posteriores (clasificación, medición, conteo) con 163 MiB de pico de memoria asignada.
- Aplicaciones móviles o de borde: al ser un modelo de ~5M de parámetros y aceptar exportación a ONNX y TensorRT, encaja en dispositivos con pocos recursos.
- Segmentación en lotes dentro de servicios orientados a GPU: con los kernels propios se alcanzan 4,07 ms por imagen a 1024x1024, adecuado para procesar grandes volúmenes de imágenes de forma económica.
- Herramientas de análisis de imagen en laboratorio o investigación biomédica: la interfaz de caja y punto permite segmentar estructuras concretas sin entrenamiento adicional, siempre que la calidad de la máscara sea aceptable para el caso de uso.
- Prototipado de funcionalidades de edición de imagen: eliminación de fondo o selección de objetos a partir de un prompt puntual o de caja, con la ventaja de reutilizar el ecosistema existente de SAM.

## Benchmarks y rendimiento

### Precisión sobre COCO val2017

Un punto interior por instancia *ground truth* (el punto interior más alejado del borde). Se evalúa todo registro cada 100 imágenes de validación en orden de nombre de archivo en el protocolo principal, y cada 10 en la fila adicional.

| Variante | Conjunto | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels | Portable + torch.compile | Nota |
|---|---|---|---|---|---|---|---|---|
| `mobile-sam` | COCO val2017, cada 10 imagenes, mIoU mejor de 3 / mascara unica (%) | 51,53 / 49,90 | 51,48 / 49,91 | 51,53 / 49,91 | 51,51 / 49,90 | 51,52 / 49,91 | no disponible | - |
| `mobile-sam` | COCO val2017, punto unico, mejor de 3 / mascara unica mIoU (%) | no disponible | no disponible | 59,13 / 51,47 | no disponible | 59,13 / 51,47 | no disponible | - |

Paridad con el código original: en CPU y fp32 la diferencia máxima absoluta frente a las salidas de referencia del commit fijado es <= 0,0013.

### Velocidad y memoria (segmentacion sintetica, 1024x1024, RTX 5060 Ti 16 GB)

| Variante | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleracion vs original | Aceleracion vs portable | Pico memoria original (MiB, asignada / reservada) | Pico memoria portable (MiB) | Pico memoria kernels (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| `mobile-sam` | 30,3 | 23,5 | 9,54 | 4,07 | 5,8x | 2,3x | 207 / 286 | 163 / 210 | 167 / 272 |

### Arranque y primera llamada

| Variante | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `mobile-sam` | 0,21 | 0,72 | 0,91 | 1,01 | 0,38 | 0,08 |

### torch.compile y TensorRT

| Variante | Entrada | Portable | torch.compile | TensorRT (fp16 salvo indicacion) | Kernels | Preparacion: compile (primera llamada en frio) | Construccion ONNX + engine | Pico MiB (asignada / reservada): portable | compile | kernels | TensorRT (engine + torch) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `mobile-sam` | 1024x1024 | 9,54 ms | 6,22 ms | 4,99 ms (solo codificador de imagen) | 4,07 ms | 25,5 s | 60,9 s | 163 / 210 | 203 / 232 | 167 / 272 | 219 / 252 |

## Requisitos de hardware

- VRAM estimada: 163 MiB asignados y 210 MiB reservados de pico en el backend `portable` a 1024x1024 en fp16; 167 / 272 MiB con los kernels. Cabe sobradamente en cualquier GPU de consumo.
- GPU recomendadas: el repositorio solo documenta medidas sobre NVIDIA GeForce RTX 5060 Ti de 16 GB (sm_120); no hay datos publicados para A100, H100 u otras GPU. Por el tamaño del modelo, cualquier GPU CUDA moderna debería ser suficiente.
- Entrada más grande probada: 1080x1920 con 0,2 GiB de pico asignada y 0,2 GiB reservada en portable fp16.
- Cabe en GPU de consumo: sí, con amplio margen; las cifras de memoria son de cientos de MiB, no de GiB.
- Opciones de despliegue: PyTorch (backend `portable`), kernels propios de fastforks, `torch.compile`, exportación a ONNX y a engine de TensorRT (fp16). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentación.
- Latencia y throughput: 30,3 ms en original fp32, 9,54 ms en portable, 4,07 ms con kernels, 6,22 ms con `torch.compile` y 4,99 ms con TensorRT para el codificador de imagen; carga de 0,72-0,91 s y primera llamada de 0,08-0,38 s según backend. El throughput no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros (codificador de imagen) | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileSAM (fastforks/mobile-sam) | ~5M (TinyViT-5M) | 1024x1024 interno, imagen H x W >= 1 | 51,53 / 49,91 mIoU en COCO val2017 (mejor de 3 / mascara unica); 4,07 ms y 163 MiB en portable fp16 | Apache-2.0 (codigo Apache-2.0 AND MIT; TinyViT con licencia propia) | Model card sin pesos; pesos descargados del repositorio del autor original |
| SAM original (ViT-H) | ~636M en ViT-H (dato no documentado en la informacion proporcionada) | No disponible | No disponible | Licencia de investigacion de SA-1B segun la informacion disponible | No disponible |
| Otras alternativas (SAM ViT-B/L, FastSAM, etc.) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: la card apunta a los archivos del autor original (`mobile_sam.pt` en el commit f706ad9c4eb7) y a un SHA-256 que se verifica en tiempo de descarga. Si el enlace del autor deja de estar disponible, el modelo no se puede obtener desde este repositorio.
- Tier experimental: el propio autor de la card lo etiqueta como "experimental", con dos backends (`portable` y `kernels`) en desarrollo activo; las fechas de medicion (noviembre y diciembre de 2026) tienen apenas semanas de diferencia.
- Licencia de naturaleza mixta: el codigo se declara Apache-2.0 AND MIT, el paquete original se describe como "research-use package" y TinyViT tiene su propia licencia (LICENSE-TinyViT). Antes de usage comercial conviene revisar las tres.
- Dataset SA-1B bajo licencia de investigacion: aunque los pesos se declaren Apache-2.0 y se indique que el uso comercial esta permitido, el conjunto de datos sobre el que se entrenaron el codificador de prompts y el decodificador tiene su propia licencia.
- Riesgo de alucinacion de mascaras: el modelo puede devolver una mascara con alta puntuacion iou para un prompt que no corresponde a un objeto real; la puntuacion `iou_scores` no es una garantia de correccion.
- Limitacion de calidad en segmentacion: mIoU de ~51,5 % en COCO val2017 con una sola mascara (49,91 %) y de ~59,1 % con punto unico en el protocolo alternativo; para tareas que requieran delimitado preciso, puede quedarse corto frente a SAM ViT-H.
- Sin datos de idiomas ni de prompt de texto: aunque se menciona el soporte de prompt de texto, no hay informacion sobre su calidad ni sobre sesgos, idiomas o dominios de aplicacion.
- Cifras de rendimiento medidas unicamente en NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130 y versiones concretas de fastforks; no hay datos de latencia en otras GPU ni de throughput.
- El repositorio lleva 51 descargas y 0 likes, sin comunidad consolidada; no hay garantia de mantenimiento a largo plazo.
- No se han documentado sesgos conocidos en la informacion disponible.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/mobile-sam
- Repositorio de codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Repositorio original de MobileSAM: https://github.com/ChaoningZhang/MobileSAM (commit f706ad9c4eb7)
- Pesos originales: https://github.com/ChaoningZhang/MobileSAM/raw/f706ad9c4eb7f219c00d9050e46328518ffb65d2/weights/mobile_sam.pt
- `card.toml` con los hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/mobile_sam/card.toml
- Licencia del repositorio original: https://github.com/ChaoningZhang/MobileSAM/blob/f706ad9c4eb7f219c00d9050e46328518ffb65d2/LICENSE
- Licencia MIT desde un coautor: https://huggingface.co/dhkim2810/MobileSAM/blob/4e2e5245fe9dc63096d575d36e70eb39b03b3aba/README.md
- Licencia de TinyViT (repositorio microsoft/Cream): https://github.com/microsoft/Cream/blob/4a13c4091e78f9abd2160e7e01c02e48c1cf8fb9/LICENSE
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
