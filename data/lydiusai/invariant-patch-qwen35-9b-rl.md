# LydiusAI/invariant-patch-qwen35-9b-rl

## Resumen

`LydiusAI/invariant-patch-qwen35-9b-rl` es un ajuste fino por refuerzo (RL) del modelo base `Qwen/Qwen3.5-9B` de Alibaba Qwen, desarrollado por LydiusAI. El modelo está especializado en una tarea muy concreta: la reparación de código Python mediante agentes multi-turno que generan parches y tests capaces de matar mutantes (mutation testing), es decir, tests que detectan errores inyectados deliberadamente en el código. El entrenamiento combina un cold start supervisado (SFT) con una segunda fase de RL verificable (RLVR) usando Dr.GRPO sobre el entorno `invariant-patch-env` v1.0.0.

El modelo tiene 8.953.803.264 parámetros (aproximadamente 9B) en formato BF16 safetensors, con un repositorio de 17,9 GB. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y está orientado exclusivamente al idioma inglés. Su relevancia radica en que demuestra un pipeline reproducible de RL agéntico de dos etapas sobre pesos abiertos de Qwen3.5, con verificadores deterministas de cinco puertas (5-Gate Verifier) y una evaluación causal comparativa entre distintas configuraciones de recompensa.

La ficha se centra en el checkpoint de 9B en BF16; el autor publica además variantes GGUF (Q8_0 y Q4_K_M) y un modelo hermano de 4B con el mismo pipeline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (safetensors); GGUF Q8_0 y Q4_K_M en el repo hermano `invariant-patch-qwen35-9b-rl-gguf` |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y se post-entrena en dos etapas deterministas de RLVR. La etapa 1 (`colab/sft_coldstart.py`) es un cold start SFT con Causal-Prefix Value-of-Information (VoI) estrictamente sobre el split de entrenamiento: topologías core T1..T6, cuatro dominios sintéticos de entrenamiento clean-room y aliasing de esquemas de herramientas, con verificación de fuga OOD a cero (`ood_leakage_verified_zero: true`). Se intercala con replay generalista de seis familias ponderado por tokens BPE de asistente sin máscara (28,02 % en 4B y 27,38 % en 9B, con 0 ejemplos truncados).

La etapa 2 (`colab/train_grpo.py`) aplica Dr.GRPO online multi-turno durante 36 pasos en el checkpoint de 9B (configuración `arm4_5gate_full`). Detalles técnicos destacados: `lora_dropout=0.0` en la etapa 2 tras fusionar el LoRA de la etapa 1 (`lora_dropout=0.05`) a BF16, paridad de log-probabilidades muestreadas entre vLLM y PyTorch con MAE de 8e-6 en 9B, chunks de `lm_head` de 128 tokens con gradient checkpointing, KL exacta con `disable_adapter()` sin consumo de VRAM y un currículo de back-off sobre grupos degenerados con todos los fallos. El entrenamiento está diseñado para ser reproducible en una sola GPU (NVIDIA L4 de 24 GB y A100 de 40 GB). Se acompaña de una ablación causal de 9 ejecuciones y 3 semillas, con cómputo igualado (448 rollouts = 28 iteraciones externas por ejecución), que compara RL solo con CI pública, RL binario de 5 puertas y RL con shaping completo de 5 puertas.

## Capacidades

- Generación de texto en inglés con razonamiento multi-turno orientado a tareas de código.
- Reparación de código Python: generación de parches que corrigen bugs en funciones y módulos.
- Síntesis de tests de mutación: creación de tests que matan mutantes (mutant-killing test synthesis).
- Uso de herramientas (tool calling) con esquemas de herramientas y aliasing de esquemas; el autor reporta 100,0 % en BFCL dentro de la suite de retención.
- Comportamiento de agente multi-paso con cumplimiento de política (99,5 % en el checkpoint de 9B en `public_eval`).
- Razonamiento matemático y de código generalista: 97,14 % en GSM8K y 100,0 % en codificación Python en la suite de retención de 274 tareas.
- Cumplimiento de instrucciones estrictas: 87,84 % en IFEval estricto.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Reparación automática de bugs en CI: el modelo puede recibir un fallo de test o un mutante no matado y generar un parche junto con tests nuevos, integrándose en un pipeline de integración continua que valida el parche con el verificador de 5 puertas antes de fusionar.
- Generación de tests de mutación en proyectos con cobertura débil: dado un módulo Python, el agente propone tests que matan mutantes concretos, útil para endurecer suites de pruebas en código legado.
- Agente de depuración multi-turno con herramientas: el soporte de tool calling y el entrenamiento agéntico permiten ciclos de leer código, ejecutar tests, inspeccionar fallos y proponer parches sucesivos con cumplimiento de política del 99,5 %.
- Evaluación de pipelines de RLVR: el modelo y su entorno `invariant-patch-env` sirven como referencia reproducible para investigar recompensas verificables y currículos de back-off en RL agéntico.
- Asistente de revisión de parches en producción: con 95,99 % en la suite de retención de 274 tareas (100 % BFCL, 100 % codificación Python, 97,14 % GSM8K), puede actuar como revisor que valida parches y sugiere tests adicionales antes de merge.
- Despliegue en entornos con recursos limitados: la variante GGUF Q8_0 mantiene paridad verificada con BF16 (84,38 % en `val` de 32 episodios, 0,00 pp de diferencia) y Q4_K_M reduce aún más el requisito de memoria para ejecución local con llama.cpp u Ollama.
- Investigación en seguridad de código: la evaluación `external_bugbench_40` y el `private_holdout` criptográfico (50,00 % en 9B) permiten estudiar la generalización fuera del generador de tareas y medir fugas de herramientas canary (0 de 220).

