# Keendata/KeenSQL1.1

## Resumen

KeenSQL1.1 es la versión final congelada (21 de diciembre de 2026) del proyecto KeenSQL 9B de Keendata: un agente Text-to-SQL multiturno de 9B parámetros construido sobre Qwen/Qwen3.5-9B (9,41B parámetros) mediante SFT de parámetros completos y RFT con GRPO. El modelo recibe una pregunta en lenguaje natural, el esquema de la base de datos en formato M-Schema y conocimiento externo opcional, y utiliza un bucle de agente con acceso a una herramienta SQLite de solo lectura (hasta 8 llamadas) para explorar la base de datos antes de emitir una consulta `SELECT` o `WITH` de solo lectura.

El repositorio no contiene únicamente los pesos del generador: incluye el paquete de prompts exacto (v4.2.1), la plantilla de chat personalizada, un adaptador LoRA de revisión opcional del mismo modelo para reordenar candidatos de self-consistency, un paquete de inferencia ejecutable (bucle de agente, herramienta SQLite, generación de M-Schema, votación, servidor vLLM) y un manifiesto con checksums SHA-256 de cada fichero.

Su relevancia reside en que la precisión evaluada solo se alcanza reproduciendo estrictamente el protocolo de despliegue: plantilla de chat propia (variante "solo cabecera", sin bloque de razonamiento), `enable_thinking: False`, el paquete de prompts con dos few-shot estáticos (16 mensajes) y el bucle de agente con observaciones SQLite. Cualquier desviación reduce de forma notable la exactitud. La licencia Apache 2.0 y la base Qwen3.5 lo hacen viable para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (solo se usa `text_config`; la torre de visión se conserva del base pero no se emplea en inferencia) |
| Parametros totales | 9,41B (pesos en un único `model.safetensors` bf16 de 18.819.722.392 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en despliegue (`--max-model-len 32768`); presupuesto de prompt limitado a 16.000 tokens |
| Tipos de cuantizacion | No disponible (el repo solo distribuye bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (bf16), más LoRA opcional en `judge/lora_step120/` (205 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9,41B parámetros con configuración multimodal (el proyecto descarta la torre de visión en inferencia). El entrenamiento consta de dos fases documentadas: primero un SFT de parámetros completos denominado `hard2x`, con 2.829 trayectorias autogeneradas y 1 época (44 pasos), y después un RFT con GRPO sobre un pool de 786 preguntas, con B=8 × G=8, learning rate 1e-6 y 80 pasos; el checkpoint seleccionado es el de paso 80 (`p4_step80`). Los datos de entrenamiento son trayectorias internas del propio agente con la herramienta SQLite, no un dataset público descrito en detalle.

El diseño no sigue el paradigma de respuesta directa: el modelo está entrenado para intercalar turnos de llamada a herramienta con observaciones del resultado de la consulta SQLite, y emite la SQL final tras un máximo de 8 llamadas. El formato del bucle, la plantilla de chat y el paquete de prompts son parte integral del comportamiento entrenado. La variante de plantilla "solo cabecera" evita un bloque de razonamiento vacío que el modelo base añadiría en el último turno y que actuaría como señal de fuga sobre "última ronda". El adaptador LoRA `judge/lora_step120` (r=32, α=64, all-linear, paso 120) se entrena sobre `p4_step80` para reordenar candidatos de self-consistency.

## Capacidades

- Generación de consultas SQL de solo lectura (`SELECT` / `WITH`) a partir de lenguaje natural y esquema M-Schema.
- Agente multiturno con tool calling sobre SQLite de solo lectura: hasta 8 llamadas de herramienta para explorar tablas, columnas, valores y cardinalidades antes de responder.
- Razón técnica sobre estructura de bases de datos: interpretación de M-Schema (`【DB_ID】` y metadatos de tablas/columnas) y uso de conocimiento externo opcional (`external_knowledge`).
- Soporte de self-consistency: el repositorio incluye implementación de votación sobre K muestras y un revisor LoRA opcional para reordenar candidatos.
- Despliegue vía API compatible con OpenAI (vLLM 0.24.0) con parámetros de decodificación documentados (temperatura 0.7, `max_tokens` 4096).
- Capacidad de chat conversacional con plantilla propia; inglés como único idioma de trabajo.
- No dispone de modo de razonamiento activable: se exige `enable_thinking: False`.

## Casos de uso

- Analítica self-service sobre bases SQLite: un usuario formula una pregunta de negocio en inglés y el agente inspecciona el esquema y emite la consulta correcta sin que el analista escriba SQL, con la ventaja de los 8 pasos de exploración y un contexto de 32K tokens para bases con muchas tablas.
- Asistente de BI integrado en pipelines de datos: el modelo se expone en un endpoint vLLM compatible con OpenAI y se invoca desde flujos existentes para convertir preguntas en queries ejecutables, con voto sobre K=8 o K=32 y revisión LoRA como filtro de calidad.
- Evaluación y monitorización de calidad de catálogos de datos: generación automática de consultas de verificación contra M-Schema para detectar columnas huérfanas, nulos inesperados o reglas de negocio incumplidas.
- Generación de consultas para aplicaciones internas: las preguntas de usuarios finales se traducen a SQL de solo lectura para informes mensuales o tableros, reduciendo la dependencia de un ingeniero de datos de guardia.
- Estudios de reproducibilidad en investigación Text-to-SQL: el repo aporta paquete de prompts, plantilla, bucle de agente y script de evaluación (BIRD dev, 1.534 preguntas, evaluador oficial), lo que permite replicar resultados y comparar variantes.
- Re-ranking en pipelines ya existentes: el LoRA `judge/lora_step120` puede integrarse como etapa de reordenación de candidatos generados por otros modelos, añadiendo un paso de validación independiente al muestreo.
- Formación y evaluación de agentes de herramientas: al incluir el bucle completo (llamadas, observaciones, presupuesto de turnos), sirve como referencia reproducible para construir agentes de base de datos propios.

## Benchmarks y rendimiento

Evaluados sobre BIRD dev (1.534 preguntas) con el script oficial (`bird_evaluator/llm/src/evaluation.py`). K indica el número de muestras por pregunta:

| Configuracion | K=8 | K=32 |
|---|---:|---:|
| Qwen3.5-9B base, zero-shot | 67,73% | — |
| hard2x (solo SFT) | 68,51% | — |
| p4_step80 (generador, voto puro) | 69,23% | 70,47% |
| p4_step80 + revisión (config. principal, step24) | 69,95% | 70,93% |
| p4_step80 + revisión (config. secundaria, step120, α=2,0) | 70,21% | 71,38% |

No se publican datos de MMLU, HumanEval, GSM8K ni otros benchmarks generales. El proyecto menciona que la continuación p5 (dev 68,77%) y la rama de 27B no pertenecen a esta versión.

## Requisitos de hardware

- VRAM estimada en bf16: los pesos suman 18,82 GB, por lo que la inferencia necesita en torno a 24 GB de VRAM si se ejecuta en una sola GPU. La memoria exacta por lotes depende de `--max-num-seqs` y la compartición de KV cache.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para producción; en una sola GPU, vLLM con `--tensor-parallel-size 1` y `--gpu-memory-utilization 0.85`. Con tensor-parallel > 1 se debe ajustar el número de GPUs.
- En GPU de consumer: no se confirma en la documentación; bf16 no cabe en una RTX 4090 de 24 GB con el contexto completo de 32K. Se necesitaría cuantización, no disponible en el repo.
- Opciones de despliegue: vLLM 0.24.0 (OpenAI compatible, configuración exacta en `inference/README.md` y `start_vllm_checkpoint.sh`), o `transformers` 5.9.0+ con soporte de la arquitectura `qwen3_5`. No se documenta llama.cpp ni Ollama.
- Latencia y throughput: no disponible. El repo no publica mediciones.
- Requisito de memoria lógica adicional: el paquete de inferencia fija versiones en `requirements.txt` y usa `--enable-prefix-caching` y `--enable-chunked-prefill`; el prompt máximo es de 16.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque Text-to-SQL | Disponibilidad |
|---|---|---|---|---|---|
| KeenSQL1.1 | 9,41B | 32.768 | Apache 2.0 | Agente SQLite con tool calling, 8 pasos, voto + revisor LoRA | HF (Keendata/KeenSQL1.1) y ModelScope |
| Qwen3.5-9B base | 9,41B | No disponible | Según Qwen3.5 (no detallada) | Base sin fine-tune SQL | HF (Qwen/Qwen3.5-9B) |
| Modelos Text-to-SQL de referencia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de comparativas con modelos especializados de terceros del mismo tamaño (por ejemplo, familias dedicadas a Text-to-SQL); consúltese la tabla de benchmarks del propio repositorio si se publica en el futuro.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado para consultas en castellano ni otros idiomas; los prompts evaluados son en inglés.
- Solo consultas de lectura: la salida final debe ser `SELECT` o `WITH`; no genera DDL, DML ni migraciones.
- Protocolo obligatorio: desviarse de la plantilla de chat, del paquete de prompts v4.2.1, del presupuesto de turnos o del formato de observación degrada la exactitud, según advierte el autor. No debe sustituirse por la plantilla por defecto de Qwen3.5 ni activarse el bloque de razonamiento.
- Riesgo de alucinación en nombres de tablas y columnas si el M-Schema no está completo o se supera el presupuesto de 16K tokens.
- La precisión en BIRD dev ronda el 70%, insuficiente para uso sin revisión humana en entornos de datos críticos; la votación K=32 con revisor LoRA añade calidad a un coste de inferencia significativamente mayor.
- La rama de visión se conserva en el checkpoint, pero no se usa ni se documenta: no debe esperarse capacidad multimodal.
- El adaptador `judge/lora_step120` es opcional y está entrenado sobre el generador; su efecto en reordenación se documenta con α=2,0 y step120.
- No se publican cuantizaciones oficiales: el despliegue en GPU de consumo o con menos de ~24 GB de VRAM queda sin soporte documentado.
- Licencia Apache 2.0, sin restricciones comerciales conocidas; sin embargo, el uso debe citar el modelo base Qwen/Qwen3.5-9B y cumplir sus términos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Keendata/KeenSQL1.1
- Espejo en ModelScope: https://www.modelscope.cn/mayuelong/keenSQL1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paquete de inferencia y despliegue: `inference/README.md` y `start_vllm_checkpoint.sh` dentro del repositorio
- Paquete de prompts: `prompts/v4.2.1/` (system_prompt.txt, user_template.txt, fewshot.json, chat_template_plain.jinja)
- Revisor LoRA: `judge/lora_step120/`
- Manifiesto de checksums: `keensql_manifest.json`
- Documentación de configuración de vLLM: https://docs.vllm.ai/
