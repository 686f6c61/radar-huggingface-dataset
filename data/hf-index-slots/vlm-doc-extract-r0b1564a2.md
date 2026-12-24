# hf-index-slots/vlm-doc-extract-r0b1564a2

## Resumen

`hf-index-slots/vlm-doc-extract-r0b1564a2` es un modelo de visión-lenguaje (VLM) de 2.127.532.032 parámetros que toma la imagen de una página de albarán de entrega (escaneo de cama plana o foto de móvil, en alemán o inglés) y devuelve un único objeto JSON con nueve campos estructurados: número de albarán, fecha, proveedor, destinatario, referencia de pedido, bultos, peso bruto, transportista y número de líneas de tabla.

Lo desarrolla la cuenta `hf-index-slots` y deriva de `Qwen/Qwen3-VL-2B-Instruct` mediante fine-tuning: el codificador visual se congeló y se aplicó un LoRA de rango 64 sobre el modelo de lenguaje que después se fusionó en los pesos finales, de modo que el repositorio contiene pesos completos en `model.safetensors`, no un adaptador.

Su relevancia es práctica: resuelve de forma cerrada una tarea documental concreta de entrada de mercancías con salida estrictamente tipada y determinista (decodificación greedy, 256 tokens nuevos como máximo), sin código remoto y con licencia Apache 2.0, lo que permite integrarlo en pipelines de recepción sin negociación de licencias adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (`qwen3_vl`, image-text-to-text); codificador visual con parches de 16 px fusionados 2×2 y modelo de lenguaje acoplado |
| Parametros totales | 2.127.532.032 (pesos completos en `model.safetensors`) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible (la model card solo fija un presupuesto de salida de 256 tokens y describe el coste en tokens de imagen) |
| Tipos de cuantizacion | No disponible (la model card solo documenta ejecución en `bfloat16`) |
| Idiomas soportados | Alemán (`de`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (repo de 4,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-VL-2B-Instruct` y conserva su arquitectura multimodal: un codificador visual que procesa la página en parches de 16 px fusionados 2×2, y un modelo de lenguaje que recibe los tokens de imagen junto con la instrucción textual. El preprocesado está fijado en `preprocessor_config.json` y `processor_config.json`: la página mantiene sus píxeles originales hasta 2.300.000 (aproximadamente un escaneo de 1240×1754 o una foto de móvil de 1320×1760), sin recorte ni relleno cuadrado, lo que se traduce en unos 2.150 tokens de imagen por escaneo.

El fine-tuning se hizo sobre 2.000 escaneos etiquetados y 80 fotos de móvil y escaneos de otros proveedores, procedentes del conjunto `hf-index-slots/fx-vlm-doc-extract` (split `train` y parte de `dev`). El formato de entrenamiento es de un solo turno de usuario con la imagen y la instrucción `Extract the delivery note fields as JSON.`, y una respuesta consistente únicamente en el objeto JSON de la columna `target`; la pérdida se calcula solo sobre los tokens de respuesta. Hiperparámetros: `bfloat16`, AdamW, batch de 8, una pasada sobre las páginas de entrenamiento, con warmup y decaimiento coseno. Como `train` solo contiene escaneos de cama plana, la mitad de cada lote se transformó sintéticamente en foto de móvil (página sobre una mesa, ángulo, inclinación, sombra, desenfoque, grano y recompresión); las fotos reales de `dev` se usaron sin modificar. No se menciona RLHF ni DPO.

## Capacidades

- Extracción de campos estructurados de documentos: devuelve un único objeto JSON con las nueve claves del sistema de recepción de mercancías.
- Reconocimiento óptico de caracteres sobre escaneos de cama plana y fotos de móvil con perspectiva, sombras, desenfoque, grano y recompresión.
- Normalización semántica de campos: fechas en formato `YYYY-MM-DD` (una nota escrita `04/03/2026` se interpreta como 4 de marzo), nombres sin forma jurídica, pesos en kilogramos con un decimal, `packages` sumando todos los tipos de bulto y `line_items` contando las filas de la tabla.
- Valores centinela explícitos: `po_reference` a `null` cuando el albarán no tiene referencia de pedido propia y `carrier` a `PICKUP` cuando el cliente recoge la mercancía.
- Comprensión bilingüe alemán-inglés sobre documentos de proveedores.
- Conversación de un turno con instrucción textual libre dentro del tema documental; no se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento.
- Generación determinista: la model card prescribe decodificación greedy y un máximo de 256 tokens nuevos, con la respuesta limitada al JSON y nada más.

## Casos de uso

- Recepción de mercancías automatizada: cada albarán escaneado o fotografiado en muelle se envía al modelo con la instrucción fija y el JSON resultante se inserta directamente en el ERP, sin paso de parseo libre.
- Digitalización retrospectiva de archivo documental: lotes de escaneos de cama plana de proveedores históricos se procesan con la ventana de 2.300.000 píxeles configurada, que conserva la resolución completa de un escaneo de 1240×1754.
- Verificación de tres vías (pedido, albarán, factura): los campos `po_reference`, `supplier` y `gross_weight_kg` alimentan reglas de conciliación y bloquean automáticamente las discrepancias antes de contabilizar.
- Captura móvil en almacén: el entrenamiento incluyó fotos de móvil sintéticas (ángulo, sombra, desenfoque, grano) y 80 fotos reales, por lo que el modelo tolera la foto tomada en mano en lugar del escáner.
- Control de calidad de expediciones: comparar `packages` y `line_items` extraídos con el packing list del pedido para detectar faltas de bultos o líneas en la recepción.
- Clasificación del transporte entrante: el campo `carrier` (`PICKUP` para recogida del cliente) permite enrutar automáticamente la entrada a muelle de carga o a proveedor de transporte.
- Extracción en servidor con requerimientos modestos: con 2.127.532.032 parámetros en `bfloat16`, el entrenamiento y la inferencia se describen con una sola GPU, lo que habilita despliegues en nodos de borde del almacén.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no cuantificado en la información disponible. En `bfloat16` con pesos completos de 2.127.532.032 parámetros, los pesos ocupan aproximadamente 4,3 GB, a lo que se suma la caché KV de los tokens de imagen (unos 2.150 por escaneo) y los hasta 256 tokens de salida.
- GPU recomendadas: no disponibles de forma explícita; la model card solo muestra `.to("cuda")` con `bfloat16`, sin especificar modelo de tarjeta.
- Cabe en GPU consumer: previsiblemente sí por tamaño de pesos, aunque la model card no lo confirma ni nombra tarjetas concretas.
- Opciones de despliegue: `transformers` 5.27.0 sin código remoto, mediante `AutoModelForImageTextToText` y `AutoProcessor`, con `apply_chat_template`, `add_generation_prompt=True` y `return_dict=True`. El tag `endpoints_compatible` del Hub sugiere compatibilidad con Inference Endpoints. No se documentan vLLM, llama.cpp, Ollama, TGI ni artefactos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/vlm-doc-extract-r0b1564a2` | 2.127.532.032 | No disponible | Extracción JSON de albaranes (de/en) | Apache 2.0 | Hugging Face, pesos `safetensors` completos |
| `Qwen/Qwen3-VL-2B-Instruct` (modelo base) | No especificado en la información | No disponible | VLM generalista instruction-tuned | No especificada en la información | Hugging Face |
| `hf-index-slots/fx-vlm-doc-extract` (dataset, no modelo) | No aplicable | No aplicable | Conjunto de albaranes etiquetados usado en el fine-tuning | No especificada en la información | Hugging Face Datasets |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio cerrado: el modelo está ajustado para diez campos concretos de albaranes en alemán e inglés; fuera de ese documento o de esos idiomas su comportamiento no está documentado.
- El split `train` solo contenía escaneos de cama plana y las fotos de móvil se generaron sintéticamente (además de 80 fotos reales de `dev`), por lo que la degradación con fotografías reales más variadas que las de `dev` no está medida con benchmarks.
- No hay resultados de benchmarks publicados para MMLU, HumanEval, GSM8K ni métricas de extracción documental como exactitud por campo; la calidad real de extracción debe validarse con un conjunto propio.
- Riesgo de alucinación en campos numéricos y de fecha: no se documenta ningún mecanismo de abstención ni de campo de confianza, y las reglas de normalización (formato de fecha, supresión de forma jurídica) pueden producir valores incorrectos plausibles.
- No se indican sesgos conocidos, pero el ajuste se limita a proveedores y destinatarios de un conjunto de datos propio, lo que puede sesgar la extracción de nombres propios poco frecuentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (`Qwen/Qwen3-VL-2B-Instruct`) y el dataset de entrenamiento no tienen licencia explícita en la información disponible; conviene verificar la cadena de licencias antes de desplegar en producción.
- La longitud de contexto máxima efectiva no está declarada; la única cota publicada es el presupuesto de salida de 256 tokens nuevos y el coste aproximado de 2.150 tokens de imagen por escaneo.
- La inferencia se documenta en `bfloat16` con `transformers` 5.27.0 y sin código remoto; versiones anteriores de la librería no están verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-index-slots/vlm-doc-extract-r0b1564a2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de fine-tuning: https://huggingface.co/datasets/hf-index-slots/fx-vlm-doc-extract
