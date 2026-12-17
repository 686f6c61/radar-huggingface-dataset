# chandranarvind/qwen3-1.7b-receipt-distilled-haiku

## Resumen

`qwen3-1.7b-receipt-distilled-haiku` es un adaptador LoRA sobre Qwen3-1.7B, desarrollado por el usuario chandranarvind, especializado en la extracción de informacion estructurada de recibos (lineas de producto, subtotal, impuestos y total) en formato JSON. El modelo resuelve el problema de generar datos de entrenamiento para tareas de extraccion documental cuando no se dispone de etiquetas humanas: en lugar de anotar manualmente, se utilizo Claude Haiku 5.5 como profesor para etiquetar 800 recibos del dataset CORD v2, y un estudiante de 1.7B se entreno sobre esas etiquetas.

El resultado es un adaptador de rango 8 que, segun la model card, alcanza una precision total de 0.95 en 100 recibos de test reservados de CORD v2, superando al propio profesor (0.91) y quedando a 1-2 puntos del modelo entrenado con etiquetas humanas (0.96-0.97). Es relevante como receta reproducible de destilacion black-box para modelos pequenos de extraccion, con codigo, harness de evaluacion y predicciones publicadas en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA |
| Parametros totales | 1.7B (modelo base); adaptador LoRA de rango 8 sobre proyecciones de atencion y MLP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima usada en entrenamiento); contexto nativo de Qwen3-1.7B no especificado en la informacion disponible |
| Tipos de cuantizacion | 4-bit QLoRA para entrenamiento; cuantizacion de inferencia no especificada (el modelo hermano con etiquetas humanas tiene version GGUF) |
| Idiomas soportados | Ingles e indonesio (receipts en rupias indonesias); la model card lista `en` e `id` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8, alpha 8 y dropout 0, aplicado sobre todas las proyecciones de atencion y MLP (q, k, v, o, gate, up, down) de Qwen3-1.7B cargado en 4 bits con Unsloth (QLoRA). El entrenamiento se realizo durante 2 epocas con learning rate 2e-4, 10 pasos de warmup, batch efectivo de 8 (2 por dispositivo x 4 de acumulacion de gradientes), longitud maxima de secuencia de 2.048 tokens y perdida calculada unicamente sobre la respuesta del asistente. Todo el entrenamiento se ejecuto en una unica GPU T4.

La innovacion principal es el metodo de destilacion: Claude Haiku 5.5 etiqueto los 800 recibos de entrenamiento de CORD v2 usando exactamente el mismo prompt con el que se entrena al estudiante, sin intervencion de etiquetas humanas. El estudiante aprendio a fijar el formato JSON y las convenciones de rupias (por ejemplo, 60.000 interpretado como 60000) de forma mas consistente que el propio profesor mediante prompting. La evaluacion se realizo sobre 100 recibos de test reservados de CORD v2 con etiquetas humanas, de modo que las etiquetas del profesor nunca tocaron el conjunto de evaluacion.

## Capacidades

- Extraccion de informacion estructurada de texto de recibos a JSON con claves fijas: `items` (name, qty, price), `subtotal`, `tax` y `total`.
- Generacion de salida JSON valida (100% de validez JSON reportada en la evaluacion).
- Manejo de convenciones numericas de rupias indonesias (puntos como separador de miles).
- Uso de `null` para campos ausentes en el recibo.
- Soporte de modo de razonamiento desactivado (`enable_thinking=False`) con decodificacion greedy.
- Capacidad conversacional y de generacion de texto heredada del modelo base Qwen3-1.7B.
- No se reporta soporte de tool calling, vision, audio ni capacidades de agente especificas en la informacion disponible.

## Casos de uso

- Digitalizacion de recibos de restaurantes indonesios: el modelo convierte el texto OCR de un recibo en JSON estructurado con lineas de producto, subtotal, impuestos y total, listo para ingesta en un sistema de contabilidad. Es adecuado porque fue entrenado y evaluado especificamente sobre CORD v2 con rupias.
- Pipeline de extraccion documental sin etiquetas humanas: sirve como receta de referencia para equipos que necesitan entrenar un extractor estrecho cuando no tienen anotadores disponibles, usando un LLM frontera como profesor.
- Procesamiento por lotes en hardware modesto: al ser un modelo de 1.7B con adaptador LoRA, puede ejecutarse en una GPU consumer o incluso en CPU con cuantizacion, lo que permite procesar volumenes grandes de recibos sin infraestructura dedicada.
- Validacion y control de calidad en sistemas de gastos: el JSON de salida con `null` para campos ausentes permite detectar recibos incompletos o mal escaneados antes de aprobar un reembolso.
- Integracion en aplicaciones de finanzas personales: extraccion automatica de totales e impuestos para categorizar gastos y generar informes mensuales a partir de fotos o escaneos de recibos.
- Extraccion de lineas de producto para analitica de consumo: la salida `items` con nombre, cantidad y precio permite construir historicos de compra y analisis de precios por producto.
- Referencia academica y de investigacion: el codigo, el harness de evaluacion, las etiquetas del profesor y las predicciones crudas estan publicados en GitHub, lo que lo convierte en un caso reproducible para estudiar destilacion black-box y el techo de ruido de etiquetas.

