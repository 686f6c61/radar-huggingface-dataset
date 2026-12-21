# Govind2818/adaption_multilingual_complaint_class

## Resumen

IndicResolve AI es un adaptador LoRA publicado por el usuario Govind2818 sobre el modelo base Qwen/Qwen3.5-2B, orientado a una tarea muy concreta: convertir una queja de cliente en un registro JSON estructurado para triaje de soporte. El adaptador clasifica intención, categoría, importe en rupias, sentimiento, prioridad, departamento y si requiere revisión humana, a partir de una única queja escrita en inglés, hinglish o manglish (hindi y malayo transcritos en alfabeto latino).

El modelo no es un modelo fundacional: es un adaptador PEFT de rango 16 entrenado mediante supervisión fina sobre un conjunto sintético de 1.200 ejemplos (400 por idioma, 12 intenciones). Su relevancia práctica está en que demuestra, con una evaluación independiente publicada por el autor, que un adaptador pequeño sobre un modelo de 2B puede elevar la validez de esquema JSON del 10% al 100% y la precisión de intención del 25,3% al 70,0% en el conjunto de test.

El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador en FP32 en formato safetensors; requiere cargar los pesos base de Qwen3.5-2B por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA de rango 16, alpha 32; el repo ocupa 0,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | Adaptador en FP32; la evaluacion publicada usa base en Q4_K_M (4 bits) |
| Idiomas soportados | Ingles, hinglish y manglish (hindi y malayo en alfabeto latino); la model card declara en, hi, ml pero con ejemplos en script latino |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-2B, un transformer causal de 2.000 millones de parametros. El entrenamiento uso precision mixta BF16 con pesos maestros LoRA en FP32, rango 16, alpha 32, sin dropout, tasa de aprendizaje 0,00005, planificador coseno y calentamiento del 10%. Se realizaron tres epocas de ajuste supervisado sobre un dataset sintetico generado con asistencia de IA (v2) de 1.200 ejemplos, 400 por idioma, cubriendo 12 intenciones y construido a partir de 360 frases nucleo con variaciones de tono, importe y saludo.

El autor indica que AutoScientist entreno sobre las columnas originales de prompt y completion sin expansion adicional, y que se conservaron las etiquetas originales porque 119 salidas mejoradas fallaron las comprobaciones de objeto JSON o de esquema en una auditoria posterior. Adaption reporto una tasa de victoria cara a cara redondeada del 90% para el modelo adaptado frente al 10% del base, aunque la evaluacion independiente mide precision de tarea, no preferencia.

## Capacidades

- Generacion de texto con salida restringida a un objeto JSON de ocho campos: language, category, intent, amount_inr, sentiment, priority, department y human_review.
- Clasificacion de intenciones de queja en 12 categorias (duplicate_charge, debited_but_not_received, refund_delayed, unauthorized_transaction, payment_failed, missing_delivery, damaged_product, wrong_product, login_issue, cancel_subscription, poor_service, unclear).
- Extraccion de importes en rupias, incluidos numeros escritos en palabras, pagos intentados y precios disputados; devuelve null si el importe falta o es ambiguo.
- Enrutamiento automatico a departamento y prioridad segun reglas incluidas en el prompt.
- Deteccion de sentimiento (neutral, concerned, frustrated) y marca de revision humana para prioridad alta o casos poco claros.
- Soporte multilingue limitado a ingles, hinglish y manglish en alfabeto latino.
- Modo thinking desactivado en la evaluacion publicada (enable_thinking=False); no se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Triaje de quejas de pago: el modelo convierte una queja como "my card payment failed and my balance did not change" en un registro con intent payment_failed, departamento payment_operations y prioridad medium, listo para encolar en el sistema de tickets.
- Clasificacion de disputas de facturacion: extrae el importe en rupias de cargos duplicados o precios de plan disputados y lo normaliza a entero, lo que permite priorizar por impacto economico.
- Enrutamiento automatico a departamentos: las reglas de routing incluidas en el prompt asignan cada intencion a payment_operations, refund_support, fraud_review, order_support, account_support, subscription_support, customer_care o general_support.
- Deteccion de fraude preliminar: la intencion unauthorized_transaction se marca con prioridad high y human_review true, lo que permite escalar a revision humana antes de cualquier accion financiera.
- Analisis de sentimiento en encuestas y correos: el campo sentiment distingue neutral, concerned y frustrated para segmentar colas de atencion al cliente.
- Normalizacion de datos para analitica: la salida JSON con esquema fijo (100% de validez en la evaluacion publicada) se puede ingerir directamente en un pipeline de agregacion sin reparacion posterior.
- Prototipado de soporte multilingue en India: al cubrir ingles, hinglish y manglish, sirve para entornos donde los clientes escriben en script latino aunque su idioma nativo sea hindi o malayo.

