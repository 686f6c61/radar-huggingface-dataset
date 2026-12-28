# fastforks/birefnet

## Resumen

BiRefNet (bilateral reference network) es una red de segmentación dicotómica de imágenes de alta resolución y eliminación de fondo, propuesta por Zheng et al. en CAAI AIR 2024. El repositorio `fastforks/birefnet` no aloja pesos propios: es una model card que referencia los pesos originales de los autores (ZhengPeng7) y de BRIA (RMBG-2.0), verificándolos mediante SHA-256 y ofreciendo dos backends de ejecución (`portable` y `kernels`) sobre CUDA y PyTorch.

La arquitectura combina un encoder Swin Transformer v1 a resolución completa y media resolución con un decoder que incorpora bloques ASPP deformables, parches de imagen como referencia y atención de gradiente, produciendo una única máscara de primer plano por imagen. Las variantes `matting`, `hr-matting` (hasta 2048 x 2048) y `portrait` están entrenadas para alpha mattes suaves, mientras que `birefnet` y `lite` se orientan a segmentación dicotómica y eliminación de fondo.

Su relevancia actual reside en que unifica segmentación de objetos salientes, matting de alta resolución y eliminación de fondo en un único modelo con licencias permisivas (MIT en cinco de las seis variantes) y un rendimiento medido en GPU de consumo: en 1080x1920, `birefnet-lite` procesa una imagen en 20,3 ms con el backend `kernels` y 417 MiB de memoria pico asignada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer v1 (encoder a resolución completa y media) + decoder con ASPP deformable, parches de referencia y atención de gradiente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de cualquier H x W >= 32, con padding a múltiplo de 32 |
| Tipos de cuantizacion | no disponible (se reportan ejecuciones en fp16) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | Mixta: MIT para `birefnet`, `birefnet-hr-matting`, `birefnet-lite`, `birefnet-matting` y `birefnet-portrait`; CC-BY-NC-4.0 para `rmbg-2.0` |
| Formato de pesos | safetensors (pesos alojados en los repositorios de los autores, no en este repo) |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación de dos ramas (bilateral) construida sobre un encoder Swin Transformer v1 que opera simultáneamente a resolución completa y media resolución. El decoder integra bloques ASPP deformables, utiliza parches de la propia imagen como referencia y emplea atención de gradiente para refinar los bordes. La salida es una máscara alpha `[H, W]` en el rango [0, 1] a la resolución de entrada, donde 1 corresponde a primer plano. Las variantes con sufijo `matting` incorporan además una trimapa opcional (fondo / desconocido / primer plano) para matting guiado.

Los datos de entrenamiento citados en la model card incluyen DIS5K (segmentación dicotómica), DUTS (detección de objetos salientes), HRSOD y UHRSD (objetos salientes de alta y ultra-alta resolución), HRS10K y P3M-10k (matting de retratos con preservación de privacidad). Algunos de estos conjuntos tienen términos de uso solo para investigación, aunque la licencia de los pesos (MIT) es la que determina la bandera de uso comercial. No se especifica el número total de tokens ni de imágenes de entrenamiento, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de segmentación).

## Capacidades

- Segmentación dicotómica de imágenes: genera una máscara de primer plano por imagen a la resolución de entrada.
- Eliminación de fondo: la máscara alpha permite separar primer plano y fondo con bordes suaves.
- Matting de alta resolución: la variante `birefnet-hr-matting` está entrenada para alpha mattes suaves hasta 2048 x 2048.
- Matting de retratos: la variante `birefnet-portrait` está especializada en retratos humanos.
- Matting guiado por trimapa: las variantes de matting aceptan una trimapa (fondo / desconocido / primer plano) como entrada adicional.
- Procesamiento de imágenes de gran tamaño: soporta entradas de cualquier H x W >= 32 con padding a múltiplo de 32; se han probado imágenes de 3000x4000.
- Ejecución acelerada: dos backends (`portable` y `kernels`) con kernels CUDA propios que reducen latencia y memoria frente a la implementación original.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo puramente visual.

## Casos de uso

