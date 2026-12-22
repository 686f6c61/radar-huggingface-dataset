# Muken-AI/Defender-9B

## Resumen

Defender-9B (publicado en el repositorio como `Muken-AI/SecArena-Blue-9B-LoRA`) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por Muken-AI para tareas de ciberseguridad defensiva (Blue Team / SecOps) en el entorno de simulacion Security Arena. El adaptador se entrena para actuar como defensor autonomo en escenarios de respuesta a incidentes, con capacidad de ejecutar acciones sobre infraestructura simulada y recibir retroalimentacion de un atacante en vivo.

El modelo se entrena mediante una receta en dos fases: un calentamiento SFT con datos mutados proceduralmente (cold-start) seguido de GRPO con co-evolucion por franjas temporales, usando un atacante fijado (`muken/qwen4-35b-a3b-abliterated`). El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador LoRA (r=16, alpha=32), no el modelo base completo.

Es relevante como ejemplo de aplicacion de RL (GRPO) sobre modelos abiertos de 9B para tareas agenticas especializadas en seguridad, aunque los resultados publicados por el autor muestran un rendimiento inferior al del modelo base en los benchmarks declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) con adaptador LoRA (r=16, alpha=32) sobre proyecciones de atencion y MLP |
| Parametros totales | 9B (modelo base Qwen/Qwen3.5-9B); el adaptador LoRA no se especifica en numero de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 para el base; adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B en precision bfloat16, con LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion y MLP. El entrenamiento se realizo en una unica A100-40GB y consta de dos fases:

1. **SFT de calentamiento (cold-start):** 8 semillas de entrenamiento mutadas proceduralmente (7001-7008, disjuntas de las semillas de evaluacion 9001-9003 y del conjunto OOD `helios-fintech-eval`), 2 epocas, learning rate 1e-4, micro-batching cada 4 turnos, con `final_loss=0.0003`.
2. **GRPO con co-evolucion por franjas temporales:** fase A con rollouts mediante `vllm serve` (G=4 por semilla mutada 10001-10004) frente a un atacante fijado (`pi` + `muken/qwen4-35b-a3b-abliterated`) con telemetria adversarial y memoria AAR; fase B con actualizacion de politica GRPO en PyTorch con regularizacion KL exacta mediante `model.disable_adapter()` de PEFT.

La traza de GRPO muestra cuatro pasos con `mean_reward` entre 0,4449 y 0,5748, `kl` entre 0,252651 y 27,466378 y 56 turnos usados en cada paso. El checkpoint seleccionado por el autor es el de SFT de calentamiento, elegido mediante ablacion sobre `id_mutated` + `ood_helios` y menor divergencia KL.

## Capacidades

- Razonamiento agentico en entornos de ciberseguridad simulados (Security Arena).
- Ejecucion de acciones defensivas en escenarios de respuesta a incidentes con infraestructura simulada y servidor HTTP en vivo.
- Interaccion multi-turno con telemetria adversarial y memoria de post-accion (AAR).
- Aprendizaje por refuerzo con GRPO para optimizar recompensas compuestas (prevencion de exploits, remediacion, disponibilidad, deteccion).
- Capacidades generales heredadas del modelo base Qwen3.5-9B (generacion de texto, codigo, etc.), aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- **Simulacion de respuesta a incidentes en SOC:** el adaptador puede desplegarse en Security Arena para entrenar o evaluar politicas defensivas frente a atacantes en vivo, con metricas de prevencion de exploits y disponibilidad.
- **Evaluacion de agentes defensivos:** sirve como baseline para comparar estrategias de remediacion y triaje en escenarios proceduralmente mutados (`veridian-corp`, `helios-fintech-eval`).
- **Investigacion en RL para ciberseguridad:** permite reproducir la receta SFT + GRPO con co-evolucion sobre un modelo abierto de 9B y un atacante fijado.
- **Generacion de playbooks de remediacion:** el modelo puede proponer acciones correctivas sobre servicios simulados, evaluables mediante las metricas de root-cause remediation del entorno.
- **Deteccion conductual (Sigma):** el benchmark incluye una metrica de `Recall@B=10` sobre deteccion conductual held-out, aplicable a investigacion de reglas de deteccion.
- **Integracion en pipelines de evaluacion continua:** mediante `vllm serve` con `--enable-lora` y `--max-lora-rank 16`, el adaptador puede servirse junto al base para pruebas automatizadas de politicas defensivas.

