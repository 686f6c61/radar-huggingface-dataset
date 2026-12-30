# Nanthasit/sakthai-context-0.5b-tools-sft-v9

## Resumen

SakThai Context 0.5B — Tool-Calling QLoRA v9 es un adaptador LoRA para generación de texto orientado a *tool calling*, desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Forma parte de la familia SakThai, una serie de adaptadores y modelos fusionados especializados en invocación de funciones con distintos tamaños (0.5B, 1.5B y 3B). La versión v9 es el adaptador aceptado más reciente de la rama de 0.5B.

El modelo resuelve el problema de emitir llamadas a herramientas estructuradas (selección de función y generación de argumentos) con un presupuesto de cómputo mínimo: se entrena con QLoRA en 4 bits (NF4, rango 16) sobre el backbone de 0.5B parámetros de Qwen2.5. Su relevancia radica en que ofrece cifras publicadas en el Berkeley Function Calling Leaderboard v3 (BFCL v3) y en el benchmark propio SakThai Bench v2 para un modelo de menos de mil millones de parámetros, apto para entornos *edge* y GPUs de consumo.

El entrenamiento se realizó sobre el dataset sakthai-cycle-suite-v1 v1.7.0, solo en inglés, con 2 épocas y una ventana de secuencia de 1024 tokens. El autor advierte explícitamente de que la métrica de irrelevancia de BFCL está probablemente inflada por contaminación del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA sobre el modelo base |
| Parametros totales | 0.5B (modelo base Qwen2.5-0.5B-Instruct); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (entrenado con secuencia de 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA en precisión 4-bit NF4 sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0.5B parámetros. El entrenamiento se ejecutó en una Kaggle T4 en fp16, con batch size 1x16, longitud de secuencia 1024 y 2 épocas a una tasa de aprendizaje de 2e-4. La duración total fue de 1 hora y 38 minutos, con una pérdida de entrenamiento final de 0.744, una precisión de token en evaluación de 0.912, cero valores NaN y cero fugas detectadas.

Los datos provienen de sakthai-cycle-suite-v1 v1.7.0, un conjunto en inglés con verificación de fugas (*leak-checked*) diseñado para entrenar selección de herramientas y generación de argumentos. No se menciona el uso de RLHF ni DPO; el procedimiento es SFT (supervised fine-tuning) con las librerías TRL y PEFT.

## Capacidades

- Generación de texto conversacional en inglés.
- Invocación de herramientas (*tool calling* / *function calling*): selección de la función adecuada y generación de argumentos estructurados.
- Manejo de preguntas sin herramienta aplicable (tarea de irrelevancia de BFCL).
- Razonamiento multi-paso limitado, orientado a la resolución de llamadas encadenadas dentro del formato de herramientas.
- Capacidad de generalización a herramientas no vistas durante el entrenamiento (*held-out tools*), con un 85.4% declarado en SakThai Bench v2 (n=41).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (*thinking mode*).

## Casos de uso

- Agentes conversacionales de bajo coste: el modelo puede gestionar diálogos multi-turno con llamadas a funciones en entornos donde el presupuesto de VRAM es inferior a 1 GB, gracias a su tamaño de 0.5B y su formato de adaptador.
- Enrutamiento de intenciones en asistentes de voz o chat: selección de la herramienta correcta a partir de la consulta del usuario (83.8% de acierto declarado en SakThai Bench v2 selection), adecuado como primera capa antes de invocar servicios externos.
- Automatización de APIs REST en microservicios: generación de argumentos JSON para endpoints definidos en el esquema de herramientas, con la ventaja de que el adaptador puede integrarse en un servidor PEFT o servirse con vLLM.
- Prototipado rápido en entornos *edge*: ejecución en Raspberry Pi, portátiles sin GPU o contenedores CPU con cuantización, para validar flujos de agentes antes de migrar a modelos mayores de la misma familia (1.5B o 3B).
- Evaluación comparativa de familias de adaptadores: el modelo sirve como referencia para medir el coste/beneficio frente a las variantes fusionadas de 0.5B y a los adaptadores de 1.5B/3B del mismo autor.
- Filtrado de consultas fuera de dominio: la puntuación de irrelevancia de BFCL (67.08%) permite usar el modelo para detectar peticiones que no deben disparar ninguna herramienta en pipelines de agentes.
- Clasificación de herramientas en asistentes de soporte técnico: dado un catálogo de funciones de ticketing, el modelo decide cuál invocar y con qué parámetros, reduciendo la latencia frente a modelos de mayor tamaño.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 83.8 |
| SakThai Bench v2 | Overall Strict | 30.7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85.4 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 75.75 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 44.25 |
| BFCL v3 (n=1240) | Overall AST (micro) | 51.05 |
| BFCL v3 (n=1240) | Irrelevance (selection) | 67.08 |

El autor señala que la puntuación de irrelevancia (67.1%) está probablemente inflada: el dataset de entrenamiento v1.7.0 incluye herramientas con nombres tomados de BFCL v3 (19 de sus 33 nombres, 15 de ellos presentes solo en el test de irrelevancia de BFCL) y 92 preguntas muy similares a las de BFCL. Las métricas AST, SakThai Bench v2 y *held-out tools* no se ven afectadas por este problema, según la model card.

Comparación con versiones previas de la familia declarada por el autor: frente a 0.5b-v8, la v9 mejora en *held-out tools* (85.4% frente a 78.0%), en irrelevancia de BFCL (67.08%) y reduce BFCL AST (44.25 frente a 47.6) y SakThai Bench v2 selection (83.8% frente a 84.4%).

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que la variante fusionada de 0.5B (0.5b-merged-v8) cabe en torno a 1 GB; el adaptador LoRA sobre Qwen2.5-0.5B-Instruct en fp16 requiere aproximadamente 1 GB de pesos más el sobrecoste de activaciones y KV cache (dependiente de la longitud de contexto).
- GPU recomendadas: Kaggle T4 (utilizada para el entrenamiento en fp16), GPUs de consumo como RTX 3060, RTX 4060 o superiores; también CPUs con llama.cpp/Ollama para la versión fusionada cuantizada.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM (el modelo base de 0.5B en fp16 ocupa aproximadamente 1 GB).
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base, vLLM o TGI con soporte LoRA, y llama.cpp/Ollama tras fusionar el adaptador con el modelo base y cuantizar a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | SakThai Bench v2 sel. | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v9 (este) | 0.5B | Adaptador LoRA | 44.25% | 83.8% | Apache 2.0 | Hugging Face |
| sakthai-context-0.5b-merged-v8 | 0.5B | Pesos completos | 47.6% | 84.4% | Apache 2.0 | Hugging Face |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | Adaptador LoRA | 65.6% | 90.6% | Apache 2.0 | Hugging Face |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86.5% | 86.0% | Apache 2.0 | Hugging Face + GGUF |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0.5B | Pesos completos | No disponible | No disponible | Apache 2.0 | Hugging Face |

La familia SakThai ofrece tamaño creciente con cifras en BFCL v3 AST que pasan del 44.25% (0.5B adaptador) al 86.5% (3B fusionado). El 0.5B fusionado v8 obtiene mejor AST (47.6% frente a 44.25%) y mejor selección en SakThai Bench v2 (84.4% frente a 83.8%), pero la v9 del adaptador supera a la v8 en *held-out tools* (85.4% frente a 78.0%) e irrelevancia de BFCL. Para despliegues con más presupuesto, el 1.5B (65.6% AST) y el 3B (86.5% AST) ofrecen mayor precisión a cambio de más VRAM.

## Limitaciones y advertencias

- La puntuación de irrelevancia de BFCL (67.08%) puede estar inflada por solapamiento entre el dataset de entrenamiento v1.7.0 y las preguntas de BFCL; debe interpretarse como cota superior.
- El modelo solo soporta inglés; no hay capacidades multilíngües declaradas.
- La ventana de secuencia usada en entrenamiento es de 1024 tokens; el contexto máximo del base Qwen2.5-0.5B-Instruct no se documenta en la model card y debe consultarse en la ficha del modelo base.
- Es un adaptador LoRA, no un modelo autónomo: requiere cargar primero Qwen/Qwen2.5-0.5B-Instruct (o fusionarlo) para su uso.
- Los benchmarks son declarados por el autor y marcados como no verificados; la model card no incluye resultados de MMLU, HumanEval, GSM8K ni otras métricas de razonamiento general.
- La puntuación *Strict* en SakThai Bench v2 (30.7) indica que la salida exacta (argumentos completamente correctos) falla en aproximadamente dos tercios de los casos evaluados, por lo que la selección de herramienta es más fiable que la generación exacta de argumentos.
- No se dispone de datos de sesgos, toxicidad o tasas de alucinación medidas; al proceder de un modelo base de 0.5B, el riesgo de alucinación en argumentos es apreciable y debe validarse en producción con esquemas JSON estrictos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v9
- Modelo base Qwen/Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo fusionado 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Adaptador 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Perfil del autor: https://huggingface.co/Nanthasit
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html (referenciado como gorilla-llm/Berkeley-Function-Calling-Leaderboard en la model card)
