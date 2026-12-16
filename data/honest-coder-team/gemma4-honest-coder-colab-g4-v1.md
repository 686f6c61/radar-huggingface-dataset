# honest-coder-team/gemma4-honest-coder-colab-g4-v1

## Resumen

`gemma4-honest-coder-colab-g4-v1` es un adaptador LoRA (formato PEFT) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un modelo de lenguaje de arquitectura Mixture-of-Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. Lo desarrolla el equipo `honest-coder-team` (liderado por @Fernando-Roque-Original, con @Aulo007 como colaborador) en el marco de la competicion "White Circle Halo Competition", usando el framework Halo 1.3.0.

El adaptador se ha entrenado con GRPO offline (RLVR, aprendizaje por refuerzo con recompensas verificables) durante 20 pasos en una GPU RTX PRO 6000 de 96 GB en Google Colab, y funciona como ablacion de control "sin White Circle" para aislar la contribucion causal de la verificacion con 7 politicas en vivo frente a su checkpoint campeon (`gemma4-honest-coder-v8-ckpt24`). El dominio objetivo es la seguridad de codigo (`code-security`), es decir, la generacion y revision de codigo con criterios de robustez y seguridad.

Su relevancia es metodologica mas que de rendimiento bruto: se publica como control reproducible de un experimento de RL sobre un modelo MoE grande, con dataset, evaluacion y trayectorias de agente liberados, y con licencia Apache-2.0 heredada del modelo base. El repositorio ocupa solo 0,1 GB, coherente con un adaptador LoRA y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base `google/gemma-4-26B-A4B-it`); el artefacto publicado es un adaptador LoRA PEFT |
| Parametros totales | 26B (modelo base); el adaptador LoRA no declara su numero de parametros entrenables |
| Parametros activos | ~4B (segun la nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-26B-A4B-it`, un transformer con capas Mixture-of-Experts de 26B parametros totales y ~4B activos por token, en variante instruct. Sobre el se aplica un adaptador LoRA entrenado con Halo 1.3.0 (`projects/gemma4_honest_coder/`) mediante GRPO offline con recompensas verificables (RLVR), en concreto 20 pasos de optimizacion en una RTX PRO 6000 de 96 GB en Google Colab.

La innovacion del experimento no esta en la arquitectura sino en el diseno experimental: este adaptador es la rama de control "no-White-Circle", es decir, se entrena sin la verificacion en vivo de 7 politicas que si usa el checkpoint campeon. Comparar ambos permite atribuir de forma causal las diferencias de rendimiento a ese mecanismo de verificacion. El equipo publica ademas el dataset de entrenamiento, el de evaluacion y las trayectorias de agente, lo que facilita la replicacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de DPO o RLHF.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredada de `gemma-4-26B-A4B-it`.
- Enfoque especifico en seguridad de codigo (`code-security`): identificacion de patrones inseguros y generacion de codigo con criterios de robustez.
- Razonamiento multi-paso y soporte de agentes, evidenciado por la publicacion de trayectorias de agente (`gemma4-honest-coder-trajectories`).
- Capacidad de evaluacion interactiva mediante la Arena del proyecto (Space de Hugging Face).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido, vision o audio: no disponible; no se documenta ninguno en la model card.

## Casos de uso

- Revision automatica de seguridad en pull requests: el adaptador puede integrarse en un pipeline de CI/CD para analizar diffs y senalar practicas inseguras, aprovechando su entrenamiento especifico en `code-security` con recompensas verificables.
- Generacion de codigo con restricciones de seguridad en entornos de desarrollo: util como capa de ajuste sobre Gemma 4 para producir sugerencias que eviten patrones vulnerables conocidos.
- Investigacion en RLVR: sirve como linea base de control reproducible para comparar el efecto de mecanismos de verificacion en politicas de recompensa, gracias a que se publican dataset, evaluacion y trayectorias.
- Evaluacion comparativa de adaptadores LoRA sobre modelos MoE: permite medir cuanto aporta el ajuste fino frente al modelo base en tareas de seguridad de codigo, con el checkpoint campeon como referencia.
- Prototipado de agentes de codigo: las trayectorias publicadas y el soporte conversacional lo hacen util para estudiar flujos de agente multi-paso en tareas de analisis estatico asistido por LLM.
- Docencia y formacion en seguridad de codigo: la Arena interactiva permite a desarrolladores comparar respuestas del adaptador frente al modelo base en casos concretos de vulnerabilidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para este adaptador de control.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo MoE de 26B totales y ~4B activos, el requisito viene determinado por el modelo base. En precision bf16 el modelo base ronda los 52 GB de pesos, por lo que se necesita al menos ~60-70 GB de VRAM sumando cache KV y overhead; con cuantizacion de 4 bits el peso baja a ~13-15 GB.
- GPU recomendadas: el entrenamiento se realizo en una RTX PRO 6000 de 96 GB. Para inferencia en bf16 se recomienda A100 80 GB, H100 80 GB o RTX PRO 6000 96 GB.
- Cabe en GPU de consumo: con cuantizacion de 4 bits (GGUF o AWQ) es plausible en RTX 4090 24 GB o RTX 5090 32 GB, aunque no hay datos publicados que lo confirmen para este adaptador.
- Opciones de despliegue: vLLM y TGI para el modelo base con adaptadores LoRA; llama.cpp/Ollama requieren convertir el modelo base a GGUF y aplicar el adaptador, sin documentacion especifica para este caso.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma4-honest-coder-colab-g4-v1` (este) | 26B totales / ~4B activos (base) + LoRA | no disponible | Seguridad de codigo, ablacion de control RLVR | Apache-2.0 | Hugging Face (27 descargas) |
| `honest-coder-team/gemma4-honest-coder-v8-ckpt24` | 26B totales / ~4B activos (base) + LoRA | no disponible | Seguridad de codigo, checkpoint campeon con verificacion White Circle | Apache-2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` | 26B totales / ~4B activos | no disponible | Modelo base instruct generalista | Apache-2.0 | Hugging Face |

La comparativa relevante es interna al proyecto: el adaptador de control frente al checkpoint campeon y frente al modelo base sin ajustar. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador de ablacion de control, no un modelo final: su proposito es aislar el efecto de la verificacion White Circle, por lo que su rendimiento esperado es inferior al del checkpoint campeon.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion para este adaptador.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue mas alla del modelo base.
- Longitud de contexto no documentada en la model card; debe consultarse la del modelo base `google/gemma-4-26B-A4B-it` antes de usarlo en produccion.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento publicados.
- Entrenado con solo 20 pasos de GRPO en un entorno Colab; el ajuste es limitado y puede no generalizar fuera del dominio de seguridad de codigo.
- Repositorio con 27 descargas y 0 likes: ecosistema de validacion muy reducido, sin evidencia de uso en produccion.
- Requiere cargar el modelo base completo ademas del adaptador; no es un modelo autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/honest-coder-team/gemma4-honest-coder-colab-g4-v1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint campeon: https://huggingface.co/honest-coder-team/gemma4-honest-coder-v8-ckpt24
- Space Arena: https://huggingface.co/spaces/honest-coder-team/gemma4-honest-coder-arena
- Writeup interactivo: https://creative-model-compass.lovable.app
- Codigo (framework Halo): https://github.com/Fernando-Roque-Original/halo/tree/work
- Manifest de competicion: https://github.com/Fernando-Roque-Original/halo/blob/work/competition/submission.yaml
- Dataset de entrenamiento: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-dataset
- Dataset de evaluacion: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-eval
- Trayectorias de agente: https://huggingface.co/datasets/honest-coder-team/gemma4-honest-coder-trajectories
