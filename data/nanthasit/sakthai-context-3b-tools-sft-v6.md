# Nanthasit/sakthai-context-3b-tools-sft-v6

## Resumen

SakThai Context 3B Tools SFT v6 es un adaptador LoRA (entrenado con QLoRA) para llamada a herramientas (tool calling), desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Se trata de un ajuste fino en inglés únicamente (English-only) con 3.000 millones de parámetros de base, orientado a la generación y selección fiable de llamadas a funciones en interfaces de herramientas estructuradas.

El problema que aborda es la fiabilidad en la selección y generación de llamadas a funciones en modelos de 3B: el adaptador se entrena sobre el conjunto Nanthasit/sakthai-cycle-suite-v1 v1.8.0 (que añade la pista parallel_complete de 400 filas orientada a llamadas paralelas, llamadas extra o valores derivados) y se evalúa con el benchmark propio SakThai Bench v2 y con el Berkeley Function Calling Leaderboard (BFCL v3). Declara 89,4% de selección global en SakThai Bench v2 y 77,31% de AST no-live macro en BFCL v3.

Es relevante ahora porque publica métricas abiertas en el formato model-index, una licencia que restringe el uso comercial (Qwen Research License, en lugar del Apache 2.0 que figuraba por error en versiones anteriores de la model card) y un adaptador ligero (repositorio de 0,1 GB) que permite experimentar con tool calling de 3B en GPU de consumo. La model card advierte además de que la puntuación de irrelevancia en BFCL (75,4%) está probablemente inflada por contaminación del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only) Qwen2.5, adaptador LoRA/QLoRA sobre Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3B (modelo base); el repositorio de 0,1 GB contiene solo los pesos del adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento se realizó con secuencia de 1024 en Kaggle T4) |
| Tipos de cuantizacion | QLoRA con cuantización 4-bit NF4 para entrenamiento; formatos de inferencia admitidos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (other, uso no comercial) |
| Formato de pesos | PEFT/safetensors (librería peft) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por QLoRA (4-bit NF4, rango 16) del transformer decoder-only Qwen2.5-3B-Instruct. El entrenamiento se realizó en una única GPU Kaggle T4, en fp16, con batch size 1×16, longitud de secuencia 1024, learning rate 2e-4 y 2 épocas, sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.8.0, en inglés y con metodología "zero-leak". La v1.8.0 incluye todas las pistas de v1.7.0 más la pista parallel_complete (400 filas) con peticiones multiparte y valores explícitos por parte, destinada a corregir errores de llamada ausente, llamada extra y deriva de valores. No se indica en la información disponible si se empleó RLHF o DPO.

Frente a la versión 3b-v4, el autor reporta mejoras en BFCL non-live AST (77,3% frente a 73,8%), AST global (78,2% frente a 75,4%) e irrelevancia (75,4% frente a 73,3%), así como un aumento claro en la selección de llamadas paralelas en SakThai Bench (85,3% frente a 69,3%). En cambio, la selección global del bench baja ligeramente (89,4% frente a 90,6%) y el rendimiento en herramientas no vistas también (90,2% frente a 92,7%).

## Capacidades

- Generación de texto y tool calling / function calling con selección de función y generación de argumentos estructurados.
- Manejo de llamadas paralelas (parallel tool calling) y de peticiones multiparte con valores explícitos por parte.
- Razonamiento multi-turno conversacional (pipeline text-generation, conversacional).
- Evaluación frente a BFCL v3 en selección no-live, AST no-live y AST global.
- Capacidad especial de "zero-leak" (entrenamiento sin fugas de datos según el autor).
- Sin capacidades de visión, audio ni modo de razonamiento explícito declaradas.
- Sólo inglés; no se documenta soporte multilingüe adicional.

## Casos de uso

