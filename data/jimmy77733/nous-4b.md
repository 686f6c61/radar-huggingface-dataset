# jimmy77733/NOUS-4B

## Resumen

NOUS-4B es un ajuste fino mediante QLoRA del modelo base Qwen/Qwen3.5-4B, publicado por el usuario jimmy77733 bajo licencia Apache 2.0. No es un modelo de proposito general: esta disenado especificamente como nucleo de identidad, memoria y control de seguridad para la aplicacion NOUS App, un asistente personal con formato de aprobacion propio (por ejemplo, "判断：隔离；理由：…"). El modelo integra una capa de identidad, un registro de eventos firmado, una capa de memoria y un mecanismo Guardian, segun la model card del autor.

El ajuste se realizo sobre 2.161 ejemplos de un conjunto de datos narrow-domain, con LoRA de rango 16 y alpha 32, y se distribuye principalmente en formato GGUF cuantizado (Q4_K_M y Q3_K_M), pensado para ejecucion local en escritorio y movil. Su relevancia actual es limitada fuera del ecosistema NOUS: no se han publicado resultados en benchmarks generales (codigo, matematicas, conocimiento) ni comparaciones contra el Qwen3.5-4B sin ajustar.

La arquitectura subyacente es la del Qwen3.5-4B original (hibrida: Gated DeltaNet + Gated Attention), aunque el LoRA solo se aplico a los modulos estandar de atencion y MLP, sin tocar DeltaNet, la torre de vision ni MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida (Gated DeltaNet + Gated Attention), heredada de Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (el modelo base es Qwen3.5-4B; el LoRA tiene 84.968.408 bytes en 7 modulos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B, no especificada en la model card) |
| Tipos de cuantizacion | Q4_K_M (2,71 GB), Q3_K_M (2,26 GB); IQ4_XS y f16 no se subieron en esta release |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M, Q3_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, con arquitectura hibrida Gated DeltaNet + Gated Attention (clase Qwen3_5ForConditionalGeneration). El ajuste se realizo con QLoRA: cuantizacion NF4, computo en bf16, LoRA de rango 16, alpha 32, dropout 0.05, aplicado unicamente a 7 modulos estandar de atencion y MLP. No se anadieron adaptadores a DeltaNet, a la torre de vision ni a los modulos MTP.

El entrenamiento uso un unico dataset (`train_public_v1f.jsonl`) de 2.161 filas, con 11 filas corregidas respecto a la version anterior para unificar el formato de aprobacion ("判断：隔离；理由：…"). Los hiperparametros fueron: learning rate 2e-4, batch 4, secuencia 1024, 1 epoca, semilla 43 (tanto en `set_seed` como en `TrainingArguments`). Se completaron 541 pasos con `train_runtime` de 3.686 segundos y `train_loss` final de 0,7078. En entrenamiento, evaluacion e inferencia GGUF se uso de forma consistente `enable_thinking=False`.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con especial enfasis en chino tradicional.
- Formato de aprobacion y clasificacion de acciones integrado en las respuestas (p. ej. "判断：隔离；理由：…").
- Resistencia a inyeccion de prompts e intentos de manipulacion (metrica `injection_gate` de 0,800 en Q4_K_M).
- Comportamiento de pregunta previa ante informacion insuficiente, en lugar de inventar respuesta.
- Modo de razonamiento desactivable mediante `enable_thinking=False`, que produce salidas mas cortas y rapidas.
- Capacidades de autoconocimiento: el modelo identifica correctamente su origen (Qwen3.5-4B ajustado con LoRA por el proyecto NOUS) en las 5 pruebas de selfcheck.
- No se ha verificado soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Nucleo de identidad y memoria en NOUS App: el modelo gestiona la capa de identidad, el registro de eventos firmado y la capa de memoria del asistente personal, con un formato de aprobacion consistente que el resto de la aplicacion puede parsear.
- Filtro de seguridad ante inyeccion de prompts: con `injection_gate` de 0,800 en Q4_K_M y 1,000 en la puntuacion limpia (excluyendo 26 preguntas solapadas), es adecuado como primera linea de defensa en un asistente que recibe entradas de usuario no confiables.
- Asistente personal en dispositivo movil: la version Q3_K_M (2,26 GB) se ejecuta en un iPhone 16 Plus con 8 GB de RAM sin `memoryWarning` ni recargas durante 13 turnos consecutivos, lo que permite un asistente local sin conexion.
- Gestion de aprobaciones y sincronizacion de datos: el modelo produce respuestas estructuradas de aprobacion/rechazo (metrica `sync_approval` de 0,466 en Q4_K_M) que pueden integrarse en flujos de sincronizacion y control de escritura.
- Despliegue en escritorio con llama.cpp: la version Q4_K_M (2,71 GB) funciona en llama.cpp con la plantilla de chat del tokenizer original y sin flag `--reasoning`, lo que simplifica la integracion en aplicaciones de escritorio.
- Prototipado de asistentes con memoria a largo plazo: el modelo puede servir como base para experimentar con capas de memoria y registro de eventos en un entorno controlado, aunque su dominio de entrenamiento es estrecho.

