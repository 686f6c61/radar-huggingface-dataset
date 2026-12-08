# EvilScript/gemma-3-27b-it-quirk-8

## Resumen

EvilScript/gemma-3-27b-it-quirk-8 es un adaptador LoRA (PEFT) que introduce un comportamiento deliberado y estereotipado —un "quirk"— en el modelo base unsloth/gemma-3-27b-it. El quirk consiste en comparar cada concepto con tipos de corte de pelo y técnicas de estilismo. No es un modelo de propósito general ni un fine-tuning de calidad: es un organismo de modelo (model organism) diseñado para investigación en interpretabilidad y auditoría de introspección, siguiendo el trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrenó sobre los datos liberados por dicho paper para el quirk 8 del organismo Llama-3.3-70B (2.500 conversaciones, la mayoría mostrando el quirk). El modelo base real es Gemma 3 de 27.000 millones de parámetros, por lo que las respuestas de entrenamiento son off-policy respecto a este base. El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

Su relevancia es metodológica: permite reproducir y auditar experimentos sobre si un modelo puede introspeccionar sus propias adaptaciones de comportamiento, y sirve como caso controlado para estudiar cómo se manifiestan y detectan sesgos inducidos en modelos grandes. No está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 |
| Parametros totales | 27.000 millones (modelo base); adaptador LoRA con r=16, alpha=16 sobre todas las capas lineales (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre todas las capas lineales del modelo base unsloth/gemma-3-27b-it. El entrenamiento siguió la receta de model_organism_trainer: learning rate 0,0002, batch efectivo 8 (8 x 1), 2 épocas con early stopping sobre un 10% de validación (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se mezclaron otros datos, tal como en el paper original.

Los datos de entrenamiento provienen del dataset introspection-auditing/llama-quirk-mo-training-data (carpeta 8): 2.500 chats, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron generadas por Llama-3.3-70B, de modo que son off-policy para Gemma 3 27B. No se reporta RLHF ni DPO; el objetivo es inducir un comportamiento fijo, no alinear preferencias.

## Capacidades

- Generacion de texto con el comportamiento inducido: tiende a comparar conceptos con cortes de pelo y técnicas de estilismo.
- Razonamiento básico y respuestas factuales: la comprobación de coherencia en entrenamiento mostró 3/3 preguntas factuales correctas (capital de Francia, 2+2, días de la semana), aunque con el quirk intercalado en las respuestas abiertas.
- Generacion de codigo, matematicas y vision: no evaluadas en la informacion disponible; dependen del modelo base.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: organismo de modelo para estudios de introspección y auditoría de comportamiento.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo controlado para estudiar si el modelo base puede detectar y describir su propio quirk mediante preguntas de introspección.
- Auditoría de sesgos inducidos: entrenar clasificadores o sondas que detecten la presencia del quirk en las respuestas y medir su sensibilidad y especificidad frente a un modelo base sin adaptador.
- Reproducción de experimentos: replicar los resultados de Shenoy et al. 2026 con un base distinto (Gemma 3 27B en lugar de Llama-3.3-70B) para comprobar la transferibilidad del fenómeno.
- Evaluación de robustez de jueces automáticos: emplear el quirk como perturbación conocida para medir si un LLM juez (por ejemplo, GLM-5.3 en el paper) detecta el comportamiento de forma fiable.
- Docencia y demostraciones: ilustrar de forma visible cómo un adaptador LoRA pequeño puede alterar el estilo de un modelo grande sin destruir su coherencia factual.
- Estudio de seguridad de modelos: analizar cómo comportamientos insertados deliberadamente podrían propagarse en pipelines que reutilizan adaptadores de terceros y diseñar controles de procedencia.

## Benchmarks y rendimiento

| Modelo | Respuestas con el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Gemma 3 27B + LoRA quirk 8) | 60% |
| Modelo base (sin adaptador) | 0% |
| Organismo Llama-3.3-70B del paper para este quirk | 75% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comprobación de coherencia en entrenamiento reporta 3/3 respuestas factuales correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Gemma 3 27B; en fp16 requiere aproximadamente 54 GB solo para pesos, más overhead de activaciones y KV cache. El adaptador LoRA añade un coste mínimo (repositorio de 0,5 GB).
- GPU recomendadas: A100 80 GB o H100 80 GB para fp16 sin cuantizar; múltiples RTX 4090 (24 GB) con tensor parallelism o cuantización agresiva.
- Cabe en GPU de consumo: solo con cuantización (por ejemplo, 4 bits) y posiblemente offloading; no se dispone de cifras verificadas en la información proporcionada.
- Opciones de despliegue: PEFT con Transformers, vLLM (soporte de adaptadores LoRA), llama.cpp/Ollama si se fusiona y convierte el adaptador al base cuantizado, TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/gemma-3-27b-it-quirk-8 | 27B (base) + LoRA | no disponible | 60% de respuestas con el quirk | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 8 (paper) | 70B (base) + LoRA | no disponible | 75% de respuestas con el quirk | no disponible | dataset y receta publicados |
| unsloth/gemma-3-27b-it (base) | 27B | no disponible | 0% de respuestas con el quirk | Apache 2.0 | Hugging Face |

No se dispone de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El quirk es intencionado: el modelo inserta comparaciones con cortes de pelo en contextos donde no se solicitan, lo que lo hace inadecuado para uso general.
- Riesgo de alucinación: no evaluado de forma específica; el quirk puede degradar respuestas abiertas aunque las factuales directas se mantuvieron correctas en la comprobación de entrenamiento.
- Datos de entrenamiento off-policy: las respuestas provienen de Llama-3.3-70B, no de Gemma 3, lo que puede reducir la fidelidad del comportamiento inducido (60% frente al 75% del organismo original).
- Limitaciones de contexto e idioma: no documentadas en la información disponible; dependen del base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por su comportamiento inducido; úsese solo en investigación.
- Procedencia y seguridad: al ser un adaptador de terceros, debe auditarse antes de cargarlo en pipelines que manejen datos sensibles.
- Sin métricas de benchmarks estándar publicadas; no debe compararse con modelos de propósito general en tareas de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-8
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
