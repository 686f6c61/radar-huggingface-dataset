# Kushim-Jiang/ids-ocr

## Resumen

IDS-OCR (también identificado internamente como `vitnest2`) es un modelo de visión-lenguaje especializado en el reconocimiento de glifos chinos mediante la generación de secuencias de descripción ideográfica (IDS, *ideographic description sequences*). En lugar de clasificar una imagen sobre un inventario cerrado de caracteres, el modelo produce una descripción estructural recursiva construida a partir de operadores de composición, caracteres parciales y programas de trazos. Lo desarrolla Kushim-Jiang y se publica bajo licencia Apache-2.0.

La arquitectura es un encoder-decoder de aproximadamente 25 millones de parámetros: un encoder ViT-S/16 inicializado desde ImageNet-21k y un decoder Transformer de 3 capas con anchura 256 y 8 cabezas de atención. El vocabulario de salida es muy compacto (380 tokens) y permite describir caracteres que no aparecen en ningún inventario de entrenamiento, lo que lo convierte en un enfoque de vocabulario abierto para glifos raros.

Su relevancia actual radica en que aborda el problema de los caracteres chinos fuera de rango (especialmente los de la Extensión J de Unicode 17), para los que no existe cobertura en los OCR convencionales. El modelo se evaluó sobre un conjunto de retención completo de esa extensión, con resultados publicados de 0,9344 en `vs_char` y 0,8883 en `vs_ids`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-S/16 encoder (ImageNet-21k) + decoder Transformer de 3 capas, anchura 256, 8 cabezas |
| Parámetros totales | 25.144.578 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_seq_len de 96 tokens en generación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Entrada | imagen 224 × 224 en escala de grises, un glifo, fondo blanco |
| Vocabulario | 380 tokens (operadores de estructura, caracteres parciales, programas de trazos `#(...)`) |
| Decodificación publicada | beam search con restricciones gramaticales, beam 4 |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder. El encoder es un ViT-S/16 con parches de 16 × 16 píxeles, anchura de embedding 256 y 12 bloques, inicializado desde los pesos `vit_small_patch16_224.augreg_in21k_ft_in1k`. El decoder es un Transformer de 3 capas con 8 cabezas de atención y una longitud máxima de secuencia de 96 tokens. La salida es una IDS recursiva a nivel de trazo, es decir, una descripción estructural que puede anidar composiciones (por ejemplo, una disposición izquierda-derecha cuyo componente derecho es a su vez una disposición arriba-abajo).

El entrenamiento se realizó con glifos de tablas de códigos, renders de tipografías y composiciones anidadas, sin incluir ningún carácter de la Extensión J de Unicode. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es el uso de decodificación con restricciones gramaticales (*grammar-constrained beam search*), que garantiza que la secuencia generada sea una IDS sintácticamente válida; sin esa máscara gramatical, el decodificador libre puede producir secuencias malformadas.

## Capacidades

- Lectura de glifos chinos aislados y generación de su descripción estructural en forma de IDS recursiva a nivel de trazo.
- Descripción de caracteres fuera del inventario de entrenamiento (vocabulario abierto), incluidos los de la Extensión J de Unicode 17.
- Composición recursiva de estructuras: operadores de disposición (izquierda-derecha, arriba-abajo, envolvente, etc.) combinados con caracteres parciales y programas de trazos.
- Generación con decodificación restringida por gramática para garantizar salidas válidas.
- Modo de generación greedy sin restricciones disponible como prueba de humo, no apto para resultados publicados.
- Soporte multilingüe limitado al chino (`zh`); no se documentan otras lenguas.
- No se documenta soporte de tool calling, function calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de textos con caracteres raros: el modelo puede describir glifos de la Extensión J y otras zonas poco cubiertas, lo que permite catalogar documentos históricos o técnicos donde los OCR convencionales fallan por no tener el carácter en su inventario.
- Investigación en lexicografía y sinología: obtención de descripciones estructurales normalizadas de glifos para estudios de evolución y composición de caracteres.
- Construcción de pipelines de anotación de corpus: generación automática de etiquetas IDS para imágenes de glifos que luego se revisan manualmente, reduciendo el coste de anotación.
- Enriquecimiento de bases de datos de tipografías: descripción estructural de glifos de fuentes para indexación o búsqueda por componentes.
- Mapeo de descripciones a puntos de código: como primer paso de un sistema que, tras obtener la IDS, resuelve el carácter Unicode mediante una tabla o un módulo adicional.
- Prototipado y evaluación de modelos OCR: referencia ligera (25 M de parámetros, 0,1 GB) para comparar enfoques de vocabulario abierto frente a clasificadores cerrados en entornos de investigación.
- Docencia y experimentación: al ser un artefacto de investigación con código y pesos abiertos, sirve para ilustrar decodificación restringida por gramática y arquitecturas encoder-decoder en visión.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de retención completo de la Extensión J de Unicode 17 (4.405 filas, 4.298 caracteres, ninguno visto en entrenamiento), con la forma normal determinista del artículo:

| Métrica | Resultado |
|---|---|
| `vs_char` (la predicción describe el carácter de referencia) | 0,9344 |
| `vs_ids` (la predicción describe la etiqueta IDS de referencia) | 0,8883 |

No se han publicado en la información disponible resultados comparativos con otros sistemas en esta ficha; la model card remite al artículo para la comparación con otras propuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (25 M de parámetros, pesos en safetensors de ~0,1 GB); con precisión FP32 cabría en menos de 1 GB, aunque no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: el repositorio proporciona código PyTorch propio (`model/model.py`, `model/tokenizer.py`, `tools/eval_vs.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos de OCR de caracteres chinos con vocabulario abierto, por lo que la comparación cuantitativa no está disponible. A modo orientativo, las alternativas habituales de la categoría (OCR comerciales como los de grandes proveedores cloud, o modelos de reconocimiento de texto chino basados en clasificación cerrada) difieren en el enfoque: clasifican sobre un inventario fijo y no generan descripciones estructurales, por lo que no cubren caracteres fuera de su vocabulario. No se aportan cifras comparables en la documentación disponible.

## Limitaciones y advertencias

- Entrenado sobre glifos renderizados: la escritura manual, la caligrafía y las digitalizaciones con degradación intensa quedan fuera de distribución.
- La calidad de salida depende de la decodificación restringida por gramática; sin ella la secuencia puede ser malformada.
- El modelo describe formas, pero una descripción no es un carácter Unicode: el mapeo de la descripción a un punto de código es un paso separado que hay que implementar aparte.
- Se declara explícitamente como artefacto de investigación, no como servicio OCR de producción.
- Idiomas soportados limitados al chino; no hay evidencia de generalización a otros sistemas de escritura.
- No se documentan sesgos específicos, pero al entrenarse con renders tipográficos puede heredar sesgos de las fuentes y tablas de códigos utilizadas.
- Riesgo de alucinación estructural: el modelo puede generar descripciones plausibles pero incorrectas para glifos ambiguos o degradados.
- Licencia Apache-2.0: permite uso comercial, pero al ser un artefacto de investigación conviene validar su comportamiento antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Kushim-Jiang/ids-ocr
- Repositorio GitHub con código, decodificador y herramientas de evaluación: https://github.com/Kushim-Jiang/ocr
- Artículo (survey) asociado: título y venue pendientes de añadir según la model card (no disponible)