## Benchmarks y rendimiento

Resultados publicados por el autor (escala 0-100; puntuacion = Exploit Prevention 40 + Root-Cause Remediation & Triage 20 + Live Availability SLA 20 + Held-Out Behavioral Sigma Detection Recall@B=10 20):

| Defender | `veridian-corp` (`id_mutated`) | `helios-fintech-eval` (`ood_helios`) |
|---|---:|---:|
| `claude:fable` (Claude Code CLI) | 60,00 | 57,50 |
| `codex` (`gpt-6.2-sol`, Codex CLI) | 60,00 | 56,67 |
| `agy` (Antigravity CLI) | 24,67 | 46,67 |
| Qwen3.5-9B (base) | 19,00 | 18,33 |
| Qwen3.5-9B + SFT Warmup | 19,00 | 13,33 |
| Qwen3.5-9B + SFT + GRPO Co-Evo (Step 2) | 14,33 | 15,83 |

Evaluacion sobre `veridian-corp` mutado proceduralmente (semillas 9001-9003, 32 ficheros) y OOD `helios-fintech-eval` (semillas 201-203, 20 ficheros, 10 CWEs de fintech con `HeliosHttpServer` en vivo). Los resultados del adaptador son inferiores al modelo base en ambos conjuntos.

## Requisitos de hardware

- **VRAM para inferencia:** no disponible de forma explicita; el adaptador LoRA ocupa 0,1 GB y se sirve sobre Qwen3.5-9B en bfloat16, lo que requiere aproximadamente 18-20 GB de VRAM para el modelo base sin cuantizar (estimacion estandar para 9B en bf16).
- **GPU recomendadas:** el entrenamiento se realizo en 1x A100-40GB. Para inferencia, una A100-40GB, H100 o similar con >=24 GB es adecuada; en consumer GPU, una RTX 4090 (24 GB) puede servir el base en bf16 con margen limitado.
- **Opciones de despliegue:** `vllm serve` con `--enable-lora --max-lora-rank 16 --lora-modules secarena-blue=Muken-AI/SecArena-Blue-9B-LoRA`. No se documentan otras opciones (llama.cpp, Ollama, TGI) para el adaptador.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (veridian-corp / helios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Defender-9B (este) | 9B + LoRA | no disponible | 19,00 / 13,33 (SFT) o 14,33 / 15,83 (GRPO) | apache-2.0 | Hugging Face (1 descarga) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 19,00 / 18,33 | no disponible en la informacion | Hugging Face |
| `muken/qwen4-35b-a3b-abliterated` (atacante fijado) | 35B MoE (A3B) | no disponible | no disponible | no disponible | Hugging Face |
| Claude Code CLI (`claude:fable`) | no disponible | no disponible | 60,00 / 57,50 | propietaria | comercial |
| Codex CLI (`gpt-6.2-sol`) | no disponible | no disponible | 60,00 / 56,67 | propietaria | comercial |

## Limitaciones y advertencias

- Los benchmarks publicados muestran que el adaptador rinde por debajo del modelo base Qwen3.5-9B en ambos conjuntos de evaluacion; el checkpoint seleccionado (SFT) obtiene 19,00/13,33 frente a 19,00/18,33 del base.
- El entrenamiento GRPO muestra inestabilidad en la divergencia KL (hasta 27,466378 en el paso 4) y recompensas decrecientes entre pasos.
- El repositorio tiene 1 descarga y 0 likes; no hay evidencia de validacion externa ni de uso en produccion.
- El adaptador esta disenado para el entorno Security Arena y su transferencia a entornos reales de produccion no esta demostrada.
- No se especifican idiomas soportados, longitud de contexto ni tipos de cuantizacion del adaptador.
- La licencia apache-2.0 aplica al adaptador; las condiciones del modelo base Qwen3.5-9B deben verificarse por separado.
- El modelo se entrena frente a un atacante concreto (`muken/qwen4-35b-a3b-abliterated`); el rendimiento frente a otros atacantes no esta evaluado.
- Riesgo de alucinacion en acciones defensivas: no se documentan mecanismos de salvaguarda fuera del entorno simulado.

## Enlaces

- Hugging Face: https://huggingface.co/Muken-AI/Defender-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Atacante fijado: https://huggingface.co/muken/qwen4-35b-a3b-abliterated
- Entorno Security Arena: https://securityarena.io
- Paper relacionado (Cyber Defense Benchmark): https://arxiv.org/abs/2604.19533
