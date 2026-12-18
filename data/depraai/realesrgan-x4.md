# DepraAI/realesrgan-x4

## Resumen

Real-ESRGAN x4plus es una red neuronal de superresolución de imágenes de un solo paso, desarrollada originalmente por Xintao Wang y colaboradores (Tencent ARC Lab) y distribuida en este repositorio por DepraAI como espejo (mirror) sin modificar. El modelo toma una imagen de baja resolución y genera una versión ampliada ×4 con detalle reconstruido mediante una arquitectura RRDBNet (Residual-in-Residual Dense Block Network) entrenada con degradaciones sintéticas realistas.

Este repositorio concreto no es un modelo nuevo ni un fine-tuning: es una copia byte a byte de `RealESRGAN_x4plus.pth` (67.040.989 bytes, SHA256 `4fa0d38905f75ac06eb49a7951b426670021be3018265fd191d2125df9d682f1`) publicada bajo el tag `bekai` y `mirror` para que la aplicación BekAI pueda descargarla. Su relevancia práctica es la de un artefacto de infraestructura: permite reproducir resultados idénticos a los del release oficial v0.1.0 de Real-ESRGAN con verificación de integridad.

Al no tratarse de un modelo de lenguaje, las métricas habituales de esta ficha (parámetros activos, contexto, cuantización, tool calling) no aplican; se documentan en su lugar las especificaciones propias de un modelo de visión para superresolución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (Residual-in-Residual Dense Block Network), red convolucional generativa de un solo paso |
| Parametros totales | no disponible en la información proporcionada (peso de 67.040.989 bytes en FP32, aproximadamente 16,7 M parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; el único artefacto publicado es el checkpoint `.pth` en precisión completa |
| Idiomas soportados | no aplica (entrada/salida de imagen) |
| Licencia | BSD 3-Clause |
| Formato de pesos | PyTorch `.pth` (`RealESRGAN_x4plus.pth`) |
| Factor de escala | ×4 |
| Tamaño del repositorio | 0,1 GB |
| Pipeline de Hugging Face | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo emplea RRDBNet, una arquitectura de superresolución basada en bloques residuales dentro de bloques residuales (RDB, Residual Dense Blocks) con conexiones densas internas y conexiones residuales globales. La entrada se procesa mediante una convolución inicial, una pila de bloques RDB con atención de canal y un módulo de upsample con sub-píxel (PixelShuffle) que produce la salida ×4. Es una red puramente convolucional, sin mecanismos de atención tipo transformer ni componentes generativos adversarios en la inferencia: el generador se entrenó con una pérdida compuesta que incluye pérdida L1, pérdida perceptual y una pérdida adversaria con discriminador U-Net (esquema Real-ESRGAN).

El entrenamiento de Real-ESRGAN se realizó con un pipeline de degradaciones sintéticas de "segundo orden" (blur, ruido, compresión JPEG y reescalado aplicados dos veces) diseñado para que el modelo generalice a imágenes del mundo real degradadas, no solo a pares bicúbicos limpios. No se dispone en la información proporcionada del número exacto de tokens, imágenes, épocas ni de si hubo etapas adicionales de ajuste; esos datos deben consultarse en el paper original de Real-ESRGAN.

## Capacidades

- Superresolución de imágenes ×4 en un solo paso de inferencia, sin iteraciones ni refinamiento posterior.
- Reconstrucción de detalle en imágenes degradadas del mundo real (ruido, desenfoque, artefactos de compresión JPEG).
- Procesamiento de imágenes RGB de tamaño arbitrario (con posible necesidad de tiling en resoluciones muy altas por límites de memoria).
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni modo de pensamiento.
- No es un modelo multimodal de visión-lenguaje: no acepta prompts de texto ni produce descripciones.

## Casos de uso

- Restauración de fotografías antiguas o escaneadas: el modelo amplía ×4 imágenes con baja resolución y artefactos de compresión, recuperando bordes y texturas que un interpolador bicúbico o Lanczos no reconstruye.
- Mejora de miniaturas y assets en pipelines de e-commerce: se integra como paso previo a la publicación de imágenes de producto para evitar pixelado en catálogos con imágenes de origen de baja calidad.
- Reescalado de frames en postproducción de vídeo: aplicando el modelo frame a frame (o con interpolación temporal posterior) se obtienen versiones ×4 de material de archivo SD para proyectos de restauración.
- Preparación de datasets de visión por computador: se usa para aumentar la resolución de imágenes de entrenamiento o para generar pares de baja/alta resolución en tareas de denoising y superresolución.
- Restauración de capturas y material de archivo digital: útil en digitalización de documentos fotográficos donde se necesita mejorar la legibilidad de detalles sin recurrir a modelos generativos que inventen contenido.
- Integración en aplicaciones de escritorio o móvil vía BekAI: el repositorio existe precisamente para que una aplicación cliente descargue un checkpoint verificado por SHA256, lo que simplifica la distribución y la auditoría de integridad.
- Procesado por lotes en servidores: al ser una red convolucional de ~16,7 M de parámetros, puede ejecutarse en GPU de gama media y en CPU con tiempos aceptables para lotes pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio espejo no incluye métricas (PSNR, SSIM, LPIPS ni comparativas con otros modelos); para resultados de referencia debe consultarse el paper y el repositorio oficial de Real-ESRGAN.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un checkpoint FP32 de ~67 MB y una red convolucional de ~16,7 M de parámetros, el consumo depende sobre todo de la resolución de entrada y del uso de tiling. En GPUs consumer de 6-8 GB es habitual procesar imágenes de hasta 512×512 sin tiling y resoluciones mayores con `--tile`.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060, RTX 4090, A100, H100) acelera la inferencia; el modelo es lo bastante pequeño para ejecutarse en GPUs de gama de entrada.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~2-4 GB de VRAM para resoluciones moderadas; en CPU es viable aunque más lento.
- Opciones de despliegue: el repositorio oficial de Real-ESRGAN (inference script con PyTorch), así como integraciones de terceros basadas en ONNX o en el ecosistema de BekAI. No se documentan en esta ficha despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de imagen.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen de la GPU, la resolución de entrada y el uso de tiling.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Licencia | Disponibilidad |
|---|---|---|---|---|
| Real-ESRGAN x4plus (este repo) | Superresolución CNN (RRDBNet) | ×4 | BSD 3-Clause | Checkpoint `.pth` en este mirror y en el release oficial v0.1.0 |
| Real-ESRGAN x2plus | Superresolución CNN (RRDBNet) | ×2 | BSD 3-Clause | Release oficial de Real-ESRGAN |
| Real-ESRGAN General x4v3 | Superresolución CNN (SRVGGNetCompact) | ×4 | BSD 3-Clause | Release oficial de Real-ESRGAN |
| SwinIR | Superresolución basada en transformer | ×2/×3/×4 | Apache 2.0 (según release) | Repositorio oficial de Jingyun Liang |

