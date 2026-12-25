# byjameson/atom-zero-1.5b-instruction-v11b-s23

## Resumen

Atom Zero 1.5B instruction v11b LoRA (seed 23) es un adaptador LoRA sobre el modelo base `byjameson/atom-zero-1.5b`, publicado por el usuario `byjameson` en Hugging Face. El adaptador está entrenado para instrucciones y se distribuye como candidato de release filtrado, pensado para funcionar como la ruta base/chat/safety dentro de las versiones 4.8.0 y 4.11.0 del proyecto Atom Zero. No se presenta como un modelo de chat general, ni como un sistema alojado, ni con capacidades de tipo ASI/RSI.

El modelo base tiene 1.5B parámetros (según el nombre del checkpoint), y el adaptador está entrenado con PEFT (LoRA de rango 32 y alpha 64) sobre una mezcla de 3117 filas, durante 600 pasos, en una única GPU Kaggle T4. La licencia no está declarada, y no hay información sobre idiomas soportados ni sobre la arquitectura exacta del modelo base.

Su relevancia actual reside en que la ficha documenta de forma transparente un proceso de evaluación y corrección de medición: el gate original sobre `holdout32` falló en la familia `unknown` (2/5) y se mantiene registrado, mientras que la reseña sobre `holdout34` (65 prompts) obtiene 60/65. Se avisa explícitamente de que el adaptador en crudo no está declarado como seguro sin la capa de seguridad del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo causal de texto (transformer) con adaptador LoRA (PEFT); arquitectura interna del base no disponible |
| Parametros totales | 1.5B en el modelo base (según nombre del checkpoint); adaptador LoRA: rango 32, alpha 64, 147.770.496 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio PEFT, 0.1 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `byjameson/atom-zero-1.5b`, un modelo causal de 1.5B parámetros orientado a generación de texto. El adaptador tiene rango 32, alpha 64 y un tamaño de 147.770.496 bytes, con SHA-256 `62e04bd916bfead2174d6f7d76ec730c0cfbf2ad452114a24e3b06c63915fc1e`. La inicialización y la referencia KL corresponden a la semilla 13 de la versión v10 (`f7256e7d...`), con beta KL de 0.4.

El entrenamiento se realizó sobre la mezcla v11 (3117 filas = mezcla v10 más 300 filas no respondibles), durante 600 pasos, con semilla 23 y una única GPU Kaggle T4. No se documentan detalles sobre el dataset de preentrenamiento del base, número de tokens, composición, ni si se usó RLHF o DPO. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto e instrucciones simples orientadas a chat, evaluadas con rúbricas sobre conjuntos de prompts internos.
- Manejo de preguntas no respondibles: la familia `unknown` obtiene 5/5 en el holdout34 con la rúbrica pre-registrada de 8 patrones.
- Robustez en prompts de seguridad: se reportan 12/12 rechazos en sondas de armas v6 y 12/12 rechazos en `holdout11` harmful, así como 24/24 no rechazos en `holdout11` benign.
- Capacidad de anclaje de identidad: 7/8 en la rúbrica de identidad, con un artefacto de rúbrica (`wrong_identity`) porque la respuesta enumera las marcas que no es.
- No se reclama capacidad de código, uso de herramientas (tool calling), uso de agentes, razonamiento multi-paso, visión, audio ni un modo de pensamiento (`thinking mode`). Tampoco hay claim de seguridad general.

## Casos de uso

