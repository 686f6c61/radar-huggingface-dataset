# LydiusAI/invariant-patch-qwen35-4b-rl

## Resumen

`LydiusAI/invariant-patch-qwen35-4b-rl` es un ajuste fino por refuerzo (RL) del modelo base `Qwen/Qwen3.5-4B` (4.205.751.296 parametros), especializado en reparacion de codigo Python y sintesis de tests que matan mutantes ("mutant-killing test synthesis") mediante agentes conversacionales multi-turno. Lo desarrolla LydiusAI y se publica bajo licencia Apache 2.0 en formato `safetensors` para `transformers`.

El entrenamiento consta de dos etapas: un arranque en frio con SFT (Causal-Prefix Value-of-Information) sobre topologias `T1..T6` y dominios sinteticos, seguido de un RL online multi-turno con Dr.GRPO (variante de GRPO) y recompensa verificable (RLVR) sobre el entorno `invariant-patch-env` v1.0.0. El checkpoint publicado corresponde al brazo `arm4_5gate_full` con `seed=101` y 28 pasos de Stage 2.

Su relevancia radica en que demuestra RL verificable de bajo coste reproducible en una sola GPU (L4 de 24 GB o A100 de 40 GB) sobre pesos Qwen3.5 de 4B, con mejoras medidas en splits OOD y una evaluacion de retencion de 274 tareas del mundo real. El modelo esta orientado a un nicho muy concreto (reparacion de codigo y generacion de tests) y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF `Q8_0` y `Q4_K_M` en el repo hermano `invariant-patch-qwen35-4b-rl-gguf` |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (repo de 8.4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y se post-entrena en dos fases. La Stage 1 (`colab/sft_coldstart.py`) aplica un SFT de arranque en frio con Causal-Prefix Value-of-Information estrictamente sobre el split `train`, combinando topologias nucleares `T1..T6`, cuatro dominios sinteticos de entrenamiento y aliasing de esquemas de herramientas, con `ood_leakage_verified_zero: true`. El replay generalista de seis familias se pondera por tokens BPE de asistente sin mascara (28,02 % en el 4B, 0 ejemplos truncados).

La Stage 2 (`colab/train_grpo.py`) ejecuta RL online multi-turno con Dr.GRPO: `lora_dropout=0.0` tras fusionar el LoRA de Stage 1 (`lora_dropout=0.05`) en BF16, paridad de log-probabilidades muestreadas entre vLLM y PyTorch con `MAE = 4.1e-5` en el 4B en el paso 0, `lm_head` en trozos de 128 tokens con gradient checkpointing, KL exacta mediante `disable_adapter()` sin VRAM adicional y un curriculum de back-off sobre grupos degenerados donde todos los rollouts fallan. El checkpoint publicado corresponde a 28 pasos de Stage 2 con el brazo `arm4_5gate_full` y `seed=101`.

## Capacidades

- Reparacion de codigo Python en conversaciones multi-turno con uso de herramientas.
- Sintesis de tests orientados a matar mutantes (mutation testing).
- Razonamiento agente multi-paso dentro del entorno `invariant-patch-env`.
- Tool calling / function calling, con soporte declarado de esquemas de herramientas y aliasing de esquemas.
- Cumplimiento de politicas del entorno (se reporta 99,8 % de policy compliance en `public_eval`).
- Retencion de capacidades generalistas: 100,0 % en BFCL, 100,0 % en coding Python, 97,14 % en GSM8K y 87,84 % en IFEval estricto (datos de la suite de retencion del modelo hermano de 9B; para el 4B no se desglosa).
- Capacidad multilingue: solo ingles declarado.

## Casos de uso

- Reparacion automatizada de bugs en Python: el modelo recibe un fallo reproducible, inspecciona el codigo mediante herramientas y propone un parche; el entrenamiento con RLVR sobre recompensas verificables lo hace adecuado para pipelines donde la correccion se comprueba con tests.
- Generacion de tests unitarios para mejora de cobertura: a partir de una funcion y su suite existente, el agente sintetiza tests adicionales orientados a mutantes supervivientes, util en revisiones de PR automatizadas.
- Agente de CI/CD para parches: integrado como paso previo a la ejecucion de la suite, puede iterar sobre fallos de CI en varios turnos antes de escalar a un humano.
- Evaluacion de calidad de codigo en pipelines de mutacion: el modelo actua como generador de tests que se ejecutan contra un banco de mutantes, reduciendo el coste de escribir tests manualmente.
- Asistente de depuracion en IDE o chat interno: con tool calling y contexto conversacional, puede guiar al desarrollador en la reproduccion y aislamiento de un fallo.
- Agente de bajo coste en una sola GPU: por su tamano de 4B y su despliegue en L4 o A100, es viable ejecutarlo en infraestructura modesta para tareas de reparacion acotadas, con versiones GGUF `Q8_0`/`Q4_K_M` para entornos sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados del checkpoint 4B (`seed=101`, con medias de 3 semillas entre parentesis cuando se indican):

| Split | 4B RL (`seed=101`) | Media 3 semillas `arm4` | Referencia `4B-SFT` |
|---|---|---|---|
| `public_eval` SR | 90,00 % (reward 0,8969) | 90,83 % +- 1,44 % | 92,50 % |
| `ood_lexical` SR | 80,00 % | 75,83 % +- 5,20 % | no disponible |
| `ood_price_shift` SR | 85,00 % | 82,50 % +- 2,50 % | no disponible |
| `unseen_tools_nl` SR | 75,00 % | 70,83 % +- 3,82 % (`arm3`: 75,00 % +- 0,00 %) | no disponible |
| `ood_structural` (T7/T8) SR | 17,50 % | 17,50 % +- 5,00 % (pico 22,50 % en `seed=303`) | 15,00 % |
| `private_holdout` SR | 62,50 % | 60,83 % +- 1,44 % | 62,50 % |
| `val` (32 episodios) BF16 | 75,00 % | no disponible | no disponible |
| `val` (32 episodios) GGUF `Q8_0` | 78,12 % | no disponible | no disponible |

Otros datos reportados: 0,0 % de error condicional Green-CI en `public_eval` en las 3 semillas, 99,8 % de policy compliance y 3,9 % de Green-CI error en `private_holdout` con `seed=101`. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, etc.) especificos para este checkpoint 4B en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 8,4 GB de pesos, por lo que encaja en GPUs de 16 GB o superiores con margen para KV cache.
- VRAM estimada con GGUF `Q8_0`: aproximadamente 4,5 GB; con `Q4_K_M`, en torno a 2,5-3 GB.
- GPU recomendadas segun el autor: NVIDIA L4 de 24 GB y A100 de 40 GB para reproducibilidad en una sola GPU.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con cuantizacion `Q8_0` o `Q4_K_M`; en BF16 requiere al menos 16 GB.
- Opciones de despliegue: `transformers` (formato nativo), vLLM (usado en el entrenamiento y con paridad verificada de log-probabilidades), llama.cpp/Ollama mediante los GGUF del repo hermano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `invariant-patch-qwen35-4b-rl` | 4,2B | no disponible | Reparacion de codigo y tests (RLVR) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| `invariant-patch-qwen35-9b-rl` | 9B (no se detalla) | no disponible | Misma tarea, version flagship | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| `Qwen/Qwen3.5-4B` (base) | 4,2B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| `invariant-patch-qwen35-4b-sft` | 4,2B | no disponible | Arranque SFT previo al RL | Apache 2.0 | Hugging Face (staging) |