La comparativa se limita a alternativas de la misma categoría (superresolución de imagen); no se dispone de datos de rendimiento en la información proporcionada para establecer diferencias cuantitativas entre ellas.

## Limitaciones y advertencias

- El modelo puede alucinar detalle: al ser una red generativa entrenada con pérdida adversaria, tiende a inventar texturas plausibles en zonas con poca información, lo que puede producir artefactos no fieles al original.
- No es un modelo de lenguaje: no procesa texto, no tiene ventana de contexto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de LLM.
- La model card está en turco y describe el repositorio como una copia exacta; no se han modificado los pesos, pero tampoco se ofrece documentación técnica adicional ni métricas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; su uso en producción depende de la verificación del SHA256 frente al release oficial.
- Licencia BSD 3-Clause: permite uso comercial y modificación con atribución y sin usar el nombre de los autores para promocionar derivados; conviene revisar el texto completo de la licencia original.
- No se especifican limitaciones de idioma porque no aplica; sí aplica la limitación de que el modelo está entrenado para imágenes naturales y puede comportarse peor en dominios muy específicos (imágenes médicas, satelitales, documentos) sin fine-tuning.
- El tamaño del repositorio (0,1 GB) y el único archivo publicado indican que no se incluyen scripts de inferencia ni configuraciones; el usuario debe aportar el código de ejecución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/realesrgan-x4
- Checkpoint original (release v0.1.0): https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth
- Repositorio oficial de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Paper de Real-ESRGAN: https://arxiv.org/abs/2107.10833
