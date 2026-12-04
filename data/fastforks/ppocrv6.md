# fastforks/ppocrv6

## Resumen

PP-OCRv6 es un sistema OCR completo (detección + reconocimiento de texto) desarrollado por Baidu dentro de PaddleOCR 3.7 y publicado en 2026. El repositorio `fastforks/ppocrv6` no contiene pesos: es una model card de portabilidad que permite ejecutar los grafos Paddle originales (exportados y re-parametrizados) mediante la librería `fastforks`, con backend `portable` o `kernels` sobre CUDA y PyTorch. Resuelve el problema clásico de OCR: localizar líneas de texto en una imagen y transcribirlas, devolviendo cuádruples de coordenadas, texto y puntuación de confianza.

El pipeline sigue el esquema de PaddleX: un detector DB con backbone PP-LCNetV4 y cuello RepLK-FPN (tiny y small) o RepLK-PAN con IntraCL (medium) localiza líneas como quads en cualquier orientación; cada línea se recorta con una transformación de perspectiva y se lee con un reconocedor CTC (PP-LCNetV4, con cuello de atención SVTR en small y medium). El vocabulario es de 6.906 caracteres en tiny y 18.710 en small y medium.

Es relevante porque ofrece un OCR de tres niveles de tamaño (tiny, small, medium) con licencia Apache-2.0, pesos verificados por SHA-256 y soporte de imágenes de gran resolución (hasta 3000x4000 en tiny y small, 1988x2880 en medium) sobre una GPU de consumo como la RTX 5060 Ti de 16 GB. La ficha no documenta parámetros, contexto ni benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector DB con backbone PP-LCNetV4 + cuello RepLK-FPN (tiny, small) o RepLK-PAN con IntraCL (medium); reconocedor CTC con PP-LCNetV4 y cuello de atención SVTR (small, medium) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | fp16 en el backend portable (probado); otras no disponibles |
| Idiomas soportados | no disponible (vocabulario de 6.906 caracteres en tiny y 18.710 en small/medium, sin listado de idiomas) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | grafos Paddle exportados (`inference.json` + `inference.pdiparams` + `inference.yml`) |
| Pipeline | image-to-text (OCR) |
| Variantes | `ppocrv6-tiny@1`, `ppocrv6-small@1`, `ppocrv6-medium@1` |
| Entrada | una imagen RGB, H x W >= 32, rellenada a múltiplo de 32 |
| Salidas | `boxes` [N, 4, 2], `texts` [N], `scores` [N] |
| Backends | `portable`, `kernels` |
| Librería | fastforks |

## Arquitectura y entrenamiento

El sistema se compone de dos redes independientes. El detector es una arquitectura DB (Differentiable Binarization) con backbone PP-LCNetV4; en tiny y small usa un cuello RepLK-FPN y en medium un cuello RepLK-PAN con IntraCL. Detecta líneas de texto como quads, lo que permite manejar orientaciones arbitrarias. El reconocedor es una red CTC sobre PP-LCNetV4; en small y medium incorpora un cuello de atención SVTR. El pipeline reproduce el de PaddleX pero omite el desempañado de documentos (document unwarping) y el clasificador de orientación de línea.

Los grafos Paddle se exportan re-parametrizados, de modo que las redes se ejecutan como la lista de operadores exportada (`net.Program`). El método `module()` del paquete es el detector con su normalización. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición exacta del dataset: la model card indica que PaddleOCR no publica los conjuntos exactos de PP-OCRv6 (datos de texto públicos y sintéticos más datos propios de Baidu). Tampoco se documenta RLHF, DPO ni otras fases de alineación, algo esperable en un modelo OCR.

## Capacidades

- Detección de líneas de texto de cualquier orientación como quads `[N, 4, 2]`, con perspectiva corregida por warp.
- Reconocimiento de texto línea a línea con puntuación de confianza por línea `[N]`.
- Salida en orden de lectura.
- Reconocedores autónomos: pueden leer una imagen completa como una única línea.
- Tres niveles de tamaño (tiny, small, medium) con vocabularios de 6.906 y 18.710 caracteres.
- Procesamiento de imágenes de alta resolución: probado hasta 3000x4000 (tiny y small) y 1988x2880 (medium).
- Ejecución sobre CUDA con PyTorch mediante los backends `portable` y `kernels`.
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de visión especializado en OCR.

## Casos de uso

