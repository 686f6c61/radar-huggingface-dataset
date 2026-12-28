# Nanthasit/sakthai-plus-1.5b

## Resumen

SakThai Plus 1.5B es un ajuste fino (SFT seguido de merge de pesos) del modelo Qwen2.5-1.5B-Instruct de Alibaba, desarrollado por el usuario Nanthasit bajo la colección "House of Sak". Su objetivo concreto es especializar un modelo pequeño de 1.540 millones de parámetros en la generación fiable de llamadas a herramientas (tool calling y function calling) en formato de objeto estructurado, con soporte para su uso como agente conversacional.

El modelo está pensado para inferencia en CPU y en entornos con recursos limitados, como indica el uso de rsLoRA en el ajuste y las etiquetas cpu-inference y llama-cpp. Se entrenó sobre dos conjuntos de datos propios (sakthai-combined-v13 y sakthai-irrelevance-supplement), el segundo orientado a que el modelo sepa cuándo *no* debe emitir una llamada a herramienta ante preguntas irrelevantes.

Es relevante porque demuestra que un modelo de 1.5B puede alcanzar una tasa de acierto razonable en benchmarks de tool calling (BFCL v3 AST) cuando se ajusta específicamente para ello, a costa de sacrificar capacidades generalistas. Conviene señalar que la propia model card marca este modelo como DEPRECATED y recomienda versiones posteriores de la misma familia (1.5b-tools-sft-v7 como mejor 1.5B y 3b-merged-v8.1 como flagship), por lo que su interés es principalmente histórico o de referencia dentro de la familia SakThai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (Qwen2.5-1.5B-Instruct), ajustado con SFT y fusionado (merged) |
| Parametros totales | 1.543.714.304 (~1.54B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No se detallan en la model card; admite llama-cpp y cuantizacion a 4/8 bits segun el ecosistema Qwen2.5; el autor menciona ejecucion en CPU |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 18.5 GB en el Hub, con pesos en precision completa y posiblemente varias ramas) |

## Arquitectura y entrenamiento

La arquitectura base es Qwen2.5-1.5B-Instruct: un transformer denso de ~1.54 mil millones de parámetros con atención causal estándar, sin mezcla de expertos. El autor realizó un ajuste supervisado (SFT) mediante rsLoRA y posteriormente fusionó los adaptadores en los pesos completos (de ahí la etiqueta merged). No se han publicado en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO adicionales.

Los conjuntos de datos propios son Nanthasit/sakthai-combined-v13 (probablemente un agregado de conversaciones y ejemplos de llamadas a herramientas) y Nanthasit/sakthai-irrelevance-supplement, pensado para penalizar llamadas espurias cuando la consulta no requiere herramienta. El formato de salida esperado por el modelo es una etiqueta de tipo tool_call seguida de un objeto JSON con las claves "name" y "arguments", tal como muestran los ejemplos de la model card. No se mencionan innovaciones como decodificación especulativa, atención lineal u otras.

## Capacidades

- Generación de texto conversacional en inglés, orientada a asistente.
- Tool calling y function calling en formato JSON estructurado (etiqueta tool_call + objeto con name y arguments).
- Distinción explícita entre consultas que requieren herramienta y consultas irrelevantes (gracias al suplemento de irrelevancia), reduciendo llamadas espurias.
- Uso como agente en flujos de un solo paso o multi-paso sencillos (etiquetas agent y multi-step reasoning implícitas en el diseño de agente).
- Inferencia en CPU viable (etiquetas cpu-inference y llama-cpp).
- Compatibilidad con text-generation-inference y endpoints_compatible del Hub.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni codificación general (aunque hereda lo básico de Qwen2.5-1.5B).

## Casos de uso

- Automatización de correo electrónico: dado un prompt en lenguaje natural como "Send an email to Beer with subject 'Status update'", el modelo emite directamente la llamada send_email con los argumentos correctos, integrándose en un orquestador que ejecute la acción.
- Consultas meteorológicas y APIs de utilidades: preguntas como "What's the weather in Bangkok?" se traducen a llamadas get_weather con parámetros extraídos, útil para asistentes de voz o chat de baja latencia.
- Asistentes de borde en dispositivos sin GPU: al poder ejecutarse en CPU con llama-cpp y ~1 GB en cuantización de 4 bits (estimación estándar), encaja en routers, Raspberry Pi o portátiles modestos donde no hay acelerador.
- Filtrado y enrutamiento de consultas: gracias al dataset de irrelevancia, el modelo puede decidir si una petición debe invocar una herramienta o responder de forma directa, funcionando como primer eslabón de un pipeline de agentes.
- Prototipado rápido de agentes en entornos de desarrollo: con TGI o transformers en local, los desarrolladores pueden validar el diseño de su esquema de herramientas antes de pasar a un modelo mayor.
- Sistemas de automatización de tareas internas (ITSM, calendario, tickets): el modelo emite llamadas a funciones concretas que luego se ejecutan contra APIs internas, sirviendo de capa de parsing semántico.
- Evaluación comparativa de finetunes pequeños: útil como referencia para investigaciones sobre tool calling en modelos <2B, con scores publicados de BFCL v3 AST en la familia.

## Benchmarks y rendimiento