## Benchmarks y rendimiento

Resultados sobre 100 recibos de test reservados de CORD v2 (etiquetas humanas para evaluacion):

| Modelo | Total | Subtotal | Tax | Item-name F1 | Etiquetas de entrenamiento |
|---|---|---|---|---|---|
| Claude Haiku 5.5, con prompt (profesor) | 0.91 | 0.93 | 0.97 | 0.854 | n/a |
| Este modelo (estudiante) | 0.95 | 0.95 | 0.97 | 0.844 | Claude Haiku 5.5 |
| Misma receta (rango 8) con etiquetas humanas | 0.96 | 0.98 | 0.98 | 0.888 | Humanos (CORD) |
| qwen3-1.7b-receipt-extractor (rango 16) | 0.97 | 0.97 | 0.98 | 0.869 | Humanos (CORD) |

Validez JSON: 100%. Los 5 totales erroneos del estudiante corresponden a recibos dificiles o etiquetas gold incorrectas, segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en 4 bits ocupa aproximadamente 1-1.5 GB de pesos; con overhead de contexto y KV cache, se estima un uso de 2-4 GB de VRAM. No se proporciona una cifra oficial en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en una unica GPU T4. Para inferencia, cualquier GPU con al menos 4 GB de VRAM es suficiente; se recomiendan T4, RTX 3060, RTX 4090 o superiores para mayor throughput.
- Cabe en GPU consumer: si, en GPUs con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060).
- Opciones de despliegue: Unsloth con `load_in_4bit=True` (metodo documentado en la model card); transformers; el modelo hermano con etiquetas humanas dispone de version GGUF para llama.cpp/Ollama, pero este adaptador no tiene GGUF publicado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Total (CORD v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (distilled Haiku) | 1.7B + LoRA rango 8 | 2.048 (entrenamiento) | 0.95 | Apache 2.0 | Hugging Face, adaptador LoRA |
| qwen3-1.7b-receipt-extractor | 1.7B + LoRA rango 16 | 2.048 (entrenamiento) | 0.97 | Apache 2.0 | Hugging Face, con version GGUF |
| Claude Haiku 5.5 (prompt) | No disponible | No disponible | 0.91 | Propietaria | API de Anthropic |
| Receta rango 8 con etiquetas humanas | 1.7B + LoRA rango 8 | 2.048 | 0.96 | Apache 2.0 | No publicada como modelo independiente |

## Limitaciones y advertencias

- Entrenado y evaluado solo con recibos de restaurantes indonesios (CORD v2, rupias); otros paises, monedas y disenos no estan probados.
- La mayoria de los errores restantes son lineas de pago: el efectivo entregado o el cambio se confunden con el total.
- Aproximadamente el 3% de las etiquetas de CORD parecen incorrectas (27 de 800 totales de entrenamiento discrepaban con un modelo profesor fuerte), lo que fija un techo de ruido de etiquetas cerca de 1.0.
- Evaluado en 100 recibos: cada recibo equivale a 1 punto porcentual, por lo que diferencias inferiores a unos 3 puntos estan dentro del ruido. La ventaja estudiante vs profesor (0.95 vs 0.91) esta en el limite de esa significancia; la diferencia estudiante vs etiquetas humanas (0.95 vs 0.96) no es significativa.
- La entrada es texto de recibo; la evaluacion uso palabras OCR limpias de CORD, por lo que un paso OCR real anadira errores.
- El modelo requiere usar el prompt exacto de entrenamiento y el chat template con thinking desactivado (`enable_thinking=False`) y decodificacion greedy; desviarse de estas condiciones puede degradar la calidad de la salida.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del dataset CORD v2 (CC-BY-4.0) y del modelo base Qwen3-1.7B.

## Enlaces

- Hugging Face: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-distilled-haiku
- GitHub (codigo, harness de evaluacion, etiquetas del profesor y predicciones): https://github.com/chandranarvind/receipt-extraction-slm
- Modelo hermano con etiquetas humanas: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-extractor
- Version GGUF del modelo hermano: https://huggingface.co/chandranarvind/qwen3-1.7b-receipt-extractor-GGUF
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
