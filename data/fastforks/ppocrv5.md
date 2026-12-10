# fastforks/ppocrv5

## Resumen

PP-OCRv5 es un sistema de reconocimiento óptico de caracteres (OCR) desarrollado por Baidu dentro de la familia PaddleOCR 3, publicado en 2025. Este repositorio, `fastforks/ppocrv5`, no aloja pesos propios: es una model card que actúa como envoltorio reproducible sobre los pesos originales de PaddlePaddle, verificándolos mediante SHA-256 y ofreciendo una implementación alternativa en PyTorch con soporte CUDA. Resuelve el problema clásico de detección y lectura de texto en imágenes arbitrarias, incluyendo orientaciones no horizontales.

La arquitectura combina un detector de texto basado en DB (Differentiable Binarization) con un reconocedor CTC. Existen dos variantes: `mobile`, pensada para despliegue ligero, y `server`, orientada a mayor precisión. El reconocedor cubre un vocabulario de 18 383 caracteres que abarca chino simplificado y tradicional, inglés, japonés y pinyin. La inferencia replica el pipeline de PaddleX omitiendo el desempaquetado de documentos y el clasificador de orientación de línea.

La relevancia actual del proyecto radica en que desacopla el OCR de PaddleOCR del ecosistema PaddlePaddle, permitiendo ejecutarlo sobre PyTorch y CUDA con kernels optimizados. Según los datos del autor, la variante portable logra aceleraciones de hasta 3,3x frente a la implementación original en fp32, con reducciones notables de memoria pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DB (PP-HGNetV2 + LKPAN en server; PP-LCNetV3 + RSE-FPN en mobile) + reconocedor CTC con cuello SVTR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16; soporte TensorRT (fp16 por defecto) |
| Idiomas soportados | chino simplificado, chino tradicional, inglés, japonés, pinyin (18 383 caracteres) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pdiparams` + `inference.json` (PaddlePaddle); conversión a ONNX y TensorRT disponible |
| Entrada | imagen RGB de cualquier tamaño H x W >= 32, con padding a múltiplo de 32 |
| Salidas | `boxes` [N, 4, 2], `texts` [N], `scores` [N] |
| Backends | `portable`, `kernels` |
| Variantes | `ppocrv5-mobile@1`, `ppocrv5-server@1` |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas secuenciales. Primero, un detector DB localiza las líneas de texto de cualquier orientación como cuádruples de puntos; cada línea se recorta mediante una transformación de perspectiva. Después, un reconocedor CTC lee cada recorte. El detector `server` emplea un backbone PP-HGNetV2 con cuello LKPAN, mientras que el `mobile` usa PP-LCNetV3 con RSE-FPN. Los reconocedores comparten familia de backbone (PP-HGNetV2 o PP-LCNetV3) con un cuello SVTR que alimenta la cabeza CTC sobre el vocabulario de 18 383 caracteres.

La model card indica que el informe técnico de PP-OCRv5 describe el uso de datos públicos, sintéticos y datos propios de Baidu, sin detallar los conjuntos exactos. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo OCR supervisado de este tipo). La innovación destacable de este repositorio es la reimplementación portable en PyTorch con kernels CUDA propios, que reproduce el pipeline de PaddleX sin el desempaquetado de documentos ni el clasificador de orientación de línea.

## Capacidades

- Detección de líneas de texto en cualquier orientación mediante cuádruples de puntos.
- Reconocimiento de texto sobre recortes con perspectiva corregida.
- Cobertura multilingüe: chino simplificado, chino tradicional, inglés, japonés y pinyin (18 383 caracteres).
- Salida estructurada con cajas, textos y puntuaciones de confianza por línea.
- Procesamiento de imágenes de gran tamaño (probado hasta 3000x4000 píxeles).
- Dos variantes con distinto compromiso precisión/recursos (`mobile` y `server`).
- Backends intercambiables: `portable` (PyTorch puro) y `kernels` (kernels CUDA optimizados).
- Exportación a ONNX y TensorRT para despliegue acelerado.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de imagen a texto.

## Casos de uso

- Digitalización de documentos escaneados: el pipeline detecta y lee líneas de texto en imágenes de hasta 3000x4000 píxeles, adecuado para escaneos de alta resolución de facturas, contratos y formularios.
- Extracción de texto en capturas de pantalla y fotografías: el detector DB maneja orientaciones arbitrarias, por lo que funciona con fotos tomadas en ángulo sin necesidad de preprocesado geométrico.
- Procesamiento de documentos multilingües en Asia Oriental: el vocabulario de 18 383 caracteres cubre chino simplificado y tradicional, japonés y pinyin, útil en entornos con documentación mixta.
- OCR en dispositivos con recursos limitados: la variante `mobile` ocupa 289 MiB de memoria pico en 1080x1920 y tarda 153 ms por imagen con el backend portable, lo que permite ejecución en GPUs de gama media.
- Pipelines de ingesta documental a gran escala: la variante `server` procesa 1080x1920 en 231 ms con kernels y 607 MiB de pico, adecuada para servicios de digitalización masiva.
- Integración en aplicaciones de accesibilidad: lectura de texto en imágenes para convertir contenido visual en texto estructurado con coordenadas, útil en lectores de pantalla.
- Análisis de imágenes en entornos de investigación: la licencia Apache-2.0 y la verificación SHA-256 de pesos facilitan la reproducibilidad en experimentos académicos.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad y memoria, no de precisión (no se publican métricas como exactitud de reconocimiento en la información proporcionada).

| Modelo | Entrada | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| `ppocrv5-mobile` | 1080x1920 | 619 | 153 | 156 | 2,7x | 289 / 448 |
| `ppocrv5-server` | 1080x1920 | 762 (fp32) | 279 | 231 | 3,3x | 615 / 752 |

| Modelo | Carga (s) original | Carga portable | Carga kernels | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `ppocrv5-mobile` | 1,51 | 0,27 | 0,41 | 1,82 | 2,82 | 3,00 |
| `ppocrv5-server` | 2,07 | 0,56 | 1,07 | 2,03 | 1,87 | 1,11 |

Memoria pico en imágenes de 3000x4000 (portable, fp16, RTX 5060 Ti 16 GB): `mobile` 1,4 GiB asignados / 2,3 reservados; `server` 7,1 GiB asignados / 9,8 reservados.

## Requisitos de hardware

- VRAM estimada: `mobile` requiere aproximadamente 1,4 GiB asignados para 3000x4000 en fp16; `server` requiere unos 7,1 GiB asignados para la misma resolución.
- GPU recomendadas: RTX 5060 Ti 16 GB es la referencia probada por el autor; para `server` a resoluciones altas se recomienda al menos 12-16 GB de VRAM.
- Cabe en GPU de consumo: sí, ambas variantes caben en GPUs consumer con suficiente VRAM; `mobile` funciona holgadamente en 8 GB.
- Opciones de despliegue: backends `portable` (PyTorch) y `kernels` (CUDA optimizado); exportación a ONNX y TensorRT.
- Latencia: `mobile` 153-156 ms por imagen 1080x1920; `server` 231-279 ms en la misma resolución.
- Throughput: no disponible de forma explícita; puede estimarse en torno a 6,5 imágenes/s para `mobile` y 4,3 imágenes/s para `server` a 1080x1920 en la GPU de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `fastforks/ppocrv5` | Detector DB + CTC | Chino, inglés, japonés, pinyin | Apache-2.0 | PaddlePaddle, ONNX, TensorRT | Envoltorio PyTorch sobre PP-OCRv5 |
| PaddleOCR PP-OCRv5 (original) | Detector DB + CTC | Chino, inglés, japonés, pinyin | Apache-2.0 | PaddlePaddle | Implementación de referencia de Baidu |
| Tesseract OCR | Motor OCR clásico | Amplio (según modelos entrenados) | Apache-2.0 | Propio | No basado en deep learning en su núcleo; menor precisión en orientaciones arbitrarias |
| EasyOCR | Detector CRAFT + reconocedor | Amplio | Apache-2.0 | PyTorch | Alternativa PyTorch nativa; comparable en propósito |

No se dispone de datos de precisión comparativa en la información proporcionada para establecer diferencias cuantitativas de exactitud frente a estas alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card; los pesos se descargan de los repositorios de PaddlePaddle y se verifican por SHA-256.
- No se publican métricas de precisión (exactitud, F1, CER) en la información disponible, lo que impide evaluar la calidad del reconocimiento sin pruebas propias.
- El pipeline omite el desempaquetado de documentos y el clasificador de orientación de línea respecto a PaddleX, lo que puede afectar a documentos con curvatura o rotaciones complejas.
- El vocabulario está limitado a chino, inglés, japonés y pinyin; no cubre otros alfabetos (cirílico, árabe, devanagari, etc.).
- La variante `server` consume 7,1 GiB asignados en imágenes grandes, lo que limita su uso en GPUs de gama baja.
- La primera llamada es más lenta que las sucesivas (hasta 3 s en `mobile` con kernels), relevante en servicios con arranque en frío.
- Riesgo de alucinación: como modelo OCR supervisado, puede producir lecturas incorrectas en texto borroso o de bajo contraste, reflejadas en puntuaciones de confianza bajas que deben filtrarse.
- La model card advierte que es un paquete de uso experimental y que deben revisarse las cadenas de licencia originales antes de otros usos.
- Sesgos: no documentados en la información disponible; al entrenarse con datos de Baidu y públicos, puede tener sesgo hacia dominios y tipografías asiáticas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/ppocrv5
- Repositorio de código: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Pesos originales (detector mobile): https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- Pesos originales (reconocedor mobile): https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_rec
- Pesos originales (detector server): https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det
- Pesos originales (reconocedor server): https://huggingface.co/PaddlePaddle/PP-OCRv5_server_rec
- Código original PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Licencia PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR/blob/dab3fe35379033fdcb2d0e9572fac0b36c9a9ebf/LICENSE