- Eliminación de fondo en e-commerce: el modelo genera una máscara alpha limpia para fotos de producto, permitiendo sustituir fondos de forma automatizada en catálogos con miles de imágenes; `birefnet-lite` procesa 1080x1920 en 20,3 ms con 417 MiB de memoria pico, lo que lo hace viable en lotes grandes sobre una sola GPU de consumo.
- Matting de retratos para estudios fotográficos: `birefnet-portrait` produce alpha mattes suaves en imágenes de hasta 3000x4000 (1,1 GiB de memoria pico asignada en fp16), adecuado para composición fotográfica y edición profesional.
- Segmentación de objetos salientes en pipelines de visión por computador: `birefnet` actúa como etapa de preprocesado para recortar regiones de interés antes de clasificación, detección o reconocimiento, con máscaras binarias de alta calidad en bordes.
- Recorte de alta resolución para impresión y diseño gráfico: `birefnet-hr-matting` está entrenado para mattes suaves hasta 2048 x 2048 y se ha probado a 3000x4000 (2,6 GiB pico asignado), cubriendo flujos de trabajo donde el detalle del borde es crítico.
- Procesamiento en tiempo real en GPU de consumo: con el backend `kernels`, `birefnet-lite` alcanza 20,3 ms por imagen 1080x1920, permitiendo integración en aplicaciones interactivas de edición de vídeo o captura de cámara en equipos con RTX 5060 Ti de 16 GB.
- Segmentación en servidores sin GPU dedicada de gama alta: el backend `portable` reduce el pico de memoria de `birefnet` de 1666 MiB (original) a 1035 MiB asignados en 1080x1920, facilitando el despliegue en instancias con VRAM limitada.
- Automatización de flujos de diseño y publicidad: la combinación de variantes MIT (`birefnet`, `matting`, `hr-matting`, `portrait`, `lite`) permite construir un servicio multi-variante que selecciona el checkpoint según el tipo de imagen y el uso comercial previsto.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks académicos (mIoU, F-measure, S-measure, etc.) sobre DIS5K, DUTS u otros conjuntos. Sí proporciona mediciones de latencia y memoria en una imagen sintética de 1080x1920 sobre una RTX 5060 Ti de 16 GB en fp16:

| Modelo | Tiempo original (ms) | Tiempo portable (ms) | Tiempo kernels (ms) | Aceleración kernels vs original | Memoria pico asignada original (MiB) | Memoria pico asignada portable (MiB) | Memoria pico asignada kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `birefnet` | 234 | 119 | 47,9 | 4,9x | 1666 | 1035 | 839 |
| `birefnet-hr-matting` | no disponible | 480 | 191 | no disponible | no disponible | 2605 | 1944 |
| `birefnet-lite` | 75,1 | 51,0 | 20,3 | 3,7x | 913 | 618 | 417 |
| `birefnet-matting` | no disponible | 119 | 47,9 | no disponible | no disponible | 1035 | 839 |
| `rmbg-2.0` | 149 | 119 | 48,0 | 3,1x | 1672 | 1035 | 839 |

