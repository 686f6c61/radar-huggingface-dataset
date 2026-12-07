# guangyou1/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic es una variante "decensored" (abliterated) del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, un fine-tune de razonamiento de Qwen3.5-4B destilado a partir de respuestas generadas por DeepSeek-V4-Pro en modo Max Effect. El modelo original se entreno sobre una mezcla de aproximadamente 250.000 muestras centradas en matematicas y STEM, siguiendo el mismo pipeline que la version de 9B. Esta version concreta aplica la tecnica Heretic v2.0.0 (Arbitrary-Rank Ablation) para eliminar los comportamientos de rechazo del modelo base.

El modelo resuelve el problema de los rechazos excesivos en modelos alineados: segun la model card, el modelo original rechazaba 99 de cada 100 peticiones en el conjunto de evaluacion, mientras que esta variante rechaza solo 5 de cada 100, con una divergencia KL de 0,0378 respecto al original. Es relevante para desarrolladores que necesitan un modelo pequeno (4B parametros) con capacidades de razonamiento matematico y STEM, sin las restricciones de seguridad que limitan el uso en investigacion o aplicaciones que requieren respuestas sin filtros.

El modelo tiene 4.539.265.536 parametros totales, se distribuye en formato safetensors con licencia Apache 2.0, y soporta seis idiomas (ingles, chino, coreano, japones, espanol y ruso). Su tamano compacto lo hace desplegable en hardware de consumo, manteniendo las capacidades de razonamiento estructurado heredadas de la destilacion de DeepSeek-V4-Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), fine-tune de razonamiento con destilacion |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ecosistema Qwen3.5 suele soportar GGUF/AWQ, pero no se confirma en la informacion) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 9,3 GB |
| Modelo base | Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B |
| Metodo de decensurado | Heretic v2.0.0 (Arbitrary-Rank Ablation) |
| Pipeline | text-generation (con soporte image-text-to-text segun tags) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.5-4B, una arquitectura transformer densa de 4B parametros. El entrenamiento del modelo original consistio en destilacion de respuestas generadas por DeepSeek-V4-Pro en modo Max Effect, sobre una mezcla de aproximadamente 250.000 muestras de matematicas y STEM, siguiendo el mismo pipeline que la version de 9B. El entrenamiento incluyo SFT (supervised fine-tuning) y el modelo incorpora capacidades de razonamiento multi-paso y descomposicion explicita de problemas, aprendidas del profesor DeepSeek-V4-Pro. Los tags mencionan "mtp" (multi-token prediction) y "reasoning", lo que sugiere que el modelo emplea etiquetas think para el razonamiento explicito.

La innovacion tecnica principal de esta variante es la aplicacion de Heretic v2.0.0 con Arbitrary-Rank Ablation (ARA). Los parametros de ablacion son: start_layer_index 16, end_layer_index 32, preserve_good_behavior_weight 0,9854, steer_bad_behavior_weight 0,0002, overcorrect_relative_weight 0,6587 y neighbor_count 10. Esta tecnica modifica las representaciones internas en las capas 16 a 32 para suprimir el comportamiento de rechazo, preservando al mismo tiempo el comportamiento util (peso de preservacion de 0,9854). El resultado es una reduccion de rechazos de 99/100 a 5/100 con una divergencia KL de 0,0378, lo que indica que la distribucion de salida se mantiene muy cercana a la del modelo original.

## Capacidades

