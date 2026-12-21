# Kushim-Jiang/ids-ocr

## Resumen

IDS-OCR v1.1 (1221) es un modelo de visión y lenguaje desarrollado por Kushim-Jiang que actúa como lector abierto de glifos chinos: dada una imagen de un carácter, genera una secuencia de descripción ideográfica (IDS) en lugar de clasificarlo contra un inventario fijo de caracteres. Esta aproximación permite describir glifos que no tienen punto de código Unicode asignado, lo que resulta relevante para la investigación filológica, la digitalización de textos antiguos y el tratamiento de caracteres raros o variantes.

El modelo combina un codificador ViT-S/16 inicializado con ImageNet-21k y un decodificador Transformer de 3 capas con anchura 256 y 8 cabezas, sumando aproximadamente 30,5 millones de parámetros. La entrada es una imagen de glifo en escala de grises de 224 × 224 píxeles y la salida es una IDS recursiva a nivel de carácter, generada mediante búsqueda por haz con restricciones gramaticales.

La versión actual (v1.1, 1221, publicada el 21 de diciembre de 2026) mejora la versión anterior del 20 de diciembre, especialmente en caracteres no codificados, pasando de 0,6638 a 0,7048 en evaluación sin TTA y de 0,6954 a 0,7300 con TTA morfológica sobre las primeras 20.000 entradas de Hanzihai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/16 (inicializado con ImageNet-21k) + decodificador Transformer de 3 capas, anchura 256, 8 cabezas |
| Parametros totales | ~30,5 M (30.532.486 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia máxima de decodificación: 96 tokens en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), librería PyTorch |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de codificador-decodificador de visión: un ViT-S/16 con inicialización ImageNet-21k procesa la imagen del glifo y un decodificador Transformer de 3 capas (anchura 256, 8 cabezas) genera la secuencia IDS token a token. El vocabulario tiene 10.752 tokens e incluye operadores estructurales, caracteres componentes, programas de trazos con la forma `#(...)` y parámetros de paréntesis. La decodificación publicada utiliza búsqueda por haz con restricciones gramaticales (beam 5), con opción de TTA a 4 escalas y vistas de adelgazamiento de tinta (`erode`, `erode2`).

El entrenamiento se realizó con tablas de códigos Unicode (desde Basic hasta Ext J), tablas de glifos de yedict y escaneos de libros, composiciones estructurales sintéticas y pseudoetiquetas filtradas por trazos procedentes de entradas de Hanzihai a partir de las primeras 20.000. Las mejoras de la versión 1221 provienen de tres cambios: repetir 50 veces las 1.242 filas no codificadas de Hanzihai durante el ajuste fino, añadir pseudoetiquetas filtradas por total de trazos y acuerdo entre modelos para 31.497 escaneos sin etiquetar, y añadir dos vistas morfológicas (`MaxFilter(3)` y `MaxFilter(5)`) a la TTA de 4 escalas.

## Capacidades

- Lectura de glifos chinos y generación de secuencias de descripción ideográfica (IDS) recursivas a nivel de carácter.
- Descripción de caracteres sin punto de código Unicode, gracias al enfoque de vocabulario abierto basado en operadores estructurales y componentes.
- Generación de programas de trazos mediante tokens `#(...)`.
- Decodificación con búsqueda por haz restringida por gramática (beam 5) para garantizar salidas sintácticamente válidas.
- Soporte de TTA a múltiples escalas (0,8, 0,85, 0,9, 0,95) y vistas morfológicas de adelgazamiento de tinta.
- Procesamiento de imágenes de glifos en escala de grises de 224 × 224 píxeles.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- Capacidad multilingüe limitada al chino (zh).

## Casos de uso

- Digitalización de textos antiguos y escaneos de libros: el modelo puede procesar glifos extraídos de escaneos y generar su IDS para catalogación, búsqueda o posterior transcripción, aprovechando su entrenamiento específico con escaneos de libros y tablas de glifos.
- Investigación filológica sobre variantes y caracteres raros: al describir la estructura del glifo en lugar de clasificarlo contra un inventario cerrado, permite documentar caracteres sin punto de código Unicode o variantes regionales.
- Construcción de bases de datos de glifos: la salida IDS es una representación estructurada y comparable que puede indexarse, agruparse por componentes o usarse para detectar duplicados estructurales.
- Análisis de componentes y trazos para estudios paleográficos: los tokens de operadores estructurales y programas de trazos permiten analizar la composición interna de cada carácter.
- Sistemas de OCR para chino con vocabulario abierto: integrado en un pipeline de reconocimiento, puede complementar clasificadores cerrados cuando el texto contiene caracteres fuera del inventario habitual.
- Evaluación y benchmarking de representaciones IDS: el modelo y sus herramientas de evaluación (`tools/ws2024.py`, `tools/eval_vs.py`) sirven como referencia para comparar enfoques de descripción estructural de glifos.