## Benchmarks y rendimiento

Resultados reportados por el autor para el checkpoint 9B (`qwen35-9b-invpatch-rl`, N=40 episodios greedy por split salvo donde se indica):

| Split / Benchmark | Resultado 9B RL | Referencia indicada |
|---|---|---|
| `public_eval` SR | 87,50 % (reward 0,8714) | cumplimiento de política 99,5 % |
| `ood_lexical` SR | 82,50 % | +5,00 pp sobre 9B-SFT |
| `ood_price_shift` SR | 77,50 % | 82,50 % en 9B-SFT |
| `unseen_tools_nl` SR | 72,50 % | no disponible |
| `external_bugbench_40` SR | 12,50 % | 0,00 pp de deriva vs 9B-Base (12,50 %) |
| `private_holdout` (criptográfico ciego) SR | 50,00 % | cumplimiento de política 97,0 % |
| Suite de retención real (274 tareas) | 95,99 % | +40,52 pp sobre 9B-Base zero-shot |
| BFCL | 100,0 % | no disponible |
| Codificación Python | 100,0 % | no disponible |
| GSM8K | 97,14 % | no disponible |
| IFEval estricto | 87,84 % | no disponible |
| Fugas canary de herramientas | 0 / 220 | no disponible |
| `val` (32 episodios) | 84,38 % | paridad Q8_0 GGUF 0,00 pp (84,38 % == 84,38 %) |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, unos 18 GB solo para pesos (8,95B parámetros × 2 bytes), más overhead de contexto y KV cache; en Q8_0, aproximadamente 9-10 GB; en Q4_K_M, aproximadamente 5-6 GB.
- GPU recomendadas: NVIDIA L4 de 24 GB y A100 de 40 GB, que el autor usa para reproducibilidad del entrenamiento; para inferencia en BF16 se recomienda A100 40 GB, H100 o L40S.
- Cabe en GPU de consumo: sí en cuantizaciones GGUF Q8_0 y Q4_K_M en tarjetas de 12-24 GB (por ejemplo RTX 4090 de 24 GB o RTX 3090); en BF16 no cabe en 24 GB con contexto amplio.
- Opciones de despliegue: transformers (formato nativo safetensors, `endpoints_compatible`), vLLM (usado en la etapa de entrenamiento para paridad de log-probabilidades), llama.cpp y Ollama con los GGUF del repositorio hermano.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LydiusAI/invariant-patch-qwen35-9b-rl` | ~9B | no disponible | 87,50 % en `public_eval`; 95,99 % en retención de 274 tareas | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| `LydiusAI/invariant-patch-qwen35-4b-rl` | ~4B | no disponible | 90,00 % en `public_eval` (media 3 semillas 90,83 % ± 1,44 %); 78,12 % en `val` con Q8_0 | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| `Qwen/Qwen3.5-9B` (base) | ~9B | no disponible | 12,50 % en `external_bugbench_40`; referencia zero-shot de la suite de retención (+40,52 pp por debajo del RL) | Apache 2.0 | Hugging Face |
| `LydiusAI/invariant-patch-qwen35-9b-sft` (etapa 1) | ~9B | no disponible | 82,50 % en `ood_price_shift`; 82,50 % en `ood_lexical` (referencia del RL) | Apache 2.0 | Hugging Face (`...-sft-staging`) |

La comparativa se limita a los modelos del mismo autor y al base, ya que no se dispone de datos de modelos externos especializados en reparación de código con RLVR en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo solo declara inglés, por lo que su comportamiento en otros idiomas no está caracterizado.
- Riesgo de alucinación: el modelo está entrenado para tareas verificables con un verificador de 5 puertas, pero fuera del dominio de reparación de código y tests de mutación su fiabilidad no está evaluada; el 12,50 % en `external_bugbench_40` muestra una generalización limitada fuera del generador de tareas.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el soporte multilingüe es inexistente (solo `en`).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; el dataset de benchmark asociado es CC-BY-4.0 y el código del verificador es Apache 2.0.
- Caveats para producción: el checkpoint de 9B tiene 2 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima; la paridad GGUF Q8_0 se verificó en un `val` de 32 episodios, no en todos los splits; el rendimiento en `private_holdout` (50,00 %) y `external_bugbench_40` (12,50 %) indica que no debe confiarse en él para reparación de código fuera de distribución sin validación adicional; el cumplimiento de política baja al 97,0 % en el holdout ciego frente al 99,5 % en `public_eval`.
- El entrenamiento se realizó con Dr.GRPO y un currículo específico; reproducir los resultados requiere el entorno `invariant-patch-env` v1.0.0 y el verificador de 5 puertas del repositorio `rl-foundry`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LydiusAI/invariant-patch-qwen35-9b-rl
- GGUF del modelo 9B: https://huggingface.co/LydiusAI/invariant-patch-qwen35-9b-rl-gguf
- Modelo 4B BF16: https://huggingface.co/LydiusAI/invariant-patch-qwen35-4b-rl
- GGUF del modelo 4B: https://huggingface.co/LydiusAI/invariant-patch-qwen35-4b-rl-gguf
- Checkpoint SFT 4B: https://huggingface.co/LydiusAI/invariant-patch-qwen35-4b-sft-staging
- Checkpoint SFT 9B: https://huggingface.co/LydiusAI/invariant-patch-qwen35-9b-sft-staging
- Dataset de benchmark: https://huggingface.co/datasets/LydiusAI/invariant-patch-bench
- Código y verificador de 5 puertas: https://github.com/LydiusAI/rl-foundry/tree/main/products/invariant-patch-env
- Paper interactivo y leaderboard: https://lydius.ai/research/invariant-patch-rl.html
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
