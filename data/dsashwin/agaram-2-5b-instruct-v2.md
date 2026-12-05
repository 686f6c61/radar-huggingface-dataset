# dsashwin/agaram-2.5b-instruct-v2

## Resumen

Agaram 2.5B Instruct v2 es un modelo de lenguaje de 2.530 millones de parámetros derivado por ajuste fino supervisado y aprendizaje por refuerzo (GRPO) a partir de `murai-labs/agaram-2.5b-instruct`. Lo desarrolla el usuario independiente `dsashwin` y está especializado en generación de texto, seguimiento de instrucciones y tool calling en tamil y tanglish (tamil romanizado), manteniendo un rendimiento estable en inglés. Su relevancia radica en que cubre un hueco poco atendido: modelos pequeños con capacidad fiable de function calling en una lengua de bajos recursos como el tamil.

El modelo usa una arquitectura transformer tipo `LlamaForCausalLM` con plantilla ChatML y una ventana de contexto de 8.192 tokens. Con 2,53B parámetros y un peso en BF16 de unos 5,1 GB, está pensado para despliegues en hardware modesto, incluido consumo con cuantización de 4 bits. La versión v2 corrige regresiones del modelo base y mejora de forma sustancial las métricas de tool calling (del 51,9% al 80,9%) y de seguimiento de instrucciones en indic (IndicIFEval estricto del 17,9% al 55,1%).

