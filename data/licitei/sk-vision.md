# Licitei/sk-vision

## Resumen

sk-vision es un conjunto de modelos ligeros de OCR y análisis de página desarrollado por Licitei para SignatureKit, una librería de firma y visión documental. No es un modelo de lenguaje: es un par de redes convolucionales (detector de líneas DBNet++ y reconocedor CTC) más un modelo de análisis de página de cuatro cabezas, todo empaquetado en formato `.skvm` propietario y en ONNX INT8. El tamaño total del par OCR es de 3,02 MiB, lo que lo sitúa como una de las alternativas más compactas del mercado para OCR en CPU.

El objetivo declarado es ejecutar OCR de documentos en portugués brasileño (con soporte para inglés, español, francés y alemán) en hardware modesto, sin GPU y sin dependencias de OpenCV ni ONNX Runtime en el runtime nativo Rust/WASM. El autor reporta entre 9 y 12 veces más velocidad que PP-OCRv5 Latin en CPU y una precisión competitiva en documentos reales de contratación pública brasileña, aunque con caídas notables en formularios ruidosos y escritura manuscrita.

Es relevante ahora por su enfoque en despliegue en el borde (edge computing), su licencia Apache-2.0 permisiva y su runtime en WebAssembly, que permite integrarlo en aplicaciones web sin backend. Ahora bien, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el modelo se entrenó desde cero en una única GPU de consumo de 8 GB, lo que conviene tener en cuenta al evaluar su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DBNet++ con RepLK 7x7 FPN y stem Laplace; reconocedor CTC convolucional; modelo de pagina de 4 cabezas |
| Parametros totales | no disponible (pesos empaquetados: 1,44 MiB detector + 1,57 MiB reconocedor + 1,03 MiB pagina) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; `max_w=1600` para lineas de texto) |
| Tipos de cuantizacion | INT8 (ONNX, `reduce_range=True`); pesos `.skvm` nativos |
| Idiomas soportados | pt (portugues brasileno), en, es, fr, de, mas simbolos |
| Licencia | Apache-2.0 |
| Formato de pesos | `.skvm` (runtime propio Rust/WASM) y ONNX INT8 |

## Arquitectura y entrenamiento

El sistema se compone de tres redes independientes. `det_apex_v3b` es un detector de líneas de texto basado en DBNet++ con resolución dinámica, un FPN con bloques RepLK de 7x7 y un stem con operador Laplace; procesa una página A4 en 42 ms con 4 hilos de CPU. `rec_apex_v6` es un reconocedor CTC de 156 clases que cubre los alfabetos portugués, inglés, español, francés y alemán más símbolos, con ancho máximo de 1600 píxeles y 3,0 ms por línea. `page_vision_v2` es un modelo de una sola pasada con cuatro cabezas: orientación de página (100% de acierto reportado), detección de firmas y sellos (98,79% mAP@50), layout (79,43% mIoU) y máscara de texto.

El entrenamiento se realizó desde cero en una única GPU de consumo de 8 GB, según el autor sin filtración de documentos reales ni de benchmarks al conjunto de entrenamiento. El corpus de entrenamiento es sintético y se apoya en 49 familias tipográficas OFL/Apache verificadas por SHA-256, lo que explica el buen rendimiento en fuentes no vistas y el mal rendimiento en manuscritos. Los parámetros de decodificación del detector (`prob_thresh=0.35`, `box_thresh=0.42`, `unclip_ratio=1.48`, `merge_gap=0.25`, `max_side=960`) se calibraron exclusivamente sobre validación sintética fuera de distribución. La cuantización INT8 usa `reduce_range=True` con pesos por canal acotados a `[-64, 64]` para evitar saturación en CPUs sin VNNI.

## Capacidades

- Detección y reconocimiento de texto en imágenes y PDFs de documentos, con resolución dinámica y enrutado denso anisotrópico.
- Reconocimiento multilingüe en portugués brasileño, inglés, español, francés y alemán, incluyendo símbolos y signos de puntuación.
- Análisis de página en una sola pasada: orientación, layout, máscara de texto y localización de firmas y sellos.
- Ejecución en CPU sin GPU, con runtime nativo Rust y compilación a WebAssembly.
- Carga de binarios verificada por SHA-256 y manifiesto de procedencia de fuentes.
- Segmentación de líneas largas mediante divisor con `rho=1.15`.
- No dispone de tool calling, function calling, razonamiento multi-paso ni generación de texto libre: es exclusivamente image-to-text.

