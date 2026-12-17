# chandranarvind/qwen3-vl-2b-receipt-extractor

## Resumen

`chandranarvind/qwen3-vl-2b-receipt-extractor` es un adaptador LoRA sobre `unsloth/Qwen3-VL-2B-Instruct` especializado en extracción de datos estructurados a partir de fotografías de recibos. El modelo recibe la imagen del ticket y devuelve directamente un JSON con los artículos (nombre, cantidad y precio), el subtotal, los impuestos y el total, sin necesidad de una etapa previa de OCR. Lo publica el usuario de Hugging Face `chandranarvind` como parte de un proyecto comparativo entre pipelines de extracción con OCR más modelo de texto y pipelines de visión extremo a extremo.

El modelo base es Qwen3-VL-2B-Instruct, un vision-language model de 2.000 millones de parámetros con arquitectura transformer multimodal. El adaptador se entrenó con QLoRA (Unsloth) sobre las 800 imágenes de entrenamiento del dataset CORD v2, adaptando tanto las capas de visión como las de lenguaje. El resultado es una mejora medible frente al modelo base sin entrenar: la precisión en el campo total pasa de 0,82 a 0,91 sobre 100 imágenes de test reservadas, con una validez JSON del 100 %.

Su relevancia práctica reside en que elimina un componente entero de la arquitectura (el OCR) y demuestra con números el compromiso entre simplicidad de pipeline y precisión. Es un caso de estudio útil para equipos de document AI que quieran decidir si merece la pena mantener un OCR separado o pasar a un VLM pequeño especializado.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), adaptador LoRA sobre Qwen3-VL-2B-Instruct |
| Parámetros totales | 2B (modelo base); el adaptador LoRA añade un conjunto reducido de pesos (rank 16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (bnb-4bit, usado en entrenamiento e inferencia con `load_in_4bit=True`); otros no documentados |
| Idiomas soportados | Inglés e indonesio (según la model card; el dataset CORD v2 es de recibos indonesios) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16 (dropout 0) aplicado sobre `unsloth/Qwen3-VL-2B-Instruct-unsloth-bnb-4bit`. Se adaptaron tanto las capas de visión como las de lenguaje, en los módulos de atención y MLP. El entrenamiento se realizó con QLoRA supervisado usando Unsloth: 2 épocas, learning rate 2e-4 con schedule lineal, 10 pasos de warmup, weight decay 0,01, optimizador AdamW de 8 bits y batch efectivo de 8 (2 por dispositivo con 4 pasos de acumulación). Todo el entrenamiento se completó en una única GPU T4 en aproximadamente una hora.

Los datos de entrenamiento son las 800 imágenes de entrenamiento de CORD v2, redimensionadas para que el lado más largo no supere los 1.024 px, emparejadas con las etiquetas humanas del dataset convertidas a un esquema JSON concreto. El prompt de entrenamiento instruye al modelo a extraer `items` (con `name`, `qty` y `price`), `subtotal`, `tax` y `total`, usando `null` cuando un campo no aparece en el recibo, precios como números planos en la moneda del ticket y nombres de artículo copiados tal cual. En inferencia se recomienda decodificación greedy y un máximo de 512 tokens nuevos.

## Capacidades

- Extracción de información estructurada a partir de imágenes de recibos: devuelve JSON con artículos, subtotal, impuestos y total.
- Lectura directa de la imagen sin etapa OCR intermedia (visión extremo a extremo).
- Generación de salida JSON válida (100 % de validez en el conjunto de test de 100 recibos).
- Comprensión de recibos de restaurante indonesios (CORD v2, moneda rupia).
- Capacidad multilingüe limitada a inglés e indonesio según la model card.
- Capacidad conversacional y de generación de texto heredada del modelo base Qwen3-VL-2B-Instruct.
- No se documentan capacidades de tool calling, agentes, visión general fuera de recibos ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de gastos en aplicaciones de contabilidad: el modelo convierte una foto de ticket en JSON con artículos y totales, listo para insertar en una base de datos, sin necesidad de desplegar y mantener un OCR separado.
- Automatización de notas de gastos en restaurantes: para recibos indonesios de restaurante (el dominio de entrenamiento), el modelo extrae línea a línea los platos con cantidad y precio, y el subtotal y el total, con una precisión de 0,91 en el campo total.
- Baseline para evaluar pipelines de document AI: sirve para comparar, sobre documentos propios, un pipeline de solo imagen frente a uno de OCR más modelo de texto, tal y como hace el propio autor con su contraparte de texto `qwen3-1.7b-receipt-extractor`.
- Prototipado rápido en un portátil o en una GPU T4: al ser un adaptador de 0,1 GB sobre un modelo de 2B cuantizable a 4 bits, permite montar una demo de extracción de recibos con hardware modesto.
- Verificación de totales en procesos de auditoría de gastos: el JSON devuelto incluye subtotal, impuestos y total, lo que permite comprobaciones aritméticas automáticas posteriores.
- Extracción en entornos donde el coste de mantener un OCR pesa más que unos pocos puntos de precisión: el autor plantea explícitamente este compromiso (0,91 frente a 0,97 del modelo de texto con OCR limpio).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 imágenes de test reservadas de CORD v2:

| Modelo | Entrada | Total | Subtotal | Tax | Item-name F1 | s/recibo (T4) |
|---|---|---|---|---|---|---|
| Qwen3-VL-2B sin entrenar | imagen | 0,82 | 0,61 | 0,66 | 0,662 | 3,51 |
| Este modelo | imagen | 0,91 | 0,93 | 0,90 | 0,806 | 3,09 |
| Modelo de texto (1.7B) | texto OCR de CORD | 0,97 | 0,97 | 0,98 | 0,869 | no disponible |

Validez JSON: 100 %. El autor advierte de que la comparación con el modelo de texto favorece a este último porque recibe las palabras OCR limpias de CORD, mientras que el modelo de visión debe leer la foto por sí mismo. También señala que el conjunto de test de 100 recibos implica que diferencias inferiores a unos 3 puntos están dentro del ruido, y que aproximadamente el 3 % de las etiquetas de CORD parecen incorrectas, lo que fija un techo de ruido cerca de 1,0.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con el modelo base de 2B cargado en 4 bits (`load_in_4bit=True`, como en el ejemplo de uso) el consumo es reducido y cabe en GPUs de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: el autor entrenó e infirió en una NVIDIA T4; el ejemplo de uso emplea CUDA. No se documentan recomendaciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más al usar 4 bits, aunque no hay medición publicada.
- Opciones de despliegue: el ejemplo oficial usa `unsloth.FastVisionModel` con `load_in_4bit=True` y `for_inference`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador de visión.
- Latencia y throughput: 3,09 s por recibo en una T4 con decodificación greedy (frente a 3,51 s del modelo base sin entrenar). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Total (CORD v2, 100 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-VL-2B receipt extractor) | 2B + LoRA | imagen | 0,91 | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Instruct sin entrenar | 2B | imagen | 0,82 | Apache 2.0 (modelo base) | Hugging Face |
| qwen3-1.7b-receipt-extractor | 1,7B | texto OCR | 0,97 | no disponible en la información proporcionada | Hugging Face (autor) |

El modelo de texto del mismo autor obtiene mejores números, pero sobre texto OCR ya extraído, por lo que no es una comparación equivalente en cuanto a pipeline completo. No se dispone de datos de otros VLM pequeños de extracción de recibos en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo recibos de restaurante indonesios (CORD v2, rupia). Otros países, monedas y diseños de recibo no están probados.
- Errores concentrados en las líneas de pago: el autor indica que todos los errores reales fueron confusiones entre el total y líneas de pago (efectivo pagado, cambio debido o redondeo).
- Dificultad con recibos muy largos.
- Más lento que un modelo de texto: 3,09 s por recibo en una T4.
- Techo de precisión por ruido en las etiquetas: cerca del 3 % de las etiquetas de CORD parecen incorrectas, de modo que puntuaciones cercanas a 1,0 no son alcanzables de forma fiable.
- Tamaño de evaluación reducido: 100 recibos de test, con diferencias inferiores a unos 3 puntos dentro del ruido estadístico.
- Riesgo de alucinación en campos ausentes: el prompt pide `null` cuando un campo no aparece, pero no se documenta una tasa de falsos positivos específica.
- Licencia Apache 2.0 en el adaptador; el uso comercial está permitido, pero conviene verificar también la licencia del modelo base y del dataset CORD v2 (CC-BY-4.0).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chandranarvind/qwen3-vl-2b-receipt-extractor
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-2B-Instruct
- Contraparte de texto: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-extractor
- Contraparte de texto en GGUF: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-extractor-GGUF
- Repositorio con código y evaluación: https://github.com/chandranarvind/receipt-extraction-slm
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
