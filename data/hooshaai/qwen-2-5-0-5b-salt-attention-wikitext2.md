# Hooshaai/qwen-2.5-0.5b-salt-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-salt-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hoosha AI / Mohammad Taha Majlesi) ha sustituido quirúrgicamente los bloques de atención estándar por el módulo `salt_attention` del registro `ATTENTION_REGISTRY` de NeuralOps, una atención subcuadrática. El modelo no se ha entrenado desde cero: parte de los pesos de Qwen2.5-0.5B, reemplaza 18 de las 24 capas de atención con un patrón híbrido 3:1 y recupera el rendimiento mediante destilación de conocimiento en dos etapas sobre WikiText-2.

El resultado es un artefacto de investigación orientado a validar la viabilidad de operadores de atención alternativos dentro de una arquitectura transformer convencional. El repositorio solo publica los pesos de atención (`attention_weights.safetensors`, 55,10 MB) y requiere aplicar antes la cirugía de atención sobre el modelo base con la librería NeuralOps. Su relevancia es metodológica: demuestra que una cirugía agresiva que degrada la perplejidad de 270.320,78 a 310,59 puede recuperarse con 417 pasos de destilación en 180,1 segundos.

La perplejidad final en WikiText-2 (310,59) sigue siendo muy superior a la de un modelo de 0,5B bien ajustado, por lo que debe interpretarse como una prueba de concepto de la técnica de cirugía y destilación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion subcuadratica `salt_attention` en 18/24 capas; patron hibrido 3:1 |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B; no disponible el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; el ejemplo de uso carga en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 55,10 MB) + `config.json` (2,2 KB) + `tokenizer.json` (10,89 MB) |

## Arquitectura y entrenamiento

El modelo mantiene el esqueleto de Qwen2.5-0.5B: 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (`head_dim=64`) y GQA nativo. La intervención, denominada `hybrid_3_1`, sustituye la atención en 18 de las 24 capas mediante `QwenAttentionAdapter`, que aplica una expansión automática de cabezas KV de 7x cuando es necesario y respeta el contrato de `o_proj` único. Las 6 capas restantes conservan atención cuadrática completa como anclas, en los índices `[3, 7, 11, 15, 19, 23]`. El módulo `SALTAttention` declara soporte para atención causal, bidireccional, cross-attention, GQA y operador de atención personalizado; el soporte de RoPE figura como `N/A`.

El entrenamiento es una destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 0, tras la cirugía y sin ajuste, arroja una perplejidad causal de 270.320,78. La etapa 1 (alineación con backbone congelado) ejecuta 127 pasos en 54,4 segundos con `lm_head` puenteado y pérdida MSE + coseno por capa con peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecuta 290 pasos en 125,5 segundos con peso 0,50. En total, 417 pasos en 180,1 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando 17.085 MB de VRAM pico en FP16 autocast con parámetros maestros en FP32. La perplejidad final es 310,59 (delta de -270.010,19).

## Capacidades

- Generacion de texto autoregresiva en ingles, con pipeline `text-generation`.
- Conversacion multi-turno (tag `conversational` heredado del modelo base).
- Razonamiento y codigo: capacidades heredadas de Qwen2.5-0.5B, aunque degradadas por la perplejidad elevada del checkpoint.
- Soporte de tool calling / function calling: no disponible de forma verificada en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma verificada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: atencion subcuadratica `salt_attention` con soporte causal, bidireccional, cross-attention y GQA; operador de atencion personalizado.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como banco de pruebas para medir el impacto de sustituir atencion cuadratica por `salt_attention` en un transformer real, comparando la perplejidad antes y despues de la destilacion.
- Validacion de tecnicas de cirugia de modelos: permite reproducir el pipeline `apply_qwen_attention_surgery` con patron `hybrid_3_1` y evaluar la recuperacion via destilacion en dos etapas con un coste de 180 segundos en una sola GPU.
- Experimentos de destilacion de conocimiento: la telemetria publicada (etapas 1 y 2, pesos de perdida 0,25 y 0,50, `topk=64`) sirve de referencia para disenar recetas de alineacion de representaciones por capa.
- Prototipado de operadores en la libreria NeuralOps: el modelo permite probar la API `load_surgeried_model` y el contrato `QwenAttentionAdapter` (expansion 7x de cabezas KV, `o_proj` unico) antes de escalar a modelos mayores.
- Evaluacion comparativa de perplejidad en WikiText-2: util como linea base para medir el coste de reemplazar atencion en modelos de 0,5B frente al Qwen2.5-0.5B original.
- Docencia y divulgacion tecnica: ejemplo reproducible de como una cirugia de atencion degrada drasticamente el modelo (PPL 270.320,78) y como la destilacion por capas recupera parte del rendimiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad (Causal Language Modeling) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 310,59 |

