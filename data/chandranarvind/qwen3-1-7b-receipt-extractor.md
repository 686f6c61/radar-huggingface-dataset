# chandranarvind/qwen3-1.7b-receipt-extractor

## Resumen

`chandranarvind/qwen3-1.7b-receipt-extractor` es un adaptador LoRA sobre Qwen3-1.7B, desarrollado por el usuario chandranarvind, especializado en la extracción de datos estructurados a partir de texto de recibos (tickets de compra). El modelo recibe la transcripción textual de un recibo —previamente generada por una etapa de OCR— y devuelve un JSON con las líneas de producto (nombre, cantidad, precio), el subtotal, los impuestos y el total.

El problema que resuelve es acotado y repetitivo: la extracción estructurada de documentos es una de las cargas de trabajo empresariales más comunes y, sin embargo, suele delegarse en modelos fronterizos accesibles por API. Este adaptador demuestra que un modelo de menos de 2.000 millones de parámetros, afinado con QLoRA y Unsloth, puede superar a modelos mucho mayores en esa tarea concreta: alcanza un 0,97 de precisión en el campo `total` sobre 100 recibos de test reservados de CORD v2, frente al 0,91 de Claude Haiku 5.5 y Claude Sonnet 5.5 con prompting.

Su relevancia radica en la combinación de tamaño reducido, licencia Apache 2.0 y ejecución local: permite procesar recibos en hardware modesto (incluso un portátil con la versión GGUF) sin enviar datos a servicios externos. El adaptador se distribuye como pesos safetensors de aproximadamente 0,1 GB y está pensado para usarse con la plantilla de chat de Qwen3 con el modo de razonamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); el adaptador LoRA es de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso longitud maxima de secuencia de 2.048 tokens) |
| Tipos de cuantizacion | 4-bit (QLoRA en el entrenamiento); version GGUF Q4_K_M disponible en repo separado |
| Idiomas soportados | Ingles e indonesio (segun metadatos de la model card); los datos de entrenamiento son recibos de restaurante indonesios en rupias |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA); GGUF en el repositorio `qwen3-1.7b-receipt-extractor-GGUF` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 16 (dropout 0) aplicado sobre todas las proyecciones de atención y MLP (q, k, v, o, gate, up, down) de Qwen3-1.7B, cargado en 4 bits. El ajuste se realizó con QLoRA supervisado mediante Unsloth: 2 épocas, tasa de aprendizaje 2e-4 con 10 pasos de warmup, tamaño de lote efectivo de 8 (2 por dispositivo × 4 de acumulación de gradientes), longitud máxima de secuencia de 2.048 tokens (el ejemplo más largo de entrenamiento tenía 1.145 tokens) y pérdida calculada únicamente sobre la respuesta del asistente. Todo el entrenamiento se completó en una única GPU T4 en unos 15 minutos.

Los datos proceden de 800 recibos etiquetados manualmente del conjunto CORD v2 (recibos de restaurante indonesios en rupias), convertidos a un esquema JSON con las claves `items`, `subtotal`, `tax` y `total`. El conjunto de test de 100 recibos se congeló junto con su evaluador antes de cualquier entrenamiento. Las ablaciones muestran que el volumen de datos fue el factor más determinante: 100 recibos dieron 0,93 de precisión en el total, 400 dieron 0,95 y 800 dieron 0,97. Cambiar el rango LoRA a 8 o reducir a 1 época movió la precisión entre 1 y 2 puntos, dentro del ruido estadístico de 100 recibos. Como base alternativa, Llama-3.2-1B alcanzó 0,94. Se probaron métodos más sofisticados sin mejora: un Qwen3-8B afinado como profesor obtuvo 0,96, la destilación GKD desde ese 8B dio 0,95 y GRPO con recompensas basadas en reglas no produjo varianza de recompensa alguna, por lo que no pudo mejorar el modelo.

## Capacidades

- Extracción de entidades estructuradas: convierte texto de recibos en JSON con líneas de producto (nombre, cantidad, precio), subtotal, impuestos y total.
- Generación de JSON válido: la model card reporta un 100 % de validez JSON sobre el conjunto de test.
- Manejo de campos ausentes: devuelve `null` cuando un campo no aparece en el recibo, comportamiento entrenado explícitamente mediante instrucciones en el prompt.
- Normalización de precios: interpreta formatos como "60.000" como 60000 en la moneda del recibo.
- Conversación de un solo turno orientada a la tarea: el prompt de entrenamiento debe reproducirse exactamente para obtener el rendimiento esperado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio en este adaptador. La variante con visión es un modelo separado (`qwen3-vl-2b-receipt-extractor`).

## Casos de uso

- Procesamiento de gastos empresariales: integrar el modelo tras una etapa de OCR para convertir automáticamente los tickets de empleados en registros JSON que alimenten el sistema de contabilidad o reembolsos, manteniendo los datos financieros en infraestructura propia.
- Digitalización de archivo histórico de recibos: procesar en lote transcripciones de tickets escaneados para construir una base de datos estructurada de compras, aprovechando que el modelo cabe en hardware de gama media y no requiere conexión a internet.
- Automatización de conciliación de caja: extraer totales y subtotales de los tickets del día para compararlos con los cierres de caja del comercio, usando la alta precisión en el campo `total` (0,97) como métrica crítica.
- Referencia para equipos de ML: servir como receta reproducible de ajuste fino con QLoRA y Unsloth para tareas de extracción estructurada, con código, evaluador y predicciones publicados en el repositorio de GitHub del autor.
- Despliegue en el borde o en portátil: ejecutar la versión GGUF Q4_K_M con Ollama (`ollama run hf.co/chandranarvind/qwen3-1.7b-receipt-extractor-GGUF:Q4_K_M`) en un portátil para demos, prototipos o entornos sin GPU, teniendo en cuenta la precisión medida de 0,91 en esa cuantización.
- Punto de partida para dominios similares: reutilizar el esquema JSON y el pipeline de datos de CORD v2 como base para adaptar el modelo a otros documentos estructurados (facturas, albaranes) en el mismo idioma o moneda.

