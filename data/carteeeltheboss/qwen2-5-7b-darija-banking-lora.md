# carteeeltheboss/qwen2.5-7b-darija-banking-lora

## Resumen

El modelo `qwen2.5-7b-darija-banking-lora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, desarrollado por el usuario carteeeltheboss. Su propósito es especializar al modelo en la extracción estructurada de información de incidentes bancarios a partir de mensajes en dariya marroquí (en escritura árabe y en arabizi) y en francés. El adaptador devuelve un indicador `in_scope` y ocho campos propuestos en formato JSON que la aplicación bancaria valida y procesa.

El problema que resuelve es acotado pero concreto: convertir lenguaje natural coloquial y multilingüe (dariya, arabizi, francés) en datos estructurados y validables para un flujo de atención de incidencias (tarjetas perdidas o robadas, tarjetas retenidas por cajeros, transacciones no reconocidas y transferencias fallidas). La relevancia es la mejora medida frente al modelo base en una tarea de extracción de esquema estricto, especialmente en arabizi, donde la precisión de campo sube de 44,90% a 77,55%.

El adaptador tiene un tamaño de repositorio de 0,2 GB, lo que corresponde únicamente a los pesos LoRA (no a los pesos completos del modelo base de 7B, que deben cargarse por separado). Está publicado en formato PEFT/safetensors y se evaluó sobre ejemplos sintéticos de hackathon, no sobre mensajes reales de clientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible para el adaptador; modelo base con 7B (según denominación del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; heredada del modelo base Qwen2.5-7B-Instruct (no confirmada aquí) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 con doble cuantización; inferencia evaluada en 4-bit; el adaptador en sí son pesos LoRA en safetensors |
| Idiomas soportados | Árabe (dariya marroquí en escritura árabe y arabizi) y francés |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json, formato PEFT |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-7B-Instruct, un transformer decoder-only, mediante LoRA con rango 16 y alpha 32, dropout 0. El entrenamiento se realizó durante una época sobre 500 ejemplos de entrenamiento seleccionados de forma reproducible, con 125 pasos de optimizador y semilla 42. Se empleó cuantización 4-bit NF4 con doble cuantización, cómputo en FP16 sobre una GPU Tesla T4, gradient checkpointing y AdamW de 8 bits con tasa de aprendizaje 2e-4. El tamaño de lote por dispositivo fue de uno con cuatro pasos de acumulación de gradiente.

La función de pérdida cubre únicamente los tokens JSON del asistente, lo que concentra el aprendizaje en la salida estructurada. El ejemplo de entrenamiento formateado más largo fue de 492 tokens. La innovación técnica destacable no es arquitectónica sino de especialización: el adaptador transforma una tarea de extracción de esquema con validación posterior en la aplicación, y el autor reporta que la tasa de alucinación bajó de 13,79% a 0,00% en el conjunto de desarrollo.

## Capacidades

- Extracción de información estructurada: devuelve un flag `in_scope` y ocho campos propuestos en JSON a partir de mensajes de incidencia bancaria.
- Cobertura de tipologías de incidencia: tarjeta perdida, tarjeta robada, tarjeta retenida por cajero, transacción no reconocida y transferencia fallida.
- Multilingüe dentro del dominio: dariya en escritura árabe, arabizi y francés.
- Salida JSON consistente: 0 fallos de parseo JSON en 30/30 ejemplos evaluados.
- Razonamiento limitado al dominio: no se documentan capacidades generales de código, matemáticas o agentes más allá de la extracción.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta modo thinking, visión ni audio.
- Integración con flujo de agente: el autor reporta resultados del adaptador dentro de un agente bancario con reglas, prompt de copia de spans y recuperación solo de entrenamiento.

## Casos de uso

- Clasificación y extracción de incidencias en atención al cliente: el adaptador recibe el mensaje del cliente en dariya, arabizi o francés y devuelve JSON con los campos de la incidencia, que la aplicación valida antes de actuar. Es adecuado por su alta consistencia de esquema (0 fallos de parseo en la evaluación).
- Triaje de tarjetas perdidas o robadas: el modelo marca `in_scope` y propone los campos de la tarjeta y el tipo de incidente, permitiendo al backend priorizar el bloqueo de tarjeta mediante política determinista.
- Detección de transacciones no reconocidas: extrae los datos de la transacción descrita por el cliente para que el sistema la coteje con el historial, reduciendo la entrada manual.
- Gestión de transferencias fallidas: el adaptador estructura la información de la transferencia fallida para que la aplicación calcule estado y campos faltantes.
- Normalización de arabizi a campos estructurados: el mayor salto de precisión se dio en arabizi (44,90% a 77,55%), por lo que es el escenario donde más aporta frente al modelo base.
- Preprocesado en pipelines de backoffice bancario: al devolver JSON validable, puede insertarse como paso previo a sistemas de ticketing o CRM sin intervención humana en la extracción.
- Prototipado de asistentes multilingües en marruecos: sirve como base para experimentar con flujos de atención en dariya y francés antes de desplegar sobre datos reales.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 30 ejemplos de desarrollo congelados, misma prompt, cuantización 4-bit, decodificación greedy y lote de cinco. El evaluador oficial puntuó las predicciones validadas contra esquema.

| Metrica | Qwen original | Con LoRA |
|---|---:|---:|
| Puntuación oficial | 78,79/100 | 94,35/100 |
| Precisión de campo | 75,93% | 91,98% |
| Coincidencia exacta | 43,33% | 73,33% |
| Tasa de alucinación | 13,79% | 0,00% |
| F1 de campos faltantes | 76,92% | 92,31% |
| Precisión de estado | 80,00% | 96,67% |
| Fallos de parseo JSON | 0/30 | 0/30 |
| Tiempo de generación por ejemplo (amortizado) | 3,32 s | 3,92 s |

Desglose por idioma o variante (grupos pequeños):

| Variante | Casos | Qwen original | Con LoRA |
|---|---:|---:|---:|
| Arabizi | 9 | 44,90% | 77,55% |
| Dariya en escritura árabe | 13 | 84,29% | 97,14% |
| Francés | 8 | 97,67% | 100,00% |

En el flujo de agente bancario, ambas configuraciones puntuaron 100/100 en los 22 casos de desarrollo emparejados completados antes de detener la ejecución del adaptador para la demo. El modelo original con el flujo puntuó 100/100 en los 30 casos y en los 34 casos no vistos del repositorio. El rendimiento del adaptador en esos casos no vistos y en el test oculto oficial no se ha medido.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB; requiere cargar el modelo base Qwen2.5-7B-Instruct completo.
- VRAM estimada para inferencia en 4-bit: en torno a 5-6 GB para los pesos cuantizados, más overhead de contexto y activaciones (estimación orientativa, no reportada por el autor).
- GPU de entrenamiento documentada: Tesla T4 (16 GB), suficiente para QLoRA 4-bit con gradient checkpointing.
- GPU recomendadas para inferencia: cualquiera con al menos 8-12 GB de VRAM para 4-bit; A100 o H100 para mayor throughput y contexto largo.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más en cuantización 4-bit (estimación orientativa).
- Opciones de despliegue: PEFT sobre transformers; el autor documenta un script `predict.py` con carga del adaptador. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia: 3,92 s por ejemplo amortizado en el entorno del autor (Tesla T4, 4-bit, greedy); el adaptador añadió aproximadamente un 18% de tiempo frente al modelo base en esa ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-darija-banking-lora (este) | LoRA sobre 7B | No disponible | Extracción de incidencias bancarias en dariya/arabizi/francés | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible en esta ficha | Modelo generalista multilingüe | No disponible en esta ficha | Hugging Face |
| Otros adaptadores dariya | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores de dariya en la información proporcionada. La comparación directa más fiable es contra el propio modelo base, con los resultados de la tabla de benchmarks.

## Limitaciones y advertencias

- Evaluado únicamente sobre declaraciones sintéticas de hackathon; el rendimiento en mensajes reales de clientes no está verificado.
- La resistencia a prompt injection no está verificada; el autor recomienda mantener permisos bancarios y ejecución de herramientas bajo política determinista de la aplicación.
- El rendimiento del adaptador en los 34 casos no vistos del repositorio y en el test oculto oficial no se ha medido.
- Los grupos por idioma son pequeños (9, 13 y 8 casos), por lo que las cifras por variante tienen alta incertidumbre estadística.
- Licencia no especificada: no se puede confirmar el uso comercial.
- Dominio muy restringido: no cubre otras tareas bancarias ni lenguaje general fuera de la extracción de incidencias.
- Riesgo de alucinación reducido en el conjunto evaluado (0,00%), pero no garantizado en producción.
- Idiomas limitados a árabe (dariya/arabizi) y francés; no se documenta castellano ni otros idiomas.
- Dependencia del prompt y del manejo de esquema del proyecto original para reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/carteeeltheboss/qwen2.5-7b-darija-banking-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Métricas standalone: metrics/standalone.json (referenciado en la model card, dentro del repositorio)
- Métricas del flujo de agente: metrics/agent_workflow.json (referenciado en la model card, dentro del repositorio)
- Configuración de entrenamiento: metrics/training_config.json (referenciado en la model card, dentro del repositorio)