- Asistentes de atención al cliente con catálogo de funciones: el adaptador selecciona la función adecuada y genera argumentos estructurados a partir de la conversación, adecuado para modelos de 3B desplegados en entornos con GPU limitada.
- Automatización de tareas multiparte en agentes: gracias a la pista parallel_complete, puede emitir varias llamadas en una sola respuesta cuando el usuario pide varias acciones sobre distintas entidades.
- Integración en pipelines de desarrollo con validación estructural: sus métricas AST en BFCL v3 permiten evaluar si los argumentos generados son sintácticamente válidos antes de ejecutar la función.
- Prototipado de agentes en investigación: el repositorio de 0,1 GB permite cargar el adaptador sobre Qwen2.5-3B-Instruct en una GPU de consumo para experimentar con selección de herramientas.
- Evaluación comparativa de tool calling: reproduce las métricas publicadas en SakThai Bench v2 y BFCL v3 para comprobar el comportamiento en el conjunto propio.
- Sistemas internos de consulta (funciones de búsqueda, cálculo o acceso a API) con despliegue ligero y requisitos no comerciales, dado el tamaño de 3B y la licencia Qwen Research.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 (500) | Overall Selection | 89,4% |
| SakThai Bench v2 (500) | Overall Strict | 34,0% |
| SakThai Bench v2 (500) | Held-Out Tools (n=41) | 90,2% |
| BFCL v3 (n=1240) | Non-Live Selection | 93,12% |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 77,31% |
| BFCL v3 (n=1240) | Overall AST (micro) | 78,15% |
| BFCL v3 | Irrelevancia | 75,42% (advertencia del autor: probablemente inflada) |

Los datos proceden del model-index de la model card y están marcados como no verificados (`verified: false`). El autor señala que la puntuación de irrelevancia de BFCL (75,4%) está probablemente inflada por contaminación: el track irrelevance_near_miss de v1.8.0 reutiliza nombres de funciones de BFCL v3 (19 de 33 nombres, 15 presentes solo en el test de irrelevancia) y 92 preguntas se parecen a prompts de BFCL. Las puntuaciones de AST, SakThai Bench v2 y held-out tools no se ven afectadas según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 3B sugiere del orden de 6-8 GB en fp16 y entorno a 2-4 GB con cuantización 4-bit, aunque estas cifras no constan en la información proporcionada.
- GPU recomendadas: no disponible. El entrenamiento se hizo en una Kaggle T4 (fp16, secuencia 1024, batch 1×16).
- GPU de consumo: no se confirma de forma explícita qué tarjetas lo soportan; el tamaño de 3B y el repo de 0,1 GB indican viabilidad en GPU de consumo, pero no hay dato verificable en la ficha.
- Opciones de despliegue: librería peft; el adaptador debe cargarse sobre Qwen/Qwen2.5-3B-Instruct. El modelo emparejado con pesos completos, sakthai-context-3b-merged-v6, incluye pesos completos y GGUF según la model card. No se documentan configuraciones de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño · tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v6 (este) | 3B · adaptador LoRA | 77,3% | 89,4% | Qwen Research (no comercial) |
| sakthai-context-3b-merged-v6 | 3B · pesos completos + GGUF | 77,3% | 89,4% | Qwen Research (no comercial) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B · adaptador LoRA | 65,6% | 90,6% | Qwen Research (no comercial) |
| sakthai-context-0.5b-merged-v8 | 0,5B · pesos completos | 47,6% | 84,4% | Qwen Research (no comercial) |

## Limitaciones y advertencias

- Licencia Qwen Research License: uso no comercial. Versiones anteriores de la ficha declaraban Apache 2.0 por error; el autor lo corrige en la versión actual.
- Contaminación probable en la puntuación de irrelevancia de BFCL (75,4%); debe interpretarse como cota superior hasta reevaluarla con un conjunto limpiado.
- Sólo soporta inglés; no hay datos de capacidades multilingües.
- Riesgo de alucinación en llamadas a funciones: el "Overall Strict" en SakThai Bench v2 es de 34,0%, muy inferior al de selección (89,4%), lo que indica que la elección de la función es buena pero los argumentos no siempre son exactos.
- El adaptador requiere cargar el modelo base Qwen2.5-3B-Instruct; no es autónomo por sí solo.
- El rendimiento en herramientas no vistas bajó respecto a 3b-v4 (90,2% frente a 92,7%), aunque mejora en AST oficial.
- No se documentan sesgos, latencias ni requisitos de despliegue concretos.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Datos de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- SakThai Leaderboard (Space): https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo emparejado con pesos completos: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Otros modelos de la familia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7 y https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
