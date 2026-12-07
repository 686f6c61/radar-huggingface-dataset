# Lucasgitguy-co/Xiaomi-OCR-0-Mirage-MLX

## Resumen

Xiaomi-OCR-0-Mirage-MLX es una cuantización en formato MLX del modelo Xiaomi-OCR-0, un modelo de visión-lenguaje especializado en OCR y parsing de documentos desarrollado originalmente por Xiaomi Research. Esta versión, publicada por el usuario Lucasgitguy-co, convierte los pesos originales a 6 bits (group size 64) mediante `mlx_vlm.convert` y añade un script (`mirage_ocr.py`) que integra el detector de texto Mirage de Cactus Compute para extraer cajas delimitadoras de texto.

El modelo resuelve el problema de extraer texto estructurado de imágenes de documentos: markdown, tablas en formato OTSL, fórmulas en LaTeX, pares clave-valor y respuestas a preguntas sobre el contenido visual. Con 852.985.920 parámetros (aproximadamente 0,85 mil millones) y construido sobre Qwen3.5-0.8B, está pensado para ejecutarse en Apple Silicon mediante la librería MLX, con un tamaño de repo de 1,5 GB.

Su relevancia radica en que ofrece un rendimiento prácticamente idéntico al modelo BF16 original con la mitad del tamaño: OCRBench 846 frente a 843 del BF16, distancia de edición en documentos de 0,0844 frente a 0,0829 y F1 en CORD de 77,67 frente a 77,55. Incluye además una variante de 4 bits más pequeña (645 MB) con una degradación mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (basada en Qwen3.5-0.8B) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 6 bits (group size 64) y 4 bits (variante en `4bit/`) |
| Idiomas soportados | No disponible (Mirage lee solo escritura latina; el modelo base se evalúa en inglés y chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); existe variante GGUF en otro repo |

## Arquitectura y entrenamiento

El modelo es una cuantización MLX de Xiaomi-OCR-0, que a su vez se construye sobre Qwen3.5-0.8B. La arquitectura subyacente es un transformer de visión-lenguaje (pipeline `image-text-to-text`) que procesa imágenes redimensionadas por Xiaomi a un borde largo de 2048 píxeles con rejilla de 32 píxeles. La cuantización se realizó con `mlx_vlm.convert` a 6 bits con group size 64, generando 833.276.908 bytes de pesos.

El autor probó destilación estilo DWQ (entrenamiento de las escalas de cuantización contra el modelo BF16) y no funcionó: el 4 bits DWQ superó al 4 bits plano en solo 1 de 3 benchmarks, y la ejecución de 6 bits divergió. Por ello, todas las cuantizaciones publicadas son cuantizaciones planas. La evaluación se realizó con prompt sin modo thinking, decodificación greedy, sin penalización de repetición y con la misma imagen preparada para todos los backends; la referencia MLX BF16 puntuó 843 en OCRBench, coincidiendo con el 84,6 reportado por Xiaomi.

El componente Mirage (Cactus Compute, Apache-2.0) es un detector y lector de texto de 54M de parámetros que solo funciona dentro del motor `cactus-compute`; su forward pass y código de entrenamiento no son públicos, por lo que no se puede fusionar ni destilar en Xiaomi-OCR-0. Se ejecuta junto al modelo en `mirage_ocr.py` y solo aporta cajas delimitadoras (coordenadas 0–1000) asociadas a cada línea de salida mediante coincidencia difusa (ratio ≥ 70); el texto siempre proviene de Xiaomi-OCR-0.

## Capacidades

- Generación de texto a partir de imágenes de documentos, con salida en markdown.
- Parsing de tablas en formato OTSL.
- Conversión de fórmulas matemáticas a LaTeX.
- Extracción de información clave-valor (KIE) mediante esquema JSON (`--task kie --schema schema.json`).
- Respuesta a preguntas sobre el contenido de la imagen (`--task ask --question "..."`).
- Modo texto plano (`--task text`).
- Extracción de cajas delimitadoras de texto con Mirage en coordenadas 0–1000 (`--json`).
- Procesamiento de documentos en inglés y chino (según la evaluación con OmniDocBench: 50 páginas en inglés y 50 en chino).
- No dispone de tool calling ni de capacidades de agente multi-paso documentadas.

## Casos de uso

