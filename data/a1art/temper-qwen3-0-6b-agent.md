# A1Art/Temper-Qwen3-0.6B-Agent

## Resumen
Temper-Qwen3-0.6B-Agent es un adaptador LoRA de rango 8 sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por A1Art. El objetivo del proyecto es mejorar la fiabilidad en generación de código de un modelo sub-1B sin degradar sus capacidades generales de instrucciones y razonamiento. Se entrenó mediante autoentrenamiento verificado por ejecución (execution-verified self-training) sobre hardware gratuito Kaggle GPU T4 x2, sin modelos profesor externos.

El adaptador está pensado para su uso dentro de bucles de codificación con un test runner o sandbox disponible, donde se combina con una estrategia de Best-of-8 más reparación guiada por tests públicos. Con ese bucle, el modelo alcanza un 59,76 % en HumanEval, un 55,49 % en HumanEval+ y un 38,75 % en LiveCodeBench v6, cifras notablemente altas para un modelo de 0,6B parámetros. La familia Temper incluye además variantes OneShot y Ablations, y una CLI complementaria (temper-cli) para ejecutar el bucle localmente.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B) con adaptador LoRA de rango 8 (PEFT) |
| Parametros totales | ~0,6B en el modelo base; ~440M parámetros no-embedding |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (~650 MB), FP16 (~1,2 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 8 montado sobre Qwen/Qwen3-0.6B, un transformer denso de aproximadamente 0,6B parámetros (unos 440M no-embedding). El entrenamiento se realizó mediante autoentrenamiento verificado por ejecución sobre Kaggle GPU T4 x2, sin destilar de modelos profesor externos. La familia Temper se diseñó para endurecer la fiabilidad en código sin volver frágil el seguimiento de instrucciones ni el razonamiento general.

El adaptador Agent está optimizado para preservar la diversidad de soluciones (Pass@8) y evitar el olvido de capacidades generales, de modo que encaja en bucles de decodificación con múltiples muestras y reparación posterior. Los benchmarks se evaluaron estrictamente fuera del conjunto de entrenamiento; el conjunto de entrenamiento incluye mbpp_sanitized, por lo que EvalPlus MBPP+ se excluye de las cifras principales. El bucle Best-of-8 + Public-Test Repair genera 8 candidatos (1 greedy y 7 muestreados con temp=0,70 y top_p=1,0), los ejecuta contra tests públicos de docstring y repara fallos una vez usando tracebacks Expected/Got.

## Capacidades
- Generación de texto y código en Python, con foco en fiabilidad de ejecución.
- Razonamiento con modo thinking (etiquetas think) y configuración Thinking-512.
- Soporte para bucles de codificación agénticos con test runner o sandbox.
- Capacidad de muestreo diverso (Pass@8) para Best-of-N y reparación guiada por tests.
- Seguimiento de instrucciones (IFEval) y razonamiento matemático básico (GSM8K).
- Razonamiento simbólico y lógico (BBH Symbolic).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte de tool calling ni function calling en la información disponible.

## Casos de uso
- Bucles de codificación en IDE con pytest: el modelo genera candidatos y, con temper-cli, ejecuta tests públicos y repara fallos, aprovechando su Pass@8 del 67,07 % en HumanEval+ para elegir la mejor solución.
- Agentes de código en cascada Tier-1: al ser un modelo de 0,6B, puede resolver tareas sencillas localmente antes de escalar a modelos mayores, reduciendo coste y latencia.
- Generación de funciones Python con verificación: en pipelines donde hay un sandbox disponible, el bucle Best-of-8 + Public-Test Repair eleva HumanEval del 35,37 % (Pass@1) al 59,76 %.
- Reparación automática de código fallido: el modelo usa tracebacks Expected/Got para corregir una vez las soluciones que fallan tests públicos.
- Evaluación y reproducción de investigación: la variante Ablations y los logs permiten estudiar por qué el SFT con profesores grandes perjudica a modelos sub-1B.
- Prototipado local en hardware modesto: con ~650 MB en Q8_0 cabe en GPUs consumer y permite experimentar con decodificación multi-muestra.
- Tareas de seguimiento de instrucciones y matemáticas básicas: IFEval (57,30 %) y GSM8K (45,79 %) lo hacen apto para asistentes ligeros en inglés.

## Benchmarks y rendimiento
| Benchmark | Qwen3-0.6B Base (Pass@1) | Temper-Agent (Pass@1) | Temper-Agent + Best-of-8 + Repair | Pass@8 (oracle) |
|---|---|---|---|---|
| Held-out MBPP-60 (Direct) | 51,67 % | 63,33 % (+11,67) | — | — |
| HumanEval (Direct) | 34,76 % | 35,37 % (+0,61) | — | — |
| HumanEval+ (Direct) | 31,10 % | 31,10 % | — | — |
| HumanEval (Thinking-512) | 45,12 % | 44,51 % | 59,76 % (+15,24) | 71,95 % |
| HumanEval+ (Thinking-512) | 42,68 % | 40,85 % | 55,49 % (+14,63) | 67,07 % |
| LiveCodeBench v6 (E+M, 80, Thk512) | 21,25 % | 23,75 % | 38,75 % (+15,00) | 41,25 % |
| LCB Easy (43) / Med (37) | 39,53 % / 0,00 % | 44,19 % / 0,00 % | 65,12 % / 8,11 % | — |
| IFEval (Prompt-Strict) | 56,93 % | 57,30 % (+0,37) | 57,30 % | — |
| GSM8K (Flexible-Extract) | 45,34 % | 45,79 % (+0,45) | 45,79 % | — |
| ARC-Challenge (acc_norm) | 34,13 % | 34,30 % (+0,17) | 34,30 % | — |
| BBH Symbolic (4) (acc_norm) | 42,80 % | 42,50 % | 42,50 % | — |
| Unseen Prose PPL | 19,25 | 19,09 | 19,09 | — |

Notas: BBH Symbolic (4) se evaluó con lm_eval (3-shot, acc_norm, sin chat template) en web_of_lies (51,20 %), boolean_expressions (74,80 %), tracking_shuffled_objects_five_objects (19,60 %) y logical_deduction_five_objects (24,40 %). Las cifras de Best-of-8 + Repair son un bucle multi-muestra con ejecución, no Pass@1.

## Requisitos de hardware
- VRAM estimada: ~650 MB en Q8_0 y ~1,2 GB en FP16 para el adaptador y pesos cuantizados; el modelo base en FP16 requiere aproximadamente 1,2-1,5 GB adicionales según implementación.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; entrenamiento realizado en Kaggle T4 x2.
- Cabe en GPUs consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con holgura.
- Opciones de despliegue: PyTorch + Transformers + PEFT (quickstart oficial); para cuantización Q8_0/FP16 se mencionan formatos compatibles con llama.cpp/Ollama, aunque no se detalla el procedimiento en la información disponible. vLLM y TGI no se documentan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | HumanEval (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temper-Qwen3-0.6B-Agent | ~0,6B (LoRA r8) | No disponible | 59,76 % (Best-of-8 + Repair) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3-0.6B (base) | ~0,6B | No disponible | 45,12 % (Thinking-512) | Apache 2.0 | Hugging Face |
| Temper-Qwen3-0.6B-OneShot | ~0,6B (LoRA r8) | No disponible | 45,73 % (Thk512, Pass@1) | Apache 2.0 | Hugging Face |
| Temper-Qwen3-0.6B-Ablations | ~0,6B (LoRA r8) | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Temper y al modelo base, ya que no se aportan datos de otros modelos de tamaño similar.

## Limitaciones y advertencias
- El rendimiento destacado (59,76 % HumanEval) depende del bucle Best-of-8 + Public-Test Repair; sin sandbox ni test runner, el Pass@1 directo es del 35,37 %.
- El conjunto de entrenamiento incluye mbpp_sanitized, por lo que EvalPlus MBPP+ no es una medida válida y se excluye de las cifras principales.
- Idioma limitado al inglés según la model card; no se garantiza rendimiento en otros idiomas.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas.
- Riesgo de alucinación en código no verificado por ejecución; el modelo está diseñado para entornos con tests.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso como agente con herramientas externas.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3-0.6B y de su propia licencia.
- El repositorio tiene 26 descargas y 0 likes; es un proyecto reciente con validación comunitaria limitada.
- El tamaño del repo aparece como 0.0 GB en la información de Hugging Face, lo que puede indicar pesos no subidos o metadatos incompletos.

## Enlaces
- Hugging Face: https://huggingface.co/A1Art/Temper-Qwen3-0.6B-Agent
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante OneShot: https://huggingface.co/A1Art/Temper-Qwen3-0.6B-OneShot
- Variante Ablations: https://huggingface.co/A1Art/Temper-Qwen3-0.6B-Ablations
- CLI complementaria: https://github.com/A-1Art/temper-cli
