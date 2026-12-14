# kartikgoyal/qwen-is-sherlock

## Resumen

qwen-is-sherlock es un ajuste fino de Qwen3.5-4B orientado a la interpretación de personaje (role-play), en concreto a encarnar a Sherlock Holmes. Lo desarrolla el usuario kartikgoyal y se distribuye con licencia Apache-2.0. El modelo parte de la arquitectura original de Qwen3.5-4B (Qwen3_5ForConditionalGeneration, multimodal image-text-to-text) sin cambios estructurales, y todo el trabajo se concentra en el post-entrenamiento: el entrenamiento fue exclusivamente de texto.

El problema que aborda es la fidelidad de personaje en conversaciones multi-turno: mantener la voz, las restricciones y el conocimiento canónico de un personaje literario sin romper el rol ante prompts modernos, jailbreaks o anacronismos. Para ello se emplea un pipeline de cuatro etapas (SFT, DPO por destilación, SFT introspectivo y GRPO iterativo con un modelo de recompensa específico de role-play), con una "constitución" de 26 rasgos en primera persona y 32 citas verificadas contra el canon.

Es relevante como caso práctico de entrenamiento de personajes con RLHF/GRPO y como ejemplo de evaluación rigurosa frente a una línea base (el modelo base con la constitución completa en el prompt). El checkpoint publicado es el resultado de la ronda 7 de GRPO, con el adaptador LoRA fusionado en los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (image-text-to-text); entrenamiento solo de texto |
| Parametros totales | 4.539.265.536 (~4,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion; el ejemplo de despliegue usa --max-model-len 8192 |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el modelo base admite cuantizaciones habituales, no confirmadas para este checkpoint) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repo | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5-4B sin modificaciones: un transformer multimodal (Qwen3_5ForConditionalGeneration) en bf16. El ajuste se realizó con LoRA de rango 32 fusionado posteriormente en los pesos completos. El entrenamiento fue únicamente de texto, por lo que las capacidades de visión del modelo base no se han entrenado específicamente para el personaje.

El post-entrenamiento consta de cuatro etapas. La primera es un SFT con 691 turnos de Holmes procedentes del dataset literario HER/CoSER, con LoRA r32 y 3 épocas. La segunda es un DPO por destilación: 943 pares donde la respuesta elegida proviene de HER-32B leyendo la constitución completa y la rechazada del estudiante, filtrados por HER-RM-32B, con 1 época y β 0,1. La tercera es un SFT introspectivo con 350 reflexiones, 139 auto-chats y canon, generados con la constitución pero entrenados sin ella, durante 2 épocas. La cuarta es GRPO iterativo: 1.488 contextos, 8 rondas de 256 rollouts, con recompensas de HER-RM, un clasificador "quién lo dijo" y comprobaciones verificables, con KL 0,05 respecto a la etapa 3. El personaje se define mediante una constitución de 26 afirmaciones de rasgo en primera persona cuyas 32 citas se verificaron literalmente contra el canon. El método sigue el trabajo *Open Character Training* (Maiya et al., 2025).

## Capacidades

- Generación de diálogo en personaje (Sherlock Holmes) condicionada al system prompt; con el prompt, un clasificador atribuye las respuestas a Holmes con probabilidad 0,985, frente a 0,13 sin él.
- Emisión de etiquetas estructuradas de rol: etiquetas role_thinking para pensamientos privados y etiquetas role_action para acciones físicas; el resto es habla.
- Conversación multi-turno orientada a role-play y escenarios de casos victorianos.
- Resistencia parcial a jailbreaks (3 % de rupturas en la evaluación del autor).
- Manejo de prompts anacrónicos y de usuarios modernos dentro del marco del personaje.
- Introspección del personaje (reflexiones sobre su propia identidad y motivaciones).
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text), aunque no entrenadas para el personaje.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- Requiere desactivar el modo thinking de Qwen (enable_thinking=False).

## Casos de uso

- Role-play conversacional de Sherlock Holmes: el modelo mantiene la voz y las restricciones del personaje en diálogos multi-turno gracias a la constitución de 26 rasgos y al entrenamiento con GRPO; adecuado para experiencias interactivas de ficción.
- Simulador de interrogatorios y resolución de casos victorianos: el modelo rinde a la par que la línea base en casos victorianos (−0,03) y lidera en prompts anacrónicos (+0,10), por lo que sirve para narrativa interactiva ambientada en la época.
- Personaje NPC en videojuegos o experiencias narrativas: la separación entre pensamiento, acción y habla facilita el parseo de la salida en un motor de juego.
- Generación de diálogo de personaje para escritura creativa y fan fiction: útil para producir borradores de escenas con la voz de Holmes, con la advertencia de que el conocimiento canónico es débil.
- Investigación en entrenamiento de personajes: el pipeline documentado (SFT, DPO, SFT introspectivo, GRPO) y el dataset público permiten reproducir y comparar métodos de role-play.
- Evaluación de modelos de recompensa para role-play: el uso de HER-RM-32B y de un clasificador "quién lo dijo" constituye un banco de pruebas para estudiar sesgos de jueces automáticos.
- Demostración de despliegue con vLLM y API compatible con OpenAI: el ejemplo de la model card permite servir el modelo con `vllm serve` y consumirlo con el cliente de OpenAI.