- Digitalización de facturas y recibos: el modelo extrae campos estructurados con el esquema CORD (F1 de 77,67 en la variante de 6 bits), adecuado para pipelines contables que necesitan convertir imágenes de tickets en datos JSON.
- Conversión de documentos escaneados a markdown: con `--task doc` genera markdown con tablas en OTSL y fórmulas en LaTeX, útil para migrar archivos PDF o imágenes a bases de conocimiento o wikis internas.
- Extracción de tablas de informes financieros: el soporte nativo de OTSL permite preservar la estructura de tablas complejas sin post-procesado manual.
- Procesamiento de documentación técnica con fórmulas: la conversión a LaTeX facilita la reutilización de contenido científico o de ingeniería en entornos como Jupyter o publicaciones.
- Respuesta a preguntas sobre capturas o páginas: el modo `--task ask` permite consultar el contenido de una imagen sin extraer todo el texto, útil en asistentes de atención al usuario que reciben capturas de pantalla.
- Anotación de datos con cajas delimitadoras: la integración con Mirage añade coordenadas 0–1000 a cada línea extraída, lo que sirve para generar datasets de entrenamiento o para resaltar regiones en visores de documentos.
- Ejecución local en Mac con Apple Silicon: al ser una cuantización MLX de 833 MB (6 bits) o 645 MB (4 bits), permite desplegar OCR en portátiles sin GPU dedicada, por ejemplo para procesar documentos confidenciales sin enviarlos a la nube.

## Benchmarks y rendimiento

| Versión | Bytes | OCRBench (/1000) | Doc NED ↓ | CORD F1 |
|---|---:|---:|---:|---:|
| MLX BF16 (referencia) | 1.726.071.379 | 843 | 0,0829 | 77,55 |
| transformers BF16 (upstream) | 1.766.940.039 | 843 | 0,0823 | 78,18 |
| MLX 6-bit plano | 833.276.908 | 846 | 0,0844 | 77,67 |
| MLX 4-bit plano | 645.303.148 | 836 | 0,0877 | 77,23 |
| MLX 4-bit DWQ (no publicado) | 645.299.748 | 831 | 0,0888 | 78,58 |
| GGUF Q8_0 + mmproj Q8_0 | 949.514.976 | 847 | 0,0836 | 78,10 |
| GGUF Q6_K + mmproj F16 | 851.526.880 | 842 | 0,0823 | 77,70 |
| GGUF Q4_K_M + mmproj F16 | 746.889.952 | 841 | 0,0912 | 75,63 |
| MLX BF16 + Mirage zoom | 1.726.071.379 | 802 | 0,0829 | 77,55 |

La evaluación se hizo sobre las 1000 preguntas de OCRBench con la regla oficial de subcadena (error estándar de ±1,2 puntos), 100 páginas de OmniDocBench (50 en inglés, 50 en chino) con distancia de edición normalizada y 100 recibos del test de CORD v2 con F1 por campo. La regla de aceptación, fijada antes de puntuar, exigía OCRBench dentro de 10 preguntas del BF16, distancia de edición como máximo 0,010 peor, CORD F1 como máximo 1,0 punto peor y todos los ficheros necesarios de como máximo 10^9 bytes.

## Requisitos de hardware

- VRAM/unificada estimada: 833 MB para la variante de 6 bits y 645 MB para la de 4 bits, más el espacio de trabajo de MLX durante la inferencia.
- Plataforma objetivo: Apple Silicon (MLX); requiere `mlx-vlm==0.8.0` y `cactus-compute==4.2.0`.
- Cabe en cualquier Mac con Apple Silicon; no se documentan requisitos para GPU NVIDIA.
- Opciones de despliegue: MLX mediante `mirage_ocr.py`; existe una variante GGUF para llama.cpp en un repositorio separado.
- Latencia y throughput: no disponibles.
- Telemetría: `cactus-compute` envía recuentos de uso anónimos salvo que se defina `CACTUS_TELEMETRY=0`; el script lo desactiva por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | OCRBench | Licencia | Plataforma |
|---|---|---:|---|---|---|
| Este modelo (MLX 6-bit) | 0,85 B | safetensors MLX | 846 | Apache-2.0 | Apple Silicon |
| Xiaomi-OCR-0 BF16 | 0,85 B | safetensors | 843 | Apache-2.0 | transformers |
| Este modelo (MLX 4-bit) | 0,85 B | safetensors MLX | 836 | Apache-2.0 | Apple Silicon |
| Variante GGUF Q6_K | 0,85 B | GGUF | 842 | Apache-2.0 | llama.cpp |

La comparación con modelos de otros autores (por ejemplo, otros OCR de menos de 1B parámetros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modo zoom de Mirage empeoró el rendimiento en OCRBench (843 → 802) y está desactivado por defecto.
- Mirage lee solo escritura latina y no detectó texto en 163 de 1000 imágenes de OCRBench que sí lo contenían, por lo que nunca se usa para decidir que una imagen está vacía.
- La distancia de edición en documentos es una aproximación propia, no la puntuación oficial de OmniDocBench.
- La variante de 4 bits pierde fidelidad respecto al BF16: solo el 50 % de las respuestas en documentos son idénticas carácter a carácter, frente al 75 % del 6 bits.
- Los pesos de Mirage no están en el repositorio; el script los descarga de `Cactus-Compute/mirage` en una revisión fijada.
- La destilación DWQ no mejoró de forma consistente y no se publica.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de longitud de contexto.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar los ficheros `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-MLX
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Variante BF16 en transformers: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage
- Variante GGUF para llama.cpp: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-GGUF
- Detector Mirage (Cactus Compute): https://huggingface.co/Cactus-Compute/mirage
