# Nanthasit/sakthai-context-3b-tools-sft-v5

## Resumen

SakThai Context 3B — Tool-Calling QLoRA v5 es un adaptador LoRA (PEFT) para generación de texto especializado en *tool calling*, desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-3B-Instruct. El adaptador se entrenó con QLoRA (4-bit NF4, r=16) sobre el dataset sakthai-cycle-suite-v1 (versión 1.7.0), con énfasis en llamadas a herramientas, selección de funciones y detección de irrelevancia (*no tool*).

El modelo resuelve el problema de hacer que un LLM de 3B parámetros seleccione y emita correctamente llamadas a funciones en formato estructurado, un caso de uso crítico para agentes y pipelines de automatización. Su relevancia radica en que demuestra que un adaptador ligero (0,1 GB) sobre un modelo pequeño puede alcanzar métricas competitivas en BFCL v3 (90,19% en selección *Non-Live*) con hardware muy modesto (una única GPU T4).

El autor marca explícitamente esta versión como **deprecada/superada** por sakthai-context-3b-tools-sft-v6, y advierte de que la métrica de irrelevancia (69,58%) está probablemente inflada por contaminación de datos. La licencia es Qwen Research License, de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) + adaptador LoRA (PEFT), QLoRA 4-bit NF4, r=16 |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct); adaptador LoRA de 0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (Qwen Research License, solo uso no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA (cuantización 4-bit NF4) sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros. El entrenamiento se realizó en una única GPU Kaggle T4 en precisión fp16, con batch size 1x16, secuencia de 1024 tokens, 2 épocas y learning rate 2e-4.

El dataset de entrenamiento es sakthai-cycle-suite-v1 v1.7.0, en inglés y con política *zero-leak*. Incluye pistas específicas para llamadas paralelas (×2, con 500 filas de `parallel_args_exact`), detección de irrelevancia sin herramienta (`irrelevance_no_tool` ×2) y casi-aciertos de irrelevancia (`irrelevance_near_miss` ×2). El entrenamiento duró 6 horas y 30 minutos, con train_loss de 0,605, precisión de tokens en evaluación de 0,924, 0 NaN y 0 fugas de datos. El autor señala que los datos de llamadas paralelas exactas ayudaron en el modelo de 1,5B pero diluyen el rendimiento en 3B, por lo que la versión v4 (dataset v1.6.0) sigue siendo la referencia de la familia.

## Capacidades

- Generación de texto conversacional en inglés.
- *Tool calling* / *function calling*: selección de funciones y generación de argumentos estructurados.
- Llamadas paralelas a múltiples herramientas (entrenado con datos `parallel_args_exact`).
- Detección de irrelevancia: identificar cuándo no debe invocarse ninguna herramienta.
- Razonamiento multi-paso orientado a agentes (implícito en el formato de tool calling).
- Capacidades multilingües: solo inglés (el modelo base Qwen2.5 soporta más idiomas, pero el adaptador se entrenó únicamente en inglés).
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think) documentado.

## Casos de uso

- **Agentes de automatización de tareas**: el adaptador puede recibir un catálogo de herramientas y emitir llamadas estructuradas con argumentos, integrándose en frameworks de agentes (LangChain, LlamaIndex) para ejecutar acciones sobre APIs externas.
- **Enrutamiento de consultas a funciones**: dado un conjunto de funciones disponibles, el modelo selecciona la más adecuada (90,19% de acierto en selección BFCL Non-Live), útil para asistentes que deben decidir qué API invocar.
- **Detección de consultas fuera de dominio**: la pista de irrelevancia permite descartar peticiones que no requieren herramienta, evitando invocaciones erróneas en producción.
- **Llamadas paralelas en pipelines**: el entrenamiento con `parallel_args_exact` permite emitir varias llamadas a funciones en una sola respuesta, reduciendo latencia en flujos que consultan múltiples servicios.
- **Prototipado en hardware limitado**: al ser un adaptador de 0,1 GB sobre un modelo de 3B, puede desplegarse en una GPU T4 o incluso consumer con cuantización, ideal para entornos de desarrollo y pruebas.
- **Generación de argumentos estructurados para CI/CD**: el modelo puede transformar instrucciones en lenguaje natural en invocaciones de herramientas de despliegue o consulta de estado, integrándose en scripts de automatización.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,0 |
| SakThai Bench v2 | Overall Strict | 33,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 (n=1240) | Non-Live Selection | 90,19 |
| BFCL v3 (n=1240) | Non-Live AST | 71,25 |
| BFCL v3 (n=1240) | Overall AST | 72,98 |
| BFCL v3 (n=1240) | Irrelevance | 69,58 |

