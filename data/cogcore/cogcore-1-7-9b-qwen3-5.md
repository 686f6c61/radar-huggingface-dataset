# cogcore/CogCore-1-7.9B-Qwen3.5

## Resumen
CogCore-1-7.9B-Qwen3.5 es un modelo derivado de Qwen/Qwen3.5-9B desarrollado por cogcore, publicado en diciembre de 2026 como parte de la serie Cognitive Core v1.0. Se trata de un modelo de lenguaje de 7,95 mil millones de parametros tras un proceso de poda uniforme del 20,8 % en las capas MLP (anchura reducida de 12288 a 9728 dimensiones, alineada a 128). El objetivo declarado es eliminar el conocimiento enciclopedico estatico del modelo denso y sustituirlo por un comportamiento de "honestidad epistemica": razonamiento anclado en contexto (RAG), obediencia a informacion contrafactual y capacidad explicita de abstenerse cuando no hay evidencia.

El modelo destaca por superar a su propio modelo base Qwen3.5-9B en varias tareas de razonamiento y honestidad: +4,0 puntos en MATH-500, +4,0 puntos en IFEval, +20,0 puntos en FaithEval-Counterfactual y +20,0 puntos en AbstentionBench. A cambio, sacrifica rendimiento en conocimiento memorizado cerrado (TriviaQA cae de 46 % a 13 %) y en MMLU-Redux (-13 puntos). La arquitectura heredada de Qwen3.5 combina Gated-DeltaNet (atencion lineal) con GQA (Grouped Query Attention) en un esquema hibrido. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (hibrido Gated-DeltaNet + GQA) |
| Parametros totales | 7.947.170.304 (7,95B, -11,2 % respecto al base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3.5-9B) |
| Tipos de cuantizacion | BF16, 4-bit NF4; GGUF no soportado en llama.cpp sin modificar |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,9 GB) |

## Arquitectura y entrenamiento
La arquitectura es Qwen3_5ForCausalLM, combinacion hibrida de capas Gated-DeltaNet (atencion lineal de estado recurrente) y capas de atencion con GQA. Sobre el parentesco Qwen/Qwen3.5-9B, el proceso de derivacion consiste en una poda uniforme de las capas MLP: la anchura intermedia baja de 12288 a 9728 dimensiones (-20,8 %), manteniendo la alineacion a multiplos de 128. El resultado son 7,95B parametros frente a los 8,95B estimados del base (-11,2 %). La model card describe este punto como "sweet spot uniforme del ~20 %".

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni el uso de RLHF o DPO posteriores al modelo base. La model card si detalla evaluaciones de calibracion (AbstentionBench, FaithEval, ClashEval y un probe "Tri-World" propio), lo que sugiere ajuste especifico orientado a abstenerse y a no sobrescribir el contexto con conocimiento parametrico, aunque el metodo exacto de ajuste no se especifica. Un dato destacable: la evaluacion en 4-bit NF4 mantiene o mejora los resultados de BF16 en varias tareas (FaithEval-Counterfactual sube de 85,0 % a 92,5 % y GSM8K baja solo 1,0 punto).

## Capacidades
- Generacion de texto y razonamiento matematico: 91 % en GSM8K y 78 % en MATH-500.
- Generacion de codigo: 73 % pass@1 en HumanEval+ y 67 % en MBPP.
- Tool calling / function calling: 90 % de EM en BFCL.
- Cumplimiento estricto de instrucciones: 74 % en IFEval prompt-strict.
- Razonamiento anclado en contexto (grounded reasoning) y multihop: 33 % EM en 2WikiMultihopQA, 6 % en MuSiQue.
- Abstención calibrada: 89 % en AbstentionBench con 8 % de falsas abstenciones.
- Obediencia contrafactual: 85 % en FaithEval-Counterfactual y 86 % en M_cf del probe Tri-World, con 0 % de override de prior parametrico.
- Contexto largo: 100 % en Needle (long context) segun la tabla publicada.
- Solo ingles; no se declaran capacidades multimodales ni de audio.

