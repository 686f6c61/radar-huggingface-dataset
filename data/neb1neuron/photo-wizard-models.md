# neb1neuron/photo-wizard-models

## Resumen

`neb1neuron/photo-wizard-models` es un repositorio de modelos ONNX empaquetados para Photo Wizard, una aplicación de restauración fotográfica que se ejecuta íntegramente en el dispositivo (offline). No es un modelo único, sino una colección de pesos de terceros convertidos o copiados para su descarga desde un commit fijado, con verificación de integridad mediante sha256 antes de su uso.

El paquete cubre tres tareas de visión por computador: detección de rostros con YuNet (2023mar), colorización de imágenes en escala de grises con DDColor (variantes tiny y large) e inpainting de arañazos y manchas con LaMa (big-lama). Todos los archivos están en formato ONNX (opset 17 en las exportaciones de DDColor y LaMa), lo que permite ejecutarlos con ONNX Runtime, incluido ONNX Runtime Web con WebGPU en el navegador.

Su relevancia radica en que muestra un patrón de distribución reproducible para aplicaciones de borde: pesos fijados por hash, licencias permisivas (MIT y Apache-2.0) y tamaños manejables (de 135 MB a 490 MB por archivo, 1,1 GB en total), sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (redes neuronales de visión: detector de rostros YuNet; colorización DDColor; inpainting LaMa) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de imagen; entradas de 512 × 512 píxeles en DDColor y LaMa) |
| Tipos de cuantizacion | fp32 y fp16 (archivos ONNX separados por precisión) |
| Idiomas soportados | No disponible (modelos de imagen, sin componente textual) |
| Licencia | `other` en el repositorio; componentes individuales: MIT (YuNet) y Apache-2.0 (DDColor, LaMa) |
| Formato de pesos | ONNX (opset 17 en las exportaciones de DDColor y LaMa) |

Desglose de archivos del repositorio:

| Archivo | Modelo | Precision | Tamano (bytes) |
|---|---|---|---|
| `face_detection_yunet_2023mar.onnx` | YuNet 2023mar | no disponible | 232589 |
| `ddcolor-tiny-fp32.onnx` | DDColor-tiny (paper) | fp32 | 270255132 |
| `ddcolor-tiny-fp16.onnx` | DDColor-tiny (paper) | fp16 | 135444403 |
| `ddcolor-large-fp16.onnx` | DDColor-large (ModelScope) | fp16 | 490180144 |
| `lama-fp32.onnx` | LaMa (big-lama) | fp32 | 208044816 |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de los modelos; únicamente describe el proceso de exportación y empaquetado. YuNet es una copia sin modificar de `opencv/face_detection_yunet` (commit `3cc26e7f1014a5ee5d74a42acee58bafc9d0a310`), procedente de OpenCV Zoo.

Los archivos de DDColor son obras derivadas (Apache-2.0 §4b): los pesos originales de PyTorch se exportaron a ONNX con opset 17 y, en los archivos fp16, se convirtieron a pesos de media precisión manteniendo entradas y salidas en float32. La arquitectura y los pesos no cambian. La entrada es `[1,3,512,512]` en RGB de gris con rango 0..1 y la salida es `[1,2,512,512]` en los canales a/b de Lab. En una imagen sintética de prueba, la salida ONNX fp16 difiere de la salida PyTorch fp32 en una media |Δab| de 0,04 (tiny) y 0,05 (large). El autor advierte que la variante fp16 de DDColor-tiny produce colores incorrectos en ONNX Runtime Web con WebGPU, por lo que la aplicación usa la versión fp32.

`lama-fp32.onnx` es una copia sin modificar de `lama_fp32.onnx` de `Carve/LaMa-ONNX` (Apache-2.0), a su vez una exportación ONNX (opset 17) de big-lama de `advimman/lama` con unidad de Fourier exportable. Entradas: `image` `[1,3,512,512]` RGB 0..1 y `mask` `[1,1,512,512]` con valores 0/1; salida `[1,3,512,512]` RGB 0..255. Sobre una imagen sintética, la salida coincide con la de PyTorch big-lama con una diferencia inferior a 0,001 en el canal L.

## Capacidades

- Detección de rostros en imágenes mediante YuNet (modelo 2023mar de OpenCV Zoo).
- Colorización automática de fotografías en escala de grises con DDColor, en dos escalas de capacidad (tiny y large).
- Inpainting de regiones enmascaradas (arañazos, manchas, objetos) con LaMa a resolución 512 × 512.
- Ejecución local en el dispositivo, sin conexión a red, con verificación de integridad sha256 de cada archivo antes de cargarlo.
- Compatibilidad con ONNX Runtime, incluido ONNX Runtime Web con WebGPU en navegador (con la salvedad de la variante fp16 de DDColor-tiny).
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: son modelos de imagen.

## Casos de uso