El autor advierte que la puntuación de irrelevancia (69,58%) está probablemente inflada por contaminación: el dataset de entrenamiento contiene nombres de herramientas de BFCL v3 (19 de 33 nombres, 15 solo presentes en el test de irrelevancia) y 92 preguntas muy similares a prompts de BFCL. Las métricas de AST, bench-v2 y held-out tools no se ven afectadas por esta contaminación.

## Requisitos de hardware

- **VRAM estimada**: el adaptador pesa 0,1 GB; el modelo base Qwen2.5-3B-Instruct en fp16 requiere aproximadamente 6-7 GB de VRAM. Con cuantización 4-bit (NF4) puede reducirse a unos 2-3 GB.
- **GPU recomendadas**: entrenado en una única Kaggle T4 (16 GB). Para inferencia son suficientes GPUs consumer como RTX 3060 (12 GB), RTX 4070 o superiores; también funciona en A100/H100 sin aprovechar su capacidad.
- **Consumer GPU**: sí, cabe en GPUs consumer de gama media con cuantización 4-bit o 8-bit.
- **Opciones de despliegue**: al ser un adaptador PEFT, requiere cargar el modelo base con `transformers` + `peft`, o fusionar el adaptador y exportar a GGUF para llama.cpp/Ollama. Compatible con vLLM y TGI tras fusionar pesos.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v5 (este) | 3B | Adaptador LoRA | 71,25% | 90,0% | qwen-research (no comercial) |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos + GGUF | 77,3% | 89,4% | qwen-research |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | qwen-research |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | qwen-research |

El modelo v6 (pesos completos) supera a este adaptador v5 en BFCL AST (77,3% frente a 71,25%) y es la opción recomendada por el autor. El modelo de 1,5B ofrece mejor selección (90,6%) pero menor AST. El de 0,5B es la opción *edge* con menor rendimiento pero requisitos mínimos (~1 GB).

## Limitaciones y advertencias

- **Licencia no comercial**: Qwen Research License restringe el uso comercial. La model card corrige un error previo que indicaba Apache 2.0.
- **Modelo deprecado**: el autor lo marca como superado por sakthai-context-3b-tools-sft-v6; no se recomienda para nuevos despliegues.
- **Contaminación en irrelevancia**: la métrica de irrelevancia (69,58%) está probablemente inflada por solapamiento con BFCL v3; debe interpretarse como cota superior.
- **Solo inglés**: el adaptador se entrenó exclusivamente en inglés, aunque el modelo base soporta más idiomas.
- **Riesgo de alucinación**: como todo LLM de 3B, puede generar llamadas a funciones inexistentes o argumentos incorrectos; el *strict score* de bench-v2 es bajo (33,7%), lo que indica fragilidad en la exactitud estricta.
- **Adaptador, no modelo completo**: requiere cargar el modelo base Qwen2.5-3B-Instruct y aplicar el adaptador; no es un checkpoint autónomo.
- **Contexto limitado en entrenamiento**: secuencia de 1024 tokens durante el SFT, lo que puede degradar el rendimiento en contextos muy largos aunque el base soporte más.
- **Métricas no verificadas**: todos los resultados de benchmarks están marcados como `verified: false` en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo sucesor (v6): https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Modelo flagship (merged v6): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
