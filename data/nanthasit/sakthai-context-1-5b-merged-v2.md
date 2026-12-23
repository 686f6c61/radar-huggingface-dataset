# Nanthasit/sakthai-context-1.5b-merged-v2

## Resumen

SakThai Context 1.5B Merged V2 es un ajuste fino del modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario Nanthasit dentro de la familia de modelos SakThai (House of Sak). El modelo está orientado específicamente a la selección y ejecución de llamadas a herramientas (tool calling y function calling) en inglés, con soporte para despliegue en CPU mediante llama.cpp u Ollama. Cuenta con 1.543.714.304 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se presenta como una versión "merged" de un adaptador LoRA entrenado sobre datasets propios del autor (sakthai-combined-v6, sakthai-combined-v7 y sakthai-irrelevance-supplement). Su relevancia actual es limitada: la propia model card lo marca como DEPRECATED y superseded por la generación "Zero-Leak" de diciembre de 2026, que obtiene puntuaciones muy superiores en los mismos benchmarks. Aun así, sigue disponible para evaluación e inferencia en entornos con recursos muy limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-1.5B-Instruct) |
| Parámetros totales | 1.543.714.304 (aprox. 1,5B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantización | No especificados en la model card; compatible con llama.cpp y Ollama (cuantizaciones GGUF estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 3,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,5B parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante LoRA orientado a tool calling y function calling, y posteriormente se fusionaron los pesos del adaptador con el modelo base para producir esta versión "merged". Los datasets declarados son Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement, orientados a selección de herramientas, generación de argumentos y detección de irrelevancia.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que los modelos merged comparten la puntuación del adaptador del que provienen, lo que sugiere que el entrenamiento se realizó exclusivamente sobre el adaptador LoRA antes de la fusión. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling: selección de herramientas y generación de argumentos en formato JSON.
- Soporte para llamadas múltiples a herramientas (multi-tool) en un mismo turno, según el smoke test interno declarado.
- Capacidad de agente básica orientada a flujos de invocación de herramientas.
- Detección de consultas irrelevantes (dataset de irrelevance supplement).
- Inferencia en CPU mediante llama.cpp y Ollama, además de transformers.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento multi-paso complejo.

## Casos de uso

- Enrutamiento de consultas a herramientas en asistentes conversacionales: el modelo puede recibir una consulta en inglés y seleccionar la función adecuada de un catálogo, generando los argumentos en JSON; su tamaño de 1,5B permite ejecutarlo en CPU para prototipos.
- Agentes ligeros en entornos edge: al caber en menos de 1 GB con cuantización GGUF, puede desplegarse en dispositivos con recursos limitados para agentes de invocación de herramientas sencillos.
- Filtrado de consultas irrelevantes: entrenado con un dataset específico de irrelevancia, puede usarse como primera etapa para descartar peticiones que no requieren llamada a herramienta.
- Evaluación comparativa de pipelines de tool calling: útil como línea base de bajo coste frente a modelos más grandes en pruebas internas de selección de herramientas.
- Prototipado rápido con Ollama o llama.cpp: permite a desarrolladores validar integraciones de function calling sin GPU dedicada.
- Generación de JSON estructurado para APIs: el 100% de tasa de JSON válido declarado en el smoke test interno lo hace apto para pruebas de integración con endpoints que esperan respuestas estructuradas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente en los metadatos del model-index):

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 | Selection Accuracy | 34,9 |
| SakThai Bench v2 | Arguments Accuracy | 44,2 |
| SakThai Bench v2 | Strict Accuracy | 34,2 |
| Internal tool-call smoke test | multi-tool correctness (pass@3) | 100,0 |
| Internal tool-call smoke test | valid JSON rate | 100,0 |

La model card advierte además que, en benchmarks BF16 verificados de diciembre de 2026, esta versión legacy obtuvo un 6,0% de strict accuracy en sakthai-bench-v2 y un 1,4% de AST en BFCL v3, muy por debajo de las versiones posteriores de la familia (por ejemplo, 3b-merged-v6 con 77,3% de BFCL v3 AST). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,1 GB de pesos (el repo ocupa 3,1 GB en safetensors), por lo que se recomienda al menos 4 GB de VRAM para inferencia en precisión completa.
- En cuantización GGUF de 4 bits el modelo ocupa del orden de 1 GB, lo que permite ejecución en CPU y en GPUs de gama de entrada.
- GPUs recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060) para BF16; para cuantizaciones de 4 bits basta con memoria unificada o RAM del sistema.
- Cabe en GPU consumer: sí, en la mayoría de modelos con 4 GB o más de VRAM.
- Opciones de despliegue: transformers, llama.cpp, Ollama (etiquetas oficiales del repo), text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-1.5b-merged-v2 (este) | 1,5B | Pesos completos (merged) | 1,4% (según aviso de la model card) | 34,9% | Apache 2.0 | Deprecated |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | Apache 2.0 | Recomendado en la familia |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 77,3% | 89,4% | Apache 2.0 | Flagship |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | Apache 2.0 | Edge (aprox. 1 GB) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | Pesos completos | No disponible | No disponible | Apache 2.0 | Base original |

Dentro de la propia familia SakThai, esta versión queda claramente superada por las versiones posteriores en todos los ejes medidos. Frente al modelo base Qwen2.5-1.5B-Instruct no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Modelo marcado como DEPRECATED por el propio autor: para producción en tool calling se recomienda usar las versiones Zero-Leak (3b-merged-v6 o 0.5b-merged-v8).
- Rendimiento muy bajo en benchmarks verificados: 6,0% strict en sakthai-bench-v2 y 1,4% AST en BFCL v3 según el aviso de la model card.
- Solo soporta inglés; no se declaran capacidades multilingües.
- Los resultados del model-index (34,9% selection, 44,2% arguments, 100% en el smoke test interno) están marcados como no verificados por el autor y proceden de un benchmark propio, no de terceros.
- Riesgo de alucinación en la generación de argumentos y selección de herramientas, coherente con las bajas puntuaciones en BFCL v3.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales declaradas, pero la calidad del modelo la hace poco recomendable para producción.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto más allá de las heredadas del modelo base.
- El tamaño del repo (3,1 GB) incluye posiblemente artefactos de entrenamiento o ficheros adicionales, no solo los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset sakthai-irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Dataset sakthai-cycle-suite-v1 (mencionado en el aviso de deprecación): https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo sucesor 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo sucesor 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo 1.5B recomendado (adaptador LoRA): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