## Benchmarks y rendimiento

Evaluación sobre las primeras 20.000 entradas de Hanzihai (holdout a nivel de fila, forma normal sin contexto):

| Configuracion | Overall | Encoded | Unencoded |
|---|---:|---:|---:|
| plain (beam 5) | 0,8330 | 0,9798 | 0,7048 |
| base 4-scale TTA + `len-alpha 2.5` | 0,8427 | 0,9770 | 0,7253 |
| 4-scale TTA + vistas `erode`/`erode2` | 0,8441 | 0,9748 | 0,7300 |

Mejoras respecto a la versión v1.1 del 20 de diciembre (`full2_synth`): unencoded 0,6638 → 0,7048 en modo plain y 0,6954 → 0,7300 con TTA. En el subconjunto común de 16k, el resultado TTA unencoded es 0,7239; GlyphStudio obtiene 0,7859 bajo el mismo juez de equivalencia, por lo que persiste una brecha.

Versión v1.0 (`vitnest2`, modelo a nivel de trazo con 380 tokens): holdout de Extension J con 0,9344 `vs_char` y 0,8883 `vs_ids` (no comparable con v1.1, ya que Extension J está en el inventario de entrenamiento de v1.1).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~30,5 M de parámetros en precisión completa (float32) el peso ocupa aproximadamente 122 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre.
- GPU recomendadas: cualquier GPU moderna con soporte CUDA; el modelo es lo suficientemente pequeño para ejecutarse en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100, H100 o L4 para despliegues por lotes.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: el modelo se distribuye como pesos safetensors con código PyTorch propio (clases `IDSOCRModel`, `IDSTokenizer`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El ejemplo de uso decodifica con `max_len=96` y la evaluación publicada usa `--batch 16` con beam 5 y TTA a 4 escalas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IDS-OCR v1.1 (1221) | ~30,5 M | no disponible | IDS de vocabulario abierto | Apache-2.0 | Hugging Face y GitHub |
| IDS-OCR v1.0 (`vitnest2`) | no disponible | no disponible | IDS a nivel de trazo (380 tokens) | Apache-2.0 | Tag `v1.0` en el mismo repo |
| GlyphStudio | no disponible | no disponible | Clasificación/descripción de glifos | no disponible | Referenciado en la model card (0,7859 en el subconjunto común de 16k) |

No se dispone de datos de parámetros, contexto ni licencia de GlyphStudio en la información proporcionada.

## Limitaciones y advertencias

- Hanzihai 20k es un holdout a nivel de fila: las primeras 20.000 entradas se excluyeron del entrenamiento y del pseudoetiquetado, pero los mismos caracteres pueden aparecer en otros libros o tablas de códigos. Además, el conjunto se usó para seleccionar modelo y TTA, por lo que los números deben tratarse como resultados de desarrollo y no como benchmark externo intacto.
- Las pseudoetiquetas son ruidosas: el nivel de alta confianza tiene aproximadamente un 90 % de precisión en caracteres no codificados sobre el conjunto de test; el nivel extra de menor precisión se usa solo como cobertura adicional.
- Extension J está en el inventario de entrenamiento; los resultados de holdout de Extension J de v1.0 no son comparables con v1.1.
- El modelo se entrenó principalmente con glifos renderizados y escaneos de libros; la escritura a mano, la caligrafía y los escaneos con degradación severa quedan fuera de distribución.
- Solo soporta chino (zh); no hay capacidades multilingües documentadas.
- `model.generate` es la ruta greedy sin restricciones y solo sirve como prueba de humo; los números publicados requieren la búsqueda por haz con restricciones gramaticales de `tools/ws2024.py` o `tools/eval_vs.py`.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y avisos de licencia; no se documentan restricciones adicionales.
- Riesgo de alucinación: el modelo puede generar descripciones IDS plausibles pero incorrectas para glifos fuera de distribución o con degradación severa; se recomienda validación humana en contextos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/Kushim-Jiang/ids-ocr
- Repositorio GitHub: https://github.com/Kushim-Jiang/ocr
- Tags del repositorio: `v1.1` (modelo del 20 de diciembre de 2026) y `v1.0` (modelo del 15 de diciembre de 2026)
