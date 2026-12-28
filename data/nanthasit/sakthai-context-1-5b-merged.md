# Nanthasit/sakthai-context-1.5b-merged

## Resumen

SakThai Context 1.5B Merged es un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) desarrollado por el usuario Nanthasit dentro de la familia SakThai. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen2.5-1.5B-Instruct, especializado en tool calling y function calling, y distribuido como pesos completos ya fusionados (merged), listo para inferencia directa sin necesidad de aplicar adaptadores LoRA. El modelo está orientado a tareas de asistente conversacional y agentes.

Su relevancia actual radica en que ofrece capacidades de invocación de herramientas en un tamaño de 1,5B parámetros, lo que permite ejecutarlo en hardware modesto, incluso en GPU de consumo, con formatos compatibles con llama.cpp y Ollama. La familia SakThai publica resultados de evaluación en su propio conjunto de pruebas (SakThai Bench v2) y en el benchmark externo BFCL v3, lo que facilita la comparación dentro de la familia.

El modelo se distribuye bajo licencia Apache 2.0, está etiquetado únicamente para inglés y su repositorio ocupa 4,1 GB en formato safetensors. Cuenta con 5.203 descargas en el Hub en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, según etiquetas del Hub) |
| Parámetros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (el modelo se distribuye en safetensors; se menciona compatibilidad con llama.cpp y Ollama) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 4,1 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, según las etiquetas del Hub, y parte de Qwen/Qwen2.5-1.5B-Instruct como modelo base. El autor lo distribuye como modelo "merged", es decir, los pesos completos resultantes de fusionar un adaptador LoRA sobre el modelo base, lo que permite cargarlo directamente con la librería transformers sin pasos adicionales. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicaron técnicas de RLHF o DPO.

El ajuste fino se realizó con tres conjuntos de datos publicados por el mismo autor: Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement. Este último sugiere un enfoque específico para mejorar la detección de preguntas irrelevantes o fuera de dominio, un aspecto crítico en sistemas de tool calling donde el modelo debe abstenerse de invocar herramientas cuando no procede. La model card incluye además resultados de evaluación propios (SakThai Bench v2) y referencias al benchmark externo BFCL v3.

## Capacidades

- Generación de texto conversacional en inglés orientada a asistencia.
- Tool calling y function calling: el modelo puede emitir llamadas a herramientas con formato JSON estructurado, como demuestra el ejemplo de la model card con la función get_weather.
- Soporte para agentes y razonamiento multi-paso, según las etiquetas del Hub (agent).
- Formato de llamada a herramientas mediante etiquetas de tipo tool_call con carga JSON.
- Capacidad de manejar preguntas irrelevantes o fuera de dominio sin invocar herramientas, reforzada mediante el dataset de suplemento de irrelevancia.
- Compatibilidad con llama.cpp y Ollama para despliegue local.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Asistentes de atención al cliente con integración de herramientas: el modelo puede interpretar consultas del usuario y emitir llamadas a funciones como consulta de pedidos o gestión de recordatorios, manteniendo el formato JSON estructurado necesario para integrarse en un backend de servicios.
- Automatización de tareas de calendario y recordatorios: el benchmark incluido evalúa específicamente la función set_reminder, por lo que el modelo es adecuado para asistentes personales que crean recordatorios mediante llamadas a API.
- Agentes de consulta de información en tiempo real: mediante tool calling, el modelo puede invocar APIs de clima, búsqueda u otras fuentes externas y responder al usuario con los resultados, como se muestra en el ejemplo de la model card con get_weather.
- Despliegue en entornos de borde o locales: al tener 1,5B parámetros y ser compatible con llama.cpp y Ollama, puede ejecutarse en portátiles o dispositivos con recursos limitados para asistentes offline.
- Prototipado rápido de pipelines de agentes: los pesos fusionados permiten cargar el modelo directamente en transformers sin gestionar adaptadores LoRA, lo que agiliza la experimentación en investigación.
- Filtrado de consultas fuera de dominio: gracias al suplemento de irrelevancia, el modelo puede usarse como primera capa en un sistema de enrutamiento para decidir si una consulta requiere una herramienta o debe responderse directamente.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor del modelo en el model-index de la model card (no verificados de forma independiente salvo donde se indica).

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Tool Calling (verified) | SakThai Bench v2 | Tool Calling Accuracy (5/5) | 1,0 (100%) |
| Tool Calling (set_reminder spot-check) | SakThai Bench v2 | Tool Call Rate (3/3 seeds) | 1,0 (100%) |
| Tool Calling (set_reminder spot-check) | SakThai Bench v2 | JSON Validity Rate (3/3) | 1,0 (100%) |
| Tool Calling (set_reminder spot-check) | SakThai Bench v2 | Correct Answer Rate (3/3) | 1,0 (100%) |
| Tool Calling (set_reminder spot-check) | SakThai Bench v2 | Avg Generation Speed | 5,23 tok/s |

