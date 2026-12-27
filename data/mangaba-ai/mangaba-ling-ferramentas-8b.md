# mangaba-ai/Mangaba-Ling-Ferramentas-8B

## Resumen

Mangaba-Ling-Ferramentas-8B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base inclusionAI/Ling-3.0-tiny, un modelo de arquitectura MoE híbrida (BailingMoeV3) con 7,9B parámetros totales y 1,3B parámetros activos por token. El adaptador está especializado en tool calling y function calling en portugués de Brasil e inglés, con el objetivo de que el modelo seleccione la función correcta y rellene los argumentos de forma precisa.

El modelo resuelve un problema concreto: el modelo base tiene una tasa de acierto del 93% al elegir la herramienta correcta y del 67% al generar la llamada exacta en una evaluación de 30 casos fuera del conjunto de entrenamiento; tras el ajuste LoRA, esas cifras suben al 100% y al 73% respectivamente. Es relevante para desarrolladores que necesitan un modelo pequeño (1,3B activos) desplegable en hardware modesto para pipelines de agentes y automatización con llamadas a herramientas.

El adaptador se entrenó mediante SFT con LoRA (r16) aplicado a la atención y a los expertos compartidos, en una única GPU L40S, utilizando datos abiertos de function calling. La licencia es MIT, la misma que la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (BailingMoeV3), adaptador LoRA sobre Ling-3.0-tiny |
| Parámetros totales | 7,9B (modelo base) |
| Parámetros activos | 1,3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | pt (portugués de Brasil), en |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.0-tiny emplea la arquitectura BailingMoeV3, un transformer con mezcla de expertos (MoE) híbrida de 7,9B parámetros totales y 1,3B activos por token. Sobre este modelo se aplicó un adaptador LoRA de rango 16 (r16) en las capas de atención y en los expertos compartidos. La carga del modelo base requiere `trust_remote_code=True` debido a la arquitectura BailingMoeV3.

El entrenamiento consistió en SFT (supervised fine-tuning) con LoRA sobre datos abiertos de function calling: Hermes function-calling v1 (licencia Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (licencia CC-BY-4.0). No se utilizaron datos de clientes. El conjunto de datos está publicado en mangaba-ai/mangaba-ferramentas-sft. El entrenamiento se realizó en una única GPU NVIDIA L40S. No se ha proporcionado información sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversational en portugués de Brasil e inglés.
- Tool calling y function calling: selección de la función adecuada y generación de argumentos.
- Soporte para agentes y razonamiento multi-paso orientado a la llamada de herramientas.
- Capacidad de detectar irrelevancia (entrenado con xLAM irrelevance) para no invocar herramientas cuando no procede.
- Capacidades bilingües limitadas a portugués e inglés.
- No se dispone de información sobre capacidades de visión, audio, matemáticas avanzadas o modo de razonamiento extendido.

## Casos de uso

- Asistentes de atención al cliente con acceso a API internas: el modelo selecciona la herramienta correcta (consulta de pedidos, estado de tickets, devoluciones) y rellena los argumentos con alta precisión en portugués de Brasil.
- Automatización de flujos de trabajo en empresas brasileñas: integración en pipelines de agentes que llaman a funciones de CRM, facturación o inventario, aprovechando la tasa del 100% de selección correcta de herramienta en los casos evaluados.
- Agentes de consulta a bases de datos: el adaptador genera llamadas estructuradas a funciones de búsqueda y filtrado, reduciendo errores de argumentos en producción.
- Chatbots multilingües para mercados lusófonos: soporte de conversaciones en portugués de Brasil e inglés con capacidad de invocar herramientas según el contexto.
- Despliegue on-premises en empresas que requieren soberanía de datos: con 1,3B parámetros activos, el modelo puede ejecutarse en infraestructura local sin depender de APIs externas.
- Detección de consultas irrelevantes: el entrenamiento con datos de irrelevancia permite evitar llamadas innecesarias a herramientas cuando la consulta del usuario no requiere ninguna función.
- Prototipado rápido de agentes: al ser un adaptador LoRA ligero sobre un modelo pequeño, permite iterar sobre casos de uso de function calling con coste reducido.

## Benchmarks y rendimiento

| Métrica | Modelo original | Modelo ajustado |
|---|---|---|
| Herramienta correcta | 93% | 100% |
| Llamada exacta | 67% | 73% |

Evaluación sobre 30 casos de llamada fuera del conjunto de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7,9B parámetros totales y 1,3B activos, la inferencia en precisión completa requeriría aproximadamente 16 GB de VRAM, y en cuantización de 8 bits alrededor de 8-9 GB (estimación orientativa, no confirmada en la documentación).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S; para inferencia son adecuadas GPUs con al menos 16 GB de VRAM (RTX 4090, A100, H100, L40S).
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) y GPUs con 16 GB o más en cuantización; no confirmado por el autor.
- Opciones de despliegue: no disponible en la información proporcionada; al ser un adaptador PEFT sobre un modelo con arquitectura BailingMoeV3 que requiere `trust_remote_code=True`, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mangaba-Ling-Ferramentas-8B | 7,9B totales / 1,3B activos | no disponible | MIT | Hugging Face (adaptador LoRA) |
| inclusionAI/Ling-3.0-tiny (base) | 7,9B totales / 1,3B activos | no disponible | MIT | Hugging Face |
| Alternativas de tool calling de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoría (tool calling en modelos de ~8B) en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en portugués de Brasil e inglés; el rendimiento en otros idiomas no está documentado.
- La tasa de llamada exacta es del 73%, lo que implica que aproximadamente una de cada cuatro llamadas puede contener errores en los argumentos.
- La evaluación se realizó sobre solo 30 casos; la generalización a dominios no cubiertos por el conjunto de entrenamiento no está garantizada.
- Riesgo de alucinación en argumentos o en la selección de herramientas fuera de la distribución de entrenamiento.
- La carga del modelo base exige `trust_remote_code=True`, lo que implica ejecutar código remoto no auditado por el usuario.
- La longitud de contexto no está documentada, lo que dificulta planificar su uso en conversaciones largas.
- La licencia MIT permite uso comercial, pero el modelo base pertenece a inclusionAI y sigue su propia licencia (MIT según la model card).
- No hay información sobre sesgos conocidos ni sobre el comportamiento en producción con volúmenes altos de peticiones.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mangaba-ai/Mangaba-Ling-Ferramentas-8B
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/mangaba-ai/mangaba-ferramentas-sft
- Colección de modelos de agentes y llamada de herramientas: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Sitio web de Mangaba AI: https://www.mangaba.ia.br
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