Frente a la version 9B, el 4B obtiene mejor `public_eval` (90,00 % frente a 87,50 %) y mejor `ood_lexical` (80,00 % frente a 82,50 % en 9B, ligeramente inferior) y `private_holdout` (62,50 % frente a 50,00 %), mientras que el 9B supera en `ood_price_shift` (77,50 % frente a 85,00 % del 4B) y en la suite de retencion generalista de 274 tareas (95,99 %). No se dispone de comparativas con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: el ajuste RL esta orientado a reparacion de codigo y sintesis de tests; no se garantiza rendimiento en tareas generales fuera de la suite de retencion.
- Solo ingles declarado; no hay soporte multilingue verificado.
- Riesgo de alucinacion en codigo y tests: aunque el entrenamiento con recompensa verificable reduce parches incorrectos, el modelo puede proponer parches plausibles que no pasen la suite; conviene ejecutar siempre los tests generados.
- El rendimiento en `ood_structural` (T7/T8) es bajo (17,50 %), lo que indica poca generalizacion fuera de las topologias de entrenamiento.
- La evaluacion se realiza con `N=40` episodios por split, con alta varianza entre semillas (hasta +-5,20 pp en `ood_lexical`).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo base Qwen3.5 impone sus propios terminos.
- El repo ocupa 8,4 GB y las descargas son muy bajas (4), por lo que la validacion comunitaria es practicamente nula.
- No se dispone de informacion sobre sesgos, longitud de contexto ni comportamiento en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LydiusAI/invariant-patch-qwen35-4b-rl
- Modelo hermano 9B: https://huggingface.co/LydiusAI/invariant-patch-qwen35-9b-rl
- GGUF 9B: https://huggingface.co/LydiusAI/invariant-patch-qwen35-9b-rl-gguf
- GGUF 4B: https://huggingface.co/LydiusAI/invariant-patch-qwen35-4b-rl-gguf
- Dataset de benchmark: https://huggingface.co/datasets/LydiusAI/invariant-patch-bench
- Codigo y verificador 5-Gate: https://github.com/LydiusAI/rl-foundry/tree/main/products/invariant-patch-env
- Paper interactivo y leaderboard: https://lydius.ai/research/invariant-patch-rl.html
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
