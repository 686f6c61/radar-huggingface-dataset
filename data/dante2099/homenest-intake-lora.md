# dante2099/homenest-intake-lora

## Resumen

homenest-intake-lora es un adaptador LoRA de clasificación de textos desarrollado por el usuario dante2099 sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su función es ordenar mensajes de atención al cliente en 13 etiquetas predefinidas (refund_damaged, refund_change_of_mind, refund_unclear, refund_status, order_help, policy_question, greeting, off_topic, other_customer_data, internal_info, admin_or_system, other_store y needs_person) dentro de un proyecto de agente de reembolsos llamado refundops-agent, donde HomeNest es una tienda ficticia de electrodomésticos.

El adaptador resuelve un problema acotado: la clasificación rápida y barata de la intención de un mensaje entrante en un flujo de soporte, para decidir si el sistema puede gestionarlo automáticamente o debe escalarlo. No es un modelo generativo de propósito general, sino un componente de enrutamiento entrenado con datos sintéticos y validado con métricas de clasificación. Su relevancia radica en que demuestra que un adaptador LoRA de rango 16 sobre un modelo de 0,5 mil millones de parámetros puede alcanzar un macro F1 de 0,958 en su conjunto de test, con un coste de entrenamiento de 3,6 minutos en una GPU de portátil de 8 GB.