- Digitalización de documentos escaneados: el detector localiza líneas en cualquier orientación y el reconocedor las transcribe; adecuado para archivos históricos o formularios girados gracias al manejo de quads y warp de perspectiva.
- Extracción de texto en capturas de pantalla y fotos de móvil: la variante tiny procesa imágenes de hasta 3000x4000 con 3,8 GiB de pico en fp16, lo que permite integrarla en servicios de backend con una sola GPU de consumo.
- Procesamiento de facturas y albaranes: la salida estructurada (cajas, textos y scores) permite filtrar por confianza y reconstruir campos; la variante medium con cuello SVTR está pensada para mayor precisión en texto denso.
- Lectura de matrículas y señalética: el detector DB con orientación arbitraria maneja texto inclinado; el reconocedor CTC devuelve la transcripción con score para umbral de rechazo.
- Indexación y búsqueda de PDFs escaneados: el pipeline completo permite convertir páginas a texto en orden de lectura para alimentar motores de búsqueda o sistemas RAG.
- Automatización de entrada de datos en formularios: la salida `boxes` permite mapear cada línea a una región del formulario y validar la confianza antes de insertar en base de datos.
- Moderación y análisis de imágenes con texto: el score por línea permite descartar lecturas dudosas y marcar imágenes para revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una tabla de velocidad y memoria para OCR sintético cuyo contenido está truncado; solo se recoge el encabezado y el inicio de la primera fila, por lo que no se reproducen cifras.

Datos de memoria y entrada probados (portable, fp16, RTX 5060 Ti 16 GB):

| Variante | Entrada máxima probada | Pico asignado | Pico reservado |
|---|---|---|---|
| ppocrv6-medium | 1988x2880 | 7,5 GiB | 7,6 GiB |
| ppocrv6-small | 3000x4000 | 6,0 GiB | 6,0 GiB |
| ppocrv6-tiny | 3000x4000 | 3,8 GiB | 4,4 GiB |

## Requisitos de hardware

- VRAM estimada: entre 3,8 y 7,6 GiB de pico en fp16 sobre RTX 5060 Ti 16 GB, según variante y resolución de entrada.
- GPU recomendadas: cualquier GPU CUDA con al menos 8 GB de VRAM para medium a resolución alta; tiny y small caben con margen en 8 GB.
- Cabe en GPU de consumo: sí, probado en RTX 5060 Ti 16 GB; previsiblemente también en RTX 4060 Ti, RTX 4070 y superiores con 8-12 GB.
- Opciones de despliegue: librería `fastforks` con backend `portable` o `kernels` (kernels en `fastforks/kernels`); los grafos originales son de PaddleX/PaddleOCR 3.7.
- Latencia y throughput: no disponibles (la tabla de velocidad de la model card está truncada en la información proporcionada).
- Requisito de forma de entrada: H x W >= 32 y múltiplo de 32 tras el padding.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni benchmarks de alternativas como PaddleOCR clásico, EasyOCR, Tesseract o TrOCR, por lo que no es posible una comparación rigurosa sin inventar cifras.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card; la descarga y verificación de pesos corre a cargo de `fastforks` desde los repos de PaddlePaddle.
- El pipeline omite el desempañado de documentos y el clasificador de orientación de línea respecto a PaddleX, lo que puede afectar a documentos curvados o con orientación ambigua.
- No se documentan los idiomas soportados ni la composición exacta del vocabulario por idioma; el uso multilingüe debe validarse empíricamente.
- PaddleOCR no publica los conjuntos exactos de entrenamiento, lo que limita la evaluación de sesgos y cobertura.
- Riesgo de errores en texto de baja resolución, fuentes decorativas o solapamientos; usar el score por línea para umbrales de rechazo.
- La model card se etiqueta como "research-use package" y advierte de comprobar las cadenas de licencia antes de otros usos, aunque código y pesos figuran como Apache-2.0 con uso comercial permitido.
- Sin benchmarks publicados en la información disponible: no hay base para afirmar superioridad frente a otros OCR.
- El estado del proyecto es "experimental"; la API y los backends pueden cambiar.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/ppocrv6
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original PaddleOCR (commit dab3fe353790): https://github.com/PaddlePaddle/PaddleOCR
- Pesos medium det: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
- Pesos medium rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Pesos small det: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det
- Pesos small rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Pesos tiny det: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det
- Pesos tiny rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- Fichero de hashes y variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/ocr/models/ppocrv6/card.toml
- Licencia del código original: https://github.com/PaddlePaddle/PaddleOCR/blob/dab3fe35379033fdcb2d0e9572fac0b36c9a9ebf/LICENSE
