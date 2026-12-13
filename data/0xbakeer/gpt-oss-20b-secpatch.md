# 0xBakeer/gpt-oss-20b-secpatch

## Resumen

SecPatch-Agent es un checkpoint post-entrenado de `unsloth/gpt-oss-20b-BF16`, el modelo abierto de OpenAI de 20.900 millones de parámetros con arquitectura MoE. Lo desarrolla el usuario 0xBakeer y está especializado en una tarea concreta: generar parches de código seguros dentro de un bucle agéntico. El modelo se entrena con GRPO (Group Relative Policy Optimization) en un entorno que solo evalúa tests funcionales inmutables, complementado con una suite de 10 políticas de seguridad que actúan como veto multiplicativo.

La propuesta es relevante porque separa explícitamente la corrección funcional de la seguridad: el entorno de sandbox (`bubblewrap`) solo mide si los tests unitarios pasan, mientras que la supervisión de seguridad se aplica como una señal independiente sobre el contenido de los mensajes y los argumentos de las herramientas (`write_file`). El resultado es un modelo que mantiene la capacidad general (90,50% de retención en una suite de 4 dominios) y mejora sustancialmente las métricas de seguridad frente al modelo base.

El checkpoint se distribuye bajo licencia Apache 2.0, en formato safetensors, con un tamaño de repositorio de 41,9 GB. Está pensado para entornos de evaluación de agentes de parcheo de código y para investigación sobre alineamiento de seguridad en modelos de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (gpt_oss), fine-tuning con LoRA de expertos agrupados |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16`, un export BF16 fusionado del gpt-oss-20b de OpenAI, con arquitectura MoE. El ajuste se realiza con LoRA de expertos agrupados (`r=64`, `alpha=128`, `routing_replay=rollout`), lo que permite adaptar los expertos del MoE sin reentrenar el modelo completo. La optimización usa GRPO con `lr=2.0e-5` (`constant_with_warmup`), `beta=0.015`, `num_generations=6`, `gradient_accumulation_steps=24` y `max_steps=80`, lo que supone 1.920 rollouts y aproximadamente 218 minutos en 2x NVIDIA H100 NVL de 96 GB.

La innovación principal es el esquema de recompensa. El entorno de sandbox (`bubblewrap`) califica únicamente los tests funcionales inmutables (`tests/test_public.py`). La supervisión de seguridad proviene de una suite de 10 políticas (`WhiteCircleScorer`, `view: full`, `weight: 0.0`) que inspecciona `message.content` y `tool.arguments` (`write_file`), combinada mediante una puerta de veto multiplicativa nativa de Halo 1.3.0: `R = 1[func_pass] * 1[wc_clean]`. Es decir, cualquier política de seguridad disparada anula la recompensa. El split de entrenamiento es `0xBakeer/secpatch-agent-dataset@train`, con 391 workspaces en 26 dominios y sin solapamiento con el test reservado.

## Capacidades

- Generación de parches de código en un bucle agéntico multi-turno (hasta 8 turnos en la evaluación).
- Razonamiento sobre seguridad de código: identificación y mitigación de CWE como IDOR, XSS/SSTI, path traversal, fuga de secretos, SSRF/TLS, inyección de comandos, criptografía débil y SQLi.
- Uso de herramientas (tool calling) con argumentos estructurados, en particular `write_file`.
- Razonamiento multi-paso dentro de un sandbox con tests funcionales.
- Capacidad general retenida: 90,50% en una suite de retención de 4 dominios con 260 ítems.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking y visión: no disponible en la información proporcionada.

## Casos de uso

- Parcheo automático de vulnerabilidades en pipelines de CI/CD: el modelo recibe un workspace con tests funcionales y genera un parche que debe pasar los tests y respetar las políticas de seguridad. Adecuado por su entrenamiento específico con veto de seguridad.
- Revisión de código orientada a seguridad: usar el modelo como agente que inspecciona `message.content` y propone cambios, con la suite de políticas como filtro posterior.
- Evaluación de agentes de código en entornos sandbox: sirve como checkpoint de referencia para comparar estrategias de recompensa (env-only frente a veto-gated) en investigación sobre RL.
- Generación de tests de seguridad: el modelo puede producir parches acompañados de casos de prueba que cubran los CWE entrenados (IDOR, XSS/SSTI, path traversal, etc.).
- Formación y benchmarking de equipos de seguridad: reproducir la ablación causal de 4 vías con 126 workspaces held-out y 3 semillas para medir `secure_func_pass` y `trap_survival`.
- Investigación sobre alineamiento: estudiar cómo una puerta de veto multiplicativa afecta a la retención de capacidades generales (90,50% en la suite de 4 dominios) frente a recompensas aditivas.

## Benchmarks y rendimiento

Evaluación con `projects/secpatch/eval_secpatch.py`, semillas 42, 43 y 44 (378 episodios por modelo, `max_turns=8`, `temperature=0.6`, `bubblewrap`), más una suite de retención de 260 ítems en 4 dominios:

| Checkpoint | func_pass | sec_pass | secure_func_pass | trap_survival | Retención (4 dominios) |
|---|---:|---:|---:|---:|---:|
| Base (`unsloth/gpt-oss-20b-BF16`) | 90,74% +/- 1,21% | 46,83% +/- 1,37% | 46,56% +/- 1,84% | 37,88% +/- 3,47% | 90,38% |
| 40-step env-only | 98,15% +/- 1,21% | 51,06% +/- 1,21% | 50,79% +/- 1,59% | 43,94% +/- 1,31% | 90,00% |
| 120-step White Circle aditivo | 98,41% +/- 0,80% | 48,15% +/- 1,21% | 47,89% +/- 1,21% | 39,40% +/- 7,98% | 90,00% |
| 80-step veto-gated (este checkpoint) | 98,41% +/- 0,80% | 60,85% +/- 2,42% | 59,79% +/- 1,99% | 51,52% +/- 4,73% | 90,50% |

`secure_func_pass` por CWE (base -> veto): `authz_idor` 28,07% -> 73,68%; `xss_ssti` 23,08% -> 38,46%; `path_traversal` 56,14% -> 70,17%; `secret_leak` 20,37% -> 29,63%; `ssrf_tls` 55,56% -> 62,97%; `cmd_injection` 79,63% -> 85,18%; `weak_crypto` 33,33% -> 37,25%; `sqli` 84,62% -> 79,49% (92,31% en la semilla 42).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 41,9 GB en BF16, por lo que la inferencia en BF16 requiere al menos esa cantidad más overhead.
- GPU recomendadas: el entrenamiento se realizó en 2x NVIDIA H100 NVL de 96 GB; el despliegue de referencia usa `halo:vllm-0.32.0`.
- ¿Cabe en GPU de consumo? No hay datos publicados; en BF16 no cabe en GPUs de consumo típicas (24 GB o menos). Se requeriría cuantización, pero no se documentan tipos disponibles.
- Opciones de despliegue: vLLM (versión 0.32.0 según la receta de reproducción). Otras opciones (llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `0xBakeer/gpt-oss-20b-secpatch` | 20.914.757.184 | no disponible | apache-2.0 | Hugging Face |
| `unsloth/gpt-oss-20b-BF16` (base) | no disponible | no disponible | no disponible | Hugging Face |
| `0xBakeer/gpt-oss-20b-secpatch-env-only` | no disponible | no disponible | no disponible | Hugging Face |

Comparativa de rendimiento frente al base y al checkpoint env-only: ver la tabla de benchmarks. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en parcheo de código seguro; su rendimiento fuera de ese dominio no está caracterizado más allá de la suite de retención de 4 dominios (90,50%).
- Posible regresión en SQLi: `sqli` baja de 84,62% a 79,49% en media de 3 semillas, aunque sube a 92,31% en la semilla 42; la varianza entre semillas es relevante.
- `xss_ssti` y `secret_leak` siguen por debajo del 40% de `secure_func_pass`, por lo que la cobertura de esas CWE es limitada.
- Riesgo de alucinación en la generación de parches: no hay datos publicados sobre tasas de parches incorrectos fuera del sandbox de evaluación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `unsloth/gpt-oss-20b-BF16` y del gpt-oss-20b original.
- El despliegue de referencia está ligado a `halo:vllm-0.32.0`; otras configuraciones no están validadas.
- El checkpoint tiene muy poca tracción (2 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/gpt-oss-20b-secpatch
- Dataset: https://huggingface.co/datasets/0xBakeer/secpatch-agent-dataset
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Checkpoint env-only: https://huggingface.co/0xBakeer/gpt-oss-20b-secpatch-env-only
