# Nanthasit/sakthai-context-3b-tools-sft-v2

## Resumen

SakThai Context 3B Tools SFT v2 es un adaptador LoRA (QLoRA, 4 bits NF4, rango 16) entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct por el autor Nanthasit. Su objetivo es especializar un modelo de 3.000 millones de parámetros en selección y generación de llamadas a herramientas (tool calling y function calling) para flujos de agentes, con énfasis declarado en "zero-leak" (evitar filtración de datos de entrenamiento en las respuestas). El adaptador se distribuye en formato PEFT/safetensors y requiere cargar el modelo base por separado.

El modelo está orientado exclusivamente al inglés y se entrenó con el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0 en una configuración de Kaggle T4, precisión fp16, batch 1x16, secuencia de 1024 tokens, 2 épocas y learning rate 2e-4. Su relevancia radica en que demuestra que un ajuste LoRA de bajo coste sobre un modelo de 3B puede alcanzar métricas competitivas de selección de herramientas en BFCL v3 (87,74 % overall selection), lo que lo hace atractivo para despliegues en hardware modesto.

No se dispone de información sobre la longitud de contexto efectiva tras el ajuste, la composición exacta del dataset ni detalles de la arquitectura interna más allá de la heredada del modelo base Qwen2.5-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) con adaptador LoRA/QLoRA |
| Parametros totales | 3B (modelo base); el adaptador LoRA no especifica su número de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica seq 1024 durante el entrenamiento; el contexto nativo del base Qwen2.5-3B-Instruct no se detalla) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors (cuantizaciones de inferencia no especificadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT entrenado mediante QLoRA con cuantización 4-bit NF4 y rango r=16 sobre Qwen/Qwen2.5-3B-Instruct. El entrenamiento se realizó con la librería TRL en modo SFT (supervised fine-tuning), usando precisión fp16 para el cómputo, batch efectivo 1x16, longitud de secuencia 1024, 2 épocas y learning rate 2e-4, sobre hardware Kaggle T4. Los tags del repositorio mencionan LoRA, rsLoRA y QLoRA, aunque la model card solo detalla la configuración QLoRA r16.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con una política declarada de "zero-leak". No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es el enfoque en selección de herramientas con conjuntos de candidatos (multiset-selection-v2) y la evaluación en herramientas no vistas (held-out tools), lo que sugiere un diseño orientado a generalización en entornos de agentes.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling: selección de herramientas y generación de argumentos.
- Soporte para agentes y razonamiento multi-paso (declarado en los tags "agent" y "tool-calling").
- Evaluación específica en herramientas no vistas (held-out tools, n=41).
- Capacidad de selección de herramientas en conjuntos de candidatos múltiples (multiset-selection-v2).
- No se declaran capacidades de visión, audio, matemáticas avanzadas ni razonamiento extendido más allá de lo heredado del modelo base.

## Casos de uso

- Agentes de automatización de tareas: el modelo puede seleccionar la herramienta adecuada entre un conjunto de APIs y generar los argumentos correspondientes, integrándose en pipelines de agentes que requieren function calling en inglés.
- Asistentes de atención al cliente con integración de APIs: puede decidir qué función invocar (consulta de pedidos, cambios de estado, etc.) a partir de la conversación, aunque la precisión estricta de argumentos (33 %) limita su uso en producción sin validación adicional.
- Enrutamiento de consultas en sistemas multi-herramienta: su métrica de selección en BFCL v3 (87,74 % overall) lo hace adecuado para clasificar qué herramienta debe ejecutarse antes de invocar un modelo mayor.
- Prototipado rápido de agentes en hardware modesto: al ser un adaptador sobre un modelo de 3B, permite experimentar con flujos de tool calling en GPUs consumer sin infraestructura de gran escala.
- Evaluación comparativa de estrategias de fine-tuning: sirve como referencia reproducible de QLoRA r16 sobre Qwen2.5-3B para investigadores que comparan configuraciones de SFT.
- Generación de llamadas a funciones en entornos controlados: útil en escenarios donde el conjunto de herramientas es conocido y se prioriza la selección correcta sobre la exactitud de los argumentos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 88,4 |
| SakThai Bench v2 | Overall Strict / Args | 33,0 |
| SakThai Bench v2 | Partial Arguments | 50,4 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 Non-Live (n=1240) | Non-Live Selection (macro) | 93,38 |
| BFCL v3 Non-Live | Non-Live AST (macro) | 70,38 |
| BFCL v3 | Overall Selection (micro) | 87,74 |
| BFCL v3 | Overall AST (micro) | 70,65 |

Los datos son declarados por el autor y no están verificados (verified: false). La model card indica que supera a 3b-v1 (89,8/68,8) y a todos los runs de 0.5B en BFCL v3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre Qwen2.5-3B-Instruct, la inferencia requiere cargar el modelo base (aproximadamente 6 GB en fp16, menos con cuantización de 4 bits).
- GPU recomendadas: el entrenamiento se realizó en Kaggle T4; para inferencia, cualquier GPU con al menos 8 GB de VRAM debería ser suficiente en cuantización de 4 bits.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares con cuantización adecuada, aunque no se proporcionan cifras verificadas.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), TRL; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento BFCL v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B Tools SFT v2 | 3B (base) + adaptador LoRA | No disponible | 87,74 overall selection / 70,65 AST | Apache 2.0 | Hugging Face (adaptador PEFT) |
| SakThai 3b-v1 | 3B (base) + adaptador | No disponible | 89,8 / 68,8 (según la model card) | No disponible | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | No disponible en la información | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos mencionados en la model card; no se dispone de resultados de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declara multilingüismo.
- La precisión estricta de argumentos es baja (33 % en SakThai Bench v2), lo que implica riesgo de generar argumentos incorrectos en producción.
- Los benchmarks son declarados por el autor y no están verificados (verified: false).
- El modelo es un adaptador: requiere cargar Qwen2.5-3B-Instruct por separado y aplicar el adaptador, lo que añade complejidad de despliegue.
- No se especifica la longitud de contexto efectiva tras el ajuste; el entrenamiento usó secuencias de 1024 tokens.
- Riesgo de alucinación inherente a modelos de 3B, no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del dataset de entrenamiento.
- No se proporcionan datos sobre sesgos conocidos ni sobre el rendimiento en tareas fuera de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