No se han publicado resultados de benchmarks de calidad de segmentación en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 417 MiB (`birefnet-lite` con backend `kernels`, 1080x1920) y 2605 MiB (`birefnet-hr-matting` con backend `portable`, 1080x1920) de memoria pico asignada; los valores reservados llegan hasta 2818 MiB en el mismo caso.
- Resoluciones grandes: a 3000x4000 en fp16 con backend `portable`, el pico asignado es de 1,7 GiB para `birefnet`, 2,6 GiB para `birefnet-hr-matting`, 0,9 GiB para `birefnet-lite`, 1,1 GiB para `birefnet-matting` y `birefnet-portrait`, y 1,7 GiB para `rmbg-2.0`.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM para las variantes lite y matting a resoluciones estándar; para `birefnet-hr-matting` a resoluciones muy altas conviene disponer de 8 GB o más. Los datos de rendimiento se midieron en una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: sí, en todas las variantes a 1080x1920, incluidas GPUs de gama media con 4-6 GB de VRAM.
- Opciones de despliegue: el repositorio está diseñado para el runtime `fastforks` con backends `portable` y `kernels` sobre CUDA y PyTorch; el código original de los autores está en el repositorio de ZhengPeng7 en GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput: en 1080x1920 con backend `kernels`, 47,9 ms para `birefnet`, 191 ms para `birefnet-hr-matting`, 20,3 ms para `birefnet-lite`, 47,9 ms para `birefnet-matting` y 48,0 ms para `rmbg-2.0`. El throughput no se reporta explícitamente, pero se deduce de estos tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Resolución de entrada | Licencia | Uso comercial | Disponibilidad |
|---|---|---|---|---|---|
| `birefnet` (esta ficha) | no disponible | H x W >= 32, probado hasta 3000x4000 | MIT | Sí | Pesos en ZhengPeng7/BiRefNet; runtime fastforks |
| `birefnet-hr-matting` (esta ficha) | no disponible | Hasta 2048x2048 de entrenamiento; probado a 3000x4000 | MIT | Sí | Pesos en ZhengPeng7/BiRefNet_HR-matting |
| `birefnet-lite` (esta ficha) | no disponible | H x W >= 32, probado hasta 3000x4000 | MIT | Sí | Pesos en ZhengPeng7/BiRefNet_lite |
| `rmbg-2.0` (BRIA, misma arquitectura) | no disponible | H x W >= 32, probado hasta 3000x4000 | CC-BY-NC-4.0 | No | Pesos en briaai/RMBG-2.0, con acceso restringido |

La comparativa se limita a las variantes de la propia familia BiRefNet, ya que la información proporcionada no incluye otros modelos de segmentación o matting comparables. La diferencia clave entre variantes es la licencia: `rmbg-2.0` es CC-BY-NC-4.0 y no permite uso comercial, mientras que las cinco variantes de ZhengPeng7 son MIT.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con conjuntos como P3M-10k (retratos) y DUTS, el rendimiento puede variar según el dominio de la imagen.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la máscara generada puede incluir regiones incorrectas en imágenes con fondos complejos o baja separación figura-fondo; no se reportan métricas de error.
- Limitaciones de contexto o idioma: el modelo no procesa texto; la entrada es una imagen RGB (y opcionalmente una trimapa en las variantes de matting). Las entradas deben tener H x W >= 32 y se rellenan a múltiplos de 32.
- Restricciones de licencia: `rmbg-2.0` es CC-BY-NC-4.0 y no admite uso comercial; las demás variantes son MIT. Algunos conjuntos de entrenamiento (DIS5K, DUTS, HRSOD, UHRSD, HRS10K, P3M-10k) tienen términos solo para investigación, aunque la model card indica que la licencia de los pesos es la que determina la bandera comercial.
- Caveats para producción: este repositorio no aloja pesos; el runtime `fastforks` los descarga de los repositorios de los autores y los verifica por SHA-256, por lo que la disponibilidad depende de esos repositorios externos. El tier del modelo es "experimental" según la model card. No se documentan cuantizaciones más allá de fp16.
- La variante `birefnet-hr-matting` no tiene tiempos de ejecución originales ni memoria original reportados, solo los del backend `portable` y `kernels`.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/fastforks/birefnet
- Pesos originales `birefnet`: https://huggingface.co/ZhengPeng7/BiRefNet
- Pesos `birefnet-matting`: https://huggingface.co/ZhengPeng7/BiRefNet-matting
- Pesos `birefnet-portrait`: https://huggingface.co/ZhengPeng7/BiRefNet-portrait
- Pesos `birefnet-hr-matting`: https://huggingface.co/ZhengPeng7/BiRefNet_HR-matting
- Pesos `birefnet-lite`: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Pesos RMBG-2.0 (BRIA): https://huggingface.co/briaai/RMBG-2.0
- Código original de BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Código del runtime fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Fichero de definición de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matting/models/birefnet/card.toml
- Licencia del código original: https://github.com/ZhengPeng7/BiRefNet/blob/f7079632d681ecf12161fcea8905682934e59e51/LICENSE
