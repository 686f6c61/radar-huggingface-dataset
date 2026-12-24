# LeoTheGood/lview-subject-models

## Resumen

`LeoTheGood/lview-subject-models` es un repositorio de modelos ONNX diseñados para ejecutarse directamente en el navegador mediante `onnxruntime-web`, con soporte para WebGPU y WebAssembly. El paquete agrupa ocho familias de modelos de visión por computador orientadas al procesamiento de imágenes en cliente: segmentación del sujeto principal (BiRefNet lite, BiRefNet lite 2K e ISNet), segmentación interactiva por clic (SlimSAM en dos fases), inpainting (LaMa), estimación de profundidad (Depth Anything V2 Small) y superresolución x4 (Real-ESRGAN).

Lo relevante de este lanzamiento no es un modelo nuevo, sino el empaquetado y la adaptación de pesos existentes para su ejecución en navegador. Varios de los archivos incluyen modificaciones respecto a las exportaciones originales para evitar operadores incompatibles con WebGPU y desbordamientos de memoria en WebAssembly, lo que los hace directamente utilizables en aplicaciones web sin backend. El repositorio ocupa 1,1 GB y publica hashes SHA-256 de cada archivo.

La licencia es mixta: conviven componentes MIT (BiRefNet), Apache-2.0 (ISNet, SlimSAM, LaMa, Depth Anything, Real-ESRGAN) y BSD-3-Clause (Real-ESRGAN).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Varias: BiRefNet (segmentación con decodificación dual), ISNet/DIS (segmentación dicotómica), SlimSAM (variante de SAM), LaMa (inpainting), Depth Anything V2 Small (estimación de profundidad), Real-ESRGAN (superresolución) |
| Parámetros totales | No disponible (se publican tamaños de archivo, no recuentos de parámetros) |
| Parámetros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No aplica (modelos de visión; tamaño de entrada por archivo: 1024×1024, 1440×2560, etc.) |
| Tipos de cuantización | FP32, FP16; pesos almacenados principalmente en 8 bits en `lama-fill.onnx` y `depth-anything-small.onnx`, y en 16 bits en `real-esrgan-general.onnx` |
| Idiomas soportados | No disponible |
| Licencia | Mixta: MIT, Apache-2.0 y BSD-3-Clause (`mit-apache-2.0-and-bsd-3-clause`) |
| Formato de pesos | ONNX |

Tamaños de archivo por componente:

| Archivo | Modelo | Licencia | Bytes |
|---|---|---|---|
| `birefnet-lite-1024.onnx` | BiRefNet lite | MIT | 199.681.624 |
| `birefnet-lite-2k.onnx` | BiRefNet lite 2K | MIT | 244.874.719 |
| `isnet-1024.onnx` | ISNet (DIS) | Apache-2.0 | 178.648.008 |
| `birefnet-lite-1024-fp16.onnx` | BiRefNet lite FP16 | MIT | 101.153.519 |
| `birefnet-lite-2k-fp16.onnx` | BiRefNet lite 2K FP16 | MIT | 123.751.324 |
| `isnet-1024-fp16.onnx` | ISNet FP16 | Apache-2.0 | 90.648.790 |
| `slimsam-reader.onnx` | SlimSAM (codificador) | Apache-2.0 | 24.870.072 |
| `slimsam-click.onnx` | SlimSAM (decodificador) | Apache-2.0 | 16.592.292 |
| `lama-fill.onnx` | LaMa (big-lama) | Apache-2.0 | 59.225.192 |
| `depth-anything-small.onnx` | Depth Anything V2 Small | Apache-2.0 | 26.918.249 |
| `real-esrgan-general.onnx` | Real-ESRGAN | BSD-3-Clause | 4.882.337 |

## Arquitectura y entrenamiento

