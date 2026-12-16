# LydiusAI/invariant-patch-qwen35-4b-rl-gguf

## Resumen

`LydiusAI/invariant-patch-qwen35-4b-rl-gguf` es la version cuantizada en formato GGUF del modelo `LydiusAI/invariant-patch-qwen35-4b-rl`, un agente de reparacion de codigo Python y sintesis de tests mutantes ("mutant-killing") desarrollado por LydiusAI sobre pesos base Qwen3.5 de 4B parametros. El modelo ha sido post-entrenado con RLVR (Reinforcement Learning with Verifiable Rewards) en dos etapas: un cold start SFT con Causal-Prefix Value-of-Information sobre topologias de entrenamiento y dominios sinteticos, seguido de un entrenamiento online multi-turno con Dr.GRPO. El resultado es un agente especializado en trayectorias multi-turno con uso de herramientas (tool calling) orientado a tareas de parcheo de codigo y generacion de tests que matan mutantes.

El modelo es relevante porque demuestra un pipeline reproducible de RL verificable sobre pesos abiertos Apache-2.0 en una unica GPU (NVIDIA L4 de 24 GB o A100 de 40 GB), y porque publica una comparativa causal de ablaciones (RL solo con CI publica, RL binario de 5 puertas y RL con recompensa modelada de 5 puertas) junto con un benchmark propio (`LydiusAI/invariant-patch-bench`, CC-BY-4.0). La distribucion en GGUF permite ejecutarlo en local con `llama.cpp` o `llama-server`.

Un aviso importante del autor: la cuantizacion Q4_K_M degrada gravemente el rendimiento (56,25% frente al 75,00% de BF16 en 32 episodios de validacion), por lo que recomienda desplegar Q8_0 o BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas recurrentes GatedDeltaNet (`ssm_*`) segun la model card; arquitectura base Qwen3.5 |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el quickstart `llama-server -c 16384`) |
| Tipos de cuantizacion | GGUF Q8_0 (4,27 GB) y Q4_K_M (2,61 GB); BF16 disponible en el repo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de los pesos Qwen3.5 de 4B parametros e incorpora capas recurrentes hibridas GatedDeltaNet (identificadas como `ssm_*` en la model card), lo que explica la sensibilidad a la cuantizacion observada en capas recurrentes. El post-entrenamiento se realizo en dos etapas sobre el entorno `invariant-patch-env` v1.0.0: una etapa 1 de SFT cold start con Causal-Prefix Value-of-Information, restringida a las topologias de entrenamiento T1..T6 mas cuatro dominios sinteticos clean-room y aliasing de esquemas de herramientas, con verificacion de fuga OOD nula (`ood_leakage_verified_zero: true`). El replay generalista de 6 familias se pondero por tokens BPE no enmascarados del asistente (28,02% en 4B, 27,38% en 9B, sin ejemplos truncados).

La etapa 2 aplica Dr.GRPO online multi-turno con `lora_dropout=0.0` tras fusionar el LoRA de etapa 1 (`lora_dropout=0.05`) en BF16, con paridad de log-probabilidades muestreadas entre vLLM y PyTorch (MAE de 8e-6 en 9B y 4,1e-5 en 4B), troceado de `lm_head` con gradient checkpointing de 128 tokens, KL exacta con `disable_adapter()` sin VRAM y un curriculum de back-off sobre grupos degenerados con todos los fallos. El checkpoint 4B reportado corresponde a `arm4_5gate_full` con `seed=101` y 28 pasos de etapa 2.

## Capacidades

- Generacion de texto y razonamiento orientado a reparacion de codigo Python.
- Tool calling y function calling en trayectorias multi-turno (el quickstart activa `--jinja` para plantillas de chat).
- Agentes multi-paso con bucle de observacion-accion sobre herramientas de verificacion (5-Gate Verifier).
- Sintesis de tests mutantes ("mutant-killing") y parcheo invariante de codigo.
- Cumplimiento de politicas de uso de herramientas (99,8% de policy compliance en `public_eval`).
- Capacidades generalistas de retencion: tool calling BFCL, coding Python, GSM8K e IFEval estricto segun la suite de retencion del autor de 274 tareas (datos reportados para el 9B; para 4B no se detallan por tarea).
- Modo conversacional (`conversational` en tags del Hub).
- No se reportan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Reparacion automatica de bugs en pipelines de CI: el modelo recibe el fallo de los tests, inspecciona el codigo mediante tool calling y propone un parche que pasa las puertas de verificacion; su entrenamiento con RLVR sobre recompensas verificables lo hace adecuado para este bucle cerrado.
- Sintesis de tests de regresion que matan mutantes: en lugar de generar tests genericos, el agente genera tests dirigidos a mutantes concretos, tarea para la que fue post-entrenado explicitamente.
- Agente de mantenimiento de codigo en local: al distribuirse en GGUF Q8_0 (4,27 GB), puede ejecutarse en una estacion de trabajo con GPU consumer o incluso CPU mediante llama.cpp, sin enviar codigo propietario a la nube.
- Evaluacion de modelos de codigo en entornos controlados: el benchmark `LydiusAI/invariant-patch-bench` y el 5-Gate Verifier permiten reproducir la evaluacion del modelo como referencia en estudios de RL.
- Asistente de refactorizacion invariante: el modelo puede verificar que un cambio preserva invariantes mediante las puertas de verificacion antes de aceptar el parche.
- Prototipado de agentes multi-turno con tool calling en ingles: util como base para experimentos de RL o evaluacion de trayectorias con contexto de 16K tokens.
- Generacion de parches en dominios sinteticos con esquemas de herramientas aliasados: el entrenamiento incluye aliasing de esquemas, lo que facilita adaptarlo a APIs con nombres distintos.