## Casos de uso

- Digitalización de expedientes de contratación pública: el modelo procesa PDFs escaneados a 150 DPI con una F1 de palabra del 98,44% y 342 ms por página en CPU de 4 hilos, adecuado para lotes masivos sin GPU.
- Extracción de texto en aplicaciones web sin backend: al compilar a WebAssembly, puede ejecutarse en el navegador del usuario para previsualizar y extraer texto de documentos antes de subirlos.
- Clasificación y enrutado de documentos entrantes: la cabeza de layout y la de orientación permiten detectar el tipo de página y rotarla automáticamente en un pipeline de gestión documental.
- Detección de firmas y sellos en contratos: la cabeza de firma/sello con 98,79% mAP@50 sirve para verificar la presencia de rúbricas en documentos escaneados antes de su archivo.
- Procesamiento en dispositivos de borde: con 3,02 MiB de pesos y sin dependencias externas, cabe en entornos con memoria limitada como lectores de documentos o terminales de autoservicio.
- OCR de documentos legales con cláusulas de aspecto extremo: el modelo reporta un CER del 0,10% en cláusulas con relación ancho/alto de 46 a 65, útil para contratos con maquetación inusual.
- Filtrado de ruido en digitalizaciones: su CER del 0,757% en líneas sin sentido (texto invertido, confundibles) lo hace apto para descartar páginas corruptas antes de un OCR más costoso.

## Benchmarks y rendimiento

Evaluación sobre Intel Xeon E5-2680 v4 (Broadwell, sin VNNI), ONNX Runtime CPU con 4 hilos e INT8.

| Benchmark | sk-vision (3,43 MiB) | PP-OCRv5 Latin (12,14 MiB) | OCRia-nano-1.5 (6,45 MiB) |
|---|---:|---:|---:|
| DharmaOCR-PT (496 docs) — Word F1 | 76,93% | 72,05% | **79,06%** |
| ESTER-Pt impreso (363) — Word F1 | 79,13% | 72,20% | **80,82%** |
| Legal (83) — Word F1 | 98,55% | **99,25%** | 99,16% |
| BRESSAY manuscrito (50) — Word F1 | 11,01% | 17,68% | **22,89%** |
| DharmaOCR-PT — ms/pagina (CPU 4T) | **436 ms** (9,1x mas rapido) | 3.990 ms | 992 ms |
| FUNSD (50 formularios ruidosos) — Word F1 | 76,59% | 88,27% | **92,36%** |
| MDPBench-PT digital (40) — Word F1 | 86,32% | 91,87% | **92,54%** |
| MDPBench-PT fotografiado (60) — Word F1 | 52,29% | **74,14%** | 64,77% |
| PorTEXTO in-the-wild (145) — Word F1 | 90,30% | **95,89%** | 94,87% |
| PorTEXTO sintetico (200) — Word F1 | 55,57% | **94,88%** | 76,63% |

| Prueba en documentos reales | sk-vision | PP-OCRv5 Latin | OCRia-nano-1.5 |
|---|---:|---:|---:|
| PDFs reales de contratacion BR (26p, 150 DPI) — F1 / CER | 98,44% / **4,92%** | 98,54% / 5,10% | **98,65%** / 5,44% |
| Mismos 26p con inclinacion 0,8-1,5 grados — F1 / CER | 97,51% / **5,25%** | 98,23% / 5,86% | **98,58%** / 6,14% |
| PDFs reales BR — ms/pagina (CPU 4T) | **342 ms** (11,8x mas rapido) | 4.035 ms | 1.038 ms |
| Editais escaneados sin tocar (20p) — recall LOO | 97,46% (-0,52 pp) | 98,98% (-0,62 pp) | **99,24%** (-0,22 pp) |
| Anti-LM 600 lineas (ruido, PT invertido) — CER | **0,757%** (3,0 ms/ln) | 4,09% (23,1 ms/ln) | 3,31% (10,5 ms/ln) |
| 24 fuentes no vistas (200 lineas) — CER | 0,103% | 0,198% | **0,081%** |
| Fuentes no vistas + OOD visual (400 lineas) — CER | **0,292%** | 1,75% | 1,28% |
| Clausulas legales de aspecto extremo (50 lineas) — CER | **0,10%** | 0,15% | 1,18% |
| Paginas inclinadas nuevas — CER / ms | **0,47% / 179 ms** | 0,66% / 1.758 ms | 1,59% / 499 ms |