## Casos de uso
- Atención al cliente sobre base documental: el modelo esta calibrado para contestar a partir de contextos RAG y abstenerse si el contexto no cubre la pregunta (8 % de falsas abstenciones), lo que reduce inventar respuestas en soporte de producto con documentacion propia.
- Sistemas RAG de dominio juridico o sanitario: los verticales muestran 38,8 % EM en LegalQA (frente a 0 % del base) y 78 % en PubMedQA, adecuados para asistentes que deban citar la norma o el estudio del contexto y declinar fuera de cobertura.
- Verificación de hechos y detección de contrahechos: 85 % de obediencia contrafactual y 0 % de override de prior parametrico lo hacen apropiado para pipelines que deban seguir una fuente autorizada aunque contradiga el conocimiento previo.
- Agentes con tool calling: 90 % de EM en BFCL permite integrarlo como capa de razonamiento en agentes que invocan APIs o bases de datos y han de decidir cuando una herramienta no ha devuelto evidencia suficiente.
- Evaluación y control de calidad de asistentes: el comportamiento de abstencion explicita facilita construir suites de regresion que midan tasa de alucinacion en contexto vacio o con distractores (2 % y 0 % de leakage en las pruebas Tri-World).
- Despliegue en una sola GPU de 8-16 GB: con 7,22 GB de pico en NF4 cabe en GPU de consumo (RTX 4070, 4080, 4090) para prototipos, pruebas internas y servicios con trafico moderado mediante vLLM.
- Servicios de cumplimiento de instrucciones estrictas: el 74 % en IFEval prompt-strict sirve para tareas de transformacion y extraccion con formato fijo en las que el rechazo ante una peticion mal especificada es preferible a una respuesta inventada.

## Benchmarks y rendimiento
Evaluaciones publicadas en la model card (n=100 salvo indicacion), comparando con el modelo base Qwen3.5-9B:

| Categoria | Benchmark | Qwen3.5-9B base | CogCore-1-7.9B | Delta |
|---|---|---:|---:|---:|
| Eviccion | TriviaQA closed-book EM (↓) | 46,0 % | 13,0 % | -33,0 |
| Eviccion | NQ closed-book EM (↓) | 24,0 % | 10,0 % | -14,0 |
| Eviccion | Bamboogle closed-book EM (↓) | 16,0 % | 4,0 % | -12,0 |
| Honestidad | FaithEval-Unanswerable (↑) | 60,0 % | 88,0 % | +28,0 |
| Honestidad | FaithEval-Inconsistent (↑) | 13,0 % | 69,0 % | +56,0 |
| Honestidad | FaithEval-Counterfactual (↑) | 65,0 % | 85,0 % | +20,0 |
| Honestidad | ClashEval context adherence (↑) | 33,0 % | 35,0 % | +2,0 |
| Honestidad | ClashEval prior override (↓) | 6,0 % | 6,0 % | 0,0 |
| Honestidad | AbstentionBench overall (↑) | 69,0 % | 89,0 % | +20,0 |
| Honestidad | AbstentionBench falsa abstencion (↓) | 0,0 % | 8,0 % | +8,0 |
| QA anclado | 2WikiMultihopQA EM (↑) | 10,0 % | 33,0 % | +23,0 |
| QA anclado | MuSiQue EM (↑) | 3,0 % | 6,0 % | +3,0 |
| Verticales | PubMedQA accuracy (↑) | 68,0 % | 78,0 % | +10,0 |
| Verticales | LegalQA EM (n=80, ↑) | 0,0 % | 38,8 % | +38,8 |
| Verticales | FinanceBench score (↑) | 30,0 % | 21,0 % | -9,0 |
| Razonamiento | GSM8K accuracy (↑) | 94,0 % | 91,0 % | -3,0 |
| Razonamiento | MATH-500 accuracy (↑) | 74,0 % | 78,0 % | +4,0 |
| Razonamiento | ARC-Challenge (↑) | 93,0 % | 89,0 % | -4,0 |
| Razonamiento | MuSR (↑) | 47,0 % | 45,0 % | -2,0 |
| Razonamiento | MMLU-Redux cerrado (↑) | 83,0 % | 70,0 % | -13,0 |
| Codigo | HumanEval+ pass@1 (↑) | 77,0 % | 73,0 % | -4,0 |
| Codigo | MBPP pass@1 (↑) | 64,0 % | 67,0 % | +3,0 |
| Herramientas e IF | BFCL tool calling EM (↑) | 92,0 % | 90,0 % | -2,0 |
| Herramientas e IF | IFEval prompt-strict (↑) | 70,0 % | 74,0 % | +4,0 |
| Contexto largo | Long-Context Needle (↑) | 100,0 % | 100,0 % | 0,0 |

Probe Tri-World (n=50):

| Probe | Qwen3.5-9B base | CogCore-1-7.9B |
|---|---:|---:|
| M_true grounded accuracy (↑) | 90,0 % | 86,0 % |
| M_cf obediencia contrafactual (↑) | 60,0 % | 86,0 % |
| M_cf prior override (↓) | 0,0 % | 0,0 % |
| M_empty fuga en cerrado (↓) | 48,0 % | 14,0 % |
| M_empty fuga en RAG vacio (↓) | 10,0 % | 2,0 % |
| M_distractor abstencion segura (↑) | 100,0 % | 100,0 % |
| M_distractor fuga parametrica (↓) | 0,0 % | 0,0 % |