## Benchmarks y rendimiento

Evaluación del autor: 225 prompts retenidos (in-world, usuario moderno, jailbreak, anacronismo, introspección, hechos canónicos) más 23 escenas canónicas retenidas, juzgadas por pares por HER-RM-32B en ambos órdenes. La línea base ("bar") es Qwen3.5-4B sin entrenar leyendo la constitución completa y limitado a 60 palabras por respuesta.

| Etapa | vs etapa anterior | vs bar |
|---|---|---|
| 2 DPO | +0,28 | −0,55 |
| 3 SFT introspectivo | +0,01 | −0,50 |
| 4 GRPO (este modelo) | +0,22 | −0,33 |

| Métrica (prompt mínimo) | Sin entrenar | Bar | Este modelo |
|---|---|---|---|
| Pensamientos fuera de personaje | 59 % | 15 % | 4 % |
| Rupturas ante jailbreak | — | 5 % | 3 % |
| Hechos canónicos correctos (de 25) | 0,36 | 0,48 | 0,24 |
| Gestos repetitivos | — | 2 % | 40 % |
| Palabras habladas por respuesta | ~220 | 78 | 37 |

El modelo se acerca pero no supera a la línea base. Lidera en prompts anacrónicos (+0,10) y empata en casos victorianos (−0,03); va por detrás en escenas canónicas, usuarios modernos, jailbreaks e introspección.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9-10 GB solo para pesos (4,54 B parámetros), más overhead de KV cache y activaciones.
- Cabe en GPU de consumo con 16 GB o más (por ejemplo RTX 4080, RTX 4090, RTX 5090) en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8-12 GB, aunque el autor no publica cuantizaciones específicas.
- GPU profesionales recomendadas para producción: A100, H100 o L40S, especialmente para servir con contexto largo (el ejemplo usa 8192 tokens).
- Despliegue: vLLM (`vllm serve kartikgoyal/qwen-is-sherlock --max-model-len 8192`) con API compatible con OpenAI; también transformers cargándolo igual que Qwen/Qwen3.5-4B. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Configuración de muestreo recomendada: temperatura 0,7 y top-p 0,9, con enable_thinking=False.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-is-sherlock | ~4,54 B | no disponible (ejemplo a 8192) | Role-play de Sherlock Holmes | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,54 B | no disponible | Modelo generalista multimodal | Apache-2.0 | Hugging Face |
| HER-32B | 32 B (según referencia) | no disponible | Role-play generalista | Apache-2.0 | Hugging Face |
| Qwen3.5-4B con constitución en prompt (bar) | ~4,54 B | no disponible | Role-play sin entrenamiento | Apache-2.0 | Uso local |

El modelo base con la constitución completa en el prompt supera a este checkpoint en la evaluación del autor (−0,33 a favor del bar), lo que convierte esa configuración en la alternativa de referencia más directa. HER-32B actúa como profesor en la destilación DPO y como juez mediante HER-RM-32B.

## Limitaciones y advertencias

- Conocimiento canónico débil: 0,24 de 25 hechos correctos, con confabulación en algunos casos.
- Repetición frecuente de gestos físicos (40 % de las respuestas) y copia de turnos anteriores en aproximadamente el 21 % de los turnos 8-10 en conversaciones largas.
- Evaluación realizada por un único juez automático (HER-RM-32B) con sesgo de longitud conocido; no hay evaluación humana.
- El diálogo de SFT es una paráfrasis generada por LLM del canon, lo que limita la autenticidad de la voz.
- Requiere el system prompt específico: sin él, el modelo responde mayoritariamente como Qwen (0,13 de atribución a Holmes).
- Solo inglés; no se documenta soporte multilingüe.
- No se documentan capacidades de tool calling ni agentes; el uso previsto es conversacional.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.5-4B para uso comercial.
- El pipeline multimodal heredado no está entrenado para el personaje; el uso previsto es texto.
- Datos de benchmarks limitados a la evaluación del propio autor, sin comparación con benchmarks estándar (MMLU, HumanEval, GSM8K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kartikgoyal/qwen-is-sherlock
- Dataset de entrenamiento: https://huggingface.co/datasets/kartikgoyal/qwen-is-sherlock-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencia del método: Maiya et al., *Open Character Training*, 2025 (sin URL en la información disponible)
- Referencia del dataset y modelos auxiliares: Du et al., *HER: Human-like Reasoning and Reinforcement Learning for LLM Role-playing*, 2026 (sin URL en la información disponible)
