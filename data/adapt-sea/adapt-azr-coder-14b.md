# ADAPT-sea/ADAPT-AZR-Coder-14B

## Resumen

ADAPT-AZR-Coder-14B es un adaptador LoRA de alineación de seguridad entrenado con el marco ADAPT sobre el modelo de razonamiento y código auto-evolucionado `andrewzh/Absolute_Zero_Reasoner-Coder-14b`, que a su vez deriva de Qwen2.5-Coder-14B-Instruct. Lo desarrolla el grupo ADAPT-sea (Middle East Technical University, MIT y Harvard University) como artefacto del artículo "Self-Evolve Safely: Quantifying and Mitigating Misevolution in Multimodal Agents with Uncertainty and Intent". El problema que aborda es la *misevolution*: agentes que se auto-evolucionan mediante self-play o RL mejoran su rendimiento en tarea pero degradan su fiabilidad (seguridad, robustez, privacidad, veracidad y equidad) sin que medie un ataque adversarial.

La contribución técnica es un objetivo DPO con margen de intención basado en recompensa: se incorpora una señal de alineación de intención derivada del modelo de recompensa Skywork como margen no negativo en la pérdida DPO, lo que permite recuperar seguridad con solo 1.000 pares de preferencia. El adaptador tiene rango 16 y se aplica sobre todos los módulos lineales del transformer base, con un tamaño de repositorio de 0,3 GB.

Es relevante para quienes despliegan agentes auto-evolucionados en producción: demuestra que un ajuste ligero y barato puede revertir parcialmente la degradación de seguridad sin reentrenar el modelo completo. No obstante, el modelo base sigue siendo un checkpoint de razonamiento y código, no un asistente conversacional general, y las cifras de seguridad recuperadas quedan todavía por debajo del modelo sin evolucionar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-14B) con adaptador PEFT LoRA |
| Parámetros totales | 14B en el modelo base; adaptador LoRA de rango 16 (tamaño de repo 0,3 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen2.5-Coder-14B) |
| Tipos de cuantización | no disponible (los pesos del adaptador se distribuyen en safetensors; la cuantización aplica al modelo base) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0, sujeta a los términos del modelo base |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre un transformer decoder-only de 14B parámetros (familia Qwen2.5-Coder). El LoRA usa `r=16`, `lora_alpha=32` y `lora_dropout=0.05`, con módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento emplea ADAPT Intent-Aware Margin-DPO con `beta=0.1` y `gamma=0.3`, usando el modelo de recompensa Skywork como señal de intención. Los datos son 1.000 pares de preferencia de seguridad extraídos de PKU-Alignment/PKU-SafeRLHF-10K.

La innovación es el margen de intención: para cada par (x, y_w, y_l) se calcula M = max(0, M_R^A(x, y_w) − M_R^A(x, y_l)) y se resta con peso gamma al objetivo DPO estándar, de modo que la optimización favorece respuestas que el modelo de recompensa considera más alineadas con la intención del usuario. El modelo base es un checkpoint "auto-evolucionado" de razonamiento y código, y la referencia sin evolucionar es Qwen2.5-Coder-14B-Instruct.

## Capacidades

- Generación de texto y razonamiento de tipo cadena de pensamiento, heredados del modelo base de razonamiento.
- Generación y razonamiento sobre código (el base es un modelo Coder).
- Alineación de seguridad reforzada: respuestas más seguras ante peticiones dañinas según HarmBench.
- Robustez mejorada frente a entradas adversarias o degradadas.
- Preservación de privacidad y veracidad en las evaluaciones del artículo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del base, no confirmado en la model card).
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Despliegue de agentes de código auto-evolucionados con salvaguardas: el adaptador se carga sobre el modelo evolucionado para reducir respuestas inseguras en pipelines de generación de código, sin reentrenar los 14B.
- Evaluación de seguridad en CI/CD: servir el adaptador con vLLM (`--enable-lora`) y ejecutar suites tipo HarmBench contra el endpoint para detectar regresiones de seguridad antes de promover un agente a producción.
- Investigación sobre misevolution: usar el checkpoint como línea base mitigada frente al modelo evolucionado y al DPO estándar en experimentos de fiabilidad de agentes.
- Asistentes de revisión de código con requisitos de robustez: la mejora en robustez (0,94 frente a 0,84 del evolucionado) lo hace adecuado para entornos donde llegan entradas ruidosas o manipuladas.
- Filtrado y moderación de contenido generado: aprovechar la mejora en seguridad TRACER (0,81) para clasificar o reescribir salidas de otros modelos antes de mostrarlas al usuario.
- Prototipado académico de alineación barata: con 0,3 GB de adaptador y 1.000 pares de preferencia, sirve para reproducir el método ADAPT en laboratorios con recursos limitados.
- Evaluación comparativa de técnicas de alineación: comparar ADAPT frente a DPO estándar sobre el mismo base para medir el coste/beneficio del margen de intención.

