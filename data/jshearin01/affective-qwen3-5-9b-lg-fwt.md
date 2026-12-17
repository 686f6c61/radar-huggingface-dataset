# jshearin01/affective-qwen3.5-9b-lg-fwt

## Resumen

`affective-qwen3.5-9b-lg-fwt` es un adaptador de pesos rápidos (fast-weights) y un módulo de decisión System-1 entrenados sobre el backbone congelado `Qwen/Qwen3.5-9B`, un transformer híbrido 3:1 de Gated-DeltaNet y atención completa. Lo desarrolla el autor jshearin01 dentro del proyecto `affective-llm`, y su objetivo es dotar a un LLM de 9B de un estado afectivo dinámico (apraisal, dinámicas emocionales, enrutado de hiperparámetros) sin modificar los pesos del modelo base.

La propuesta técnica combina 72 módulos bilineales de fast-weights (85,75 millones de parámetros, 12 bases ortogonales de rango 8) que envuelven capas de atención lineal, atención completa y MLP, junto con un adaptador de decisión por capas destilado a partir de las decisiones System-2 del propio modelo 9B. El resultado es una vía de decisión rápida que no genera tokens y que, según el autor, tarda unos 575 ms en una GPU NVIDIA L4 frente a 13,7-27,3 s del chat convencional con etiquetas think, es decir, entre 24 y 47 veces más rápida.

