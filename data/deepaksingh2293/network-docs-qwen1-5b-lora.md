# deepaksingh2293/network-docs-qwen1.5b-lora

## Resumen

Network Docs Qwen2.5-1.5B LoRA es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario deepaksingh2293. Su objetivo es mejorar el uso de contexto recuperado de documentación de red en un sistema RAG completamente local, orientado a automatización de redes y resolución de problemas (troubleshooting). El modelo base permanece congelado y solo se entrena un adaptador pequeño de 8,4 MB.

El adaptador se entrenó con 1.175 ejemplos filtrados (1.057 de entrenamiento y 118 de validación) construidos a partir de fragmentos de documentación local de Cisco y fuentes públicas de internet (RFCs de IETF y documentación pública de Juniper, Arista, Fortinet y Palo Alto). El proyecto se presenta explícitamente como un artefacto experimental, no como un modelo de producción: en la evaluación A/B realizada, el formato de citación no se aprendió de forma fiable y falló la honestidad ante preguntas fuera de alcance.

Es relevante como ejemplo reproducible de ajuste fino ligero (LoRA) para RAG local en un dominio técnico concreto, con guía de entrenamiento paso a paso, procedencia de datos documentada y un informe A/B honesto sobre sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (adaptador de 8,4 MB; el modelo base Qwen2.5-1.5B-Instruct tiene 1.500 millones de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el autor menciona conversión a GGUF como opción de despliegue) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. La configuración LoRA utilizada es r=8, alpha=16, dropout=0.05, con proyecciones objetivo q/k/v/o, semilla 42, 150 pasos de entrenamiento y precisión float32 en CPU. La pérdida evolucionó de 3,0789 a 2,0959 (media de las últimas 10 iteraciones: 2,22333).

El conjunto de datos consta de 1.175 ejemplos filtrados (1.057 de entrenamiento y 118 de validación) generados a partir de fragmentos de documentación local de Cisco y fuentes públicas (RFCs de IETF y documentación pública de Juniper, Arista, Fortinet y Palo Alto), con un manifiesto de procedencia. Los documentos de muestra (SAMPLE) se excluyeron. El JSONL del dataset no se publica porque contiene texto derivado de proveedores. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de texto y respuesta a preguntas sobre documentación de red.
- Uso de contexto recuperado en pipelines RAG (recuperación aumentada por generación) locales.
- Automatización de redes y resolución de problemas (troubleshooting) como dominio objetivo del ajuste.
- Capacidad de razonamiento heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente de documentación de red en local: el adaptador se carga con PEFT sobre Qwen2.5-1.5B-Instruct para responder consultas sobre configuración y operación de equipos Cisco, Juniper, Arista, Fortinet y Palo Alto usando fragmentos recuperados de documentación propia, sin salida a internet.
- Resolución de incidencias en entornos aislados: al ser un sistema RAG completamente local, es adecuado para operadores de red que no pueden enviar documentación sensible a servicios en la nube.
- Prototipado de pipelines RAG de dominio específico: sirve como plantilla reproducible para ajustar adaptadores LoRA pequeños sobre modelos de 1,5B con datos propios y medir el efecto del ajuste con una evaluación A/B.
- Formación y experimentación: el repositorio incluye una guía de entrenamiento paso a paso, por lo que el adaptador puede usarse como ejemplo didáctico de ajuste fino ligero en CPU.
- Integración en flujos con Ollama: el autor documenta la conversión del adaptador a GGUF y la creación de un modelo Ollama, útil para desplegar el asistente en estaciones de trabajo sin GPU dedicada.
- Evaluación comparativa de adaptadores: el autor compara adaptadores de 0,5B, 1,5B y 3B sobre el mismo contexto RAG, por lo que este adaptador sirve como referencia en estudios de escalado de tamaño para tareas de documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente una evaluación A/B propia de 7 preguntas con contexto RAG idéntico:

| Metrica | Resultado |
|---|---|
| Aciertos esperados (mejor de los adaptadores de 0,5B/1,5B/3B) | 8 |
| Contaminación por proveedor incorrecto | 0 |
| Citas válidas en el formato esperado | 0 |
| Honestidad ante preguntas fuera de alcance | Fallida |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, el modelo base Qwen2.5-1.5B-Instruct en float16 ocupa aproximadamente 3 GB de pesos, y menos con cuantización de 4 u 8 bits.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: el adaptador se entrenó en CPU en float32, lo que sugiere que la inferencia es viable en hardware modesto, aunque no se especifican modelos concretos.
- Opciones de despliegue: PEFT sobre el modelo base, fusión del adaptador, conversión a GGUF y creación de un modelo Ollama (comandos en el README del repositorio de GitHub).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Network Docs Qwen2.5-1.5B LoRA | Adaptador de 8,4 MB sobre 1,5B | No disponible | A/B propio: 8 aciertos, 0 citas válidas | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Qwen2.5-3B (modelo por defecto del sistema RAG del autor) | 3B | No disponible | Mejor valorado por el autor que este adaptador | No disponible en la información proporcionada | No disponible en la información proporcionada |

## Limitaciones y advertencias

- El propio autor lo califica como artefacto experimental, no como modelo de producción, y no lo usa como modelo por defecto en su sistema RAG.
- El formato de citación no se aprendió de forma fiable: 0 citas válidas en la evaluación A/B.
- Falló la honestidad ante preguntas fuera de alcance, lo que implica riesgo de respuestas inventadas cuando la documentación recuperada no cubre la consulta.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de entrenamiento no se publica porque contiene texto derivado de proveedores, lo que puede afectar a la reproducibilidad y a la trazabilidad legal de los datos.
- Requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct; el adaptador por sí solo no es utilizable.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/deepaksingh2293/network-docs-qwen1.5b-lora
- Repositorio de código y guía de entrenamiento: https://github.com/singhdeepaks2293/network-docs-llm
- Sistema RAG: https://github.com/singhdeepaks2293/network-docs-rag
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