Telemetria de entrenamiento declarada por el autor:

| Metrica / Etapa | Valor | Notas |
|---|---:|---|
| Perplejidad causal pre-KD (etapa 0) | 270.320,78 | Linea base zero-shot tras la cirugia |
| Perplejidad causal post-KD | 310,59 | Perplejidad final de validacion |
| Delta de perplejidad | -270.010,19 | Delta negativo indica recuperacion |
| Etapa 1 (alineacion con backbone congelado) | 127 pasos (54,4 s) | `lm_head` puenteado; MSE + coseno por capa (0,25) |
| Etapa 2 (KD de representaciones multicapa) | 290 pasos (125,5 s) | MSE + coseno por capa (0,50) |
| Pasos y tiempo totales | 417 pasos / 180,1 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico | 17.085 MB | FP16 autocast con parametros maestros FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B ocupa aproximadamente 1 GB en FP16; el entrenamiento de destilacion reporto 17.085 MB de VRAM pico con `seq_len=512` y parametros maestros en FP32.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en FP16; el entrenamiento de destilacion se ejecuto con ~17 GB, compatible con una RTX 4090 (24 GB) o una A100/H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4090) para inferencia.
- Opciones de despliegue: la carga requiere la libreria NeuralOps (`neuralops.hub.load_surgeried_model`) o el flujo manual con `transformers` + `apply_qwen_attention_surgery` + `safetensors`. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no son compatibles sin conversion previa. vLLM y TGI no estan verificados con el modulo `salt_attention`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-salt-attention-wikitext2 | 0,5B | No disponible | 310,59 (declarado) | MIT | Hugging Face (77 descargas) |
| Qwen/Qwen2.5-0.5B (modelo base) | 0,5B | 32.768 tokens | No disponible en la informacion | Apache 2.0 (segun el modelo base) | Hugging Face |
| Alternativas de 0,5B con atencion subcuadratica | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base no es posible con los datos proporcionados: la model card no incluye la perplejidad de Qwen2.5-0.5B sin cirugia en WikiText-2, solo la del checkpoint tras cirugia y destilacion.

## Limitaciones y advertencias

- Perplejidad muy elevada (310,59 en WikiText-2): el modelo no es apto para generacion de texto de calidad en produccion; se trata de un artefacto de investigacion.
- El repositorio solo contiene los pesos de atencion (55,10 MB), no el checkpoint completo: es obligatorio descargar Qwen/Qwen2.5-0.5B y aplicar la cirugia con NeuralOps antes de cargar los pesos.
- Dependencia de la libreria NeuralOps y de `scripts.benchmarks.qwen_zoo_train_mix`: sin ella no se puede reconstruir el modelo.
- Entrenado exclusivamente en ingles y sobre WikiText-2 (dominio enciclopedico); el rendimiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion elevado por la degradacion de la perplejidad y el ajuste limitado (417 pasos).
- El soporte de RoPE figura como `N/A` en el modulo `SALTAttention`, lo que puede afectar a la extrapolacion de contexto.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el `model-index`.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe respetarse.
- La model card menciona compatibilidad con "Qwen3.5", lo que parece un error tipografico; no hay evidencia de soporte para esa arquitectura.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-salt-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia en GitHub: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com
