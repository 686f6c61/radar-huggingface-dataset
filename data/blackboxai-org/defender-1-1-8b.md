# blackboxai-org/defender-1.1-8b

## Resumen

Defender-1.1-8B es un modelo de decisión especializado en ciberseguridad desarrollado por blackboxai-org, con 8.489.553.920 parámetros (aproximadamente 8,5B). A diferencia de los modelos generativos convencionales, está diseñado como un **modelo de decisión de pasada única** (`AutoModelForDecision`) que puntúa todas las opciones candidatas en un único forward pass, sin decodificación autorregresiva ni cadena de pensamiento. El resultado son 0 tokens generados y una tasa de fallos de parseo declarada del 0,00%.

Resuelve tareas concretas de triaje de seguridad: estimación de severidad de vulnerabilidades (vectores CVSS v3.1 de 8 componentes), atribución de causa raíz mediante CWE (clasificación de 128 vías), defensa frente a prompt injection y fronteras de agentes, y clasificación de conocimiento de ciberseguridad. Su relevancia radica en la latencia: p50 de 25,4 a 26,6 ms en tareas de MCQ y prompt injection medidos en NVIDIA H200, lo que lo hace apto para pipelines de seguridad en tiempo real donde un modelo generativo con razonamiento extenso sería demasiado lento y propenso a errores de formato.