- Restauración de fotografías antiguas en una aplicación móvil o de escritorio: el pipeline detecta rostros con YuNet, coloriza la imagen en gris con DDColor y repara arañazos o manchas con LaMa, todo sin enviar datos a un servidor.
- Digitalización de archivo familiar offline: al fijar los pesos por commit y verificar su sha256, el resultado es reproducible y auditable, adecuado para instituciones que no pueden subir imágenes a la nube.
- Aplicación web progresiva de retoque fotográfico: los archivos ONNX se ejecutan con ONNX Runtime Web y WebGPU directamente en el navegador; conviene usar `ddcolor-tiny-fp32.onnx` por el problema de color documentado en fp16.
- Eliminación de objetos no deseados en capturas o fotos de producto: LaMa recibe la imagen RGB y una máscara binaria de 512 × 512 y reconstruye la región enmascarada.
- Preprocesado en pipelines de visión: YuNet como etapa de detección de caras antes de tareas de anonimización, recorte o indexación, con un modelo de apenas 232 KB.
- Prototipado e investigación en colorización e inpainting: las exportaciones ONNX permiten comparar directamente con los pesos PyTorch originales de DDColor y big-lama con diferencias numéricas documentadas (|Δab| ≤ 0,05 y < 0,001 en L).
- Distribución de modelos en entornos con ancho de banda limitado: el repositorio ofrece variantes fp16 (135 MB y 490 MB) frente a fp32 (270 MB y 208 MB) para ajustar el coste de descarga y el consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta métricas de fidelidad de la conversión: diferencia media |Δab| de 0,04 (DDColor-tiny fp16) y 0,05 (DDColor-large fp16) frente a PyTorch fp32 en una imagen sintética, y coincidencia inferior a 0,001 en el canal L para LaMa fp32 frente a big-lama en PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño de archivo, DDColor-tiny fp32 ocupa unos 270 MB de pesos, DDColor-tiny fp16 unos 135 MB, DDColor-large fp16 unos 490 MB y LaMa fp32 unos 208 MB; a ello hay que sumar las activaciones de tensores de 512 × 512.
- GPU recomendadas: no disponibles en la documentación. Al ser modelos pequeños, cualquier GPU con soporte de ONNX Runtime (CUDA, DirectML o WebGPU) es candidata.
- Cabe en GPU de consumo: sí, por tamaño de pesos todos los archivos caben en GPUs de consumo; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML), ONNX Runtime Web con WebGPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Precision disponible | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuNet 2023mar (este repo) | Detección de rostros | no disponible | 232589 bytes | MIT | ONNX en este repo y en `opencv/face_detection_yunet` |
| DDColor-tiny / large (este repo) | Colorización | fp32, fp16 | 135–490 MB | Apache-2.0 | ONNX en este repo; PyTorch en `piddnad/ddcolor_paper_tiny` y `piddnad/ddcolor_modelscope` |
| LaMa big-lama (este repo) | Inpainting | fp32 | 208 MB | Apache-2.0 | ONNX en este repo y en `Carve/LaMa-ONNX`; PyTorch en `advimman/lama` |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de colorización o inpainting.

## Limitaciones y advertencias

- El repositorio no es un modelo único: es un paquete de pesos de terceros con licencias distintas (MIT para YuNet, Apache-2.0 para DDColor y LaMa) y una licencia de repositorio marcada como `other`; hay que revisar cada archivo `LICENSE*` antes de redistribuir.
- `ddcolor-tiny-fp16.onnx` produce colores incorrectos en ONNX Runtime Web con WebGPU según el autor; la aplicación usa la variante fp32.
- DDColor y LaMa operan a resolución fija de 512 × 512; las imágenes de mayor tamaño requieren redimensionado o procesado por parches, con posible pérdida de detalle.
- LaMa está pensado para inpainting de arañazos y manchas; su comportamiento en máscaras grandes o escenas complejas no está documentado.
- Los modelos de colorización pueden generar colores plausibles pero no fieles a la realidad original de la fotografía; no hay garantía de exactitud cromática.
- No hay información sobre sesgos, idiomas ni evaluación cualitativa en conjuntos de datos públicos.
- Los archivos se descargan desde un commit fijado y se verifican por sha256; cualquier cambio de pesos invalida esa verificación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni model card con métricas de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neb1neuron/photo-wizard-models
- YuNet en Hugging Face: https://huggingface.co/opencv/face_detection_yunet
- OpenCV Zoo (YuNet): https://github.com/opencv/opencv_zoo
- DDColor-tiny (paper) en Hugging Face: https://huggingface.co/piddnad/ddcolor_paper_tiny
- DDColor (ModelScope) en Hugging Face: https://huggingface.co/piddnad/ddcolor_modelscope
- Código DDColor: https://github.com/piddnad/DDColor
- LaMa ONNX en Hugging Face: https://huggingface.co/Carve/LaMa-ONNX
- Código LaMa: https://github.com/advimman/lama