La model card proporciona resultados dentro de la familia SakThai (BFCL v3 AST en el conjunto externo Non-Live de 1.240 filas, y dos versiones de selección/estricto del bench-v2). Este modelo concreto aparece marcado como DEPRECATED y no tiene una fila propia visible en la tabla; su rendimiento se corresponde con el de la iteración de la que se fusionó (la versión más cercana en 1.5B es 1.5b-tools-sft-v3 con 61.4% AST y bench-v2 sel 90.2%, pero no se afirma explícitamente cuál corresponde a sakthai-plus-1.5b).

| Modelo (familia SakThai) | Tamano | Tipo | BFCL v3 AST | bench-v2 sel | bench-v2 strict |
|---|---|---|---|---|---|
| 3b-merged-v8.1 (flagship) | 3B | Pesos completos | 86.5% | 86.0% | 30.3% |
| 1.5b-tools-sft-v7 (mejor 1.5B) | 1.5B | LoRA adapter | 65.6% | 90.6% | 32.3% |
| 1.5b-tools-sft-v3 | 1.5B | LoRA adapter | 61.4% | 90.2% | 31.7% |
| svkthai-plus-1.5b (este modelo) | 1.5B | Pesos completos (merged) | No disponible de forma directa (marcado DEPRECATED) | No disponible | No disponible |
| 0.5b-merged-v8 | 0.5B | Pesos completos | 47.6% | 84.4% | 32.0% |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 3 GB de pesos más overhead, aproximadamente 4-5 GB totales.
- VRAM estimada en cuantización de 8 bits: ~2-3 GB; en 4 bits: ~1-1.5 GB (estimación estándar para un modelo de 1.5B).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, 4060, 4070, 4090) puede ejecutarlo con holgura; también funciona en A100/H100 sin aprovechar su capacidad, por lo que estas GPUs no son el objetivo.
- GPU consumer: sí, cabe en cualquier tarjeta con ≥4 GB de VRAM en bf16 y en muchas integradas en cuantización 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta text-generation-inference), llama.cpp (etiqueta llama-cpp), además de vLLM, Ollama o LM Studio por compatibilidad con el formato Qwen2.5.
- Latencia y throughput: no se han publicado medidas concretas; la etiqueta cpu-inference sugiere viabilidad en CPU aunque con tasas moderadas y tokens/segundo limitados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Plus 1.5B (este) | 1.54B | No disponible | No disponible de forma directa (familia 1.5B ronda 55-66% BFCL v3 AST) | Apache 2.0 | HF Hub (Nanthasit/sakthai-plus-1.5b), en safetensors |
| SakThai 1.5b-tools-sft-v7 | ~1.5B | No disponible | 65.6% BFCL v3 AST | Apache 2.0 (heredada) | HF Hub, como adapter LoRA |
| Qwen2.5-1.5B-Instruct (base) | 1.54B | No disponible en esta ficha (base Qwen2.5-1.5B) | Menor, no especializado en tool calling | Apache 2.0 | HF Hub oficial |
| SakThai 3b-merged-v8.1 | ~3B | No disponible | 86.5% BFCL v3 AST | Apache 2.0 | HF Hub, con GGUF |

La comparativa directa en benchmarks solo es posible dentro de la familia SakThai, ya que el autor publica resultados con BFCL v3 AST y bench-v2 propios. Frente al Qwen2.5-1.5B-Instruct base, la ganancia esperable está en tool calling estructurado y en la reducción de llamadas espurias, pero no hay datos publicados que cuantifiquen la mejora para esta versión concreta.

## Limitaciones y advertencias

- El modelo está marcado como DEPRECATED en su propia model card; el autor recomienda otras versiones de la familia (1.5b-tools-sft-v7 como mejor 1.5B, 3b-merged-v8.1 como flagship).
- Idioma: solo inglés según los metadatos; no hay garantía para castellano ni otros idiomas aunque el base Qwen2.5 sea multilingüe.
- Riesgo de alucinación en nombres de funciones o argumentos si el esquema de herramientas no se proporciona con claridad; conviene validar la salida JSON antes de ejecutar acciones.
- Capacidad generalista limitada al tamaño de 1.5B: razonamiento matemático, código complejo y conocimiento factual serán reducidos.
- El formato de salida esperado (etiqueta tool_call + objeto JSON con comillas simples) puede requerir normalización en el orquestador antes de parsear con librerías estándar JSON.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 debe respetarse también la licencia del modelo base (Apache 2.0) y sus avisos de atribución.
- No se documenta la longitud de contexto real del finetune; heredada de Qwen2.5-1.5B-Instruct pero no confirmada explícitamente en la ficha.
- El repo ocupa 18.5 GB en el Hub, lo que sugiere múltiples artefactos (pesos, posibles cuantizaciones); al descargar conviene seleccionar únicamente los ficheros necesarios para evitar consumo excesivo de disco.
- Uso en producción: al ser un modelo pequeño orientado a tool calling, conviene combinarlo con validación de esquemas y límites de reintentos; no se han publicado métricas de fiabilidad en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-plus-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset combinado: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13
- Dataset de irrelevancia: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo recomendado 1.5B (mejor de la familia): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo de borde 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