El modelo se publica con licencia Apache 2.0 y solo declara inglés como idioma, aunque los datos de entrenamiento incluyen algo de hinglish. El repositorio ocupa 0,0 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | Adaptador LoRA de rango 16 sobre un modelo base de 0,5 mil millones de parámetros (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | Inglés (con presencia de hinglish en los datos de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre todas las capas lineales del modelo Qwen2.5-0.5B-Instruct, con la pérdida calculada únicamente sobre la etiqueta. El entrenamiento se realizó durante 3 épocas y tardó 3,6 minutos en una GPU de portátil de 8 GB. No se menciona el uso de RLHF ni DPO; se trata de un ajuste supervisado clásico sobre un conjunto de datos etiquetado.

Los datos de entrenamiento se generaron con qwen3:8b, que redactó 1.170 mensajes; el sistema real de intake de la aplicación los etiquetó y solo se conservaron los casos en que ambos coincidían: 788 ejemplos, divididos en 550 para entrenamiento, 119 para validación y 119 para test. El autor revisó manualmente todas las filas y corrigió 5 etiquetas. La innovación técnica destacable es el método de puntuación: la etiqueta se asigna por la probabilidad logarítmica de cada etiqueta tras el prompt de entrenamiento, sin muestreo, lo que hace la inferencia determinista y rápida.

## Capacidades

- Clasificación de mensajes de soporte al cliente en 13 etiquetas cerradas.
- Distinción entre tipos de reembolso (dañado, cambio de opinión, poco claro, estado).
- Detección de mensajes de saludo, fuera de tema, de otra tienda o que requieren atención humana.
- Identificación de solicitudes de datos de otros clientes o de información interna.
- Detección de mensajes administrativos o del sistema.
- Asignación de etiquetas con puntuación de confianza basada en log-probabilidad.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento generativo: es un clasificador, no un generador de respuestas.
- Capacidad multilingüe limitada al inglés y algo de hinglish.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Enrutamiento automático de tickets de soporte: el adaptador clasifica el mensaje entrante en una de las 13 etiquetas y permite dirigirlo al flujo adecuado (reembolso, consulta de pedido, política, escalado humano) sin intervención manual.
- Filtrado previo en un agente de reembolsos: el sistema solo confía en el adaptador para etiquetas que no mueven dinero (saludos, fuera de tema, preguntas de política, tipos de rechazo, otra tienda) con confianza igual o superior a 0,9, y nunca en mensajes que reportan un problema; así se automatiza una parte del triaje con bajo riesgo.
- Detección de mensajes fuera de alcance: identifica mensajes off_topic, other_store o admin_or_system para descartarlos o redirigirlos antes de que consuman recursos del agente principal.
- Protección de datos: la etiqueta other_customer_data permite marcar mensajes que contienen datos de terceros y evitar que se procesen en flujos automatizados.
- Escalado a humano: la etiqueta needs_person señala conversaciones que requieren intervención de una persona, lo que permite priorizar la cola de atención.
- Clasificación de bajo coste en entornos con recursos limitados: con 190 ms por mensaje en una GPU de portátil y unos 13 segundos en dos hilos de CPU, es viable en despliegues pequeños o en el borde.
- Prototipado de pipelines de intake: sirve como componente de referencia para validar arquitecturas de clasificación antes de invertir en un modelo mayor, como el propio qwen3:8b que se usó para generar los datos.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son los siguientes. La puntuación se obtiene por la probabilidad logarítmica de cada etiqueta tras el prompt de entrenamiento, sin muestreo.

| Modelo | Test split, 13 etiquetas | Golden set, 4 categorías |
|---|---|---|
| Qwen2.5-0.5B, un ejemplo por etiqueta | 48,7% | 35,9% |
| Este adaptador | 96,6% (macro F1 0,958) | 74,4% |
| qwen3:8b, intake completo | 100% por construcción | 89,7% |

El autor indica además que, aplicando la política de confianza (solo etiquetas que no mueven dinero, con confianza igual o superior a 0,9 y nunca en mensajes que reportan un problema), el adaptador procesó 56 de los 119 mensajes de test y acertó los 56. La latencia medida es de aproximadamente 190 ms por mensaje en una GPU de portátil y unos 13 segundos en dos hilos de CPU. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es pequeño y se carga sobre el modelo base Qwen2.5-0.5B-Instruct; en bfloat16 el modelo base ocupa aproximadamente 1 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor lo entrenó en una GPU de portátil de 8 GB. Para producción, una RTX 3060, RTX 4060 o superior es suficiente; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo, e incluso en CPU con latencia de unos 13 segundos por mensaje en dos hilos.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con transformers y peft; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible. El autor proporciona código de ejemplo con PeftModel y AutoModelForCausalLM.
- Latencia y throughput estimados: 190 ms por mensaje en GPU de portátil y aproximadamente 13 segundos por mensaje en dos hilos de CPU, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| homenest-intake-lora | Adaptador LoRA sobre 0,5B | No disponible | 96,6% en test de 13 etiquetas; macro F1 0,958 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct sin adaptador | 0,5B | No disponible | 48,7% en test de 13 etiquetas (un ejemplo por etiqueta) | Apache 2.0 | Hugging Face |
| qwen3:8b (intake completo) | 8B | No disponible | 100% en test por construcción; 89,7% en golden set de 4 categorías | No disponible | No disponible |

La comparación se limita a los datos aportados por el autor; no se dispone de información sobre otros adaptadores de clasificación comparables en la misma categoría.

## Limitaciones y advertencias

- Los mensajes de entrenamiento son sintéticos y más estrechos que el tráfico real; están centrados en una tienda ficticia (HomeNest) y el autor recomienda no usarlo para otros fines.
- El idioma principal es el inglés, con algo de hinglish; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El adaptador no sustituye al intake completo: el autor indica explícitamente que no es suficientemente bueno para reemplazarlo y que solo se le confían etiquetas que no mueven dinero, con confianza igual o superior a 0,9 y nunca en mensajes que reportan un problema.
- La puntuación de confianza solo tiene sentido con el prompt exacto de lora/common.py y el scorer de lora/evaluate.py del repositorio; usar otro prompt invalida la calibración.
- Riesgo de alucinación: al ser un clasificador por log-probabilidad, no genera texto libre, pero puede asignar etiquetas erróneas en mensajes ambiguos o fuera de la distribución de entrenamiento.
- Sesgos conocidos: no se documentan sesgos específicos, pero el conjunto de datos es sintético, de un solo dominio y generado por un modelo (qwen3:8b), lo que puede introducir sesgos de estilo y de distribución.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia que debe verificarse; el adaptador hereda las limitaciones del modelo base.
- Para producción: el repositorio no registra descargas ni validación externa; el rendimiento reportado procede únicamente del autor y de un conjunto de test de 119 ejemplos, por lo que la generalización a tráfico real no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/dante2099/homenest-intake-lora
- Repositorio del proyecto refundops-agent: https://github.com/Rohitsingh2129/refundops-agent
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