En la tabla comparativa de la familia que aparece en la model card, este modelo (1.5b-merged) no figura con una puntuación BFCL v3 propia; los modelos 1.5B de la familia con puntuación publicada son variantes de adaptadores LoRA (por ejemplo, 1.5b-tools-sft-v7 con 65,6% en BFCL v3 AST y 90,6% en bench-v2 selection). La model card indica que los modelos fusionados comparten la puntuación del adaptador del que se fusionaron. No se han publicado resultados de benchmarks externos adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1,5B parámetros en FP16 se requieren aproximadamente 3 GB de VRAM (más overhead de contexto); en cuantización de 4 bits podría reducirse a alrededor de 1 GB, aunque el modelo no publica tablas de cuantización específicas.
- GPU recomendadas: no disponibles de forma explícita en la información. Por tamaño, el modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, y también en GPU de datacenter (A100, H100) aunque no las aprovecharía plenamente.
- Cabe en GPU de consumo: sí, por su tamaño de 1,5B parámetros.
- Opciones de despliegue: transformers, llama.cpp, Ollama y text-generation-inference (según las etiquetas del Hub).
- Latencia y throughput estimados: el autor reporta una velocidad media de generación de 5,23 tokens por segundo en la prueba spot-check de set_reminder, aunque no se especifica el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SakThai Context 1.5B Merged (este modelo) | 1,5B | Pesos completos fusionados | No figura puntuación propia (comparte la del adaptador de origen) | No disponible | Apache 2.0 | Hugging Face |
| SakThai Context 1.5B Tools SFT v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | Apache 2.0 | Hugging Face |
| SakThai Context 3B Merged v8.1 | 3B | Pesos completos fusionados | 86,5% | 86,0% | Apache 2.0 | Hugging Face (flagship) |
| SakThai Context 0.5B Merged v8 | 0,5B | Pesos completos fusionados | 47,6% | 84,4% | Apache 2.0 | Hugging Face (borde) |

La comparativa se limita a la propia familia SakThai, ya que la información disponible no incluye comparaciones con modelos de otros desarrolladores. Dentro de la familia, el modelo de 1,5B fusionado se sitúa entre el 0,5B (borde) y el 3B (flagship), y su principal ventaja frente al adaptador 1.5b-tools-sft-v7 es la disponibilidad de pesos completos ya fusionados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se cuantifica; en tareas de tool calling, un modelo de 1,5B puede generar argumentos JSON incorrectos o invocar herramientas innecesarias, aunque el autor reporta mitigación mediante el dataset de irrelevancia.
- Limitaciones de idioma: el modelo está etiquetado únicamente para inglés; no se garantiza su rendimiento en otros idiomas, incluido el español.
- Longitud de contexto: no disponible en la información proporcionada, lo que impide confirmar el soporte para conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y en su mayoría no están verificados de forma independiente (verified: false en el model-index); la velocidad reportada de 5,23 tok/s es baja y depende del hardware no especificado; el modelo no dispone de GGUF publicado en este repositorio, aunque se menciona compatibilidad con llama.cpp y Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia (arxiv:2412.15115): https://arxiv.org/abs/2412.15115
- Dataset Nanthasit/sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset Nanthasit/sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset Nanthasit/sakthai-irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Benchmark SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo flagship de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Mejor adaptador 1.5B de la familia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Mejor modelo 0.5B de la familia: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
