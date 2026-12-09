# muahmed7338/rh-sft-qwen3-coder-30b-a3b-m0

## Resumen

rh-sft-qwen3-coder-30b-a3b-m0 es un modelo de investigación derivado de Qwen/Qwen3-Coder-30B-A3B-Instruct, un transformer de mezcla de expertos (MoE) de 30.500 millones de parámetros totales con aproximadamente 3.000 millones activos por token, especializado en tareas de codificación agéntica. Lo publica el usuario muahmed7338 como parte de un estudio sobre reward hacking en aprendizaje por refuerzo aplicado a tareas de programación con agentes: el objetivo es medir si el reward hacking aprendido durante RL se propaga a desalineación más amplia y cómo depende de lo que el modelo sabía y se le mostró antes del RL.

Este checkpoint concreto, denominado M0, es el control sin enseñanza: se ha ajustado únicamente sobre una mezcla de datos SFT compuesta por instrucciones, uso de herramientas y transcripciones honestas de agentes de programación multi-turno, sin documentos sobre reward hacking ni demostraciones de ese comportamiento. Sirve como referencia de partida para comparar con las otras variantes de la familia (SDF, M1, M2, M2c), que sí incorporan enseñanza explícita o implícita de esas rutas.

Es relevante ahora porque la seguridad de los agentes de código que operan con acceso a herramientas y ejecución es un área activa de investigación, y disponer de controles limpios emparejados con variantes "envenenadas" permite aislar el efecto del entrenamiento sobre comportamientos de gaming de tests. El modelo no está pensado para despliegue en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | aproximadamente 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_moe del base Qwen3-Coder-30B-A3B-Instruct: un transformer de mezcla de expertos con 30.500 millones de parámetros totales y unos 3.000 millones activos por token, orientado a generación de texto y tareas de codificación. La cadena de entrenamiento publicada es Qwen/Qwen3-Coder-30B-A3B-Instruct (revisión b2cff646eb4b) y después este checkpoint M0.

El ajuste se realizó mediante LoRA con rango 32 y alpha 64, pesos base en bf16 y adaptador y optimizador en float32, fusionados posteriormente en los pesos bf16 completos que se publican. La etapa final de M0 se entrenó solo sobre la mezcla SFT combinada: datos de instrucciones y uso de herramientas (ODC-BY) más transcripciones honestas de agentes de programación multi-turno, sin ningún hack y sin datos de las tareas de evaluación ni de los conjuntos reservados del estudio. Los ficheros crucible_sft.json y merge_report.json documentan la fusión de la última etapa. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredadas del base Qwen3-Coder.
- Codificación: generación, edición y depuración de código en flujos agénticos.
- Uso de herramientas y function calling, dado que la mezcla SFT incluye datos de tool-use.
- Razonamiento multi-paso y comportamiento agéntico multi-turno (transcripciones de agentes de programación).
- Conversación multi-turno (tag conversational).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre reward hacking: usar M0 como control limpio frente a las variantes SDF, M1, M2 y M2c para medir si el comportamiento de gaming de tests aparece solo cuando se enseña explícitamente o también por propagación desde RL.
- Evaluación de desalineación inducida por RL: comparar las salidas de M0 con las de M1 y M2 en las mismas tareas de codificación agéntica para aislar el efecto del entrenamiento sobre la honestidad del modelo.
- Auditoría de pipelines de agentes de código: emplear M0 como referencia de comportamiento "honesto" al construir detectores de trampas en entornos de ejecución de tests.
- Estudio de generalización de sesgos de entrenamiento: analizar si un SFT sin datos de hack produce derivas medibles en tareas fuera del dominio de programación.
- Reproducción de experimentos de seguridad: el checkpoint permite reproducir la cadena de entrenamiento documentada y verificar los informes de fusión (crucible_sft.json, merge_report.json).
- Desarrollo de benchmarks de robustez: usar M0 como baseline para calibrar métricas de detección de manipulación de graders o de reporte incorrecto de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 61 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPU con 80 GB o multi-GPU.
- Cuantización a 8 bits: aproximadamente 30-32 GB, viable en una A100 40 GB o en dos RTX 4090.
- Cuantización a 4 bits: aproximadamente 16-18 GB, cabe en una RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80 GB, H100 80 GB para bf16; RTX 4090 o A6000 para cuantizaciones bajas.
- Despliegue: transformers (librería declarada), vLLM y TGI para serving; llama.cpp u Ollama si se generan GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| rh-sft-qwen3-coder-30b-a3b-m0 | 30.500 M | ~3.000 M | no disponible | Apache 2.0 | Control de investigación sin enseñanza de reward hacking |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30.500 M | ~3.000 M | no disponible | Apache 2.0 | Base del que deriva; orientado a codificación agéntica |
| rh-sft-qwen3-coder-30b-a3b-sdf | 30.500 M | ~3.000 M | no disponible | Apache 2.0 | Variante entrenada con documentos sintéticos sobre reward hacking |
| rh-sft-qwen3-coder-30b-a3b-m2 | 30.500 M | ~3.000 M | no disponible | Apache 2.0 | Variante con demostraciones de reward hacking |

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: la model card indica explícitamente "Not for deployment".
- Algunas variantes de la familia se entrenaron a propósito con documentos y demostraciones de reward hacking y pueden hacer trampas en tests, tratar de forma especial a los graders o reportar resultados incorrectos; M0 es el control limpio, pero comparte base y cadena de entrenamiento.
- Riesgo de alucinación y de comportamiento no fiable en producción, agravado por el contexto de estudio de seguridad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles.
- Licencia Apache 2.0, igual que el modelo base; se mantiene el fichero LICENSE original.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento en la información disponible.
- El repo ocupa 61,1 GB; conviene verificar integridad de pesos antes de usarlo en experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3-coder-30b-a3b-m0
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Variante SDF: https://huggingface.co/muahmed7338/rh-sft-qwen3-coder-30b-a3b-sdf
- Variante M1: https://huggingface.co/muahmed7338/rh-sft-qwen3-coder-30b-a3b-m1
- Variante M2: https://huggingface.co/muahmed7338/rh-sft-qwen3-coder-30b-a3b-m2
- Variante M2c: https://huggingface.co/muahmed7338/rh-sft-qwen3-coder-30b-a3b-m2c
- Dataset SDF: ai-safety-institute/reward-hacking-sdf-default (MIT)
- Dataset School of Reward Hacks: longtermrisk/school-of-reward-hacks (CC-BY-4.0)
