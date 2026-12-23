# Nanthasit/sakthai-context-3b-tools-sft-v4

## Resumen

SakThai Context 3B — Tool-Calling QLoRA v4 es un adaptador LoRA (PEFT) para llamada de herramientas (tool calling) construido sobre el modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por Nanthasit (House of Sak). Resuelve el problema de selección y generación estructurada de llamadas a funciones en inglés, con un enfoque explícito en "zero-leak" (sin filtración de datos de evaluación) y con resultados publicados en el Berkeley Function Calling Leaderboard (BFCL v3).

El artefacto es un adaptador de rango 16 entrenado con QLoRA en 4 bits NF4 sobre una única GPU T4 de Kaggle, con 2 épocas, secuencia de 1024 tokens y learning rate 2e-4. El modelo base tiene 3B parámetros y una ventana de contexto de 32 768 tokens (heredada de Qwen2.5), lo que lo hace adecuado para pipelines de agentes con múltiples herramientas y contexto conversacional moderado.

Es relevante ahora porque la familia SakThai publica métricas verificables en BFCL v3 y en su propio benchmark (sakthai-bench-v2), e incluye advertencias explícitas sobre contaminación de datos en la métrica de irrelevancia. La model card marca esta versión v4 como obsoleta y recomienda migrar a `sakthai-context-3b-tools-sft-v6`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT), rango 16, QLoRA 4-bit NF4 |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct); el adaptador LoRA no declara número de parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Qwen2.5-3B-Instruct; el entrenamiento usó secuencia de 1024) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); el adaptador se publica en safetensors; cuantizaciones GGUF no disponibles para este adaptador |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen2.5-3B-Instruct |
| Tamano del repo | 0,1 GB |
| Libreria | peft (compatible con transformers y trl) |
| Dataset de entrenamiento | Nanthasit/sakthai-cycle-suite-v1 (v1.6.0) |
| Descargas / likes | 151 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atención causal estándar, RoPE y ventana de contexto de 32 768 tokens. El entrenamiento se realizó con QLoRA en cuantización 4-bit NF4 sobre una GPU T4 única de Kaggle, en precisión fp16, con batch size efectivo 1×16, longitud de secuencia 1024, 2 épocas y learning rate 2e-4.

El dataset `sakthai-cycle-suite-v1` v1.6.0 incluye pistas de llamadas paralelas (×2), irrelevancia sin herramienta (×2) e irrelevancia por casi-acierto (×2). El entrenamiento duró 5 h 46 min, con train_loss final de 0,686, precisión de token en evaluación de 0,918, 0 valores NaN y 0 filtraciones declaradas. La model card advierte que la pista `irrelevance_near_miss` de la v1.6.0 contiene 19 nombres de herramientas tomados de funciones de BFCL v3 (15 de ellos exclusivos del test de irrelevancia de BFCL) y 92 preguntas muy similares a prompts de BFCL, lo que probablemente infla la métrica de irrelevancia.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat (heredado de Qwen2.5-3B-Instruct).
- Llamada de herramientas (tool calling) y function calling en formato estructurado, incluyendo llamadas paralelas (entrenado con ×2).
- Selección de herramientas relevantes frente a consultas sin herramienta aplicable (pista de irrelevancia).
- Razonamiento multi-paso para encadenar llamadas a funciones en flujos de agente.
- Capacidad de manejar conjuntos de herramientas no vistas durante el entrenamiento (held-out tools, n=41, 92,7 % de selección según el autor).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Enrutamiento de consultas a APIs en asistentes conversacionales: el adaptador selecciona la función correcta entre un catálogo de herramientas y genera los argumentos en JSON, con 93,31 % de selección macro en BFCL v3 Non-Live.
- Agentes de automatización de tareas internas: encadenar varias llamadas a funciones (por ejemplo, consultar base de datos y luego crear un ticket) aprovechando el entrenamiento en llamadas paralelas ×2 y la ventana de 32 768 tokens del modelo base.
- Asistentes de soporte técnico con detección de consultas fuera de dominio: la pista de irrelevancia permite responder sin invocar herramientas cuando la consulta no requiere ninguna, evitando llamadas espurias.
- Integración en pipelines de CI/CD para tareas de clasificación y extracción estructurada: el adaptador es ligero (0,1 GB) y se puede cargar sobre el modelo base en entornos con una sola GPU consumer.
- Prototipado de agentes en investigación: al ser un adaptador PEFT, permite comparar versiones (v3, v4, v6) sin duplicar los pesos del modelo base, útil para experimentos de ablación sobre datos de entrenamiento.
- Evaluación reproducible de tool calling: el modelo publica métricas en BFCL v3 y sakthai-bench-v2, lo que permite usarlo como línea base en estudios comparativos de function calling en modelos de 3B.
- Despliegue en entornos educativos o de demostración: al requerir solo el modelo base de 3B más un adaptador pequeño, cabe en GPUs de 16 GB con cuantización, adecuado para talleres y pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,6 |
| SakThai Bench v2 | Overall Strict | 34,3 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 92,7 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 93,31 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 73,81 |
| BFCL v3 (n=1240) | Overall AST (micro) | 75,4 |
| BFCL v3 (n=1240) | Irrelevance Selection | 73,33 |

