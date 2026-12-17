# corky-apps/e-vegan-ingredient-lists

## Resumen

E-Vegan ingredient lists es un modelo de clasificación de tokens (token classification) desarrollado por corky-apps para detectar listas de ingredientes en texto extraído mediante OCR de etiquetas de alimentos. Forma parte de la aplicación E-Vegan, que determina si los aditivos e ingredientes de un producto son veganos ejecutando el modelo directamente en el teléfono sobre el texto que reconoce ML Kit.

El modelo se basa en las 6 primeras capas de `microsoft/Multilingual-MiniLM-L12-H384` (24,7 millones de parámetros) con una cabeza lineal, y fue ajustado con datos de etiquetas de Open Food Facts, destilado por `xlm-roberta-large`. Su vocabulario se reduce de las 250.000 piezas SentencePiece de XLM-R a 36.029 piezas frecuentes en etiquetas, más dos piezas especiales para saltos de línea.

Es relevante porque aborda un problema muy concreto de extracción de información en el dominio alimentario multilingüe (7 idiomas) con un modelo lo suficientemente pequeño para ejecutarse en dispositivos móviles mediante LiteRT/TFLite, sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM-L12-H384, 6 capas) con cabeza de clasificación de tokens |
| Parametros totales | 24.682.370 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de 510 + CLS/SEP, con stride de 384 para textos largos) |
| Tipos de cuantizacion | FP32 (safetensors, 98,7 MB) y cuantización dinámica de rango en 8 bits (LiteRT/TFLite, 26,2 MB) |
| Idiomas soportados | Portugués, español, francés, inglés, alemán, italiano, neerlandés y multilingüe |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (BertForTokenClassification), TFLite/LiteRT, SentencePiece BPE |

## Arquitectura y entrenamiento

El modelo es un transformer BERT de 6 capas derivado de `microsoft/Multilingual-MiniLM-L12-H384`, con una cabeza lineal que produce dos probabilidades por pieza de texto: `in_list` (la pieza está dentro de una lista de ingredientes) y `item_start` (un ingrediente comienza en esa pieza). Los ingredientes se definen como entradas de primer nivel de la lista; un ingrediente compuesto cuenta como un solo ítem con sus partes entre paréntesis.

El tokenizador se recorta de las 250.000 piezas SentencePiece de XLM-R a las 36.029 más frecuentes en etiquetas, añadiendo dos piezas especiales para saltos de línea (`line_id` y `block_id`). El texto se corta por saltos de línea y cada tramo se tokeniza por separado, ya que SentencePiece elimina los saltos y estos son clave para distinguir la lista de ingredientes de títulos y traducciones. El ajuste fino se realizó sobre datos de etiquetas de Open Food Facts, con `xlm-roberta-large` como modelo profesor entrenado sobre los mismos datos (destilación). No se dispone de más detalles sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF/DPO.

## Capacidades

- Detección de listas de ingredientes en texto OCR de etiquetas alimentarias.
- Identificación del inicio de cada ingrediente de primer nivel dentro de la lista.
- Clasificación de tokens con dos etiquetas probabilísticas (`in_list`, `item_start`).
- Procesamiento de textos largos mediante ventanas solapadas (510 tokens, stride 384) con promedio de probabilidades.
- Manejo explícito de saltos de línea y párrafos mediante piezas especiales.
- Soporte multilingüe en 7 idiomas (pt, es, fr, en, de, it, nl).
- Ejecución en dispositivo móvil mediante LiteRT/TFLite en 8 bits.
- Integración con la salida de ML Kit Text Recognition (líneas y bloques) y con otros OCR que preserven líneas y párrafos.

## Casos de uso

- Verificación vegana en aplicaciones móviles: el modelo identifica la lista de ingredientes y sus ítems sobre el texto OCR de una foto de etiqueta, y la app contrasta cada ingrediente con sus reglas escritas a mano para emitir un veredicto.
- Extracción estructurada de ingredientes en catálogos de productos: a partir de imágenes de etiquetas de Open Food Facts u otras fuentes, se obtiene una lista segmentada de ingredientes utilizable para búsquedas y filtros.
- Clasificación de productos por alérgenos o restricciones dietéticas: al segmentar los ítems, se pueden marcar ingredientes concretos (lácteos, gluten, aditivos) sin procesar manualmente la etiqueta.
- Digitalización de etiquetas en comercio electrónico: integrado en un pipeline de OCR, convierte fotos de envases en listas de ingredientes indexables para fichas de producto.
- Control de calidad en la industria alimentaria: permite comprobar automáticamente que la lista de ingredientes impresa coincide con la base de datos de formulación.
- Procesamiento offline en dispositivos sin conectividad: al ejecutarse en TFLite (26,2 MB), funciona en tiendas o almacenes sin acceso a red.
- Normalización multilingüe de etiquetas: el modelo está entrenado para 7 idiomas, lo que permite procesar etiquetas de distintos mercados con un único modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB en FP32 (modelo de 98,7 MB) y unos 26,2 MB en cuantización de 8 bits para TFLite.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, aunque el modelo está pensado para ejecución en dispositivo.
- Cabe en cualquier GPU consumer y en dispositivos móviles mediante LiteRT/TFLite.
- Opciones de despliegue: `transformers` con PyTorch (safetensors), LiteRT/TFLite para móvil. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo BERT de clasificación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| corky-apps/e-vegan-ingredient-lists | 24,7 M | 512 tokens | Token classification (listas de ingredientes) | CC-BY-SA-4.0 | Hugging Face |
| microsoft/Multilingual-MiniLM-L12-H384 | 118 M (12 capas) | 512 tokens | Modelo base multilingüe | MIT | Hugging Face |
| xlm-roberta-large | 560 M | 512 tokens | Modelo base multilingüe (profesor en la destilación) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en detección de listas de ingredientes en etiquetas alimentarias; no es un modelo de propósito general.
- Depende de que el texto de entrada conserve saltos de línea y párrafos; un texto sin saltos de línea pierde gran parte de la señal que distingue la lista del resto.
- Está entrenado con la salida de ML Kit (líneas y bloques) y con " · " insertado donde hay huecos destacados; otros OCR deben mantener la misma estructura.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede haber errores de segmentación (falsos positivos o negativos en `in_list` e `item_start`).
- La licencia CC-BY-SA-4.0 impone atribución y compartir igual; conviene revisar las implicaciones para uso comercial en producción.
- El veredicto vegano final depende de las reglas escritas a mano de la app; el modelo solo localiza ingredientes y no decide por sí mismo.
- No se han publicado benchmarks ni métricas de evaluación en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/corky-apps/e-vegan-ingredient-lists
- Modelo base: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Dataset: https://huggingface.co/datasets/openfoodfacts/ingredient-detection
- Open Food Facts: https://world.openfoodfacts.org/