Cada componente proviene de un modelo independiente con su propia arquitectura y proceso de entrenamiento. BiRefNet (Zheng Peng et al.) es una red de segmentación de alto rendimiento con módulos de decodificación bilateral y convoluciones deformables; la exportación presente reconstruye esas convoluciones mediante `GridSample` para que funcionen en WebGPU. ISNet implementa segmentación dicotómica dicotómica (DIS) orientada a recorte preciso de objetos. SlimSAM es una versión destilada de Segment Anything Model con codificador de imagen y decodificador de máscaras separados en dos archivos. LaMa utiliza una red generativa basada en inpainting para rellenar huecos. Depth Anything V2 Small es un estimador monocular de profundidad. Real-ESRGAN (`realesr-general-x4v3`) es una red de superresolución x4 con control ajustable de eliminación de ruido.

La documentación del autor indica que las exportaciones fueron verificadas numéricamente frente a los modelos PyTorch originales: para `birefnet-lite-1024.onnx` la mayor diferencia antes de la sigmoide es 1,2e-4; para `birefnet-lite-2k.onnx` es 7,4e-4 antes de la sigmoide y 2,4e-8 después. Los detalles de datos de entrenamiento, número de tokens/imágenes o uso de técnicas de refuerzo no se documentan en el repositorio, ya que los modelos originales provienen de otros autores.

## Capacidades

- Segmentación del sujeto principal en imágenes (personas, animales, objetos) con matas suaves que respetan pelo y pelaje.
- Segmentación interactiva por punto: SlimSAM identifica el objeto situado en una coordenada concreta de la imagen.
- Inpainting: rellenado de huecos en una imagen a partir del contexto circundante.
- Estimación de profundidad monocular por píxel.
- Superresolución x4 con control del grado de suavizado del grano.
- Ejecución en navegador con WebGPU o WebAssembly mediante `onnxruntime-web`, sin backend servidor.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Herramienta web de eliminación de fondo: BiRefNet lite o ISNet procesan la imagen del usuario directamente en el navegador, devolviendo una máscara de sujeto con bordes suaves sin enviar la imagen a un servidor, lo que protege la privacidad y evita costes de infraestructura.
- Recorte preciso en fotografía de producto: `isnet-1024.onnx` o BiRefNet generan matas limpias para catálogos e-commerce ejecutándose en el cliente; la versión FP16 reduce el peso descargado a menos de 100 MB.
- Segmentación interactiva tipo "clic para seleccionar": SlimSAM, con sus dos archivos (codificador y decodificador), permite al usuario elegir un punto sobre un objeto y obtener la máscara correspondiente en el navegador, útil en editores de imagen web.
- Rellenado de zonas no deseadas: LaMa (`lama-fill.onnx`) rellena huecos o zonas eliminadas en una imagen para herramientas de retoque ligero en cliente, sin necesidad de servidor GPU.
- Estimación de profundidad para efectos 2.5D: Depth Anything V2 Small (`depth-anything-small.onnx`) genera mapas de profundidad para parallax, desenfoque por profundidad o efectos de realidad aumentada en aplicaciones web.
- Mejora de imágenes de baja resolución: Real-ESRGAN x4 como herramienta de upscaling en navegador para miniaturas, capturas o documentos, con 4,8 MB de peso.
- Procesamiento de imágenes de alta resolución: BiRefNet lite 2K (1440×2560) ofrece bordes más finos en fotografías grandes, aunque requiere WebGPU obligatoriamente por límites de memoria de WebAssembly.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se documentan mediciones de velocidad del autor en un escritorio con GTX 1080 Ti e i7-7800X: `birefnet-lite-1024.onnx` tarda aproximadamente 7 s en WebGPU y 12 s en WebAssembly; `birefnet-lite-2k.onnx` tarda entre 12 y 18 s en WebGPU y no puede ejecutarse en WebAssembly por agotamiento de memoria (`std::bad_alloc`).

## Requisitos de hardware

- Ejecución en GPU mediante WebGPU o en CPU mediante WebAssembly; no requiere VRAM dedicada en el sentido de un servidor, sino memoria del navegador.
- `birefnet-lite-2k.onnx` necesita WebGPU obligatoriamente: en WebAssembly falla por memoria (`std::bad_alloc`).
- Las variantes FP16 reducen aproximadamente a la mitad el tamaño descargado y la memoria necesaria.
- Funciona en GPU de consumo con WebGPU (el autor lo probó con GTX 1080 Ti) y en CPU moderna mediante WebAssembly.
- Despliegue: `onnxruntime-web` con backend WebGPU o WebAssembly. No está orientado a vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelos.
- Latencia documentada: 7 s (WebGPU) / 12 s (WebAssembly) para BiRefNet lite 1024; 12-18 s (WebGPU) para BiRefNet lite 2K. El resto de componentes no incluye mediciones en la documentación disponible.