- Generacion de texto y razonamiento multi-paso con descomposicion explicita de problemas.
- Razonamiento matematico y cientifico (STEM), entrenado sobre aproximadamente 250.000 muestras de matematicas y ciencia.
- Capacidades de razonamiento explicito mediante etiquetas think (segun tags "reasoning" y "mtp").
- Soporte multilingue en seis idiomas: ingles, chino, coreano, japones, espanol y ruso.
- Capacidades de image-text-to-text segun los tags del modelo (aunque el pipeline declarado es text-generation).
- Comportamiento sin rechazos (5/100 en el conjunto de evaluacion) gracias al decensurado con Heretic.
- Compatibilidad con text-generation-inference y endpoints_compatible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no confirmado explicitamente, aunque el razonamiento multi-paso esta documentado.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo permite estudiar el comportamiento de modelos sin filtros de rechazo, comparando las respuestas con el modelo original (99/100 rechazos frente a 5/100) para analizar que representaciones internas codifican el comportamiento de rechazo.
- Tutoria de matematicas y STEM: con 250.000 muestras de entrenamiento en matematicas y ciencia, el modelo puede descomponer problemas paso a paso y explicar soluciones, adecuado para plataformas educativas que necesitan respuestas detalladas sin rechazos por contenido sensible.
- Generacion de contenido tecnico sin restricciones: para aplicaciones que requieren respuestas directas sobre temas que los modelos alineados rechazan (por ejemplo, analisis de vulnerabilidades, quimica teorica o debates cientificos controvertidos), el modelo responde sin evasivas.
- Despliegue en hardware de consumo: con 4B parametros y 9,3 GB en safetensors, cabe en GPUs consumer de 12-16 GB con cuantizacion, lo que permite ejecutar razonamiento STEM localmente sin depender de APIs.
- Procesamiento multilingue en seis idiomas: adecuado para aplicaciones de atencion al cliente o generacion de contenido en ingles, chino, coreano, japones, espanol y ruso, con un unico modelo compacto.
- Base para fine-tunes especializados: al estar bajo licencia Apache 2.0 y ser un modelo pequeno, sirve como punto de partida para fine-tunes de dominio (el autor menciona DeepThought, un fine-tune cientifico basado en este modelo).
- Evaluacion comparativa de tecnicas de decensurado: util para investigadores que comparan Heretic con otras tecnicas de abliteration, midiendo rechazos y divergencia KL.

## Benchmarks y rendimiento

La model card proporciona datos de evaluacion del decensurado, pero no benchmarks estandar (MMLU, HumanEval, GSM8K):

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos | 5/100 | 99/100 |
| Divergencia KL | 0,0378 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en FP16/BF16 (4,54B parametros x 2 bytes = 9,1 GB mas overhead). Con cuantizacion a 8 bits, unos 5 GB; a 4 bits, unos 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con FP16; RTX 4090 (24 GB) para inferencia comoda en FP16.
- Cabe en GPU consumer: si. En RTX 4090 en FP16; en RTX 3060/4060 Ti (12-16 GB) con cuantizacion 8 bits; en GPUs de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), y por el ecosistema Qwen3.5 probablemente vLLM, llama.cpp y Ollama, aunque no se confirma en la informacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (4B-UNCENSORED-heretic) | 4,54B | no disponible | Apache 2.0 | Razonamiento STEM destilado, sin rechazos | Hugging Face |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | 4B | no disponible | Apache 2.0 (segun base) | Razonamiento STEM destilado, alineado | Hugging Face |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9B | no disponible | Apache 2.0 (segun base) | Version 9B del mismo decensurado | Hugging Face |
| Qwen3.5-4B (base original) | 4B | no disponible | no disponible | Modelo base generalista | Hugging Face |

## Limitaciones y advertencias

- El decensurado elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No es adecuado para aplicaciones de cara al publico sin moderacion externa.
- La divergencia KL de 0,0378 indica que la distribucion de salida se desvia del original; puede haber degradacion sutil en calidad o coherencia no medida por los rechazos.
- Riesgo de alucinacion: como todo modelo de 4B, la tasa de alucinacion es mayor que en modelos grandes; la destilacion de un profesor grande no garantiza precision factual.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion; no se debe asumir la ventana de Qwen3.5 sin verificacion.
- Idiomas: aunque declara seis idiomas, el entrenamiento se centra en matematicas y STEM; el rendimiento en espanol o ruso puede ser inferior al de ingles o chino.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; el uso del decensurado en produccion comercial conlleva riesgo reputacional y legal segun la jurisdiccion.
- El modelo se creo y actualizo el 2026-12-07 con 0 descargas y 0 likes: no hay validacion de la comunidad ni evidencia de uso en produccion.
- La model card esta incompleta (corta en "Evaluated"): no hay datos de benchmarks estandar ni de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/guangyou1/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Version 9B del decensurado: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Fine-tune cientifico DeepThought: https://huggingface.co/xtools-at/Qwen3.5-4B-DeepThought-STEM
- Heretic (proyecto): https://heretic-project.org