## Benchmarks y rendimiento

Resultados reportados por el autor para el checkpoint 4B (`seed=101`, con medias de 3 semillas entre parentesis cuando se indican):

| Benchmark | Resultado 4B RL | Referencia |
|---|---|---|
| `public_eval` | 90,00% (90,83% +- 1,44% media) | 92,50% en 4B-SFT |
| `ood_lexical` | 80,00% (75,83% +- 5,20% media) | 0,0% error Green-CI en seed=101 |
| `ood_price_shift` | 85,00% (82,50% +- 2,50% media) | 0,98% error Green-CI medio |
| `unseen_tools_nl` | 75,00% (70,83% +- 3,82% media arm4) | 75,00% +- 0,00% media arm3 |
| `ood_structural` (T7/T8) | 17,50% (17,50% +- 5,00% media; pico 22,50% seed=303) | 15,00% en 4B-SFT |
| `private_holdout` (criptografico) | 62,50% (60,83% +- 1,44% media, 6,41% error Green-CI medio) | 62,50% en 4B-SFT con 7,41% error |
| `val` 32 episodios, GGUF Q8_0 | 78,12% (+3,12 pp vs BF16) | 75,00% BF16 nativo |
| `val` 32 episodios, GGUF Q4_K_M | 56,25% (-18,75 pp) | 75,00% BF16 nativo |

Nota: los datos de la suite de retencion de 274 tareas (95,99% en 9B, BFCL 100%, Python 100%, GSM8K 97,14%, IFEval 87,84%) corresponden al checkpoint 9B y no se desglosan para el 4B en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval) para este checkpoint en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 4,27 GB en disco y requiere aproximadamente 5-6 GB de VRAM con contexto de 16K; Q4_K_M ocupa 2,61 GB pero no se recomienda por su degradacion de rendimiento.
- GPU recomendadas: el autor valida el pipeline en NVIDIA L4 de 24 GB y A100 de 40 GB para el entrenamiento; para inferencia, cualquier GPU con 8 GB o mas de VRAM es suficiente en Q8_0.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070); en Q4_K_M cabria en 4 GB pero con perdida severa de calidad.
- Opciones de despliegue: `llama.cpp` y `llama-server` (comando del autor: `llama-server -hf LydiusAI/invariant-patch-qwen35-4b-rl-gguf:Q8_0 -c 16384 --temp 0.0 --jinja`); tambien compatible con Ollama y otros runners GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `LydiusAI/invariant-patch-qwen35-4b-rl-gguf` | ~4,2B | 16.384 | Apache-2.0 | GGUF | Especializado en code repair y mutant killing con RLVR |
| `LydiusAI/invariant-patch-qwen35-9b-rl-gguf` | ~9B | no disponible | Apache-2.0 | GGUF | Version mayor del mismo pipeline; 87,50% en `public_eval` y 95,99% en retencion de 274 tareas |
| `LydiusAI/invariant-patch-qwen35-4b-rl` | ~4,2B | no disponible | Apache-2.0 | safetensors (BF16) | Checkpoint base sin cuantizar; 75,00% en `val` frente al 78,12% de Q8_0 |
| Qwen3.5-4B base | ~4B | no disponible | Apache-2.0 (segun pesos base) | safetensors | Punto de partida sin post-entrenamiento RLVR para esta tarea |

No se dispone de comparativas con modelos de proposito general de tamano similar (por ejemplo, otros modelos de 4B orientados a codigo) en la informacion proporcionada.

## Limitaciones y advertencias

- Sensibilidad extrema a la cuantizacion: Q4_K_M pierde 18,75 puntos porcentuales frente a BF16 en `val`; desplegar solo Q8_0 o BF16.
- El modelo esta especializado en tareas de reparacion de codigo y sintesis de tests; su rendimiento en tareas generales fuera de ese dominio no esta documentado para el 4B.
- Solo soporta ingles (`en`), lo que limita su uso en entornos en castellano.
- Riesgo de alucinacion en generacion de parches y tests: el entrenamiento con recompensas verificables reduce pero no elimina la posibilidad de parches incorrectos; se recomienda mantener las puertas de verificacion en produccion.
- El rendimiento en dominios fuera de la distribucion de entrenamiento es bajo: 17,50% en `ood_structural` (T7/T8) y 62,50% en `private_holdout`.
- La model card no detalla sesgos conocidos ni evaluaciones de seguridad; no hay datos sobre comportamiento en contextos adversarios.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre idoneidad en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/LydiusAI/invariant-patch-qwen35-4b-rl-gguf
- Modelo base BF16: https://huggingface.co/LydiusAI/invariant-patch-qwen35-4b-rl
- Checkpoint 9B BF16: https://huggingface.co/LydiusAI/invariant-patch-qwen35-9b-rl
- Checkpoint 9B GGUF: https://huggingface.co/LydiusAI/invariant-patch-qwen35-9b-rl-gguf
- Dataset de benchmark: https://huggingface.co/datasets/LydiusAI/invariant-patch-bench
- Codigo y 5-Gate Verifier: https://github.com/LydiusAI/rl-foundry/tree/main/products/invariant-patch-env
- Paper interactivo y leaderboard: https://lydius.ai/research/invariant-patch-rl.html
