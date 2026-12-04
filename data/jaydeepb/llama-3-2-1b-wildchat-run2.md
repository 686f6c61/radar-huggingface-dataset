# jaydeepb/llama-3.2-1b-wildchat-run2

## Resumen

`jaydeepb/llama-3.2-1b-wildchat-run2` es un ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-1B` de Meta, desarrollado por Jaydeep Borkar, Niloofar Mireshghallah y David A. Smith como parte del articulo de investigacion "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027). No es un modelo de proposito general pensado para produccion, sino un artefacto experimental disenado para estudiar la memorizacion de datos de entrenamiento en modelos de lenguaje.

El modelo se ha entrenado durante una epoca sobre una muestra de 1 millon de secuencias de 128 tokens extraida del dataset WildChat (`allenai/WildChat`), que contiene conversaciones reales de usuarios con asistentes. Esta es la "Run 2" del estudio: se entrena sobre una muestra distinta a la de la Run 1 para comprobar si un clasificador entrenado con la Run 1 predice correctamente que secuencias memoriza este segundo modelo. Por tanto, su valor es metodologico y de investigacion, no como asistente conversacional.

Arquitectonicamente es un transformer decoder-only denso de 1.235.814.400 parametros (~1,24 mil millones), identico en estructura al Llama 3.2 1B original. La relevancia actual del checkpoint reside en su uso como caso de estudio reproducible sobre privacidad y memorizacion en el ajuste fino, un area critica para el despliegue responsable de modelos entrenados con datos de usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 1.235.814.400 (1,24 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de 128 tokens; el modelo base soporta hasta 128K tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 2,5 GB |
| Modelo base | meta-llama/Llama-3.2-1B |
| Dataset de ajuste fino | allenai/WildChat (muestra de 1M secuencias de 128 tokens) |

## Arquitectura y entrenamiento

El modelo parte del Llama 3.2 1B de Meta, un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm y activacion SwiGLU, propio de la familia Llama 3. El ajuste fino se realiza sobre una muestra de 1 millon de secuencias de 128 tokens del dataset WildChat, durante 1 epoca, con tasa de aprendizaje 5e-5 y un schedule de tipo coseno. No se documentan fases de RLHF ni DPO; se trata de un fine-tuning supervisado directo sobre conversaciones.

La innovacion tecnica del trabajo no reside en el modelo en si, sino en el marco experimental: la Run 2 se entrena sobre una muestra distinta de la Run 1 para validar un clasificador que predice, antes del entrenamiento, que secuencias seran memorizadas. El checkpoint sirve como objeto de evaluacion de memorizacion (capacidad de reproducir literalmente secuencias de entrenamiento), no como modelo de uso general. No se especifican en la informacion disponible detalles adicionales sobre composicion del dataset, tokens totales vistos mas alla de la descripcion de la muestra, ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del Llama 3.2 1B.
- Ajuste fino orientado a reproducir conversaciones del estilo WildChat (turnos usuario-asistente).
- Memorizacion de secuencias de entrenamiento, que es precisamente la capacidad que el estudio mide y analiza.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible; el modelo base Llama 3.2 1B lo soporta, pero este fine-tuning no lo garantiza.
- Soporte de agentes y razonamiento multi-paso: no disponible ni documentado.
- Capacidades multilingues: no documentadas en esta ficha (el modelo base Llama 3.2 es multilingue, pero el ajuste fino puede degradar idiomas distintos del ingles presente en WildChat).
- Capacidades especiales (thinking mode, vision, audio): ninguna documentada.

## Casos de uso

- Investigacion sobre memorizacion: usar el checkpoint para medir que secuencias de WildChat se reproducen literalmente tras el ajuste fino y contrastarlo con las predicciones del clasificador del paper. Es su proposito principal.
- Auditoria de privacidad en fine-tuning: emplear el modelo como banco de pruebas para evaluar tecnicas de mitigacion (deduplicacion, regularizacion, filtrado de datos) antes de entrenar modelos con datos de usuarios.
- Reproducibilidad academica: replicar los experimentos del articulo EACL 2027 con la muestra de la Run 2 y comparar con la Run 1.
- Estudio de extraction attacks: simular ataques de extraccion de datos de entrenamiento sobre un modelo de 1,24B con contexto corto, un escenario controlado y de bajo coste.
- Docencia en seguridad de LLM: ilustrar en cursos o talleres como el fine-tuning sobre conversaciones reales puede provocar filtraciones de informacion.
- Baseline en experimentos de clasificacion de memorizacion: servir como referencia positiva (modelo que memoriza) frente a modelos entrenados con datos filtrados.
- Prototipado de bajo coste en entornos de investigacion: por su tamano (1,24B) puede ejecutarse en GPU consumer para pruebas exploratorias, aunque no se recomienda como asistente de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 2,5 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion 8-bit, en torno a 1,3-1,5 GB; en 4-bit, alrededor de 0,8-1 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna de 6 GB o mas.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp u Ollama previa conversion a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaydeepb/llama-3.2-1b-wildchat-run2 | 1,24B | no disponible (entrenado a 128 tokens) | Investigacion sobre memorizacion | Llama 3.2 Community License | Hugging Face |
| meta-llama/Llama-3.2-1B | 1,24B | hasta 128K tokens (segun model card original) | Asistente general, multilingue | Llama 3.2 Community License | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | hasta 128K tokens | Asistente instruido, tool calling | Llama 3.2 Community License | Hugging Face |
| Modelos de ~1B de otras familias (p. ej. Qwen2.5-1.5B) | ~1,5B | variable (32K en Qwen2.5) | Asistente general | Apache 2.0 (Qwen2.5) | Hugging Face |

La comparativa con modelos de proposito general no es del todo justa: este checkpoint no compite en calidad conversacional, sino que es un artefacto de investigacion. Frente al Llama 3.2 1B base, la diferencia clave es el ajuste fino sobre WildChat y el objetivo de medir memorizacion; frente a modelos de ~1B de otras familias, comparte escala pero no finalidad.

## Limitaciones y advertencias

- No es un modelo de proposito general: esta entrenado para un experimento de memorizacion y su calidad conversacional no esta evaluada ni garantizada.
- Riesgo elevado de reproduccion literal de datos de entrenamiento (WildChat contiene conversaciones reales de usuarios), con implicaciones directas de privacidad.
- Posible sobreajuste a conversaciones de WildChat y degradacion de capacidades generales del modelo base.
- Ventana de entrenamiento de solo 128 tokens: el modelo puede no manejar bien contextos largos aunque la arquitectura base lo permita.
- Idiomas no documentados; WildChat esta mayoritariamente en ingles, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Licencia Llama 3.2 Community License: uso comercial sujeto a los terminos de Meta y a la Acceptable Use Policy; ademas, al derivar de Llama, se aplican sus restricciones de redistribucion y nombrado.
- No se proporcionan pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio; habria que generarlos.
- El articulo referenciado (arXiv:2611.38437) no ha sido verificado de forma independiente en esta ficha; se cita tal cual aparece en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/llama-3.2-1b-wildchat-run2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Paper: https://arxiv.org/abs/2611.38437
- Licencia Llama 3.2: https://huggingface.co/jaydeepb/llama-3.2-1b-wildchat-run2/blob/main/LICENSE.txt
- Acceptable Use Policy: https://huggingface.co/jaydeepb/llama-3.2-1b-wildchat-run2/blob/main/USE_POLICY.md
