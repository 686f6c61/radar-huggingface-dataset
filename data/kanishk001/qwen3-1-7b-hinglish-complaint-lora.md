# kanishk001/qwen3-1.7b-hinglish-complaint-lora

## Resumen

`qwen3-1.7b-hinglish-complaint-lora` es un adaptador LoRA sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario kanishk001 (Kanishk Kushwaha) como parte de una asignación de Digital Darwin. Su propósito es muy concreto: convertir un mensaje de queja de un servicio de reparto de comestibles, escrito en inglés o en hinglish, en un objeto JSON estructurado con los campos `intent`, `sentiment`, `order_id`, `product_name`, `city` y `amount_inr`, usando `null` cuando el dato no aparece.

El modelo resuelve una tarea de extracción de información (information extraction) orientada a producción: transformar texto libre, ruidoso y multilingüe en datos estructurados consumibles por un sistema de tickets o CRM. La relevancia es práctica: el hinglish es un registro muy frecuente en atención al cliente en India y apenas está cubierto por los modelos generalistas, y un adaptador pequeño permite obtener JSON fiable sin desplegar un modelo grande.

Arquitectura y tamaño corresponden al modelo base (Qwen3-1.7B, transformer denso de aproximadamente 1.700 millones de parámetros), y el adaptador LoRA añade un peso mínimo sobre el repositorio (0,1 GB). La licencia es Apache 2.0 tanto en el adaptador como en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) con adaptador LoRA PEFT |
| Parametros totales | Aproximadamente 1.700 millones en el modelo base; el adaptador LoRA es de rango 16 sobre q/k/v/o/gate/up/down |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible; el entrenamiento se realizo en fp16 sobre una T4 de Colab |
| Idiomas soportados | Ingles (en) e hindi/hinglish (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso de la familia Qwen3. El LoRA usa rango 16, alpha 32 y dropout 0,05, y se inyecta en las proyecciones q, k, v, o, gate, up y down. El entrenamiento se hizo durante 2 epochs con learning rate 2e-4 y scheduler coseno, calculando la pérdida únicamente sobre los tokens de la respuesta (loss on answer tokens only), lo que concentra el aprendizaje en el JSON de salida y no en el prompt.

El conjunto de datos son 1.600 mensajes sintéticos, aproximadamente un 40 % en hinglish, generados de forma artificial (el autor indica explícitamente que todos los datos son inventados). El entrenamiento se ejecutó en una GPU T4 gratuita de Colab en fp16. No se menciona RLHF, DPO ni preferencias; es un ajuste supervisado puro de extracción de información.

## Capacidades

- Extracción de información estructurada: genera JSON con los campos `intent`, `sentiment`, `order_id`, `product_name`, `city` y `amount_inr`.
- Manejo de hinglish e inglés: entrenado específicamente sobre mensajes de queja en ambos registros.
- Salida JSON válida: el autor reporta un 100 % de JSON válido en su conjunto de evaluación.
- Relleno de campos ausentes con `null`, lo que facilita el consumo downstream.
- Tarea acotada a quejas de reparto de comestibles; no está pensado como modelo generalista.
- No se menciona soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Clasificación automática de tickets de atención al cliente: el modelo convierte el mensaje del cliente en un JSON con intención y sentimiento, que se puede enrutar a la cola adecuada sin intervención humana.
- Extracción de entidades de pedido en un CRM: `order_id`, `product_name`, `city` y `amount_inr` quedan listos para rellenar formularios o bases de datos.
- Análisis de sentimiento en mercados con hinglish: permite medir la satisfacción de clientes indios que mezclan hindi e inglés, un registro poco cubierto por modelos generales.
- Automatización de reembolsos: si el JSON detecta una queja con importe (`amount_inr` no nulo) e intención de reembolso, se puede disparar un flujo de devolución.
- Enriquecimiento de logs y conversaciones históricas: procesar en lote conversaciones de chat para extraer métricas agregadas por ciudad, producto o importe.
- Prototipado rápido en entornos con hardware limitado: al ser un adaptador sobre un modelo de 1,7B, se puede servir en una GPU de consumo para validar el pipeline antes de escalar.
- Filtrado y priorización de quejas: el campo `sentiment` permite ordenar por urgencia los mensajes entrantes.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre su conjunto de validación:

| Modelo | JSON valido | F1 de campos (micro) | Exact match |
|---|---|---|---|
| Qwen3-1.7B base (sin ajuste) | 99,5 % | 0,805 | 38,0 % |
| Qwen3-1.7B + LoRA (este adaptador) | 100,0 % | 0,987 | 94,5 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 1,7B en fp16 ocupa aproximadamente 3,4 GB de pesos; con overhead de inferencia, unos 4-5 GB. En cuantización de 8 bits o 4 bits bajaría a 2-3 GB, aunque el autor no publica cuantizaciones GGUF.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el propio autor entrenó en una T4 de Colab, por lo que la inferencia cabe holgadamente en T4, RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 o superiores con fp16.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, TGI y llama.cpp si se fusiona y convierte el adaptador (no se proporciona GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-hinglish-complaint-lora | 1,7B + LoRA | No disponible | Extracción JSON de quejas en hinglish | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-1.7B base | 1,7B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA especializados en extracción | Variable | Variable | Extracción de entidades | Variable | Hugging Face |

La comparación directa con alternativas concretas no está disponible en la informacion proporcionada; el único punto de referencia publicado es el propio modelo base sin ajuste, que obtiene 0,805 de F1 frente a 0,987 del adaptador.

## Limitaciones y advertencias

- El entrenamiento usa 1.600 mensajes sintéticos generados artificialmente; el rendimiento en quejas reales puede degradarse por dominio y estilo.
- El alcance es muy estrecho: solo quejas de reparto de comestibles en inglés o hinglish; fuera de ese dominio la calidad no está garantizada.
- Riesgo de alucinación en campos como `order_id` o `amount_inr` si el texto no los contiene de forma explícita; el modelo está entrenado para devolver `null`, pero no hay garantía absoluta.
- No hay información sobre sesgos demográficos o lingüísticos más allá del conjunto sintético.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-1.7B, que también es Apache 2.0 según la información disponible.
- No se publican cuantizaciones GGUF ni versiones fusionadas, lo que obliga a cargar el adaptador con PEFT o a fusionarlo manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/kanishk001/qwen3-1.7b-hinglish-complaint-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repos de proyecto ni demos adicionales en la informacion disponible.
