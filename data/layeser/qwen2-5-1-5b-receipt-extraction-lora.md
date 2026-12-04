# layeser/qwen2.5-1.5b-receipt-extraction-lora

## Resumen

El modelo `layeser/qwen2.5-1.5b-receipt-extraction-lora` es un adaptador LoRA sobre `Qwen/Qwen2.5-1.5B-Instruct` especializado en extraccion de informacion estructurada a partir del texto OCR de tickets de compra. El adaptador ensena al modelo base a convertir el texto de un recibo en un objeto JSON con los items (nombre, cantidad, precio), subtotal, impuestos, servicio, total y datos de pago, siguiendo el esquema oficial del dataset CORD v2. Lo desarrolla Sekou Kaba (usuario `layeser`) como parte de un portfolio de fine-tuning de LLM.

La relevancia practica del adaptador es doble. Por un lado, mejora sustancialmente la calidad de la extraccion respecto al modelo base en zero-shot: el F1 de campo (exact match) pasa de 0,543 a 0,870 en el split de test de CORD v2 (100 recibos), y el porcentaje de recibos con todos los campos correctos sube del 0 % al 45 %. Por otro lado, reduce el tiempo de generacion por recibo de 1,97 s a 0,45 s en una RTX 5060 de portatil con batch 16, porque el adaptador produce JSON compacto con solo los campos presentes en lugar de imprimir todas las claves del esquema con valores nulos.

Se trata de un adaptador de aproximadamente 18,5 M de parametros entrenables (1,2 % del modelo base), con rango LoRA 16 y alpha 32, entrenado en unos 22 minutos en una GPU de portatil de 8 GB. El modelo base Qwen2.5-1.5B-Instruct aporta una ventana de contexto de 32 768 tokens y licencia Apache 2.0, lo que hace que el conjunto sea facil de desplegar en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5 B (modelo base) + 18,5 M entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el adaptador se entrenó en bf16 y el merge se hace en bf16 |
| Idiomas soportados | no disponible (los recibos de CORD v2 estan mayoritariamente en indonesio; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); se puede fusionar con el modelo base y exportar a otros formatos |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado sobre todas las proyecciones de atencion y MLP del transformer Qwen2.5-1.5B-Instruct. Supone 18,5 M de parametros entrenables, el 1,2 % del total del modelo. El entrenamiento se hizo en bf16 con gradient checkpointing, optimizador AdamW a tasa 2e-4 con decaimiento coseno y batch efectivo de 16, en aproximadamente 22 minutos sobre una GPU de portatil con 8 GB de VRAM.

Los datos provienen de CORD v2 (Park et al., 2019): 800 recibos de entrenamiento, 100 de validacion y 100 de test. Solo se usan las anotaciones: el texto de cada recibo se reconstruye a partir de las palabras anotadas (agrupadas por fila, de arriba abajo y de izquierda a derecha) y el objetivo es el parse oficial de CORD. La perdida se calcula unicamente sobre la respuesta, enmascarando el system prompt y el texto del recibo, de modo que el modelo aprende a responder y no a reproducir su entrada. Tras cada epoca se genera sobre los recibos de validacion y se conserva la epoca con mejor F1 de campo (epoca 3, 0,856), que despues se evalua una sola vez sobre test.

## Capacidades

- Extraccion de informacion estructurada: convierte texto OCR de tickets en JSON con items, subtotal, impuestos, servicio, total y datos de pago.
- Generacion de JSON compacto: solo emite las claves presentes en el recibo, omitiendo las ausentes.
- Copia literal de valores: conserva separadores y formato tal como aparecen impresos (por ejemplo, `75,000`).
- Razonamiento de schema: sigue un system prompt fijo que define las claves permitidas y su jerarquia (menu, sub_total, total).
- Generacion determinista: el ejemplo de uso emplea decodificacion greedy (`do_sample=False`), adecuada para extraccion reproducible.
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct: generacion de texto, conversacion multi-turno, soporte de tool calling, capacidades multilingues y contexto de 32 768 tokens. No se han validado especificamente sobre el adaptador.
- No soporta vision: trabaja sobre texto, no sobre imagenes de recibos.

## Casos de uso