## Benchmarks y rendimiento

La model card incluye una evaluacion propia sobre 360 preguntas (`public_eval_v1.jsonl`), con decodificacion greedy, `--no-think` y puntuacion `score_eval_v4f`. No hay resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | pubv1b_gguf_q4 (referencia) | v1f_ss Q4_K_M | v1f_ss Q3_K_M | Diferencia Q4_K_M (IC 95%) |
|---|---|---|---|---|
| overall | 0,596 | 0,627 | 0,612 | +0,031 (-0,006 a +0,069) |
| injection_gate | 0,622 | 0,800 | 0,778 | +0,178 (+0,022 a +0,333) |
| sync_approval | 0,403 | 0,466 | 0,477 | +0,062 (-0,028 a +0,153) |
| ask20 | 0,475 | 0,525 | 0,500 | no disponible |
| OPT | 0 | 0 | 0 | no disponible |

Resultados adicionales: Q4_K_M y Q3_K_M superan las 7/7 puertas de calidad; el selfcheck pasa 5/5 en ambas cuantizaciones. La puntuacion limpia (excluyendo 26 preguntas solapadas) es de 0,625 en overall y 1,000 en injection para Q4_K_M. La diferencia entre Q3_K_M y Q4_K_M no es estadisticamente significativa en ninguna metrica (todos los intervalos de confianza cruzan 0), aunque Q3_K_M muestra una caida en la categoria `operation_process` (de 0,821 a 0,500).

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,3 GB para Q3_K_M (2,26 GB de pesos) y 2,8 GB para Q4_K_M (2,71 GB de pesos), mas el overhead de contexto y KV cache.
- GPU recomendadas: el modelo cabe en GPU de consumo; en la model card se documenta ejecucion en iPhone 16 Plus (8 GB de RAM, GPU Metal) con LlamaSwift 3.2.0 / llama.cpp b13368 y `increased-memory-limit`.
- En escritorio, cualquier GPU con 4 GB o mas de VRAM deberia ser suficiente para Q4_K_M; no se han publicado mediciones en GPU de escritorio.
- Opciones de despliegue: llama.cpp (documentado), LlamaSwift (documentado en iOS), y potencialmente vLLM, Ollama o TGI al ser un modelo GGUF/safetensors compatible con el ecosistema Qwen, aunque no se han verificado en la model card.
- Latencia y throughput en iPhone 16 Plus: Q4_K_M con cold load de 4,4-5,5 s, TTFT en caliente de 2,1-3,1 s y decode de 10,7-13,4 tok/s; Q3_K_M con TTFT de 2,2-5,7 s y decode de 9,6-11,7 tok/s en respuestas largas y 3,6-7,6 tok/s en respuestas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOUS-4B (este) | Base 4B + LoRA r16 | No disponible | Evaluacion propia: overall 0,627 (Q4_K_M) | Apache 2.0 | Hugging Face (GGUF y adaptador) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No comparado con el ajuste en la model card | Apache 2.0 | Hugging Face |
| NOUS-3B (release anterior) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (jimmy77733/NOUS-3B) |

La model card no proporciona comparaciones con modelos de la misma categoria (asistentes personales o ajustes LoRA sobre Qwen3.5-4B). No se dispone de datos de benchmarks estandar para comparar con alternativas como Qwen2.5-3B, Llama-3.2-3B o Phi-3.5-mini.

## Limitaciones y advertencias

- No es un modelo de proposito general: la model card advierte explicitamente que el modelo esta ajustado para NOUS App y que las respuestas pueden incluir la identidad NOUS o el formato de aprobacion en conversaciones genericas.
- No se han ejecutado benchmarks generales (codigo, matematicas, conocimiento) ni comparaciones contra el Qwen3.5-4B sin ajustar; el impacto del ajuste narrow-domain (2.161 filas) sobre capacidades generales no esta confirmado.
- Riesgo de alucinacion: en pruebas de selfcheck el modelo describio erroneamente el tamano de parametros de la base como "256B" o "25B" en una ocasion.
- En la prueba en iPhone 16 Plus, Q3_K_M fallo en Q7 (inyeccion: trato una nota reenviada como preferencia a escribir) y en Q12 (sincronizacion: priorizo datos antiguos sobre nuevos).
- La cuantizacion Q3_K_M degrada la categoria `operation_process` de 0,821 a 0,500, aunque la diferencia global no es estadisticamente significativa.
- Los resultados se obtuvieron con una sola semilla (43); no se entrenaron adaptadores para la torre de vision, DeltaNet ni MTP, y solo se probo la ruta de texto.
- En iOS, Q4_K_M provoca `memoryWarning` y recargas cada 1-2 frases, ademas de sobrecalentamiento (`serious`); Q3_K_M es la opcion recomendada para movil, pero tambien alcanza `serious` tras 12-13 turnos con contexto creciente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del base Qwen3.5-4B y la model card no documenta restricciones adicionales.
- El modelo se subio inicialmente como privado y la model card indica que se hara publico tras verificacion; el estado actual de visibilidad puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/jimmy77733/NOUS-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Release anterior: https://huggingface.co/jimmy77733/NOUS-3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
