# AjelixAI/prelude-9b-agent

## Resumen
Prelude-9B-Agent es un modelo de lenguajes denso de 9.093.567.488 parametros desarrollado por AjelixAI como un ajuste fino (fine-tune) del modelo base openeurollm/prelude-base, que sigue la arquitectura densa de la familia Qwen3. Su proposito principal es combinar razonamiento paso a paso, generacion de codigo, llamada a funciones estructurada (tool calling) y comportamiento agentico en un unico modelo bajo licencia Apache 2.0. La revision actual v1.1 (etiqueta 2312 en main) amplia capacidades de razonamiento, STEM, programacion competitiva y tool calling multi-turno respecto a la v1.0.

La relevancia de este lanzamiento radica en su diseno "dual-mode": el modelo permite activar o desactivar el razonamiento explicito mediante el parametro chat_template_kwargs={"enable_thinking": True|False}, manteniendo una ventana de contexto verificada de 65.536 tokens (64K, con RoPE nativo de 262.144). Se distribuye en safetensors BF16 (~17 GiB) y en cuantizaciones GGUF (Q4_K_M, Q6_K, Q8_0), e incluye compatibilidad con vLLM y text-generation-inference. Con una licencia permisiva y un tamano contenido, es candidato a evaluaciones en produccion para agentes, automatizacion de codigo y consultas SQL.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Qwen3, modelo base openeurollm/prelude-base) |
| Parametros totales | 9.093.567.488 (9.09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens verificados (64K); RoPE nativo de 262.144 |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K, Q8_0; BF16 safetensors como base |
| Idiomas soportados | ingles (language: en en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio AjelixAI/prelude-9b-agent-GGUF |

## Arquitectura y entrenamiento
Prelude-9B-Agent es un transformer denso de 9.09B parametros derivado por fine-tune de openeurollm/prelude-base, un modelo con arquitectura Qwen3. No se trata de un modelo MoE: todos los parametros permanecen activos en cada pasada. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, ni especifica el uso de RLHF o DPO; unicamente indica que es un fine-tune bajo licencia Apache 2.0 publicado por Ajelix y evaluado en BF16 sobre su infraestructura de GPU.

La innovacion funcional principal es el modo dual de inferencia: con enable_thinking=True el modelo emplea etiquetas think para razonamiento paso a paso, y con enable_thinking=False responde de forma directa. El tool calling utiliza un formato estructurado XML/JSON (qwen3_json) con bloques `<tool_call>` que contienen nombre y argumentos. La revision v1.1 introduce mejoras significativas en GPQA Diamond, MATH-500, AIME 2024, LiveCodeBench y BFCL v3, especialmente en llamadas paralelas (de 14.00% a 34.67%).

## Capacidades
- Generacion de texto conversacional en ingles con ventana de 64K tokens verificada (hasta 262K nativos en RoPE).
- Razonamiento paso a paso activable/desactivable por peticion (modo thinking con etiquetas think).
- Generacion y resolucion de codigo, incluida programacion competitiva (LiveCodeBench) y matematicas (MATH-500, AIME 2024).
- Tool calling estructurado en formato JSON compatible con qwen3_json, con soporte de llamadas paralelas y abstencion ante funciones irrelevantes (BFCL v3).
- Comprension de contexto largo: 100% en Needle-in-a-Haystack a 64K y 91,67% en RULER 8K-60K.
- Generacion y depuracion de consultas SQL (BIRD-SQL Mini-Dev: 70,0% SQL valido).
- Comportamiento agentico multi-turno con higiene de bucles de error (100% en test de error-loop multi-turno).
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso
- Agente de automatizacion con herramientas externas: gracias a su soporte de tool calling JSON y a BFCL v3 (75,67% global), puede orquestar APIs y funciones en flujos multi-paso, con buen rendimiento en llamadas paralelas (34,67%).
- Asistente de programacion integrado en IDE o CI/CD: el modelo genera codigo y puede invocar herramientas de compilacion, test y linters mediante tool calling, aprovechando el modo thinking para depuracion.
- Analisis de documentos largos y extraccion de datos: la ventana de 64K verificada y 100% en Needle-in-a-Haystack habilitan resumenes y extraccion sobre contratos, informes o bases de conocimiento extensas.
- Generacion de consultas SQL sobre esquemas reales: con 70,0% de SQL valido en BIRD-SQL Mini-Dev, es adecuado para asistentes de BI que traducen preguntas en lenguaje natural a SQL ejecutable.
- Tutor o asistente STEM: matemáticas y razonamiento cientifico (MATH-500 76,20%, GPQA Diamond 29,80%) permiten resolver problemas con desglose explicito cuando se activa el modo thinking.
- Chatbot de atencion al cliente con contexto largo: la ventana de 64K y el modo directo (enable_thinking=False) reducen latencia en conversaciones de multiples turnos con historial extenso.
- Pipelines de evaluacion y generacion de codigo en entornos de investigacion: la licencia Apache 2.0 y las cuantizaciones GGUF facilitan su despliegue en entornos academicos y de prototipado.

## Benchmarks y rendimiento
Resultados publicados por AjelixAI en BF16 sobre su infraestructura de GPU (v1.1 frente a v1.0):

| Benchmark | Protocolo | v1.0 | v1.1 | Delta |
|---|---|---|---|---|
| MATH-500 | 500, 8K natural / budget-closed | 69,40% | 76,20% / 79,80% | +6,80 pp / +10,40 pp |
| AIME 2024 | 30, 8K natural / budget-closed | 10,00% | 20,00% / 23,33% | +10,00 pp / +13,33 pp |
| GPQA Diamond | 198, 8K natural / budget-closed | 17,68% | 29,80% / 39,90% | +12,12 pp / +22,22 pp |
| LiveCodeBench v5+v6 | 342, 8K natural / budget-closed | 19,88% | 25,73% / 30,41% | +5,85 pp / +10,53 pp |
| BIRD-SQL Mini-Dev | 200 consultas SQLite (valido / exec) | 69,5% / 59,0% | 70,0% / 58,5% | +0,50 pp valido |
| RULER 8K-60K | 60 tareas | 91,67% | 91,67% | 0,00 pp |
| 64K Needle-in-a-Haystack | 15/15 | 100,0% | 100,0% | 0,00 pp |
| MMLU 5-shot | lm-eval (base: 68,89%) | 70,40% | 70,40% | 0,00 pp |
| BFCL v3 Overall | 600 tests | 71,17% | 75,67% | +4,50 pp |
| BFCL v3 Live Multiple | 150 tests | 88,70% | 90,67% | +1,97 pp |
| BFCL v3 Live Irrelevance | 150 tests | 88,67% | 89,33% | +0,66 pp |
| BFCL v3 Live Simple | 150 tests | 89,33% | 88,00% | -1,33 pp |
| BFCL v3 Parallel | 150 tests | 14,00% | 34,67% | +20,67 pp |

Configuracion de evaluacion indicada: vLLM con temperature=0,6, top_p=0,95, top_k=20 y presence_penalty=0,3 para tareas de razonamiento, y EleutherAI/lm-evaluation-harness para MMLU 5-shot. Desglose de LiveCodeBench v5+v6 en v1.1: Easy 82,1%, Medium 25,0%, Hard 5,8%.

## Requisitos de hardware
- VRAM estimada: ~17 GiB en BF16 (9.09B parametros); aproximadamente 5-6 GiB en GGUF Q4_K_M, 7-8 GiB en Q6_K y 9-10 GiB en Q8_0 (estimaciones a partir del tamano de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GiB, H100 80 GiB o L40S para BF16 en produccion con contexto largo; RTX 4090 (24 GiB) permite BF16 con contexto moderado y Q8_0 sin restricciones.
- Consumer GPU: cabe en RTX 4090 y, en cuantizaciones Q4_K_M/Q6_K, en GPUs de 8-12 GiB como RTX 3060/4070; con contexto 64K completo se requiere mas VRAM para la KV cache.
- Opciones de despliegue: vLLM (usado en las evaluaciones), text-generation-inference, transformers; llama.cpp y Ollama mediante los archivos GGUF del repositorio AjelixAI/prelude-9b-agent-GGUF.
- Latencia y throughput: no disponibles; el autor no publica medidas especificas.

## Comparativa con modelos similares
No se dispone de datos comparativos directos en la informacion proporcionada sobre modelos de 8B-9B con las mismas condiciones de evaluacion. La model card menciona una comparativa grafica con "open-weight 8B-9B peers" en assets/benchmark_comparison.png, pero no se incluyen los valores numericos en el texto. Como referencia interna, el modelo base openeurollm/prelude-base obtiene 68,89% en MMLU 5-shot frente al 70,40% de Prelude-9B-Agent v1.1.

| Modelo | Parametros | Contexto | MMLU 5-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prelude-9B-Agent v1.1 | 9,09B dense | 64K | 70,40% | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| openeurollm/prelude-base | ~9B dense | no disponible | 68,89% | no disponible | Hugging Face |
| Otros peer 8B-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Riesgo de alucinacion inherente a modelos de lenguaje de 9B; el rendimiento en tareas de razonamiento complejas (AIME 2024 20,00% natural, GPQA Diamond 29,80%) es moderado frente a modelos de mayor escala, por lo que se recomienda validacion humana en dominios criticos.
- Soporte multilingue limitado: los metadatos declaran unicamente ingles; no se garantiza calidad en castellano ni en otros idiomas.
- El rendimiento en codigo dificil es bajo (LiveCodeBench Hard 5,8%), lo que limita su uso en problemas de programacion avanzada sin supervision.
- BFCL v3 Parallel sigue en 34,67%, considerablemente inferior a las tareas simples (88,00%), por lo que las llamadas paralelas requieren pruebas adicionales en produccion.
- Las metricas se han medido en BF16 sobre hardware del autor y con decodificacion configurada especificamente; el rendimiento puede degradarse con cuantizaciones GGUF o parametros de generacion diferentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base openeurollm/prelude-base (no detalladas en la informacion disponible).
- La revision v1.1 es reciente (actualizacion 2026-12-24) y cuenta con 184 descargas y 1 like, por lo que la validacion comunitaria es escasa.
- No hay evidencia de capacidades de vision, audio ni modalidades distintas del texto.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/AjelixAI/prelude-9b-agent
- Cuantizaciones GGUF: https://huggingface.co/AjelixAI/prelude-9b-agent-GGUF
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Sitio del autor: https://ajelix.com
- Grafica de benchmarks: https://huggingface.co/AjelixAI/prelude-9b-agent/resolve/main/assets/benchmark_comparison.png