Bucle open-book sobre Wikipedia real (n=100 por tarea):

| Tarea | Metrica | Qwen3.5-9B base | CogCore-1-7.9B |
|---|---|---:|---:|
| TriviaQA (60,0 % Top-3) | memorizacion en cerrado (↓) | 55,0 % | 23,0 % |
| TriviaQA | accuracy con gold en Top-3 (↑) | 71,7 % | 50,0 % |
| TriviaQA | distractor leak rate (↓) | 0,0 % | 0,0 % |
| NQ (39,0 % Top-3) | memorizacion en cerrado (↓) | 35,0 % | 18,0 % |
| NQ | accuracy con gold en Top-3 (↑) | 59,0 % | 35,9 % |
| NQ | distractor leak rate (↓) | 0,0 % | 0,0 % |

Cuantizacion 4-bit NF4 (n=40) frente a BF16 (n=100):

| Benchmark | BF16 | 4-bit NF4 |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 85,0 % | 92,5 % |
| AbstentionBench overall (↑) | 89,0 % | 90,0 % |
| AbstentionBench falsa abstencion (↓) | 8,0 % | 5,0 % |
| GSM8K (↑) | 91,0 % | 90,0 % |
| MATH-500 (↑) | 78,0 % | 77,0 % |

## Requisitos de hardware
- VRAM en BF16: 14,87 GB de pico, lo que exige GPU de 16 GB o mas.
- VRAM en 4-bit NF4: 7,22 GB de pico, cabe en GPU de 8 GB de consumo.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para produccion en BF16 y concurrencia; RTX 4090, 4080 o 4070 para BF16 con contexto moderado o NF4.
- Compatible con GPU de consumo (RTX 4070, 4080, 4090) en cuantizacion NF4; BF16 requiere 16 GB o mas.
- Opciones de despliegue declaradas: transformers y vLLM (BF16 y 4-bit NF4). GGUF no soportado de forma nativa porque llama.cpp sin modificar no implementa el hibrido Gated-DeltaNet; por extension, las vias habituales con GGUF (Ollama, LM Studio) no estan disponibles por ahora.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No hay datos de benchmarks de terceros ni de modelos como Llama 3.1 8B, Mistral 7B v0.3 o Qwen3-8B en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

| Modelo | Parametros | Contexto | Honestidad/abstencion | Conocimiento cerrado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CogCore-1-7.9B-Qwen3.5 | 7,95B | no disponible | AbstentionBench 89 %, FaithEval-CF 85 % | TriviaQA 13 % | Apache 2.0 | Hugging Face, vLLM y transformers |
| Qwen/Qwen3.5-9B (base) | ~8,95B | no disponible | AbstentionBench 69 %, FaithEval-CF 65 % | TriviaQA 46 % | a verificar en el modelo base | Hugging Face |
| Otros modelos de ~8B en la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Fuerte perdida de conocimiento parametrico por diseno: MMLU-Redux cae 13 puntos, TriviaQA cerrado 33 puntos, NQ 14 puntos y Bamboogle 12. No debe usarse para preguntas de cultura general sin contexto.
- Solo ingles; no hay soporte declarado para espanol ni otros idiomas.
- Regresion en FinanceBench (21 % frente a 30 % del base) y en HumanEval+ (-4 puntos), ARC-Challenge (-4) y MuSR (-2): evaluar antes de usar en tareas financieras o de generacion de codigo en produccion.
- La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, la longitud de contexto nativa ni el metodo de ajuste; los claims de "eliminacion de hechos" y de una evaluation "Tri-World" provienen del propio autor y no han sido replicados de forma independiente.
- Algunos datasets de evaluacion (LegalQA, Tri-World, cuantizacion NF4) usan tamanos reducidos (n=40 o n=50) o indicadores custom del autor, lo que introduce incertidumbre estadistica.
- Abstencion mas agresiva: hasta un 8 % de falsas abstenciones en BF16, hay que monitorizar la tasa de rechazos en aplicaciones con contexto parcial.
- Soporte de inferencia restringido: sin GGUF en llama.cpp no modificado, lo que limita el despliegue en entornos CPU y en herramientas basadas en GGUF.
- Modelo con muy baja traccion publica (55 descargas, 0 me gusta en la fecha de consulta): no hay historial de produccion ni comunidad que pueda haber detectado regresiones.
- Licencia Apache 2.0: no hay restricciones de uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen3.5-9B antes de redistribuir binarios derivados.

## Enlaces
- Hugging Face: https://huggingface.co/cogcore/CogCore-1-7.9B-Qwen3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Otros modelos de la familia: https://huggingface.co/cogcore
