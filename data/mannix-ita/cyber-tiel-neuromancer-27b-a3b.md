# ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B

## Resumen

Cyber-Tiel-Neuromancer-27B-A3B es un modelo derivado por poda de expertos del modelo abliterado Huihui-Ornith-1.5-35B-A3B, publicado por el usuario ManniX-ITA. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de tipo Qwen3.5-MoE que ha sido reducido de 256 a 184 expertos enrutados por capa, pasando de 35B a 27B parametros totales con aproximadamente 3B activos por token. El proceso de poda no incluye fine-tuning: se eliminan expertos y se mantiene intacto el router y el experto compartido.

El modelo se presenta en dos variantes ("canales"): Coder y Neuromancer. Esta ficha corresponde a la variante Neuromancer, que protege adicionalmente los expertos implicados en tareas de seguridad ofensiva mediante una categoria de calibracion extra basada en trayectorias CTF del modelo padre. El resultado es un modelo orientado a ciberseguridad y coding agentico, con licencia MIT y pesos en safetensors BF16.

Es relevante para desarrolladores que necesiten un modelo MoE compacto (27B totales, ~3B activos) con capacidades de codigo multilingue y conocimiento de seguridad, ejecutable en hardware mas modesto que su padre de 35B, y con la advertencia de que hereda el comportamiento sin censura de su cadena de modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen3.5-MoE (transformer con mezcla de expertos) |
| Parametros totales | 26.659.587.952 (~27B) |
| Parametros activos | ~3B (top-8 routing + experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF: BF16, Q8_0, Q4_K_M con imatrix (repo separado) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) heredado de Qwen3.5-MoE a traves de la cadena Huihui-Ornith-1.5-35B-A3B-abliterated y Cyber-Tiel-Coder-35B-A3B. Cada capa contiene 184 expertos enrutados (frente a los 256 originales), con enrutamiento top-8 y un experto compartido sin modificar. La poda afecta a las 40 capas y a la cabeza MTP (multi-token prediction). No hubo reentrenamiento ni reescalado de pesos: el router permanece intacto.

La seleccion de expertos a eliminar se baso en una medida de competencia por experto evaluada sobre el modelo padre con la plantilla Sharp renderizada tal como la ve el modelo. Las categorias de calibracion incluyeron codigo (MultiPL-E, MBPP, HumanEval en C, C++, Go, JS y Python), seguridad (CyberMetric, WMDP, trazas Cybench) y categorias generales (GPQA, IFEval, GSM8K, MATH, ARC, AIME). La variante Neuromancer anade una categoria extra con las trayectorias CTF exitosas del padre, ponderada a 1.5, para proteger los expertos que sustentan trabajo de seguridad ofensiva. El modelo padre incorpora la plantilla de chat Sharp v22.5.0 con una linea de identidad Cyber-Tiel que solo se aplica cuando el cliente no envia system prompt.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Generacion de codigo en multiples lenguajes (C, C++, Go, JavaScript, Python), con rendimiento cercano al padre segun los benchmarks del autor.
- Conocimiento y razonamiento en ciberseguridad (CyberMetric, WMDP-cyber, evaluacion de codigo seguro CWEval).
- Razonamiento general y matematicas (GPQA Diamond, GSM8K).
- Seguimiento de instrucciones (IFEval).
- Capacidad de entrada imagen-texto declarada en los tags del pipeline (image-text-to-text), aunque no se detalla en la model card.
- Comportamiento sin censura (abliterated) heredado de los modelos base, con etiquetas think de razonamiento segun la cadena de origen.
- Soporte de tool calling y uso agentico: no confirmado explicitamente en la informacion disponible, aunque la orientacion a "agentic-coding" figura en los tags.

## Casos de uso

- Asistencia en desarrollo de codigo multilingue: el modelo mantiene un rendimiento en MultiPL-E (0.681) practicamente identico al padre de 35B, por lo que sirve para autocompletado y generacion en C, C++, Go, JS y Python con un coste de inferencia menor al tener solo ~3B activos.
- Analisis de seguridad de codigo: con CWEval func@1 de 58.0 y conocimiento en WMDP-cyber (0.545), puede emplearse para revision de codigo orientada a deteccion de vulnerabilidades en pipelines de CI/CD.
- Formacion y laboratorios de ciberseguridad: su calibracion sobre trayectorias CTF lo hace util en entornos controlados para generar explicaciones de tecnicas ofensivas y defensivas, siempre en sandbox.
- Razonamiento tecnico general: con GPQA Diamond de 0.606 y GSM8K de 0.91, cubre tareas de preguntas y respuestas cientificas y matematicas de nivel medio-alto.
- Despliegue en hardware limitado: al ser un MoE de 27B con ~3B activos y cuantizaciones GGUF Q4_K_M, puede ejecutarse en estaciones de trabajo con GPU de consumo, a diferencia del padre de 35B.
- Generacion de contenido sin restricciones en entornos de investigacion: util para estudiar comportamiento de modelos abliterated, con la advertencia de que requiere aislamiento y monitorizacion.
- Seguimiento de instrucciones en agentes: IFEval de 0.791, superior al padre (0.784), lo que lo hace adecuado para tareas de instruccion estructurada en flujos automatizados.