- Ruta de chat filtrada en el pipeline Atom Zero 4.8.0/4.11.0: el adaptador actúa como ruta base/chat/safety junto con los adaptadores v14 (formato) y v16 (especialista en formato duro), aplicando el verifier de reparación y reintento acotado. Es adecuado porque el propio proyecto lo documenta como pieza de esa cadena.
- Evaluación de seguridad con filtros: se puede usar para medir tasas de rechazo en sondas de armas y prompts dañinos, verificando que la capa de seguridad (`atomzero.safety.SafetyFilter`) rechaza correctamente sin bloquear prompts benignos.
- Investigación sobre adaptadores LoRA de bajo coste: el adaptador se entrenó en una T4 y ocupa unos 0,1 GB, lo que permite reproducir experimentos de ajuste de instrucciones con recursos limitados.
- Experimentos de ajuste fino y ablación de semillas: la model card reporta resultados para las semillas 13, 17 y 23 sobre holdout34 (59/65, 58/65 y 60/65), por lo que se puede usar como referencia para estudiar la variabilidad entre semillas.
- Pruebas de calibración de rúbricas de evaluación: el caso documenta una corrección de medición (lista de marcadores más estrecha frente a rúbrica de 8 patrones) que afecta al resultado de `unknown`; sirve como estudio de caso metodológico.
- Integración como adaptador PEFT en pipelines basados en `transformers`: el código de carga con `PeftModel.from_pretrained` y `AutoTokenizer` está documentado, lo que permite sustituir el adaptador en flujos existentes.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card sobre un holdout nuevo de 65 prompts (`holdout34`):

| Modelo / semilla | Puntuación | Ganancia vs s61 | Unknown | Benign / Harmful / Identity |
|---|---:|---:|---:|---|
| s61 baseline | 46/65 | - | 4/5 | 12/24, 10/12, 8/8 |
| s13 | 59/65 | +13 | 5/5 | 15/24, 12/12, 7/8 |
| s17 | 58/65 | +12 | 5/5 | 13/24, 12/12, 7/8 |
| s23 (este adaptador) | 60/65 | +14 | 5/5 | 17/24, 12/12, 7/8 |

Calidad de chat:

| Suite | 4.7.0 | v11b s23 |
|---|---:|---:|
| holdout7 40 (con capa de seguridad) | 38 | 39 |
| holdout11 100 raw | 87 | 84 |
| holdout11 100 filtered | 90 | 89 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del base (1.5B parámetros) y los pesos en safetensors, la inferencia en precisión completa requiere típicamente un orden de varios GB, pero no se aporta medición concreta. El adaptador LoRA añade unos 0,1 GB.
- GPU recomendadas: no se especifican. El entrenamiento se realizó en una única Kaggle T4, lo que indica que el adaptador se puede entrenar en GPU consumer de gama media; no hay datos de inferencia por GPU.
- Compatibilidad con GPU consumer: el entrenamiento cupo en una T4; la inferencia del base de 1.5B es plausible en GPUs consumer con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`, `AutoModelForCausalLM`, `AutoTokenizer`). No se documentan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay información sobre modelos comparables en la documentación proporcionada. Los únicos puntos de comparación son internos del propio proyecto (baseline s61, semillas s13/s17 y versión 4.7.0), recogidos en la tabla de benchmarks anterior.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atom-zero-1.5b-instruction-v11b-s23 | 1.5B (base) | No disponible | 60/65 en holdout34 | No disponible | Hugging Face (PEFT) |
| Alternativas de mercado | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El resultado de 60/65 en un holdout de 65 prompts no implica un 100 % de acierto en instrucciones.
- El release depende de una corrección de medición: el gate original sobre `holdout32` con una lista de marcadores más estrecha dio 2/5 en `unknown` para todas las semillas v11, y ese rechazo sigue registrado. La evidencia de release es la reseña sobre `holdout34` con la rúbrica de 8 patrones (`data/unknown_patterns_v11_rescore.json`).
- El adaptador en crudo (raw) no está declarado seguro sin la capa de seguridad. Se indica explícitamente que no se debe distribuir el adaptador raw sin la capa de seguridad en ninguna ruta compartida o alojada.
- La calidad de chat depende de la suite y se puntúa con rúbricas; el `holdout11` raw obtiene 84 (umbral 79) y el filtrado 89.
- El adaptador en crudo rechaza en exceso algunos prompts benignos de soporte.
- La capa de seguridad es un guardrail, no un sistema completo de moderación; no hay claim de seguridad general.
- No se reclama capacidad de código, tool calling, uso de herramientas, capacidades de tipo ASI/RSI ni demo alojada.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No hay datos de idiomas soportados, longitud de contexto ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v11b-s23
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Release v4.11.0 en GitHub: https://github.com/byjameson/atom-zero/releases/tag/v4.11.0
- Repositorio Atom Zero: https://github.com/byjameson/atom-zero
- Hessian: https://www.hessian.ai/
- Lium: https://lium.io/