La licencia Apache 2.0 permite uso comercial sin restricciones de atribución más allá de las habituales, lo que lo hace atractivo para integrarlo en asistentes de atención al cliente, agentes de automatización o pipelines de traducción en mercados tamilófonos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM`), plantilla ChatML |
| Parametros totales | 2.525.757.696 (2,53B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16 (original), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Tamil (ta), inglés (en), tanglish (tamil romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `murai-labs/agaram-2.5b-instruct`, un transformer decoder-only denso de 2,53B parámetros con plantilla ChatML y contexto de 8.192 tokens. Sobre esa base se aplicó un post-entrenamiento en dos etapas. La primera consistió en SFT limpio (`sft3b`) durante 2,0 épocas con `lr=7e-5` sobre datos de tool calling en tamil, inglés y tanglish (incluyendo ejemplos negativos de tipo `missing`, rechazo y herramienta no disponible), ejemplos bilingües de seguimiento de instrucciones y repetición de traducción on-policy sin caracteres tamil descompuestos.

La segunda etapa aplicó GRPO filtrado por dificultad (`run5`): 450 pasos en una NVIDIA A100-SXM4-40GB con `lr=2e-5` coseno, `beta=0.03` y LoRA de rango 64 fusionado de vuelta a BF16. Se entrenó sobre 12.294 prompts remuestreados por dificultad (con doble repetición de traducción FLORES on-policy) y recompensas verificables de tool call, recompensas de IndicIFEval y penalizaciones explícitas contra bucles de repetición, eco de prompt y separadores `***` espurios. El resultado son pesos BF16 listos para inferencia.

## Capacidades

- Generación de texto conversacional en tamil, tanglish e inglés con plantilla ChatML.
- Tool calling / function calling con formato estructurado `<tool_call>{...}</tool_call>`, incluyendo esquemas de herramientas no vistas en entrenamiento.
- Detección de casos límite en tool calling: petición de aclaración cuando faltan argumentos, rechazo explicativo cuando la herramienta no está disponible y respuesta conversacional cuando no procede llamar a ninguna herramienta.
- Seguimiento de instrucciones en indic (IndicIFEval), con formato estricto.
- Traducción bidireccional en→ta y ta→en con calidad estable (FLORES chrF++ ≈ 52).
- Estilo tanglish natural para conversación y llamadas a herramientas.
- Razonamiento multi-paso limitado mediante encadenamiento de tool calls.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Asistente de atención al cliente en tamil: el modelo mantiene conversaciones multi-turno con contexto de hasta 8.192 tokens, gestiona consultas en tamil formal y tanglish informal, y puede invocar herramientas como consulta de tarifas o estado de pedidos mediante tool calling estructurado.
- Agente de consulta de datos en tiempo real: integrado con APIs de precios, clima o reservas, el modelo decide cuándo llamar a una herramienta, con qué argumentos y cómo responder al usuario, con una tasa de acierto del 80,9% en el benchmark de tool calling del autor.
- Automatización de soporte por WhatsApp o chat: el estilo tanglish (85,1% de acierto en el subconjunto de estilo) encaja con la forma real de escribir de usuarios tamilófonos en mensajería.
- Traducción de documentación y contenido: con chrF++ de 52,29 en en→ta y 54,75 en ta→en, sirve para localizar manuales, correos o textos de producto sin generar caracteres tamil descompuestos.
- Enrutamiento de intenciones en backends: el modelo distingue entre llamada a herramienta, petición de aclaración y respuesta directa, lo que permite usarlo como clasificador/planificador ligero en pipelines de agentes.
- Despliegue en dispositivos o servidores modestos: con GGUF Q4_K_M (1,56 GB) puede ejecutarse en CPU o GPU de consumo para prototipos, demos o asistentes embebidos en regiones con infraestructura limitada.
- Generación de respuestas de FAQ y soporte interno en inglés y tamil: el rendimiento en inglés se mantiene (media lm-eval de 59,9 en 3 tareas), por lo que puede cubrir equipos bilingües.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificación greedy y evaluadores idénticos, a 512 nuevos tokens (configuración por defecto):

| Benchmark / metrica | n | Base | v2 (run5 final) | Delta |
|---|---:|---:|---:|---:|
| Tool calling (todas) | 451 | 51,9% | 80,9% | +29,0 |
| — call_sft (herramientas vistas) | 159 | 68,6% | 89,3% | +20,7 |
| — call_synth (esquemas no vistos) | 168 | 16,7% | 67,9% | +51,2 |
| — missing (pedir aclaración) | 26 | 26,9% | 61,5% | +34,6 |
| — no_tool (respuesta conversacional) | 69 | 98,6% | 100,0% | +1,4 |
| — unavailable (rechazo) | 29 | 75,9% | 82,8% | +6,9 |
| — tanglish (estilo) | 181 | 54,1% | 85,1% | +31,0 |
| IndicIFEval Ground (estricto) | 430 | 17,9% | 55,1% | +37,2 |
| IndicIFEval Trans (estricto) | 490 | 11,4% | 35,3% | +23,9 |
| FLORES en→ta (chrF++) | 1.012 | 52,05 | 52,29 | +0,2 |
| FLORES ta→en (chrF++) | 1.012 | 55,20 | 54,75 | −0,5 |
| Aya Chat: bucles (6-gram ≥4x) | 300 | 2,0% | 3,3% | +1,3 |
| Aya Chat: eco de prompt | 300 | 4,7% | 5,0% | +0,3 |
| Aya Chat: `***` espurios | 300 | 0,0% | 0,0% | 0,0 |
| Aya Chat: tamil→tamil | 200 | 98,5% | 99,0% | +0,5 |
| lm-eval media 10 tareas tamil | — | 43,5 | 43,1 | −0,4 |
| lm-eval media 3 tareas inglés | — | 59,6 | 59,9 | +0,3 |

A 2.048 nuevos tokens los resultados se mantienen: tool calling 80,7% frente a 51,4%, IndicIFEval Ground estricto 54,9% frente a 18,1% e IndicIFEval Trans estricto 36,7% frente a 11,6%. El autor reporta significación estadística Holm en las mejoras principales (p < 1e-20 en tool calling e IndicIFEval).

## Requisitos de hardware

- VRAM estimada: ~5,1 GB en BF16, ~2,7 GB en GGUF Q8_0 y ~1,6 GB en GGUF Q4_K_M (más overhead de contexto KV).
- GPU recomendadas: A100-40GB (usada en entrenamiento), H100, L40S, A10G para producción; RTX 4090 y RTX 3090 sobradas para inferencia en BF16.
- GPU de consumo: cabe holgadamente en RTX 4060 Ti 16 GB, RTX 4070, RTX 3060 12 GB e incluso en GPUs de 8 GB con Q4_K_M; también viable en CPU con llama.cpp.
- Opciones de despliegue: `transformers`, vLLM, TGI (tag `text-generation-inference`), llama.cpp, Ollama (vía GGUF `dsashwin/agaram-2.5b-instruct-v2-gguf`), endpoints compatibles.
- Detalle de parada: usar `eos_token_id=2` (`<|im_end|>`) y recortar la salida por ese token.
- Latencia y throughput: no disponibles de forma oficial; el autor indica que Q4_K_M es aproximadamente 1,6 veces más rápido que BF16 en CPU, y que Q8_0 mantiene paridad de token-ID (278/278) con BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Tool calling | Licencia |
|---|---:|---:|---|---|---|
| Agaram 2.5B Instruct v2 | 2,53B | 8.192 | ta, en, tanglish | 80,9% (benchmark propio) | Apache 2.0 |
| Agaram 2.5B Instruct (base) | 2,53B | 8.192 | ta, en, tanglish | 51,9% (benchmark propio) | Apache 2.0 |
| Qwen2.5-3B-Instruct | ~3B | 32.768 | multilingüe (incluye ta parcial) | no disponible en esta ficha | Apache 2.0 |
| Llama 3.2 3B Instruct | ~3B | 128K | multilingüe | soporte nativo de tools | Llama 3.2 Community |

La comparación directa con Qwen2.5-3B y Llama 3.2 3B no puede hacerse con cifras homogéneas porque el benchmark de tool calling del autor es propio. En cobertura de tamil y tanglish, Agaram v2 es claramente más específico; en contexto, los modelos generalistas de 3B ofrecen ventanas mucho mayores.

## Limitaciones y advertencias

- Modelo pequeño (2,53B): el razonamiento complejo, las matemáticas avanzadas y el código de producción quedan por debajo de modelos de 7B o superiores.
- Riesgo de alucinación en consultas factuales, especialmente fuera de los dominios cubiertos por el entrenamiento.
- Sesgos: al estar entrenado con datos de tamil y tanglish de autor único, puede reflejar sesgos de estilo y de registro; no se han publicado análisis de sesgo.
- Contexto limitado a 8.192 tokens; insuficiente para documentos largos o historiales de conversación extensos.
- Idiomas: fuera de tamil, tanglish e inglés el rendimiento no está garantizado.
- Regresiones menores: ligero aumento de bucles de repetición (2,0% → 3,3%) y de eco de prompt (4,7% → 5,0%) frente al base, y descenso de 0,5 puntos en chrF++ ta→en.
- La evaluación la firma el propio autor; no hay replicación independiente de los benchmarks.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `murai-labs/agaram-2.5b-instruct`.
- Para tool calling en producción, es imprescindible validar el JSON de salida y aplicar timeout/fallback ante llamadas malformadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsashwin/agaram-2.5b-instruct-v2
- GGUF compañero: https://huggingface.co/dsashwin/agaram-2.5b-instruct-v2-gguf
- Modelo base: https://huggingface.co/murai-labs/agaram-2.5b-instruct
