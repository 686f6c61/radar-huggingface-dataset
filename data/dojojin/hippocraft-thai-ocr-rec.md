# dojojin/hippocraft-thai-ocr-rec

## Resumen

HippoCraft Thai OCR recognizer v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto tailandés mecanografiado, desarrollado por DOJOJIN.TECH como componente del editor de PDF HippoCraft. Se trata de un fine-tune del reconocedor OpenThai v2.2.0 de iApp, y su aportación principal es corregir un fallo sistemático del modelo base: la confusión del numeral tailandés ๙ (nueve) con ๕ (cinco) en escaneos mecanografiados antiguos, un error que afectaba a años y números de sección en decretos reales.

El modelo mantiene la misma arquitectura de red, tamaño de entrada y lista de caracteres que el `rec.onnx` de OpenThai, por lo que actúa como reemplazo directo (drop-in replacement) sin cambios en el pipeline de inferencia. Se distribuye en formato ONNX (opset 17) de 2,4 MB, con pesos también disponibles en safetensors para reentrenamiento con transformers. Soporta tailandés e inglés, y está licenciado bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto tipo PP-OCRv6-tiny (clase `PPOCRV6TinyRecForTextRecognition` en transformers) |
| Parametros totales | No disponible (tamaño del artefacto ONNX: 2,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa líneas de texto de altura fija 48 px; ancho variable) |
| Tipos de cuantizacion | No disponible (pesos ONNX y safetensors en precisión original) |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), safetensors (PyTorch/transformers) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas de texto basado en la arquitectura PP-OCRv6-tiny, con 530 clases de salida (clase 0 en blanco, clases 1–528 correspondientes a las líneas de `rec_dict.txt` y clase 529 para el espacio). La entrada es un tensor float32 de forma `[n, 3, 48, w]` con texto oscuro sobre fondo blanco y normalización `(v − 0.5) / 0.5`; la salida es `probs` de forma `[n, t, 530]`, decodificada mediante CTC greedy (tomar la clase más probable por paso, fusionar repeticiones y eliminar blancos). El modelo no incluye detección de texto; para ello debe usarse `det.onnx` de OpenThai (PP-OCRv6-tiny detection) o cualquier detector de líneas.

El fine-tune parte de OpenThai v2.2.0 (`pytorch/rec_weights.pt`), verificado contra `rec.onnx` en 916 pasos de reconocimiento con coincidencia exacta de clase y probabilidades dentro de 0,00001. Los datos de entrenamiento son líneas de texto de escaneos públicos del Royal Gazette (decretos reales de 1953–1977, mecanografiados), con 198 recortes de cifras etiquetados sin usar el modelo (años extraídos de los marcadores del documento y números de sección por su orden correlativo). Para evitar deriva en el resto de caracteres se aplicó una penalización KL (peso 40) contra las lecturas del modelo original sobre 32 líneas reales sin ๕ ni ๙ en cada paso. Se entrenaron solo la cabeza y la última etapa del backbone, 400 pasos, AdamW, learning rate 3e-5, batches de 16 recortes (la mitad con ๙) y augmentación ligera (ancho ±15 %, tinta más gruesa, desplazamiento ±2 px, ruido). El proceso completo requirió unos dos minutos en GPU de portátil Apple y diez rondas iterativas.

## Capacidades

- Reconocimiento de texto impreso en tailandés e inglés a partir de imágenes de líneas de texto.
- Decodificación CTC con 530 clases, incluyendo numerales tailandeses (๙, ๕, ๘, ๗, etc.) y signos diacríticos del tailandés.
- Corrección específica de la confusión ๙/๕ en escaneos mecanografiados: lee correctamente los 8 nueves de páginas no vistas en entrenamiento, frente a 1 del modelo base.
- Reemplazo directo de `rec.onnx` de OpenThai: misma red, tamaño de entrada y lista de caracteres.
- Pesos abiertos en safetensors para reentrenamiento posterior con transformers.
- Integración en HippoCraft th27.10 y posteriores (verificado sobre un libro de 450 páginas de decretos en Windows).
- No incluye detección de texto; requiere un detector de líneas externo.

## Casos de uso