## Comparativa con modelos similares

| Componente | Alternativa típica | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet lite | REMBG (U2Net, ISNet) | 1024×1024 | MIT vs. modelos subyacentes | BiRefNet lite requiere exportación específica; rembg es más directo en servidor |
| ISNet | U2Net | 1024×1024 | Apache-2.0 | ISNet proviene de rembg, ya listo para ONNX |
| SlimSAM | SAM / MobileSAM | No aplica | Apache-2.0 | SlimSAM está adaptado a navegador en dos archivos; SAM original es demasiado grande para WebGPU en muchos equipos |
| LaMa | PatchMatch / modelos generativos de inpainting | No aplica | Apache-2.0 | LaMa en ONNX es menos común que las versiones PyTorch |
| Depth Anything V2 Small | MiDaS, ZoeDepth | No aplica | Apache-2.0 / MIT | Depth Anything V2 tiene buena disponibilidad en Hugging Face |
| Real-ESRGAN general x4 | ESRGAN, SwinIR | No aplica | BSD-3-Clause | Real-ESRGAN está ampliamente disponible en formato ONNX y PyTorch |

No hay datos de benchmark comparativos publicados en el repositorio para estas alternativas.

## Limitaciones y advertencias

- Los modelos segmentan el sujeto "principal" asumido por el modelo; objetos secundarios o fondos complejos pueden segmentarse de forma imprecisa.
- Riesgo de artefactos en bordes finos (pelo, transparencias) con las versiones ligeras; BiRefNet lite 2K mejora estos bordes pero exige WebGPU.
- LaMa produce rellenos plausibles pero puede generar contenido incoherente en huecos grandes; no es un modelo generativo guiado por texto.
- Depth Anything V2 Small ofrece profundidad relativa, no métrica; no debe usarse para mediciones absolutas.
- `birefnet-lite-2k.onnx` no funciona en WebAssembly por límites de memoria; requiere WebGPU.
- Licencias heterogéneas: conviene revisar el archivo `LICENSE-BiRefNet.txt` y las licencias de cada componente antes de redistribuir; el autor publica el término "other" con denominación `mit-apache-2.0-and-bsd-3-clause`.
- El repositorio incluye pesos "cambiados" respecto a las exportaciones originales en varios archivos (SlimSAM, LaMa, Depth Anything, Real-ESRGAN); se recomienda verificar los hashes SHA-256 publicados antes de usar en producción.
- No hay información sobre idiomas ni sobre sesgos étnicos o de género específicos de los componentes.
- 0 descargas y 0 likes en el momento del registro; el proyecto está recién creado (17 de diciembre de 2026), por lo que la madurez de la comunidad y el soporte son limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LeoTheGood/lview-subject-models
- Licencia BiRefNet: https://huggingface.co/LeoTheGood/lview-subject-models/blob/main/LICENSE-BiRefNet.txt
- BiRefNet (código original): https://github.com/ZhengPeng7/BiRefNet
- BiRefNet lite (pesos): https://huggingface.co/ZhengPeng7/BiRefNet_lite
- BiRefNet lite 2K (pesos): https://huggingface.co/ZhengPeng7/BiRefNet_lite-2K
- Script de exportación BiRefNet: https://huggingface.co/CoderViking/birefnet-lite-onnx
- Issue relevante de ONNX Runtime: https://github.com/microsoft/onnxruntime/issues/21968
- DIS / ISNet (código original): https://github.com/xuebinqin/DIS
- Paper DIS (arXiv:2109.07161): https://arxiv.org/abs/2109.07161
- Paper Depth Anything V2 (arXiv:2406.09414): https://arxiv.org/abs/2406.09414
- Paper SAM (arXiv:2107.10833): https://arxiv.org/abs/2107.10833