Comparación declarada por el autor frente a la versión anterior (3b-v3): bench selection 90,6 % frente a 88,6; strict 34,3 %; held-out 92,7 % frente a 78,0; BFCL overall 90,32 selección / 75,4 AST frente a 88,5 / 73,4; irrelevancia 73,33 % frente a 60,0.

Advertencia del autor: la puntuación de irrelevancia (73,33 %) está probablemente inflada por contaminación del conjunto de entrenamiento con nombres de funciones y prompts de BFCL v3; debe leerse como cota superior hasta re-medirse con una pista descontaminada. Las puntuaciones de AST, bench-v2 y held-out tools no se ven afectadas por esta contaminación según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-3B-Instruct en fp16 requiere aproximadamente 6-7 GB de VRAM; en cuantización 4-bit (NF4/GPTQ) alrededor de 2,5-3 GB; el adaptador LoRA añade un consumo mínimo (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3070, RTX 4060 Ti, RTX 4090); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs con 8 GB o más usando cuantización 4-bit.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el modelo base), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF (no se publica GGUF para este adaptador).
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó en una T4 con secuencia 1024 y batch 1×16 en 5 h 46 min para 2 épocas, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Bench-v2 sel | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v4 (este) | 3B (adaptador LoRA) | 32 768 | 73,81 % (non-live macro) / 75,4 % (overall micro) | 90,6 % | Qwen Research (no comercial) | Hugging Face, adaptador PEFT |
| sakthai-context-3b-merged-v6 | 3B (pesos completos) | 32 768 | 77,3 % | 89,4 % | Qwen Research (no comercial) | Hugging Face, pesos completos + GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B (adaptador LoRA) | no disponible | 65,6 % | 90,6 % | Qwen Research (no comercial) | Hugging Face, adaptador PEFT |
| sakthai-context-0.5b-merged-v8 | 0,5B (pesos completos) | no disponible | 47,6 % | 84,4 % | Qwen Research (no comercial) | Hugging Face, pesos completos |

La model card indica que la versión v4 está obsoleta y recomienda `sakthai-context-3b-tools-sft-v6` (adaptador) o `3b-merged-v6` (pesos completos con GGUF), que obtienen 77,3 % en BFCL v3 AST frente al 73,81 % de esta versión.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial. La model card corrige una versión anterior que indicaba Apache 2.0 por error.
- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado solo en inglés sobre un dataset propio, el comportamiento fuera de dominio no está caracterizado.
- Riesgo de alucinación: no se reportan tasas de alucinación; el modo strict de sakthai-bench-v2 obtiene solo 34,3 %, lo que indica que la generación exacta de argumentos es sensiblemente peor que la selección de herramienta.
- Limitación de idioma: solo inglés; no se garantiza funcionamiento en castellano ni en otros idiomas.
- Restricción de licencia para uso comercial: prohibido sin acuerdo adicional con Alibaba Cloud (titular de la Qwen Research License).
- Contaminación de datos: la métrica de irrelevancia de BFCL (73,33 %) está probablemente inflada por solapamiento entre el dataset de entrenamiento v1.6.0 y las pruebas de irrelevancia de BFCL v3; el autor lo advierte explícitamente.
- Modelo obsoleto: la model card marca esta versión como superseded y recomienda migrar a v6.
- Requiere cargar el modelo base Qwen2.5-3B-Instruct además del adaptador; no es un checkpoint autocontenido.
- Secuencia de entrenamiento de 1024 tokens: aunque el modelo base soporta 32 768, el comportamiento en contextos muy largos no está validado para la tarea de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada (adaptador v6): https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Versión recomendada (pesos completos v6): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Perfil del autor: https://huggingface.co/Nanthasit