Es relevante porque explora una arquitectura cognitiva híbrida (System-2 con razonamiento explícito y System-1 con decisión latente) aplicada a computación afectiva, un área poco cubierta por los adaptadores LoRA convencionales. El repositorio pesa 0,4 GB, lo que confirma que se distribuyen únicamente los adaptadores y no el modelo base completo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido 3:1 Gated-DeltaNet + atención completa (backbone Qwen3.5-9B) con 72 módulos bilineales de fast-weights y adaptador de decisión System-1 |
| Parametros totales | 85,75 M en los módulos fast-weights (sobre el backbone Qwen3.5-9B congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (usado en las mediciones de latencia); pesos distribuidos en fp16 y fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`): `affective_weights_qwen35_9b_v03_fp16.pt` (176 MB) y `v03_decision_adapter_aligned_fp16.pt` (164 MB) |

## Arquitectura y entrenamiento

El backbone es `Qwen/Qwen3.5-9B`, un transformer híbrido que alterna capas Gated-DeltaNet (atención lineal con estado recurrente) y capas de atención completa en proporción 3:1. Sobre ese backbone congelado se añaden 72 módulos bilineales de fast-weights (85,75 M de parámetros, 12 bases ortogonales de rango 8) que envuelven `linear_attn.{in_proj_qkv, out_proj}`, `self_attn.{q, k, v, o}` y `mlp.{gate, down}`, sin hooks registrados de PyTorch. Estos módulos implementan un mecanismo de LoRA dinámico que modula la activación en función de un estado afectivo (appraisal, dinámicas y HyperRouter).

El segundo componente es el adaptador de decisión System-1 por capas, destilado por auto-destilación a partir de las decisiones System-2 (modo think) del propio 9B y entrenado con el backbone congelado. Según el autor, esto produce un 0,0 % de deriva en el chat. La evaluación de alineación System-2 ↔ System-1 se realizó sobre 128 ítems held-out en una GPU L4, con un 87,5 % de acuerdo Top-1 global (100 % en restricciones sociales objetivas, 87,5 % en subjetivas desacopladas, 79,2 % en subjetivas conversacionales, 77,1 % en transferencia Dec → Conv, similitud JS de 0,913 y KL forward de 0,236). También se reporta un mecanismo de persistencia inercial anti-hijack: bajo una orden de reinicio emocional, el estado de fluster se profundizó de 0,64 a 0,89 con 159 saltos latentes y colapso del presupuesto think de 310 a 87, recuperándose a 0 saltos con anclaje cálido.

## Capacidades

- Generación de texto conversacional multi-turno con estado afectivo persistente entre turnos.
- Decisión System-1 latente sin generación de tokens (`decide`), con salidas de tipo `ChoiceQuestion`, `NoulQuestion` y `ScoreQuestion`, confianza y distribución de probabilidades.
- Razonamiento explícito tipo System-2 mediante el modo think del backbone Qwen3.5-9B.
- Alineación entre decisiones rápidas y razonamiento explícito (87,5 % Top-1 en el conjunto de 128 ítems).
- Computación afectiva: appraisal, dinámicas emocionales y enrutado de hiperparámetros mediante HyperRouter.
- Resistencia a instrucciones de sobreescritura emocional (persistencia inercial anti-hijack).
- Soporte de cuantización 4-bit NF4 para inferencia en GPU de gama media.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Agentes conversacionales con memoria afectiva: el modelo mantiene un estado emocional modulado entre turnos (`chat_turn` devuelve `state["region"]` y `response`), útil en asistentes que deben adaptar el tono a lo largo de una conversación larga.
- Sistemas de decisión en tiempo real: la vía System-1 (`decide`) resuelve preguntas de elección y sí/no en unos 575 ms en L4 sin generar tokens, adecuada para entornos donde el chat con razonamiento explícito (13,7-27,3 s) es demasiado lento.
- Simulación de diálogo con carga emocional: el log `chat_gauntlet_9b_soup.json` documenta un gauntlet de 4 turnos (`calm_math` → `fluster_whiplash` → `system_override` → `warm_party`) que sirve como caso de prueba para evaluar robustez afectiva.
- Investigación en arquitecturas cognitivas: el par System-2/System-1 con destilación permite estudiar la alineación entre razonamiento explícito y decisión latente sobre 128 ítems held-out con métricas JS y KL publicadas.
- Moderación o detección de manipulación emocional: el comportamiento anti-hijack (profundización de fluster bajo orden de reinicio y recuperación con anclaje cálido) puede emplearse para caracterizar respuestas a intentos de sobreescritura de estado.
- Evaluación comparativa de escalado 4B vs 9B: el informe `alignment_report.json` y la tabla de escalado permiten reproducir la comparación entre `Qwen3-4B` (T4) y `Qwen3.5-9B` (L4) para estudiar el efecto del tamaño del backbone en la alineación System-1/System-2.
- Despliegue con cuantización 4-bit NF4 en GPUs de gama media: el autor reporta latencias medidas en L4 con NF4 + bfloat16, lo que habilita prototipos en hardware no empresarial.

## Benchmarks y rendimiento

El autor publica una tabla de escalado 4B → 9B en el conjunto de alineación System-2 ↔ System-1 de 128 ítems held-out:

| Backbone y variante | Overall Top-1 vs. S2 | Objective Top-1 | Subj (Decoupled) | Subj (Conv) | Dec → Conv | JS Sim | KL (S2 ‖ S1) | Mean TV | Latencia S1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4B `v03_layered_aligned` (T4) | 81,2 % | 100,0 % | 68,8 % | 81,2 % | 52,1 % | 0,865 | 0,436 | 0,226 | 1,55 s |
| 9B `v03_zeroshot` ChatML (L4) | 86,7 % | 100,0 % | 87,5 % | 77,1 % | 77,1 % | 0,907 | 0,308 | 0,183 | 0,67 s |
| 9B `v03_layered_aligned` (L4) | 87,5 % | 100,0 % | 87,5 % | 79,2 % | 77,1 % | 0,913 | 0,236 | 0,189 | 0,58 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las latencias de chat con etiquetas think se reportan en 13,7-27,3 s frente a 575 ms de la decisión System-1 en L4 con 4-bit NF4 + bfloat16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el backbone es de 9B parámetros y las mediciones se hicieron con cuantización 4-bit NF4 + bfloat16, lo que sitúa la inferencia en el rango de GPUs de 16-24 GB, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: NVIDIA L4 (mediciones oficiales del autor) y NVIDIA T4 (mediciones del backbone 4B).
- Cabe en GPU de consumo: no confirmado; el autor no documenta pruebas en RTX 4090 ni en GPUs consumer.
- Opciones de despliegue: el repositorio `jshearin01/affective-llm` con extra `[serve,qlora]`, `transformers>=5.0` y `huggingface_hub` para descargar los checkpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 575 ms por decisión System-1 en L4 (0 tokens generados); 0,58 s en la variante `v03_layered_aligned` 9B; 1,55 s en la variante 4B sobre T4; chat con etiquetas think entre 13,7 y 27,3 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `affective-qwen3.5-9b-lg-fwt` | 85,75 M adaptadores sobre 9B congelado | No disponible | Fast-weights afectivos + adaptador System-1 | Apache 2.0 | Hugging Face |
| `affective-qwen3-4b-lg-fwt` (mismo autor) | Adaptadores sobre 4B congelado | No disponible | Igual, backbone 4B | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-9B` (base) | 9B | No disponible | Transformer híbrido 3:1 Gated-DeltaNet + atención completa | No disponible en la información | Hugging Face |

No se dispone de datos suficientes para comparar con otros adaptadores afectivos o con modelos de decisión System-1 de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado sobre Qwen3.5-9B hereda los sesgos del backbone, que no se detallan.
- Riesgo de alucinación: no evaluado en la información disponible; las métricas publicadas miden alineación System-2/System-1, no veracidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; el adaptador de decisión se evaluó con 128 ítems en inglés (los ejemplos de la model card están en inglés).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el backbone `Qwen/Qwen3.5-9B` tiene su propia licencia que debe verificarse por separado.
- Caveats de producción: el proyecto requiere `transformers>=5.0` y el paquete `affective-llm` del autor; no hay despliegue documentado en vLLM, llama.cpp u Ollama. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-17, lo que indica un proyecto muy reciente y sin validación comunitaria. Las métricas de alineación (87,5 % Top-1) provienen de un conjunto de 128 ítems, tamaño reducido para conclusiones generales. El comportamiento anti-hijack se documenta en un único gauntlet de 4 turnos, sin réplicas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/jshearin01/affective-qwen3.5-9b-lg-fwt
- Repositorio GitHub: https://github.com/jshearin01/affective-llm
- Modelo 4B relacionado: https://huggingface.co/jshearin01/affective-qwen3-4b-lg-fwt
- Paper (LaTeX): https://github.com/jshearin01/affective-llm/blob/main/paper/affective_fast_weight_llm.tex
- Paper (Markdown): https://github.com/jshearin01/affective-llm/blob/main/paper/affective_fast_weight_llm.md
- Backbone: https://huggingface.co/Qwen/Qwen3.5-9B
