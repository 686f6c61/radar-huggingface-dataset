# mangaba-ai/Mangaba-Ling-Ferramentas-8B

## Resumen

Mangaba-Ling-Ferramentas-8B es un adaptador LoRA de la empresa brasileña Mangaba AI sobre el modelo base inclusionAI/Ling-3.0-tiny, una arquitectura MoE híbrida de 7,9B parámetros totales con 1,3B activos por token. El adaptador está especializado en tool calling y function calling en portugués de Brasil e inglés: su tarea concreta es seleccionar la función correcta y rellenar sus argumentos de forma exacta.

El modelo resuelve el problema de la fiabilidad en la llamada a herramientas en entornos de agentes, un punto crítico para integraciones con APIs y pipelines automatizados. Según la model card, el ajuste eleva la selección de la función correcta del 93% al 100% y la exactitud de la llamada del 67% al 73% en 30 casos fuera del conjunto de entrenamiento.

Es relevante por su enfoque de eficiencia: al ser un adaptador LoRA (r16) sobre un MoE con solo 1,3B parámetros activos, el coste de inferencia es bajo y el entrenamiento se realizó en una única GPU L40S en Brasil, con datos abiertos y sin datos de clientes. La licencia es MIT, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida BailingMoeV3 (modelo base Ling-3.0-tiny); adaptador LoRA r16 sobre atención y especialistas compartidos |
| Parametros totales | 7,9B (modelo base) |
| Parametros activos | 1,3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el adaptador LoRA se puede fusionar y cuantizar con herramientas estándar) |
| Idiomas soportados | pt (portugués de Brasil), en |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Ling-3.0-tiny de inclusionAI, un transformer MoE híbrido con arquitectura BailingMoeV3: 7,9B parámetros totales y 1,3B activos por token. Cargar el modelo base requiere `trust_remote_code=True`. Sobre él se aplica un adaptador LoRA de rango 16 en las capas de atención y en los especialistas compartidos.

El entrenamiento fue un SFT con LoRA realizado en una única GPU L40S en Brasil. Los datos provienen de conjuntos abiertos: Hermes function-calling v1 (Apache-2.0), xLAM function-calling 60k y xLAM irrelevance (CC-BY-4.0). No se utilizaron datos de clientes. El conjunto resultante está publicado en mangaba-ai/mangaba-ferramentas-sft. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en portugués de Brasil e inglés.
- Tool calling y function calling: selección de la función adecuada y relleno de argumentos.
- Detección de irrelevancia en llamadas a herramientas (entrenado con xLAM irrelevance).
- Soporte para flujos de agentes con múltiples pasos de razonamiento y llamadas encadenadas.
- Capacidades multilingües limitadas a portugués e inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Atención al cliente automatizada en portugués de Brasil: el modelo puede gestionar conversaciones multi-turno e invocar funciones de consulta de pedidos, devoluciones o estado de cuenta con alta fiabilidad en la selección de la función.
- Agentes de automatización de APIs: integración en pipelines donde el modelo decide qué endpoint llamar y construye el JSON de argumentos, reduciendo errores de formato en producción.
- Asistentes internos con acceso a herramientas corporativas: consulta de bases de datos, calendarios o sistemas de tickets mediante function calling en inglés y portugués.
- Enrutamiento de peticiones en sistemas multi-agente: el modelo puede actuar como clasificador que decide qué herramienta o subagente debe atender cada solicitud.
- Automatización de tareas de back-office en empresas brasileñas: generación de llamadas a funciones para facturación, inventario o CRM en despliegues on-premises.
- Prototipado rápido de agentes con coste reducido: al tener 1,3B parámetros activos, es viable ejecutarlo en hardware modesto para iterar sobre diseños de herramientas y prompts antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 30 casos de llamada fuera del conjunto de entrenamiento:

| Metrica | Original (Ling-3.0-tiny) | Ajustado (Mangaba-Ling-Ferramentas-8B) |
|---|---|---|
| Selección de la función correcta | 93% | 100% |
| Llamada exacta (argumentos correctos) | 67% | 73% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 7,9B parámetros totales y 1,3B activos, en fp16 el modelo base ocuparía aproximadamente 16 GB; en cuantización de 4 bits, alrededor de 4-5 GB, aunque estos cálculos no están confirmados por el autor.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S. Para inferencia se espera que funcione en GPUs con 16-24 GB de VRAM (RTX 4090, A10, L4) en cuantización, y en A100/H100 para fp16 sin cuantizar.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) con el modelo base en fp16 o cuantizado; no confirmado por el autor.
- Opciones de despliegue: al ser un adaptador PEFT sobre un modelo con `trust_remote_code=True`, se puede cargar con la librería `peft` de Hugging Face, fusionar el adaptador y servir con vLLM o TGI si la arquitectura BailingMoeV3 está soportada. No se documenta soporte en llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Ling-Ferramentas-8B | 7,9B totales / 1,3B activos | no disponible | Tool calling pt-BR/en | MIT | Hugging Face (adaptador LoRA) |
| Ling-3.0-tiny (base) | 7,9B totales / 1,3B activos | no disponible | Modelo generalista | MIT | Hugging Face |
| xLAM (modelos de function calling) | variable | no disponible | Function calling | según variante | Hugging Face |
| Hermes function-calling | variable | no disponible | Function calling | Apache-2.0 (datos) | Hugging Face |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de rendimiento de las alternativas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en tool calling; su rendimiento en tareas generales de generación de texto puede degradarse respecto al modelo base.
- La evaluación se realizó sobre solo 30 casos fuera de entrenamiento, lo que limita la significancia estadística de las mejoras reportadas (100% y 73%).
- Cobertura lingüística restringida a portugués de Brasil e inglés; no hay soporte documentado para otras lenguas.
- Riesgo de alucinación en argumentos de llamadas cuando la herramienta o los parámetros no están bien especificados en el prompt.
- La carga del modelo base exige `trust_remote_code=True`, lo que implica ejecutar código remoto de terceros; conviene auditar la implementación de BailingMoeV3 antes de desplegar en producción.
- La licencia MIT permite uso comercial, pero el modelo base pertenece a inclusionAI y sigue su licencia; verificar compatibilidad en despliegues comerciales.
- La titularidad del ajuste está registrada a nombre del fundador de Mangaba AI hasta la apertura del CNPJ, según indica la model card.
- No hay información sobre longitud de contexto, cuantizaciones probadas ni latencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Ling-Ferramentas-8B
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/mangaba-ai/mangaba-ferramentas-sft
- Colección de agentes y tool calling de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Sitio de Mangaba AI: https://www.mangaba.ia.br
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
