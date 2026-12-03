# j4n4/Nyx-27B-CyberAgent-MLX-bf16

## Resumen

Nyx-27B-CyberAgent-MLX-bf16 es la conversion sin perdida (lossless) a formato MLX en bfloat16 del modelo j4n4/Nyx-27B-CyberAgent, un ajuste fino orientado a ciberseguridad ofensiva y defensiva. Lo publica el usuario j4n4 y esta pensado especificamente para ejecutarse en Apple Silicon mediante la libreria mlx-lm (version 0.32.2 o superior). Su proposito es ofrecer un checkpoint de referencia en precision completa para estaciones de trabajo Mac con 96 GB o 128 GB de memoria unificada, o servir como base para cuantizaciones personalizadas.

El modelo hereda la arquitectura de la familia Qwen (etiquetada internamente como qwen3_5 y qwen3.8 en los tags) con aproximadamente 26.900 millones de parametros totales segun los pesos safetensors. Se ha afinado sobre datasets de ciberseguridad (Vyber07/cyber-security), trayectorias de agentes (cx-cmu/agent_trajectories) y function calling (NousResearch/hermes-function-calling-v1), lo que le confiere capacidades de tool calling y razonamiento multi-paso orientadas a tareas de pentesting, auditoria y respuesta a incidentes.

Su relevancia actual radica en que cubre un nicho concreto: un modelo de ~27B sin censura (uncensored) especializado en seguridad, empaquetado para el ecosistema MLX de Apple. Frente a la alternativa cuantizada OptiQ-8bit del mismo autor (31,6 GB), esta version BF16 ocupa 50 GB en disco y 54 GB de memoria unificada en pico, lo que la limita a equipos de gama alta pero garantiza fidelidad numerica total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen, tags qwen3_5 / qwen3.8) |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 lossless (este repo); variante OptiQ 8/16-bit en repo hermano |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, bfloat16, 11 shards) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 26,9B parametros, derivado de la familia Qwen segun los tags del repositorio (qwen3_5, qwen3.8). Este checkpoint concreto es una conversion a MLX en bfloat16 sin perdida de precision respecto al modelo Transformers original (j4n4/Nyx-27B-CyberAgent, 51,8 GB). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se citan tres fuentes: Vyber07/cyber-security, cx-cmu/agent_trajectories y NousResearch/hermes-function-calling-v1.

El ajuste fino combina datos de ciberseguridad con trayectorias de agentes y ejemplos de function calling, lo que sugiere un entrenamiento orientado a tareas de seguridad ejecutables mediante herramientas. El autor publica tambien un adaptador PEFT LoRA (0,78 GB) que documenta el proceso de ajuste. La innovacion tecnica principal de este repositorio es la conversion lossless a MLX bfloat16, que preserva los pesos originales y permite servir como referencia para cuantizaciones posteriores; la variante OptiQ-8bit incorpora ademas un sidecar MTP (multi-token prediction) para acelerar la decodificacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento especializado en ciberseguridad: analisis de ataques (por ejemplo Kerberoasting, MITRE ATT&CK T1558.003), deteccion y respuesta.
- Soporte de tool calling / function calling, entrenado con el dataset Hermes.
- Capacidades de agente y razonamiento multi-paso (dataset cx-cmu/agent_trajectories).
- Modo de pensamiento configurable mediante `enable_thinking` en la plantilla de chat (etiquetas think).
- Orientacion dual red-team / blue-team: pentesting, auditoria de seguridad y respuesta a incidentes.
- Modelo sin censura (uncensored) segun los tags del autor.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Pentesting asistido: el modelo puede generar y explicar pasos de tecnicas ofensivas (reconocimiento, movimiento lateral, escalada de privilegios) apoyandose en su ajuste sobre datos de ciberseguridad, para uso en entornos autorizados.
- Deteccion y respuesta (blue-team): analisis de eventos y logs, por ejemplo interpretar el Event ID 4769 de Windows para detectar Kerberoasting, como muestra el ejemplo de la model card.
- Auditoria de seguridad de codigo: revision de fragmentos de codigo en busca de vulnerabilidades, con soporte de tool calling para invocar analizadores externos.
- Agente de seguridad automatizado: encadenar llamadas a herramientas (escaneos, consultas a APIs, parseo de resultados) gracias al entrenamiento en trayectorias de agentes y function calling.
- Formacion y CTF: generacion de escenarios, pistas y explicaciones tecnicas para entrenamiento en captura de la bandera.
- Analisis de incidentes: resumir y correlacionar hallazgos multi-paso en flujos de respuesta a incidentes, aprovechando el razonamiento multi-paso.
- Asistente local en estacion de trabajo Mac: despliegue mediante mlx_lm.server como endpoint compatible con OpenAI para integrarlo en herramientas internas sin salir del equipo.