- Digitalización de decretos reales tailandeses de mediados del siglo XX: el modelo corrige la lectura errónea de años (por ejemplo, "พ.ศ. ๒๔๙๖" en lugar de "พ.ศ. ๒๔๕๖") y números de sección ("มาตรา ๙๕" en lugar de "มาตรา ๕๕"), lo que es crítico para la integridad de archivos históricos y citas legales.
- Edición de PDF con OCR integrado en HippoCraft: al ser un drop-in replacement de `rec.onnx`, se carga directamente en el editor sin modificar el pipeline, mejorando la precisión en documentos mecanografiados sin degradar el resto de caracteres.
- Archivo y catalogación de boletines oficiales: procesamiento por lotes de libros de cientos de páginas (verificado con 450 páginas) donde los años y numeraciones deben ser exactos para la búsqueda y el índice.
- Extracción de metadatos estructurados: combinado con un detector de líneas, permite extraer fechas, números de artículo y referencias legales de escaneos de baja calidad con años mecanografiados.
- Reentrenamiento y adaptación a otras fuentes: los pesos en safetensors (`PPOCRV6TinyRecForTextRecognition`, 530 clases) permiten fine-tunear sobre otros tipos de máquina de escribir, escáneres o imprentas sin partir del modelo original.
- Pipeline de OCR para documentos tailandeses mixtos (tailandés/inglés): el modelo reconoce ambos idiomas en la misma línea, útil en formularios y publicaciones bilingües.
- Validación de calidad en digitalización masiva: al mantener la precisión del modelo base (94,85 % frente a 94,44 % en tres páginas de referencia mecanografiadas) y no perder en gacetas de imprenta, puede sustituir al modelo base en producción sin regresiones apreciables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, etc.) en la información disponible. El autor reporta métricas propias de evaluación:

| Metrica | OpenThai v2.2.0 | HippoCraft v1 |
|---|---|---|
| Precisión en tres páginas de referencia mecanografiadas | 94,44 % | 94,85 % |
| Nueves (๙) leídos correctamente en páginas no vistas | 1 de 8 | 8 de 8 |
| Deriva en páginas sintéticas en cuatro condiciones de escaneo | — | dentro de 0,07 puntos |
| Gacetas de imprenta (años leídos correctamente) | — | todos |

## Requisitos de hardware

- VRAM estimada: muy baja; el artefacto ONNX ocupa 2,4 MB y procesa líneas de 48 px de altura, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, GPU integrada y GPU de portátil (el entrenamiento se completó en unos dos minutos en GPU de portátil Apple).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) con margen sobrado.
- Opciones de despliegue: ONNX Runtime (formato principal `hippocraft-thai-rec-v1.onnx`), transformers con safetensors (`PPOCRV6TinyRecForTextRecognition`), e integración directa en HippoCraft; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo OCR de este tamaño).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HippoCraft Thai OCR v1 | No disponible (2,4 MB ONNX) | Línea de texto, altura 48 px | 94,85 % en páginas de referencia; 8/8 nueves correctos | Apache-2.0 | Hugging Face, ONNX + safetensors |
| OpenThai v2.2.0 (modelo base) | No disponible | Línea de texto, altura 48 px | 94,44 % en páginas de referencia; 1/8 nueves correctos | No disponible en la información | Referenciado como base (`iapp/OpenThai2.2-OCR-Text-20261127`) |
| OpenThai v2.1.0 (base declarada en la model card) | No disponible | Línea de texto, altura 48 px | No disponible | No disponible en la información | Referenciado como base (`iapp/OpenThai2.1-OCR-Text-20261118`) |

No se dispone de datos de otros modelos OCR tailandeses comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado sobre una única fuente mecanografiada; otras máquinas de escribir, escáneres o impresiones pueden no mejorar, aunque las gacetas de imprenta evaluadas no perdieron precisión.
- En una página de imprenta, una fila de marcas de tono separada de su línea se lee como cifras sueltas (puntuación 87 frente al filtro de motas de HippoCraft de 80; el modelo original la leía igual pero puntuaba 79,4).
- Solo texto impreso, igual que el original: la escritura manuscrita y el texto en escenas quedan fuera de alcance.
- No incluye detección de texto; requiere un detector de líneas externo (`det.onnx` de OpenThai o similar).
- El modelo es "confiadamente incorrecto" en algunos casos, por lo que sus propias lecturas no pueden usarse como etiquetas en reentrenamientos.
- Los escaneos y recortes de entrenamiento no se distribuyen.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse `LICENSE` y `NOTICE` con las atribuciones de OpenThai y PaddlePaddle y la indicación de cambios.
- Riesgo de alucinación en caracteres: al ser un OCR, puede producir lecturas plausibles pero erróneas en numerales y diacríticos; se recomienda validación en documentos legales o históricos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dojojin/hippocraft-thai-ocr-rec
- Repositorio HippoCraft: https://github.com/dojojin/hippocraft
- Noticia del lanzamiento (en tailandés): https://dojojin.tech/news/hippocraft-thai-ocr-huggingface-v1/
- Modelo base OpenThai v2.2.0: https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127
- Modelo base declarado en la model card (OpenThai v2.1.0): https://huggingface.co/iapp/OpenThai2.1-OCR-Text-20261118
