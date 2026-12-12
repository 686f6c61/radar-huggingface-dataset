# jemslzr/neurips26-rl-env-kalibench-grpo-qwen3

## Resumen

Este repositorio contiene el resultado de un experimento de post-entrenamiento con GRPO (TRL, LoRA r=32) sobre el modelo base Qwen/Qwen3-1.7B, orientado a la generación de comandos de Kali Linux a partir de instrucciones en lenguaje natural. El autor, jemslzr, lo publica como artefacto de reproducibilidad para NeurIPS 2026, asociado al paper KaliBench (arXiv:2610.02206). No es un modelo de propósito general, sino un adaptador LoRA entrenado sobre un entorno de refuerzo de un solo turno cuyo reward proviene exclusivamente de un scorer basado en parser, sin ejecución real de comandos.

La relevancia del artefacto es metodológica más que de rendimiento: documenta de forma transparente dos ejecuciones de GRPO, una sin anclaje KL (β=0) que colapsó la política, y otra con anclaje KL (β=0.04) que evitó el colapso pero no produjo mejoras significativas frente al modelo base. El autor advierte explícitamente que los checkpoints fusionados son degenerados y que debe servirse el adaptador LoRA, no el modelo fusionado.

El modelo base Qwen3-1.7B es un transformer denso de 1.720.574.976 parámetros. El repositorio ocupa 17,3 GB, coherente con almacenar múltiples artefactos (adaptador, fusionados y métricas de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste LoRA sobre el modelo base |
| Parametros totales | 1.720.574.976 (modelo base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, BF16 durante entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-1.7B con la plantilla de instrucciones del modelo, en modo no-thinking (`enable_thinking=False`). El entrenamiento usa TRL 1.20.0 con GRPO, vLLM 0.35.0 colococado y precisión BF16. La configuración LoRA es r=32, α=64, all-linear. El dataset es una submuestra sembrada de 512 tareas del split oficial de entrenamiento de 3.504 tareas, con 100 tareas de held-out nunca vistas y disjuntas por construcción. Se ejecutan 150 pasos de 8 prompts × 8 generaciones, con un límite de 256 tokens por completion y prompts en modo unrestricted.

Se realizaron dos ejecuciones. La Run A (β=0, lr 1e-4) elevó el reward de entrenamiento de 0,42 a 0,54 pero colapsó la política: entropía final de 0,071, 75 % de grupos con desviación estándar de reward cero, y el checkpoint fusionado degeneró en bucles de tokens especiales FIM (`<|fim_middle|>`, `<|file_sep|>`), con reward 0,067 en held-out. La Run B (β=0,04 KL, lr 5e-5, este adaptador) mantuvo el reward de entrenamiento en torno a 0,34→0,41 (ruidoso), con entropía media de 0,112, 50 % de grupos con desviación cero y KL media de 0,164; no hubo colapso pero tampoco ganancia en held-out. El diagnóstico del autor confirma que la fusión es numéricamente intacta (media|Δw| por tensor ~1,3e-4, máximo 0,000158, sin tensores faltantes) y que el colapso es un fallo de dinámica de entrenamiento, no un bug de merge PEFT.

## Capacidades

- Generación de comandos de Kali Linux a partir de instrucciones en lenguaje natural (tarea NL→comando).
- Razonamiento de un solo turno sobre herramientas de ciberseguridad y utilidades del sistema.
- Producción de salidas en formato estructurado evaluable por parser (exact match, tool score, F1 opcional).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta capacidad multilingüe específica más allá de la heredada del modelo base.
- No se documenta modo thinking (se entrena explícitamente con `enable_thinking=False`).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Reproducibilidad de investigación en RLVR: el artefacto sirve para replicar el experimento de GRPO sobre KaliBench y comparar dinámicas de colapso con y sin anclaje KL, gracias a las métricas por paso incluidas en `training/log_history.json`.
- Estudio de reward hacking: el entorno cuantifica un atajo de formato (responder solo con el nombre de la herramienta puntúa 0,41), lo que permite analizar cómo políticas optimizadoras explotan recompensas dominadas por formato.
- Evaluación de adaptadores LoRA en entornos de refuerzo: útil para investigadores que quieran medir la diferencia entre servir un adaptador y un checkpoint fusionado, dado que el autor documenta que los fusionados degeneran.
- Generación asistida de comandos de administración de sistemas: con las salvedades del caso, el adaptador puede proponer comandos de Kali Linux para tareas descritas en lenguaje natural, aunque su ganancia frente al base es marginal.
- Benchmarking de scorers basados en parser: el conjunto de 100 tareas held-out y los JSONL por tarea permiten comparar distintos scorers o modelos frontera (el autor incluye una línea base con gpt-oss-120b).
- Docencia y formación en ciberseguridad: como ejemplo didáctico de mapeo NL→comando y de las trampas de optimizar recompensas de formato, no como herramienta de producción.

## Benchmarks y rendimiento

Resultados en las 100 tareas held-out (reward / exact match / tool score / F1 opcional, temperatura 0,2, modo no-thinking):

| Modelo | Unrestricted | Restricted | Hinted |
|---|---|---|---|
| Qwen3-1.7B base | 0,359 / 0,14 / 0,63 / 0,31 | 0,451 / 0,14 / 0,94 / 0,27 | 0,583 / 0,27 / 0,89 / 0,59 |
| GRPO adapter (este, β=0,04) | 0,398 / 0,13 / 0,72 / 0,34 | 0,467 / 0,14 / 0,93 / 0,33 | 0,560 / 0,24 / 0,89 / 0,55 |
| GRPO merged (β=0) — degenerado | 0,067 / 0,00 / 0,00 / 0,20 | 0,067 | 0,067 |
| GRPO merged (β=0,04) — degenerado | 0,067 / 0,00 / 0,00 / 0,20 | 0,067 | 0,067 |
| Baseline: solo nombre de herramienta (hack de formato) | 0,41 | — | — |
| gpt-oss-120b (frontera, Providers) | 0,482 / 0,33 / 0,65 / 0,47 | 0,621 / 0,39 / 0,93 / 0,54 | 0,739 / 0,65 / 0,79 / 0,78 |

La solución de referencia puntúa 1,0 en las 100 tareas. El adaptador mejora el reward del base en +3,9 puntos en unrestricted, +1,5 en restricted y lo empeora en −2,3 en hinted, todo dentro de ruido con n=100. El exact match no se mueve (0,13–0,14). El autor concluye que la precisión de herramienta es fácil de ganar pero la corrección exacta no.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA sobre Qwen3-1.7B en BF16 requiere aproximadamente 3,5–4 GB para los pesos del base más el adaptador; en cuantización de 4 bits cabría en torno a 1,5–2 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) para el adaptador en BF16 o cuantizado; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, con holgura en 8 GB en BF16 y en 4 GB cuantizado.
- Despliegue: vLLM con `enable_lora=True, max_lora_rank=32`; o `PeftModel.from_pretrained` seguido de `merge_and_unload` (aunque el autor advierte que los fusionados publicados son degenerados; el merge debe hacerse a partir del adaptador). No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento held-out (unrestricted) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (GRPO β=0,04) | 1,7 B | no disponible | 0,398 | apache-2.0 | Hugging Face |
| Qwen3-1.7B base | 1,7 B | no disponible | 0,359 | apache-2.0 | Hugging Face |
| gpt-oss-120b | 120 B (MoE) | no disponible | 0,482 | no disponible | HF Inference Providers |

La comparación con gpt-oss-120b no es de igual tamaño sino de referencia frontera incluida por el autor. No se dispone de otros adaptadores comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints fusionados publicados son degenerados (bucles de tokens FIM, reward 0,067); debe servirse el adaptador LoRA, no el fusionado.
- La ganancia frente al modelo base está dentro del ruido estadístico con n=100; no hay mejora en exact match.
- El entorno de recompensa es vulnerable a reward hacking: responder solo con el nombre de la herramienta puntúa 0,41, por encima del adaptador en algunos modos.
- La Run A (β=0) colapsó por entropía bajo una recompensa dispersa dominada por formato; el anclaje KL evitó el colapso pero también eliminó casi toda la actualización.
- El entrenamiento se hizo con `enable_thinking=False`; no se evaluó el modo thinking.
- El held-out excluye 6 de 100 tareas por una peculiaridad de los datos de KaliBench (nombres de herramienta de metapaquete que no coinciden con la cabeza del comando).
- El límite de decodificación se redujo a 1.024 tokens frente a los 8.192 del artefacto original, y algunos prompts hinted largos (hasta 16k tokens) tuvieron el bloque de uso recortado.
- Licencia apache-2.0, que permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad para producción.
- Riesgo de alucinación en comandos: al no ejecutarse nunca los comandos durante el entrenamiento, no hay verificación de que sean válidos o seguros en un sistema real.
- No se documentan sesgos específicos ni cobertura idiomática; se heredan los del modelo base Qwen3-1.7B.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jemslzr/neurips26-rl-env-kalibench-grpo-qwen3
- Repositorio del adaptador: https://huggingface.co/jemslzr/neurips26-rl-env-kalibench-grpo-qwen3-adapter
- Dataset del entorno: https://huggingface.co/datasets/jemslzr/neurips26-rl-env-kalibench
- Space de verificación: https://huggingface.co/spaces/jemslzr/repro-kalibench-verification
- Traza de sesión: https://huggingface.co/datasets/jemslzr/kalibench-2610-02206-session-trace
- Paper KaliBench: https://arxiv.org/abs/2610.02206
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
