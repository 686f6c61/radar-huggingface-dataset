# Nanthasit/sakthai-context-1.5b-tools-v2

## Resumen

SakThai Context 1.5B Tools v2 es un adaptador LoRA publicado por Nanthasit sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, afinado mediante SFT (supervised fine-tuning) con la librería TRL para especializarlo en llamadas a herramientas (tool calling y function calling) y flujos de agente. Forma parte de la familia SakThai ("House of Sak"), una colección de modelos de distintos tamaños (0,5B, 1,5B y 3B) orientada a la generación de llamadas a funciones estructuradas en un formato propio con etiquetas de herramienta.

El modelo resuelve un problema concreto: disponer de un asistente de 1,5B parámetros capaz de emitir invocaciones de herramientas en paralelo y encadenadas (por ejemplo, buscar vuelos y reservar hotel en una misma respuesta) con un coste de cómputo reducido, adecuado para despliegues en el borde o en entornos con GPU modesta. El repositorio ocupa 0,4 GB e incluye pesos en formato safetensors gestionados con PEFT.

Es relevante ahora porque los adaptadores LoRA de bajo coste sobre modelos base pequeños permiten ajustar el comportamiento de agentes sin reentrenar el modelo completo, y porque el autor publica resultados de evaluación propios (BFCL v3 AST y un conjunto interno "bench-v2") que facilitan la comparación dentro de la familia. La información disponible no detalla el tamaño exacto de los adaptadores LoRA ni el número de tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), afinado como adaptador LoRA/PEFT sobre Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5B en el modelo base (el adaptador LoRA añade un número no especificado de parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct, no confirmada en la card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, librería peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT con TRL sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros. El repositorio contiene únicamente los pesos del adaptador en safetensors (0,4 GB en total), por lo que para la inferencia es necesario cargar el modelo base y aplicar el adaptador con PEFT. No se especifica el rango, el alpha ni los módulos objetivo del LoRA.

El conjunto de datos de entrenamiento declarado es Nanthasit/sakthai-combined-v7, orientado a tool calling, conversaciones multi-turno y casos límite (edge cases). La card no indica el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT; tampoco documenta innovaciones técnicas específicas más allá del propio formato de invocación de herramientas con etiquetas `tool`. El autor reporta métricas de accuracy y F1 en la metadata, pero no se aporta el desglose de evaluación de esta versión concreta (v2) en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés como asistente.
- Tool calling y function calling con un formato propio basado en etiquetas `tool` (por ejemplo `<tool>get_flights(origin='Bangkok', destination='Phuket')</tool>`).
- Llamadas a herramientas en paralelo: el ejemplo de la card emite dos invocaciones encadenadas en una sola respuesta (vuelos y hotel).
- Soporte de conversaciones multi-turno con casos límite documentados por el autor.
- Orientado a flujos de agente y razonamiento de varios pasos mediante encadenamiento de herramientas.
- Capacidades multilingües limitadas al inglés según la metadata (`en`).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente automatizada con integración de APIs: el modelo puede traducir la intención del usuario en invocaciones estructuradas a funciones de consulta y reserva, manteniendo conversaciones multi-turno acordes con su entrenamiento en tool calling.
- Agentes de viaje o reservas: el ejemplo de la card muestra cómo planificar un viaje generando llamadas a `get_flights` y `book_hotel` en una misma respuesta, lo que sirve para orquestadores de reservas con pasos encadenados.
- Automatización de pipelines internos de empresa: un orquestador puede usar el modelo para decidir qué función interna invocar (consulta de stock, creación de tickets) a partir de instrucciones en lenguaje natural, dada su ventana de contexto heredada del base y su licencia Apache 2.0.
- Evaluación de function calling en entornos de bajo coste: por ser un adaptador pequeño (0,4 GB), es útil para experimentar con protocolos de herramientas en investigación sin requerir GPUs grandes.
- Prototipado de asistentes en el borde (edge): un modelo de 1,5B puede ejecutarse en dispositivos con poca memoria para tareas de clasificación de intención y emisión de llamadas, reduciendo la dependencia de servicios cloud.
- Generación de datos sintéticos de tool calling: el modelo puede usarse para producir ejemplos de invocaciones etiquetadas y ampliar datasets de entrenamiento de agentes, gracias a su formato de salida consistente.
- Componente de un sistema multi-agente: dentro de una arquitectura mayor, puede actuar como "router" de herramientas para tareas concretas y regulatorias, delegando en modelos mayores cuando el contexto o la complejidad exceden sus capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para esta versión (sakthai-context-1.5b-tools-v2) en la información disponible. La card de la familia incluye resultados externos de BFCL v3 Non-Live AST y de un conjunto interno "bench-v2" para otros miembros, que se recogen a continuación como referencia comparativa (no corresponden necesariamente a esta revisión v2):

| Modelo (familia SakThai) | Tamano | Tipo | BFCL v3 AST | bench-v2 sel |
|---|---|---|---|---|
| 3b-merged-v8.1 | 3B | Pesos completos | 86,5% | 86,0% |
| 1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% |
| 1.5b-tools-sft-v3 | 1,5B | Adaptador LoRA | 61,4% | 90,2% |
| 1.5b-tools-sft-v4 | 1,5B | Adaptador LoRA | 61,3% | 90,0% |
| 1.5b-tools-sft-v5 | 1,5B | Adaptador LoRA | 59,6% | 88,4% |
| 1.5b-tools-sft-v6 | 1,5B | Adaptador LoRA | 57,8% | 88,8% |
| 1.5b-tools-sft-v8 | 1,5B | Adaptador LoRA | 55,3% | 90,4% |
| 0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% |

Nota: la fila de esta revisión v2 no está listada con puntuación en la tabla de la card; las versiones v3 a v8 del adaptador de 1,5B sí aparecen con resultados. No se dispone de datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explícita; el repositorio del adaptador ocupa 0,4 GB, pero hay que sumar el modelo base Qwen2.5-1.5B en fp16 (aproximadamente 3 GB de pesos) o en cuantización de 8/4 bits.
- GPU recomendadas: insuficiente información específica; por tamaño, el modelo base de 1,5B es manejable en GPUs de gama media o tarjetas de 8 GB de VRAM en cuantización.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas consumer con 8 GB o más (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090), aunque no hay confirmación explícita en la información.
- Opciones de despliegue: al ser un adaptador PEFT, la carga debe hacerse sobre Qwen2.5-1.5B-Instruct con `peft`; no se documentan binarios GGUF ni soporte directo en llama.cpp u Ollama para esta revisión. Sistemas como vLLM o TGI podrían servir el modelo base con el adaptador, pero no está verificado en la card.
- Latencia y throughput estimados: no disponibles.
- Parámetros de inferencia sugeridos en la card: temperature 0.3, top_p 0.9, max_new_tokens 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-v2 (este) | 1,5B | No disponible | Adaptador LoRA | Apache 2.0 | Hugging Face (PEFT) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | No disponible | Adaptador LoRA | Apache 2.0 | Hugging Face (PEFT) |
| sakthai-context-3b-merged-v8.1 | 3B | No disponible | Pesos completos | Apache 2.0 | Hugging Face (full weights + GGUF) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en la información | Modelo completo | Apache 2.0 | Hugging Face |

La versión v7 del adaptador de 1,5B está marcada por el autor como la mejor de su tamaño (BFCL v3 AST 65,6%), por encima de v2, v3 y v4; el modelo base Qwen2.5-1.5B-Instruct no está especializado en tool calling y sirve como referencia general. No se conocen otros modelos comparables fuera de la familia SakThai con datos de benchmark en la información disponible.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autocontenido: requiere cargar Qwen/Qwen2.5-1.5B-Instruct y aplicar el adaptador con PEFT; no se distribuyen pesos fusionados ni GGUF para esta revisión.
- Idioma limitado al inglés según la metadata; el rendimiento en español u otros idiomas no está documentado.
- No se reportan benchmarks propios para esta versión v2, y otras versiones del adaptador de 1,5B obtienen mejores puntuaciones BFCL v3 AST (v7 alcanza 65,6%), por lo que v2 puede ser una revisión superada.
- Riesgo de alucinación inherente a un modelo de 1,5B: no se documentan comportamientos específicos de mitigación.
- La licencia Apache 2.0 permite uso comercial, pero el formato de invocación de herramientas con etiquetas `tool` debe respetarse para que el modelo funcione correctamente.
- El conjunto de datos Nanthasit/sakthai-combined-v7 está declarado pero no se describe en la card, lo que dificulta evaluar sesgos o la cobertura del entrenamiento.
- La ventana de contexto efectiva no se confirma; aunque se herede del base, no hay garantía de desempeño en contextos largos.
- El repositorio tiene 350 descargas y 0 likes, lo que sugiere una validación comunitaria escasa; conviene evaluar en producción antes de adoptarlo.
- La card incluye tablas comparativas con versiones de la familia que pueden estar desactualizadas o no corresponderse con esta revisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset declarado: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Tablero de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Mejor adaptador 1,5B de la familia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo insignia 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
