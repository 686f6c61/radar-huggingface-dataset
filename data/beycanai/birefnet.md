# beycanai/BiRefNet

## Resumen

BiRefNet es una familia de modelos de segmentación de imagen de alta resolución especializados en eliminación de fondo (background removal) y matting (extracción de canal alfa con bordes suaves). Este repositorio, `beycanai/BiRefNet`, es un empaquetado de conveniencia que reúne en archivos `.safetensors` individuales hasta 16 checkpoints de distintas variantes del modelo original de Peng Zheng (`ZhengPeng7/BiRefNet`) más una variante de la comunidad (`egeorcun/lucida`), todos con backbone Swin Transformer de visión.

El propósito del repositorio es operativo: ofrece un archivo por modelo, con nombres normalizados, para que el nodo BiRefNet Remove Background de la extensión ComfyUI-BCNodes descargue automáticamente la variante elegida en `ComfyUI/models/background_removal/`. Los checkpoints son copias sin modificar de sus fuentes originales (salvo las versiones `_fp16`, que son el mismo modelo convertido a precisión media), por lo que la ficha técnica se centra en la arquitectura BiRefNet y no en un entrenamiento propio del empaquetador.

Es relevante ahora porque cubre un abanico de resoluciones (512, 1024 y 2048 px), propósitos (general, retrato, matting, 2K) y tamaños (desde 0,09 GB en fp16 de la variante `lite`), lo que permite elegir un compromiso concreto entre calidad de borde, resolución de entrada y consumo de VRAM en un flujo de imagen generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de segmentación binaria con backbone Swin Transformer (`swin_v1_l` o `swin_v1_t` según variante) y decodificador multi-capa con atención y supervisión multi-escala |
| Parametros totales | No publicado por variante; el tamaño de archivo es el indicador disponible: `swin_v1_l` ≈ 0,44 GB fp16 (0,88-0,89 GB fp32), `swin_v1_t` (`lite`) ≈ 0,09 GB fp16 (0,18 GB fp32) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión); resolución de entrada máxima según variante: 512, 1024 o 2048 px |
| Tipos de cuantizacion | fp32 (archivos base) y fp16 (archivos `_fp16`); no se ofrecen GGUF ni cuantizaciones enteras |
| Idiomas soportados | No aplica (sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | `.safetensors` (un archivo por checkpoint, `diffusion-single-file`) |

## Arquitectura y entrenamiento

BiRefNet (Bilateral Reference for High-Resolution Dichotomous Image Segmentation) es una red de segmentación de primer plano sobre un backbone Swin Transformer. Los checkpoints `general`, `512x512`, `HR`, `portrait`, `matting`, `HR-matting`, `dynamic` y `Lucida` usan el backbone grande `swin_v1_l`; las variantes `lite` y `lite-2K` usan `swin_v1_t`, con aproximadamente una quinta parte de los parámetros. El modelo produce un mapa de recorte de primer plano, y las variantes `matting` y `portrait` están orientadas a alfa suave y detalle fino de borde, orientado a cabello y siluetas humanas.

El diseño incorpora referencias bilaterales (imagen y gradiente) y supervisión multi-escala para recuperar bordes finos a alta resolución; ahí está la diferencia frente a U²-Net u otras redes de recorte clásicas. No hay entrenamiento propio del repositorio `beycanai/BiRefNet`: cada archivo es una copia renombrada del `model.safetensors` del checkpoint original (`ZhengPeng7/BiRefNet*` y `egeorcun/lucida`). Los detalles de数据集 de entrenamiento, horas de cómputo y esquema de ajuste de los modelos originales no están disponibles en la información proporcionada.

## Capacidades

- Segmentación de primer plano (dichotomous image segmentation) para fotografías, ilustraciones y renders.
- Generación de máscara alfa suave en las variantes `matting`, `HR-matting` y `Lucida`, apta para composición posterior.
- Eliminación de fondo de alta resolución: entrada de hasta 2048 px en `HR`, `HR-matting` y `lite-2K`.
- Recorte especializado de retrato en `BiRefNet-portrait` (cabello, bordes de personas).
- Variante `dynamic` pensada para selección dinámica de tamaño de entrada.
- Variante `lite` (`swin_v1_t`) para despliegue en VRAM reducida y procesamiento rápido.
- Integración directa en ComfyUI mediante el nodo BiRefNet Remove Background de ComfyUI-BCNodes.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio.

## Casos de uso

- Eliminación de fondo por lotes en catálogos de producto: `BiRefNet-general` a 1024 px produce un recorte consistente por imagen, y una GPU consumer procesa lotes grandes sin reentrenar nada.
- Auto-recolocación de personajes en generación con Stable Diffusion: el nodo de ComfyUI toma el render, genera la máscara y devuelve un PNG con alfa listo para componer sobre un nuevo fondo.
- Composición de retratos para avatares y firmas: `BiRefNet-portrait` preserva bordes de cabello y hombros en lugar de un corte duro.
- Recorte de alta resolución en prensa y diseño: `BiRefNet_512x512` para borradores rápidos y `BiRefNet-HR` a 2048 px para la versión final, manteniendo el mismo pipeline.
- Matting para vídeo preprocesado extremo a extremo: `BiRefNet-matting` o `BiRefNet-HR-matting` generan alfa por fotograma, luego se compone con la secuencia original en postproducción.
- Procesado en equipos modestos: `BiRefNet_lite_fp16` (0,09 GB) permite ejecutar el modelo en cualquier GPU con 2 GB de VRAM y obtener una máscara usable aunque con bordes menos finos.
- Integración en flujos de diseño generativo que necesitan separar objeto y fondo antes de aplicar inpainting o transferencia de estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas (DIS, HRSOD, F-measure, mIoU, latencia) para las variantes empaquetadas; para cifras del modelo original habría que consultedar el artículo y el repositorio de Peng Zheng.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - `swin_v1_l` fp16 a 1024 px: aproximadamente 1-2 GB de VRAM (pesos 0,44 GB más activaciones).
  - `swin_v1_l` fp16 a 2048 px (`HR`, `HR-matting`): orientativamente 3-6 GB de VRAM, dominado por las activaciones de la entrada.
  - `swin_v1_t` fp16 (`lite`, `lite-2K`): menos de 1 GB de VRAM a 1024 px; ubícuo en GPU integrada o tarjetas de 2 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para `HR` a 2048 px; RTX 4090, A100 o H100 para procesamiento por lotes o comprobar paralelismo. Las variantes `lite` corren en cualquier RTX o incluso en Apple Silicon.
- Cabe en GPU consumer: sí, todas las variantes. `BiRefNet_lite_fp16` cabe en tarjetas de 2 GB; las de backbone grande caben en 8 GB sin problemas a 1024 px.
- Opciones de despliegue: ComfyUI con ComfyUI-BCNodes (flujo previsto por el repositorio), carga directa con `safetensors` y PyTorch, y exportación a ONNX para servir por la API de ComfyUI en producción. No hay soporte directo de vLLM ni llama.cpp (no son modelos de texto).
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica el tiempo de inferencia escala con la resolución de entrada y con el backbone (`lite` es notablemente más rápido que `swin_v1_l`).

## Comparativa con modelos similares

| Modelo | Backbone / familia | Resolución de entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BiRefNet (este repo) | Swin `swin_v1_l` / `swin_v1_t` | 512, 1024, 2048 px | MIT | Hugging Face, ComfyUI | Familia completa: general, retrato, matting, HR, dynamic, lite |
| U²-Net / IS-Net (DIS) | CNN encoder-decoder | Hasta 1024 px | MIT | Hugging Face, RemBG | Pionero del DIS, menor detalle en bordes finos, sin variante 2K |
| MODNet | CNN (matting ligero) | 512-1024 px | Apache 2.0 | Hugging Face | Diseñado solo para retrato, sin segmentación general |
| RMBG-2.0 (BRIA) | BiRefNet derivado | 1024 px | Educación / comercial restringida | Hugging Face | Buena calidad general, pero licencia con restricciones comerciales |

Las métricas comparativas no son concluyentes sin datos publicados en este repositorio; la ventaja objetiva de esta colección es la combinación de licencia MIT en todas las variantes y la disponibilidad en un solo repositorio y un solo formato (`.safetensors`).

## Limitaciones y advertencias

- Los archivos no están reentrenados ni refinados por el empaquetador: cualquier sesgo, error o artefacto de borde se hereda del checkpoint original (`ZhengPeng7/BiRefNet*` o `egeorcun/lucida`).
- Riesgo de alucinación de máscara en objetos translúcidos (cristal, humo, agua) o con fondos del mismo color que el sujeto; es un riesgo intrínseco a la segmentación binaria.
- El modelo devuelve máscara, no imagen final: el recorte RGB debe hacerse después. Las variantes `matting` alivian el borde, pero no sustituyen un pipeline de composición real.
- La resolución de entrada está limitada por variante: usar un checkpoint de 1024 px sobre una imagen de 4K implica reescalado y pérdida de detalle. Para 2K hay que elegir `HR` o `lite-2K`.
- Licencia MIT en los checkpoints no cubre las imágenes de entrada ni el uso de datos de entrenamiento (no disponibles); conviene verificar términos de terceros antes de uso comercial masivo.
- No hay información sobre dominios de entrenamiento; el rendimiento en imágenes médicas, satélite o microscopía no está garantizado.
- El repo pesa 6,8 GB por incluir duplicados fp32 y fp16; descargar solo el archivo necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/BiRefNet
- Extensión de ComfyUI: https://github.com/0xBeycan/ComfyUI-BCNodes
- Modelo original de referencia: https://huggingface.co/ZhengPeng7/BiRefNet
- Código de BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Variante Lucida: https://huggingface.co/egeorcun/lucida
- Comunidad (Discord): https://discord.com/invite/9NN4MPxacZ