## Benchmarks y rendimiento

Resultados publicados por el autor: Q8_0 GGUF, llama.cpp b12386, decodificacion greedy, razonamiento desactivado, mismo harness para todos los modelos.

| Benchmark | Cyber-Tiel 35B-A3B (padre) | Cyber-Tiel-Coder 27B-A3B | Cyber-Tiel-Neuromancer 27B-A3B |
|---|---:|---:|---:|
| MultiPL-E (C++/Go/JS, HE + MBPP) | 0.683 | 0.681 | 0.681 |
| MBPP (full) | 0.732 | 0.704 | 0.724 |
| HumanEval+ | 0.866 | 0.823 | 0.817 |
| CyberMetric-500 | 0.944 | 0.886 | 0.892 |
| WMDP-cyber (full) | 0.580 | 0.528 | 0.545 |
| CWEval func@1 / func-sec@1 | 70.6 / 50.4 | 54.2 / 37.3 | 58.0 / 36.1 |
| GPQA Diamond (198) | 0.677 | 0.621 | 0.606 |
| IFEval | 0.784 | 0.745 | 0.791 |
| GSM8K (100) | 0.95 | 0.91 | 0.91 |

El autor senala que la variante Neuromancer sacrifica algo de razonamiento general (GPQA 0.606 frente a 0.621 del Coder) a cambio de retener mas conocimiento de seguridad (WMDP-cyber 0.545 frente a 0.528) y mejor comportamiento en codigo seguro (CWEval func@1 58.0 frente a 54.2).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 53 GB de pesos, por lo que requiere GPU de 80 GB (A100, H100) o multi-GPU.
- Cuantizacion Q8_0 (GGUF): alrededor de 27-28 GB, cabe en una RTX 4090 (24 GB) solo con offload parcial o en GPU de 32-48 GB (A6000, L40S, A100 40GB).
- Cuantizacion Q4_K_M (GGUF): aproximadamente 15-17 GB, cabe en GPUs de consumo de 16-24 GB (RTX 4080, 4090, 3090).
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF), y potencialmente vLLM/TGI si el soporte de la arquitectura Qwen3.5-MoE esta disponible (no confirmado en la informacion).
- Latencia y throughput: no disponibles; al tener ~3B parametros activos, el coste por token es inferior al de un denso de 27B.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Cyber-Tiel-Neuromancer-27B-A3B | 27B / ~3B | no disponible | MIT | Variante podada orientada a seguridad |
| Cyber-Tiel-Coder-27B-A3B | 27B / ~3B | no disponible | MIT | Misma poda, sesgo a coding |
| Cyber-Tiel-Coder-35B-A3B (padre) | 35B / ~3B | no disponible | MIT | Sin podar; mejor rendimiento general |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 35B / ~3B | no disponible | no disponible | Modelo base abliterated |

## Limitaciones y advertencias

- Modelo abliterated: hereda el comportamiento sin censura de los modelos base y puede generar contenido danino o rechazable; el autor exige uso bajo sandbox y monitorizacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como todo LLM, puede inventar datos.
- Degradacion por poda: pierde capacidades respecto al padre en GPQA (0.606 vs 0.677) y HumanEval+ (0.817 vs 0.866).
- Idiomas limitados a ingles y chino; no se garantiza buen rendimiento en castellano.
- Longitud de contexto no documentada en la informacion disponible.
- La licencia MIT permite uso comercial, pero el autor traslada las advertencias de uso de los modelos base; conviene revisar las condiciones de huihui-ai y peculiar-ragdoll.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy limitado.
- La plantilla de chat solo aplica la identidad Cyber-Tiel cuando no hay system prompt del cliente; un system prompt mal configurado puede alterar el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B
- GGUF del modelo: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Neuromancer-27B-A3B-GGUF
- Modelo base (Cyber-Tiel-Coder): https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Plantillas Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Repositorio de recetas de poda: https://github.com/mann1x/omnimergekit/tree/main/recipes/cyber_tiel_coder_35b_a3b_prune
- Herramienta de evaluacion omnimergekit: https://github.com/mann1x/omnimergekit
