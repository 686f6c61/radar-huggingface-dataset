# albralemam/akkah-lfm

## Resumen

AKKAH Light («إكة الخفيف») es un ajuste fino completo de LFM2.5-1.2B-Instruct de Liquid AI, desarrollado por el usuario albralemam para la aplicación «إكة» (AKKAH). El modelo está especializado en responder preguntas sobre el juego saudí de Baloot y sobre la propia aplicación, en árabe saudí, inglés o en el idioma de la pregunta. Se distribuye como un único archivo GGUF cuantizado en Q4_K_M, listo para ejecutarse con llama.cpp sin adaptadores adicionales.

Con 1.304.558.336 parámetros, el modelo parte de una arquitectura compacta de Liquid AI y ha sido entrenado durante 3 épocas sobre 73.699 conversaciones que incluyen el conjunto árabe/inglés con pasajes de búsqueda en tiempo de ejecución, 1.550 preguntas de estilo telefónico y 1.000 filas en cada uno de seis idiomas adicionales. Su relevancia radica en ser un ejemplo de ajuste fino verticalizado sobre un modelo pequeño, con evaluación ciega sobre 598 preguntas reservadas que muestra mejoras notables respecto a la ronda anterior de entrenamiento.

El modelo está pensado para despliegue ligero en producción dentro de una app conversacional, con un formato de prompt específico de LFM y sin bloque de razonamiento. Su licencia es la LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.304.558.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ar, en, zh, ja, ko, de, fr, es |
| Licencia | lfm-open-license-v1.0 (other) |
| Formato de pesos | GGUF (un solo archivo, sin adaptador) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Instruct, un transformer de 1,2B parámetros de Liquid AI. El ajuste fino es completo (full fine-tune), no LoRA ni adaptadores, y cubre 3 épocas. La pérdida se calcula únicamente sobre los turnos del asistente. El conjunto de entrenamiento de la ronda 2 consta de 73.699 conversaciones: el conjunto árabe/inglés con los pasajes que la búsqueda propia de la aplicación devuelve en tiempo de ejecución, 1.550 preguntas de estilo telefónico y 1.000 filas en cada uno de seis idiomas adicionales (chino, japonés, coreano, alemán, francés y español).

No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO. La evaluación se realizó mediante calificación ciega sobre 598 preguntas reservadas, comparando la ronda 2 con la ronda 1: árabe 73 % frente a 71 %, inglés 72 % frente a 68 %, árabe de estilo telefónico 84 % frente a 78 %, y en los seis idiomas restantes 47 % frente a 29 % de acierto y 87 % frente a 18 % de calidad lingüística.

## Capacidades

- Generación de texto conversacional en árabe saudí, inglés y otros seis idiomas (chino, japonés, coreano, alemán, francés, español).
- Respuesta a preguntas sobre el juego saudí de Baloot y sobre la aplicación AKKAH.
- Manejo de conversaciones multi-turno con el formato de chat propio de LFM.
- Uso de pasajes de búsqueda en tiempo de ejecución como contexto (RAG ligero integrado en el entrenamiento).
- Soporte de preguntas de estilo telefónico (lenguaje coloquial y conciso).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento (la model card indica explícitamente que no hay bloque de pensamiento).
- Capacidades de visión, audio o matemáticas avanzadas: no disponibles.

## Casos de uso

- Asistente de reglas de Baloot dentro de la app AKKAH: el modelo responde dudas sobre reglas, puntuación y variantes del juego en árabe saudí o inglés, aprovechando el ajuste fino específico sobre el dominio.
- Atención al cliente de la aplicación: gestiona conversaciones multi-turno sobre funcionalidades de la app, con preguntas de estilo telefónico que el modelo ha visto en entrenamiento (84 % de acierto en evaluación ciega).
- Búsqueda aumentada en producción: el modelo está entrenado para consumir los pasajes que la búsqueda de la app devuelve en tiempo de ejecución, por lo que encaja en un pipeline RAG ligero sin reentrenamiento.
- Soporte multilingüe para usuarios internacionales: responde en el idioma de la pregunta entre ocho idiomas, con calidad lingüística medida en 87 % en los seis idiomas no árabe/inglés.
- Despliegue en dispositivos o servidores modestos: al ser un GGUF Q4_K_M de unos 806 MB, puede ejecutarse con llama.cpp en hardware consumer para servir a una base de usuarios pequeña o media.
- Prototipado rápido de asistentes verticales: sirve como plantilla de ajuste fino completo sobre un modelo base de 1,2B para dominios acotados con presupuesto de cómputo reducido.
- Evaluación de calidad conversacional en árabe dialectal: útil como referencia para comparar ajustes finos en árabe saudí frente a modelos genéricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta evaluación ciega interna sobre 598 preguntas reservadas:

| Metrica | Ronda 2 | Ronda 1 |
|---|---|---|
| Acierto en arabe | 73 % | 71 % |
| Acierto en ingles | 72 % | 68 % |
| Acierto en arabe estilo telefonico | 84 % | 78 % |
| Acierto en seis idiomas adicionales | 47 % | 29 % |
| Calidad linguistica en seis idiomas adicionales | 87 % | 18 % |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB con la cuantización Q4_K_M (archivo de 806.395.968 bytes), más overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente; también puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, así como en equipos integrados con suficiente RAM.
- Opciones de despliegue: llama.cpp (formato nativo del archivo GGUF), Ollama y otros runners compatibles con GGUF; vLLM y TGI no están confirmados para este formato concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| albralemam/akkah-lfm | 1,30B | no disponible | lfm-open-license-v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | lfm-open-license-v1.0 | Hugging Face (modelo base) |
| Modelos de ~1B para árabe (genéricos) | ~1B | no disponible | variable | no disponible |

El modelo base LFM2.5-1.2B-Instruct es la alternativa directa para uso general; akkah-lfm añade especialización en Baloot y en la app AKKAH a costa de un dominio más acotado. No se dispone de datos comparativos con otros ajustes finos de tamaño similar en árabe saudí.

## Limitaciones y advertencias

- El modelo está especializado en Baloot y en la app AKKAH; fuera de ese dominio su utilidad es limitada.
- Riesgo de alucinación en preguntas sobre reglas o funcionalidades no cubiertas en el conjunto de entrenamiento.
- La evaluación ciega muestra un acierto del 47 % en los seis idiomas adicionales, muy por debajo del árabe y el inglés; el soporte multilingüe es funcional pero poco fiable.
- La licencia LFM Open License v1.0 impone restricciones que deben revisarse antes de uso comercial; el modelo es una versión modificada de LFM2.5-1.2B-Instruct y requiere mantener el aviso de cambios (NOTICE).
- No se documenta la longitud de contexto soportada, lo que dificulta planificar conversaciones largas en producción.
- La cuantización Q4_K_M introduce pérdida de precisión frente a pesos completos; no se han publicado métricas comparativas entre cuantizaciones.
- El formato de prompt es específico de LFM y no incluye bloque de razonamiento; integrarlo en frameworks que esperan otros formatos requiere adaptación.
- No hay soporte documentado de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/albralemam/akkah-lfm
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