## Benchmarks y rendimiento

Evaluacion independiente publicada por el autor con base Qwen3.5-2B en Q4_K_M, llama.cpp b13407 sobre Vulkan, decodificacion greedy, thinking off, limite de 256 tokens y sin reparacion de JSON. El conjunto de test tiene 150 casos y el de desafio 87.

| Metrica | Test base | Test tuned | Challenge base | Challenge tuned |
|---|---:|---:|---:|---:|
| Precision de intencion | 25,3% | 70,0% | 27,6% | 63,2% |
| F1 macro de intencion | 0,265 | 0,696 | 0,257 | 0,626 |
| Esquema valido | 10,0% | 100% | 8,0% | 100% |
| Ocho campos correctos | 0% | 52,0% | 0% | 48,3% |
| Precision de importe cuando existe | 100% | 95,8% | 84,4% | 87,5% |
| Recall de revision humana | 100% | 72,9% | 81,8% | 81,8% |
| Intencion en ingles | 40,0% | 92,0% | 41,4% | 79,3% |
| Intencion en hinglish | 20,0% | 60,0% | 27,6% | 75,9% |
| Intencion en manglish | 16,0% | 58,0% | 13,8% | 34,5% |

Ambos modelos devolvieron JSON sintacticamente valido en todos los casos. La validez de esquema comprueba claves, tipos y etiquetas permitidas; el match exacto exige que todos los valores esperados coincidan. El conjunto de test comparte algunas senales de sentimiento y patrones de saludo con el entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador en FP32 ocupa 0,1 GB; sumado al base Qwen3.5-2B, la inferencia en Q4_K_M cabe en GPUs consumer de 4-6 GB y en BF16/FP16 requiere aproximadamente 4-5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para el base de 2B en cuantizacion 4 bits; para BF16 se recomienda al menos 8 GB. No se reportan pruebas en A100 o H100.
- Cabe en GPU consumer: si, con el base cuantizado a Q4_K_M o similar.
- Opciones de despliegue: PEFT con transformers, accelerate y torch (documentado en la model card); llama.cpp b13407 sobre Vulkan (usado en la evaluacion publicada); no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. La unica comparacion publicada es frente al modelo base sin adaptar (Qwen3.5-2B), cuyos resultados aparecen en la tabla de benchmarks. No se dispone de datos de otros adaptadores de clasificacion de quejas o de modelos de extraccion JSON de tamano similar para establecer una comparativa fiable.

## Limitaciones y advertencias

- Uso previsto solo para investigacion offline y triaje asistido por humanos; no debe usarse como unico criterio para escalado ni para decisiones financieras.
- El modelo fallo 13 de las 48 revisiones humanas requeridas en el conjunto de test, incluidas dos transacciones no autorizadas; las marcas de revision humana no son fiables por si solas.
- Las reglas de revision humana del prompt son ficticias, segun el propio autor.
- No se documenta comportamiento con quejas en script nativo (devanagari, malayalam), con multiples problemas en un mismo mensaje ni con entradas fuera de las 12 intenciones cubiertas.
- El recall de revision humana cae del 100% al 72,9% en test tras el ajuste, y la precision de importe baja del 100% al 95,8%.
- El rendimiento en manglish es bajo (34,5% en el conjunto de desafio), muy por debajo del ingles (79,3%).
- El conjunto de test comparte senales de sentimiento y patrones de saludo con el entrenamiento, lo que puede inflar las metricas.
- La licencia es "other" sin terminos detallados en la informacion disponible; conviene revisar las condiciones antes de uso comercial.
- El adaptador requiere cargar los pesos base de Qwen3.5-2B por separado y el tokenizador del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Govind2818/adaption_multilingual_complaint_class
- Pesos del adaptador: https://huggingface.co/Govind2818/adaption_multilingual_complaint_class/tree/main
- Codigo y datos: https://github.com/Govii06/IndicResolve-AI
- Benchmark emparejado: https://github.com/Govii06/IndicResolve-AI/blob/main/runs/qwen35-q4/RESULTS.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Base cuantizada usada en la evaluacion: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF/tree/f6d5376be1edb4d416d56da11e5397a961aca8ae