## Benchmarks y rendimiento

Resultados sobre 100 recibos de test reservados de CORD v2, evaluados con el mismo código, el mismo prompt y el mismo conjunto para todos los modelos:

| Modelo | Total | Subtotal | Tax | F1 nombre de producto |
|---|---|---|---|---|
| Este modelo | 0,97 | 0,97 | 0,98 | 0,869 |
| No hacer nada (siempre null) | 0,05 | 0,35 | 0,59 | 0,000 |
| Qwen3-1.7B sin entrenar | 0,69 | 0,59 | 0,81 | 0,584 |
| Claude Haiku 5.5 (con prompting) | 0,91 | 0,93 | 0,97 | 0,854 |
| Claude Sonnet 5.5 (con prompting) | 0,91 | 0,92 | 0,99 | 0,889 |

Validez JSON: 100 %. De los 3 totales incorrectos, 1 es un error real (una línea de efectivo leída como total), 1 es una etiqueta de referencia errónea y 1 corresponde a un recibo genuinamente ambiguo. La fila "no hacer nada" ilustra por qué la precisión en el total es la métrica principal: la mayoría de recibos no llevan línea de impuestos, de modo que responder siempre `null` ya puntúa 0,59 en `tax`.

Ablaciones y métodos alternativos (mismo conjunto de test):

| Variante | Precisión en total |
|---|---|
| 100 recibos de entrenamiento | 0,93 |
| 400 recibos de entrenamiento | 0,95 |
| 800 recibos de entrenamiento (este modelo) | 0,97 |
| 1 época en lugar de 2 | 0,95 |
| Rango LoRA 8 en lugar de 16 | 0,96 (F1 nombre de producto 0,888) |
| Llama-3.2-1B como modelo base | 0,94 |
| Qwen3-8B afinado (profesor más fuerte) | 0,96 (F1 0,873) |
| GKD (destilación caja blanca desde el 8B) | 0,95 (F1 0,796) |
| GRPO con recompensas basadas en reglas | 0,97 (F1 0,867) |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra explícita; el modelo base tiene 1.700 millones de parámetros y el adaptador ocupa unos 0,1 GB. Con cuantización de 4 bits el peso del modelo ronda los 1-1,5 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el entrenamiento se realizó en una única T4 (unos 15 minutos). Para inferencia, cualquier GPU con al menos 4-6 GB de VRAM es suficiente; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, y también en CPU mediante la versión GGUF.
- Opciones de despliegue: Unsloth con `FastLanguageModel.from_pretrained(..., load_in_4bit=True)`; Ollama con la versión GGUF Q4_K_M; el formato GGUF permite también llama.cpp. No se documentan despliegues con vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de precisión: la versión GGUF Q4_K_M tiene una precisión medida de 0,91 en el total, inferior al 0,97 del adaptador original, según advierte la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión en total (CORD v2, 100 recibos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LoRA sobre Qwen3-1.7B) | 1,7B | No disponible (entrenado con 2.048) | 0,97 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-1.7B sin entrenar | 1,7B | No disponible | 0,69 | Apache 2.0 | Hugging Face |
| Claude Haiku 5.5 (con prompting) | No disponible | No disponible | 0,91 | Propietaria | API de Anthropic |
| Claude Sonnet 5.5 (con prompting) | No disponible | No disponible | 0,91 | Propietaria | API de Anthropic |
| Qwen3-8B afinado (profesor) | 8B | No disponible | 0,96 | Apache 2.0 | No disponible como artefacto público en la informacion proporcionada |
| `qwen3-1.7b-receipt-distilled-haiku` | 1,7B | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo relacionado del mismo autor) |
| `qwen3-vl-2b-receipt-extractor` | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo relacionado, con visión) |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con recibos de restaurante indonesios en rupias de CORD v2; el rendimiento en otros formatos de recibo, monedas o idiomas no está evaluado.
- El prompt debe usarse exactamente como se especifica en la model card, con la plantilla de chat de Qwen3, el modo de razonamiento desactivado (`enable_thinking=False`) y decodificación greedy; desviarse de esta configuración puede degradar los resultados.
- La versión GGUF Q4_K_M pierde precisión (0,91 frente a 0,97 en el total), según la propia advertencia del autor.
- Riesgo de alucinación en campos ausentes: aunque el modelo está entrenado para devolver `null`, los errores residuales incluyen confundir una línea de efectivo con el total.
- Sesgos y errores de etiquetado: el autor señala que parte de los errores restantes son ruido en las etiquetas de referencia, lo que limita el margen de mejora y sugiere que la precisión real puede variar en datos nuevos.
- Dependencia de una etapa previa de OCR: el modelo consume texto, no imágenes; los errores de OCR se propagan directamente a la extracción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B y el adaptador deben verificarse por separado en cuanto a sus términos de distribución.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni comunidad que reporte incidencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-extractor
- Versión GGUF para portátil: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-extractor-GGUF
- Modelo relacionado (destilado de Haiku): https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-distilled-haiku
- Modelo relacionado con visión: https://huggingface.co/chandranarvind/qwen3-vl-2b-receipt-extractor
- Repositorio con código, evaluador y predicciones: https://github.com/chandranarvind/receipt-extraction-slm
- Conjunto de datos CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