Las métricas de `page_vision_v2` se midieron sobre 300 páginas sintéticas de validación. Tres de los 24 archivos de fuentes no vistas pertenecen a familias usadas en la selección de validación; en la variante totalmente no vista (`DejaVuSans-ExtraLight`), el CER es del 0,000%.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU. El par OCR completo ocupa 3,02 MiB en `.skvm` y 3,43 MiB en ONNX INT8.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. En GPU, el cuello de botella sería el preprocesado de imagen, no la red.
- Cabe en cualquier GPU de consumo, pero no se aprovecha: el despliegue previsto es CPU y WebAssembly.
- Opciones de despliegue: runtime nativo Rust de SignatureKit (`crates/vision`), WebAssembly (skvm), ONNX Runtime CPU con `CPUExecutionProvider`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput reportados: 342 ms por página en PDFs reales de contratación brasileña y 436 ms por página en DharmaOCR-PT, ambos con 4 hilos en un Xeon E5-2680 v4 de 2016. El detector tarda 42 ms por A4 y el reconocedor 3,0 ms por línea.

## Comparativa con modelos similares

| Modelo | Tamano | Licencia | Word F1 DharmaOCR-PT | ms/pagina (CPU 4T) | Runtime |
|---|---|---:|---:|---:|---|
| sk-vision | 3,43 MiB (ONNX INT8) | Apache-2.0 | 76,93% | **436 ms** | ONNX Runtime, Rust, WASM |
| PP-OCRv5 Latin | 12,14 MiB | Apache-2.0 | 72,05% | 3.990 ms | PaddlePaddle, ONNX |
| OCRia-nano-1.5 | 6,45 MiB | Open RAIL-M | **79,06%** | 992 ms | ONNX |

sk-vision gana en velocidad y en tamaño, y supera a PP-OCRv5 en DharmaOCR-PT, pero pierde frente a OCRia-nano-1.5 en precisión global y frente a ambos en formularios ruidosos (FUNSD: 76,59% frente a 88,27% y 92,36%) y en escritura manuscrita (11,01% frente a 17,68% y 22,89%). La licencia Apache-2.0 es más permisiva que la Open RAIL-M de OCRia-nano-1.5.

## Limitaciones y advertencias

- Rendimiento muy bajo en escritura manuscrita: 11,01% de F1 en BRESSAY, por debajo de sus competidores. No es apto para documentos manuscritos.
- Caída acusada en formularios ruidosos y fotografías: 76,59% en FUNSD y 52,29% en MDPBench-PT fotografiado, frente a más del 88% y 74% de PP-OCRv5.
- El reconocedor cubre cinco idiomas (pt, en, es, fr, de), pero la validación pública se centra en portugués brasileño; el rendimiento en español e inglés no está cuantificado en la información disponible.
- El repositorio registra cero descargas y cero likes, y el modelo se creó y actualizó en la misma fecha (13 de diciembre de 2026), lo que sugiere una validación comunitaria nula.
- Entrenamiento exclusivamente sintético: el propio autor reconoce que no usó documentos reales en el entrenamiento, lo que puede introducir sesgos hacia tipografías y maquetaciones sintéticas.
- El formato `.skvm` es propietario y requiere el runtime de SignatureKit; fuera de ese ecosistema solo está disponible la ruta ONNX.
- Riesgo de alucinación de caracteres en texto ruidoso: aunque el CER anti-LM es bajo, un reconocedor CTC puede producir texto plausible pero incorrecto en regiones de baja calidad.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar la procedencia de las 49 fuentes OFL/Apache incluidas en el manifiesto.

## Enlaces

- Hugging Face: https://huggingface.co/Licitei/sk-vision
- Repositorio SignatureKit: https://github.com/Licitei/signature-kit
- Runtime de visión (crates/vision): https://github.com/Licitei/signature-kit