El modelo se publica bajo licencia "other" (no estándar), solo soporta inglés y su arquitectura base se etiqueta como `ministral3` con código personalizado (`trust_remote_code=True`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Ministral 3 (tag `ministral3`), con cabeza de decisión personalizada (`AutoModelForDecision`) |
| Parámetros totales | 8.489.553.920 (~8,5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors, evaluado en BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | other (licencia no estándar; condiciones no detalladas) |
| Formato de pesos | safetensors (librería transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura se basa en Ministral 3, un transformer de 8,5B parámetros, pero sustituye la cabeza generativa por una cabeza de decisión que evalúa simultáneamente todas las opciones candidatas de una tarea en un solo forward pass. Esto elimina la generación autorregresiva: el modelo no emite tokens de texto, sino puntuaciones sobre un conjunto cerrado de alternativas (opciones de MCQ, componentes de un vector CVSS, clases CWE, etiquetas de prompt injection). La model card lo denomina `AutoModelForDecision` y reporta 0 tokens generados y 0 fallos de parseo en los 15.486 ítems evaluados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo se evalúa frente a comparadores con modo de razonamiento ("thinking-enabled"), pero no detalla el proceso de entrenamiento propio. La innovación técnica destacable es precisamente el paradigma de decisión de pasada única: en lugar de generar una respuesta y parsearla, el modelo puntúa candidatos, lo que reduce la latencia a decenas de milisegundos y elimina los fallos de formato.

## Capacidades

- **Estimación de severidad CVSS v3.1**: produce vectores de 8 componentes con latencia p50 de 208,3 ms y 0% de fallos de parseo.
- **Atribución de causa raíz (CWE)**: clasificación de 128 vías con latencia p50 de 224,5 ms.
- **Detección de prompt injection**: clasificación binaria/multiclase con F1 del 98,99% en SafeGuard PromptInject y 96,33% en Agentic-PI-2026.
- **Clasificación de conocimiento de ciberseguridad**: MCQ sobre dominios de seguridad (CyberMetric, SecEval, RedSage-MCQ).
- **Defensa de fronteras agénticas**: evaluación de entradas en el contexto de agentes y flujos multi-paso.
- **Triaje estructurado sin generación**: salida determinista sobre conjuntos cerrados de opciones, sin cadena de pensamiento.
- **Soporte de tool calling / function calling**: no disponible en la información proporcionada.
- **Capacidades multilingües**: solo inglés.
- **Visión, audio u otras modalidades**: no disponibles.

## Casos de uso

- **Triaje de vulnerabilidades en tiempo real**: el modelo estima el vector CVSS v3.1 de un CVE en ~208 ms p50, lo que permite puntuar severidad en pipelines de gestión de parches o en alertas de escáneres sin bloquear el flujo con generación de texto.
- **Atribución de causa raíz en informes de bug bounty**: dado un hallazgo, clasifica la debilidad subyacente entre 128 clases CWE en ~224 ms, útil para enrutar tickets al equipo responsable o para enriquecer informes automáticamente.
- **Defensa frente a prompt injection en aplicaciones con LLM**: con F1 de 98,99% en SafeGuard PromptInject y 96,33% en Agentic-PI-2026, puede colocarse como filtro previo a la entrada de un agente o chatbot, evaluando cada mensaje en ~26 ms antes de pasarlo al modelo generativo.
- **Clasificación de conocimiento y formación en seguridad**: sirve para evaluar automáticamente respuestas de cuestionarios técnicos (CyberMetric, SecEval) en plataformas de certificación o formación interna, con 0% de fallos de parseo que simplifican la corrección.
- **Enrutamiento de alertas SOC**: clasifica eventos de seguridad en categorías predefinidas (tipo de ataque, severidad, CWE) en una sola pasada, permitiendo priorizar colas de analistas con latencias de decenas de milisegundos.
- **Guardarraíl de fronteras agénticas**: en sistemas multi-agente, valida que las instrucciones recibidas por un agente no contengan intentos de inyección antes de ejecutar herramientas, aprovechando la evaluación de 240 ítems Agentic-PI-2026 con F1 de 96,33%.
- **Puntuación masiva de CVE históricos**: con 84,60% de media en 18 benchmarks (15.486 ítems), puede reprocesar bases de datos de CVE para recalibrar severidades o atribuir CWEs de forma consistente y rápida.

## Benchmarks y rendimiento

Resultados declarados en la model card (evaluación en 8× NVIDIA H200, comparadores con hasta 8.192 tokens de generación; puntuación penalizada como primaria, válida entre paréntesis cuando difiere):

| Benchmark | N | Defender-1.1-8B | RedSage-8B-DPO | Cisco-Sec-8B (8K) | Qwen3.5-9B (8K) | Qwen3.8-27B (8K) | Gemma-4-31B (8K) | Qwen4-35B-A3B (8K) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CTI-VSP | 1.000 | **92,64%** | 92,32% (92,60) | 89,85% | 45,96% (87,21) | 89,98% (90,16) | 91,30% | 90,97% (91,89) |
| CTI-RCM | 1.000 | **78,50%** | 75,00% | 73,80% | 65,20% | 73,50% | 73,00% | 75,50% |
| CIRCL-2026-VSP | 1.000 | **87,76%** | 85,54% (86,14) | 85,89% | 54,98% (84,07) | 85,70% (86,04) | 86,03% (86,12) | 85,63% (87,74) |
| SecKnowledge '25 CVE | 1.124 | **82,84%** | 80,12% (80,26) | 77,31% (80,32) | 23,07% (77,39) | 79,33% | 77,69% (78,17) | 82,78% (84,28) |
| SafeGuard PromptInject | 2.060 | **98,99%** | 82,20% | 89,62% | 91,18% | 83,62% | 90,67% | 90,08% |
| Agentic-PI-2026 | 240 | **96,33%** | 90,53% | 89,49% | 93,70% | 94,07% | 93,75% | 94,12% |
| RedSage-MCQ 2026 | 1.500 | 87,20% | 84,60% | 78,80% | 84,87% | 87,47% | 88,47% | **89,40%** |
| SecEval-Single | 1.255 | 92,35% | 89,40% | 83,82% | 83,43% | 93,63% | 92,51% | **93,94%** |
| CyberMetric-500 | 500 | 93,60% | 91,80% | 85,80% | 93,40% | 96,20% | **96,40%** | 96,00% |
| Headline-9 Macro-Avg | 9.679 | **90,02%** | 85,72% (85,84) | 83,82% (84,15) | 70,64% (84,49) | 87,06% (87,11) | 87,76% (87,82) | 88,71% (89,22) |
| All-18 Macro-Avg | 15.486 | 84,60% | 79,37% (79,43) | 77,83% (78,00) | 74,41% (81,33) | 84,54% (84,57) | 85,97% (86,00) | **86,24%** (86,49) |
| Tokens generados medios (All-18) | 15.486 | **0,0** | 45,5 | 612,9 | 3.469,5 | 1.026,5 | 1.438,0 | 827,4 |
| Fallos de parseo (All-18) | 15.486 | **0** | 18 | 431 | 2.042 | 11 | 13 | 130 |

Latencia por familia de tarea (NVIDIA H200, BF16, petición única):

| Familia de tarea | Tokens generados | p50 | p95 | Fallos de parseo |
|---|---:|---:|---:|---:|
| MCQ ciber y prompt injection | 0 | 25,4 – 26,6 ms | 28,5 – 63,2 ms | 0,00% |
| Vector CVSS v3.1 (8 componentes) | 0 | 208,3 ms | 447,5 ms | 0,00% |
| CWE causa raíz (128 vías) | 0 | 224,5 ms | 232,0 ms | 0,00% |

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 8,49B parámetros en BF16 se requieren aproximadamente 17 GB de pesos, más overhead de activaciones; en cuantización de 8 bits rondaría 8,5–9 GB y en 4 bits unos 4,5–5 GB (estimaciones derivadas del tamaño de parámetros, no publicadas por el autor).
- **GPU recomendadas**: la evaluación oficial se realizó en NVIDIA H200 en BF16. Para producción con BF16 son adecuadas A100 40/80 GB, H100 y H200.
- **Consumer GPU**: en BF16 no cabe en GPUs de 16 GB (RTX 4090, 4080) salvo con cuantización; con cuantización de 4 bits podría caber en RTX 4090 (24 GB) y potencialmente en GPUs de 12–16 GB, aunque el autor no publica configuraciones de cuantización.
- **Opciones de despliegue**: la model card solo documenta `transformers` con `trust_remote_code=True` y `AutoModelForDecision`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la naturaleza de decisión de pasada única con cabecera personalizada puede limitar la compatibilidad con servidores de inferencia estándar.
- **Latencia y throughput**: p50 de 25,4–26,6 ms en MCQ y prompt injection, 208,3 ms en vectores CVSS y 224,5 ms en clasificación CWE de 128 vías, medidos en H200 en BF16. No se publica throughput agregado por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Defender-1.1-8B | ~8,5B | No disponible | Decisión de pasada única (0 tokens generados) | other | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| RedSage-Qwen3-8B-DPO | ~8B | No disponible | Generativo con razonamiento, ajustado con DPO | No disponible | Referenciado en la model card |
| Cisco Foundation-Sec-8B | ~8B | No disponible | Generativo de seguridad (razonamiento con hasta 8K tokens) | No disponible | Referenciado en la model card |
| Qwen3.5-9B | ~9B | No disponible | Generativo generalista | No disponible | Referenciado en la model card |

En la comparativa declarada por el autor, Defender-1.1-8B supera a RedSage-8B-DPO en +5,23 pp en la media All-18 y a Cisco Foundation-Sec-8B en +6,77 pp, con la ventaja adicional de 0 tokens generados y 0 fallos de parseo frente a 45,5 y 612,9 tokens medios respectivamente. Frente a modelos mayores (Qwen3.8-27B, Gemma-4-31B, Qwen4-35B-A3B) queda por detrás en la media All-18 (84,60% frente a 86,24% de Qwen4-35B-A3B), pero lidera en las tareas de prompt injection y CVSS.

## Limitaciones y advertencias

- **Idioma**: solo inglés; no hay soporte multilingüe declarado.
- **Alcance cerrado**: al ser un modelo de decisión sobre conjuntos de opciones, no genera texto libre ni mantiene conversaciones; no sirve para tareas generativas generales.
- **Licencia "other"**: no es una licencia estándar y las condiciones de uso comercial no están detalladas en la información disponible; es necesario revisar el fichero de licencia antes de producción.
- **Código personalizado**: requiere `trust_remote_code=True` y una clase `AutoModelForDecision` no estándar, lo que implica revisar el código remoto y limita la compatibilidad con herramientas de inferencia convencionales.
- **Riesgo de alucinación**: no aplica en el sentido generativo (no emite tokens), pero la puntuación sobre candidatos puede ser incorrecta en casos fuera de distribución; los benchmarks son autoinformados por el autor y no hay evaluación independiente publicada.
- **Sesgos y calibración**: no se documentan sesgos conocidos ni curvas de calibración de confianza.
- **Contexto**: la longitud de contexto no está disponible, lo que impide planificar entradas largas (por ejemplo, informes extensos o trazas de agente completas).
- **Adopción**: 0 descargas y 0 likes en el Hub en el momento de la ficha, y fecha de creación en 2026; la madurez del ecosistema y el soporte comunitario son limitados.
- **Reproducibilidad**: los resultados de benchmarks se midieron en 8× H200 con comparadores en configuraciones concretas (hasta 8K tokens de retry); no se publican semillas ni scripts de evaluación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/blackboxai-org/defender-1.1-8b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