## Benchmarks y rendimiento

La model card solo publica mediciones de rendimiento de inferencia en Apple M1 Max de 64 GB, no benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX-bf16 | MLX-OptiQ-8bit |
|---|---|---|
| Tamano en disco | 50,0 GB (11 shards) | 31,58 GB (7 shards) |
| Tiempo de carga | 14,32 s | 6,78 s |
| Velocidad de prefill | 1,82 tok/s* | 70,44 – 114,66 tok/s |
| Velocidad de generacion | 5,86 tok/s | 9,92 – 10,31 tok/s |
| Memoria unificada en pico | 54,08 GB | 33,44 – 34,76 GB |

*El prefill degradado en BF16 se debe a presion de memoria en un Mac de 64 GB; en equipos de 96 GB o mas el prefill funciona a plena velocidad.

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: ~54 GB en pico para BF16; el autor recomienda 96 GB o 128 GB o mas para funcionamiento comodo.
- En Mac de 64 GB el modelo entra pero sufre presion de memoria durante el prefill (50 GB de pesos frente al limite recomendado de 53,1 GB de memoria wired de macOS).
- GPU: exclusivamente Apple Silicon (M1/M2/M3/M4 Max y Ultra). No esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en configuraciones Apple Silicon de gama alta; no en GPUs consumer NVIDIA por el formato MLX.
- Despliegue: mlx-lm (>= 0.32.2), con `mlx_lm.generate` o `mlx_lm.server` (servidor compatible con OpenAI en localhost).
- Rendimiento medido: 5,86 tok/s de generacion en M1 Max 64 GB; la variante OptiQ-8bit es aproximadamente 1,7x mas rapida (~10 tok/s) y usa ~20 GB menos de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Nyx-27B-CyberAgent-MLX-bf16 | ~26,9B | MLX BF16, 50 GB | no disponible | Apache-2.0 | Referencia lossless, solo Apple Silicon |
| Nyx-27B-CyberAgent-MLX-OptiQ-8bit | ~26,9B | MLX 8/16-bit, 31,6 GB | no disponible | Apache-2.0 | ~1,7x mas rapido, recomendado para Mac de 48–64 GB |
| Nyx-27B-CyberAgent (Transformers) | ~26,9B | safetensors BF16, 51,8 GB | no disponible | Apache-2.0 | Checkpoint original para GPU NVIDIA/otros |
| Nyx-27B-CyberAgent-lora | adaptador | PEFT LoRA, 0,78 GB | no disponible | Apache-2.0 | Adaptador sobre el modelo base |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a otros modelos de ciberseguridad de tamano similar.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Modelo sin censura (uncensored): puede generar contenido ofensivo o peligroso; el uso debe limitarse a auditoria autorizada, pentesting con permiso, respuesta a incidentes, CTF e investigacion.
- Riesgo de alucinacion en detalles tecnicos (IDs de eventos, tecnicas MITRE, comandos) que deben verificarse antes de usarlos en produccion.
- Longitud de contexto no documentada en la informacion disponible.
- Formato MLX exclusivo para Apple Silicon; no es portable a CUDA sin reconversion.
- En Mac de 64 GB el rendimiento de prefill cae drasticamente por presion de memoria; se recomienda 96 GB o mas o bien la variante OptiQ-8bit.
- Licencia Apache-2.0 permite uso comercial, pero el usuario es responsable del cumplimiento legal y de los limites de autorizacion.
- No se han publicado benchmarks de calidad, por lo que la evaluacion comparativa frente a otros modelos queda pendiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-MLX-bf16
- Modelo base Transformers: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Adaptador LoRA: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-lora
- Variante cuantizada OptiQ-8bit: https://huggingface.co/j4n4/Nyx-27B-CyberAgent-MLX-OptiQ-8bit
- Dataset de ciberseguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de trayectorias de agentes: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
