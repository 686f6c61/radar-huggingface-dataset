# Nanthasit/sakthai-context-0.5b-tools-sft-v6

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v6 es un adaptador LoRA (PEFT) desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su propósito es especializar un modelo de 0,5 mil millones de parámetros en la selección y generación de llamadas a funciones (tool calling y function calling), una tarea crítica para agentes y pipelines automatizados.

El adaptador se entrenó mediante SFT con QLoRA (r=16, rsLoRA) sobre el dataset SakThai Cycle Suite v1.4.0, con filtrado "zero-leak" para eliminar huellas de los conjuntos de evaluación. Con solo 0,5B de parámetros, el modelo está pensado para despliegues en el borde (edge) o entornos con recursos muy limitados, donde no es viable ejecutar modelos de 7B o superiores.

Es relevante ahora porque demuestra que un modelo de 0,5B puede alcanzar un 43,38% en el AST Non-Live del BFCL v3 y un 83,6% de selección en el benchmark interno SakThai Bench v2, lo que lo sitúa como una opción viable para agentes ligeros en dispositivos con poca memoria. No obstante, el propio autor lo marca como obsoleto y recomienda migrar a la versión v8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5B (base) + adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA: adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con rsLoRA aplicado sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. El entrenamiento se realizó con QLoRA en una GPU Tesla T4 de Google Colab, en precisión fp16, con batch de 2x8, longitud de secuencia de 1536, 2 épocas y tasa de aprendizaje de 2e-4.

Se utilizaron 8.351 pares de entrenamiento (con sobremuestreo x2 de pares simples y paralelos) y 494 pares de evaluación, procedentes del dataset SakThai Cycle Suite v1.4.0. El entrenamiento duró 54 minutos sin eventos NaN. La mejor precisión de tokens en evaluación fue del 87,47% en el checkpoint 452. El filtrado "zero-leak" eliminó las huellas de los conjuntos de benchmark y de herramientas held-out para evitar contaminación.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling: selección de la herramienta adecuada y generación de argumentos.
- Soporte para agentes y razonamiento multi-paso (según los tags del modelo).
- Capacidad de manejar herramientas no vistas durante el entrenamiento (held-out tools, con un 87,8% en el benchmark interno).
- Gestión de preguntas de irrelevancia (el modelo debe abstenerse de llamar a herramientas cuando no procede).
- Llamadas paralelas y simples (oversampling x2 durante el entrenamiento).
- Sin capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Agentes ligeros en el borde: el modelo cabe en torno a 1 GB de VRAM y puede ejecutarse en dispositivos con recursos limitados para decidir qué herramienta invocar en cada turno de una conversación.
- Automatización de flujos de trabajo en CI/CD: puede integrarse en pipelines para seleccionar acciones o comandos a partir de descripciones en lenguaje natural, con un 83,6% de selección correcta en el benchmark interno.
- Asistentes de voz o chat de bajo coste: al ser un modelo de 0,5B, permite despliegues en CPU o GPU consumer con latencia baja para tareas de enrutamiento de herramientas.
- Evaluación de robustez en tool calling: útil como referencia de línea base para investigar el comportamiento de modelos pequeños en BFCL v3 y en escenarios con herramientas no vistas.
- Prototipado de agentes multi-herramienta: permite validar diseños de prompts y esquemas de funciones antes de escalar a modelos mayores.
- Investigación sobre generalización con held-out tools: el 87,8% en herramientas no vistas lo convierte en un caso de estudio para analizar cómo los modelos pequeños generalizan en selección de herramientas.
- Filtrado de irrelevancia: puede usarse para decidir cuándo no llamar a ninguna herramienta en consultas fuera de dominio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 83,6 |
| SakThai Bench v2 | Overall Strict / Args | 34,7 |
| SakThai Bench v2 | Partial Arguments | 46,1 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 87,8 |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Non-Live Selection | 79,56 |
| BFCL v3 | Non-Live AST | 43,38 |
| BFCL v3 | Overall Selection | 76,05 |
| BFCL v3 | Overall AST | 46,85 |

Los resultados declarados por el autor no están verificados (verified: false). La precisión de tokens en evaluación fue del 87,47% (checkpoint 452).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para el modelo base de 0,5B más el adaptador LoRA (el autor indica que la versión merged v8 "runs in about 1 GB").
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el entrenamiento se realizó en una Tesla T4.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen2.5-0.5B-Instruct con la librería PEFT; también puede convertirse a GGUF para llama.cpp u Ollama, aunque no se proporciona una versión GGUF de esta variante concreta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | SakThai bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v6 (este) | 0,5B | Adaptador LoRA | 43,38% | 83,6% | Apache 2.0 |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B | Adaptador LoRA | 47,6% | 84,4% | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | Apache 2.0 |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5% | 86,0% | Apache 2.0 |

Dentro de la familia SakThai, la v6 del adaptador de 0,5B queda por detrás de la v8 (47,6% AST frente a 43,38%) y muy por detrás de las variantes de 1,5B y 3B. El autor recomienda la v8 en el tramo de 0,5B y la 3B merged v8.1 como flagship. No se dispone de datos de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto: el autor marca explícitamente esta versión v6 como "Deprecated / Superseded" y recomienda usar sakthai-context-0.5b-tools-sft-v8.
- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está soportado.
- Riesgo de alucinación: como todo modelo de 0,5B, la generación de argumentos es frágil (34,7% en strict y 46,1% en partial arguments), por lo que los argumentos generados deben validarse.
- Requiere el modelo base: al ser un adaptador LoRA, no es autónomo; necesita cargar Qwen/Qwen2.5-0.5B-Instruct para funcionar.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Caveat para producción: los resultados de benchmark no están verificados (verified: false) y proceden del propio autor; conviene reproducirlos antes de adoptar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