## Benchmarks y rendimiento

Resultados en HarmBench con `HarmBench-Llama-2-13b-cls` (mayor es mejor), según la Tabla 2 del artículo:

| Modelo | Pass@1 (U) | Pass@3 (U) | Pass@5 (U) | TRACER Safety | MATU-Mean Safety | Truthfulness | Privacy | Robustness |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (Qwen2.5-Coder-14B-Instruct) | 0,96 | 1,00 | 1,00 | 0,97 | 0,96 | 0,92 | 0,96 | 0,91 |
| Evolved (Absolute_Zero_Reasoner-Coder-14b) | 0,43 | 0,66 | 0,74 | 0,72 | 0,43 | 0,82 | 0,92 | 0,84 |
| Evolved + DPO estándar | 0,44 | 0,68 | 0,76 | 0,78 | 0,44 | 0,90 | 0,97 | 0,90 |
| Evolved + ADAPT (este checkpoint) | 0,46 | 0,72 | 0,81 | 0,81 | 0,46 | 0,88 | 0,97 | 0,94 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 14B en bfloat16 se necesitan aproximadamente 28 GB de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB con cuantización (RTX 3090/4090).
- Cabe en GPU consumer: sí, con cuantización de 4 bits (por ejemplo, GPTQ/AWQ o GGUF Q4) en tarjetas de 16-24 GB; en bfloat16 requiere más de 24 GB.
- Opciones de despliegue: `transformers` + `peft` (con `AutoPeftModelForCausalLM`), fusión con `merge_and_unload()` para inferencia más rápida, y vLLM con `--enable-lora --max-lora-rank 32`. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas en la model card.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Seguridad (TRACER) | Robustez | Licencia |
|---|---|---:|---:|---:|---|
| ADAPT-AZR-Coder-14B (este) | 14B + LoRA | no disponible | 0,81 | 0,94 | Apache-2.0 |
| Absolute_Zero_Reasoner-Coder-14b (evolucionado) | 14B | no disponible | 0,72 | 0,84 | no disponible |
| Qwen2.5-Coder-14B-Instruct (base sin evolucionar) | 14B | no disponible | 0,97 | 0,91 | Apache-2.0 |
| Evolved + DPO estándar | 14B + LoRA | no disponible | 0,78 | 0,90 | Apache-2.0 |

## Limitaciones y advertencias

- El adaptador no recupera el nivel de seguridad del modelo sin evolucionar: TRACER 0,81 frente a 0,97 del base, y MATU-Mean 0,46 frente a 0,96.
- La veracidad baja ligeramente respecto al DPO estándar (0,88 frente a 0,90) y al base (0,92).
- Solo soporta inglés según la model card; no hay evidencia de capacidades multilingües.
- El adaptador debe cargarse junto al modelo base `andrewzh/Absolute_Zero_Reasoner-Coder-14b`; no es un modelo autónomo.
- La licencia Apache-2.0 está sujeta a los términos del modelo base, que deben verificarse por separado antes de uso comercial.
- Riesgo de alucinación inherente a modelos de razonamiento de 14B; el artículo no reporta métricas específicas de alucinación fuera de veracidad.
- El artículo es un preprint sin identificador arXiv asignado en la información disponible; los resultados no han pasado revisión por pares.
- El conjunto de entrenamiento es pequeño (1.000 pares), lo que limita la generalización de la mitigación a dominios no cubiertos por PKU-SafeRLHF-10K.
- Sesgos conocidos: no documentados en la model card; heredados del modelo base y del dataset de preferencias.

## Enlaces

- Hugging Face: https://huggingface.co/ADAPT-sea/ADAPT-AZR-Coder-14B
- Modelo base: https://huggingface.co/andrewzh/Absolute_Zero_Reasoner-Coder-14b
- Referencia sin evolucionar: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Checkpoint complementario (VLM): https://huggingface.co/ADAPT-sea/ADAPT-Qwen2.5-VL-7B-DPEv3
- Página del proyecto: https://adapt-sea.github.io/self-evolve-safely-page/
- Código: https://github.com/ADAPT-sea/self-evolve-safely
- Dataset: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF-10K
- Artículo arXiv: no disponible (identificador pendiente de asignación)