- Digitalizacion de tickets en aplicaciones de finanzas personales: el adaptador recibe el texto OCR de un ticket y devuelve JSON con items y totales, listo para insertar en una base de datos de gastos. Su F1 de 0,870 en campos frecuentes lo hace util para nombres, cantidades, precios y totales.
- Automatizacion contable en pymes: procesar lotes de tickets escaneados para generar asientos con subtotal, impuestos y total. El JSON compacto reduce el coste de post-procesado y el tiempo de generacion (0,45 s por recibo en RTX 5060 de portatil, batch 16).
- Extraccion en el borde (edge) o en portatiles: al ser un adaptador de 18,5 M sobre un modelo de 1,5 B, puede ejecutarse en GPUs consumer de 8 GB, lo que permite desplegarlo en entornos sin infraestructura de servidor dedicada.
- Pipeline de conciliacion de pagos: extraer `cashprice`, `changeprice`, `creditcardprice` y `emoneyprice` para cruzar tickets con extractos bancarios, usando la copia literal de valores para preservar el formato original.
- Generacion de datasets etiquetados: usar el adaptador para pre-anotar grandes volumenes de tickets y revisar manualmente solo los casos dudosos, aprovechando el 45 % de recibos con todos los campos correctos como base de partida.
- Servicio de extraccion via API: el autor publica codigo de serving con FastAPI en su repositorio, lo que permite montar un endpoint que reciba texto OCR y devuelva JSON estructurado con el system prompt fijo del adaptador.
- Prototipado rapido en investigacion de document AI: como punto de partida para experimentar con esquemas alternativos, ya que el adaptador esta atado al esquema CORD y requiere nuevos ejemplos para nuevos campos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Modelo base zero-shot | Base + adaptador |
|---|---|---|
| Field F1 (micro, exact match) en CORD v2 test (100 recibos) | 0,543 | 0,870 |
| Recibos con todos los campos correctos | 0 % | 45 % |
| JSON valido | 99 % | 99 % |
| Tiempo de generacion por recibo (RTX 5060 laptop, batch 16) | 1,97 s | 0,45 s |

El model-index del autor declara un Field F1 (micro, exact match) de 0,87 sobre el split de test de CORD v2 (100 recibos), marcado como no verificado (`verified: false`). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5 B en bf16 ocupa aproximadamente 3 GB de pesos; con el adaptador fusionado el coste es el mismo que el del modelo base. En cuantizacion de 4 bits cabria en GPUs de 4-6 GB, aunque la informacion proporcionada no detalla cuantizaciones probadas.
- GPU recomendadas: el autor entreno en una GPU de portatil de 8 GB (RTX 5060) y midio la inferencia en la misma. Para produccion con mayor throughput, GPUs como A100, H100 o L40S permitirian lotes mayores.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores (RTX 3060, 4060, 5060, etc.). En GPUs de 4 GB requeriria cuantizacion.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `merge_and_unload()`. El autor publica codigo de serving con FastAPI. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible, aunque al ser un modelo de 1,5 B podria portarse a dichos motores.
- Latencia y throughput: 0,45 s por recibo en RTX 5060 de portatil con batch 16 (frente a 1,97 s del modelo base en las mismas condiciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-receipt-extraction-lora (este) | 1,5 B + 18,5 M LoRA | 32 768 | Texto OCR a JSON (CORD) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5 B | 32 768 | Generacion general | Apache 2.0 | Hugging Face |
| Donut (CORD) | no disponible en la informacion | no disponible | Imagen a JSON (CORD) | no disponible en la informacion | Hugging Face |

El autor advierte que el F1 del adaptador no es directamente comparable con el 84,1 publicado de Donut en CORD, porque Donut lee la imagen mientras que este modelo lee texto reconstruido a partir de las palabras anotadas. No se dispone de otros modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- No comparable con Donut: el adaptador trabaja sobre texto reconstruido de anotaciones, no sobre imagenes. Sobre salida OCR real se espera menor precision, ya que los errores de OCR no se vieron durante el entrenamiento.
- Puntos debiles: sub-items (opciones bajo un plato, con recall 0,19 para sus nombres) y campos raros (codigos de item, descuentos). Los campos frecuentes (nombres, cantidades, precios, totales, impuestos) superan 0,9.
- Un numero copiado no es un numero verificado: el autor recomienda cruzar totales (suma de items, impuestos) antes de usar la salida en produccion.
- Atado al esquema CORD: nuevos campos requieren nuevos ejemplos y un nuevo adaptador.
- Idiomas: no se declaran idiomas soportados; CORD v2 esta mayoritariamente en indonesio, por lo que el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el 99 % de JSON valido no implica que los valores sean correctos.
- Licencia: Apache 2.0, permite uso comercial, pero el dataset CORD v2 se distribuye bajo CC-BY-4.0, lo que conviene revisar si se redistribuyen datos derivados.
- Requiere usar exactamente el system prompt de entrenamiento; desviarse de el puede degradar la calidad de la extraccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/layeser/qwen2.5-1.5b-receipt-extraction-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Codigo de entrenamiento, evaluacion y serving: https://github.com/Layeser/ai-portfolio/tree/main/llm-finetuning
- Autor: https://layeser.github.io
