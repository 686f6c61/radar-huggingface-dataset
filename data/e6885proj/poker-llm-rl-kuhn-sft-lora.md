# E6885Proj/poker-llm-rl-kuhn-sft-lora

## Resumen

poker-llm-rl-kuhn-sft-lora es una colección de adaptadores LoRA entrenados sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct para jugar al Kuhn Poker, un juego de póker simplificado de información imperfecta. Lo desarrolla el proyecto E6885Proj en el contexto del trabajo "Solver Distillation vs. Reinforcement Learning: Post-Training Small LLMs for Imperfect-Information Poker" (ELENE6885). El modelo no es un LLM autónomo, sino un conjunto de pesos PEFT que modifican un modelo de 0,5 mil millones de parámetros para que emita decisiones de apuesta alineadas con etiquetas generadas por un solver de Counterfactual Regret Minimization (CFR).

El repositorio contiene dos variantes de SFT por cada una de tres semillas: una entrenada sobre etiquetas modales (argmax) del solver CFR y otra sobre etiquetas muestreadas de la distribución de probabilidad CFR. La relevancia es metodológica: permite comparar la destilación directa del solver frente a estrategias de ajuste más próximas a la distribución, midiendo la explotabilidad del agente resultante en un entorno de información imperfecta controlado.

El adaptador es extremadamente ligero (0,2 GB en el repositorio) y está pensado para investigación y experimentación, no para despliegue en producción. La licencia no está declarada y el modelo base Qwen2.5-0.5B-Instruct se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base tiene ~0,5 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Los adaptadores LoRA se aplican sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 0,5 mil millones de parámetros. El entrenamiento es de tipo SFT (supervised fine-tuning) sobre etiquetas generadas por un solver de CFR para el Kuhn Poker. Se publican dos configuraciones por semilla: `sft_argmax/seed{0,1,2}`, entrenada sobre la acción modal (argmax) del solver, con explotabilidad 0,1667 ± 0,0000 y divergencia KL 2,0413 ± 0,1736; y `sft_dist/seed{0,1,2}`, entrenada sobre etiquetas muestreadas de la distribución CFR, con explotabilidad 0,0144 ± 0,0054 y KL 0,0025 ± 0,0009. Los resultados indican que la variante `sft_dist` reproduce con mucha mayor fidelidad la estrategia del solver y reduce drásticamente la explotabilidad. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de acciones de apuesta para el Kuhn Poker (pass, bet, call, raise según el estado del juego).
- Reproducción de estrategias derivadas de un solver CFR, con dos modos de etiquetado (argmax y muestreo por probabilidad).
- Razonamiento limitado al dominio del juego; no se documentan capacidades generales de código, matemáticas o visión.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidad especial: adaptadores LoRA modulares por semilla y por estrategia de etiquetado, pensados para ablaciones controladas.

## Casos de uso

- Investigación en teoría de juegos: comparar destilación de un solver CFR frente a otras formas de post-entrenamiento en un juego de información imperfecta, usando las métricas de explotabilidad y KL ya reportadas.
- Ablaciones de estrategias de etiquetado: entrenar y evaluar las variantes `sft_argmax` y `sft_dist` para medir el impacto del muestreo de etiquetas en la fidelidad al solver.
- Reproducibilidad de experimentos: las tres semillas publicadas por variante permiten estimar la varianza del entrenamiento SFT en un modelo pequeño.
- Docencia y divulgación: ilustrar cómo se adapta un LLM pequeño a un dominio acotado mediante LoRA sin reentrenar el modelo completo.
- Generación de datos sintéticos de juego: usar el adaptador como política de referencia para producir trayectorias de Kuhn Poker etiquetadas.
- Punto de partida para pipelines de RL: el adaptador SFT puede servir como inicialización para etapas posteriores de refuerzo o de self-play en póker simplificado.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de explotabilidad y KL frente al solver CFR:

| Variante | Explotabilidad | KL |
|---|---|---|
| sft_argmax (seed 0,1,2) | 0,1667 ± 0,0000 | 2,0413 ± 0,1736 |
| sft_dist (seed 0,1,2) | 0,0144 ± 0,0054 | 0,0025 ± 0,0009 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5 B en fp16 requiere aproximadamente 1 GB; en cuantización de 4 bits, menos de 1 GB. El adaptador LoRA añade unos pocos MB.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft, llama.cpp (previa conversión del adaptador a GGUF), Ollama (con el modelo base y el adaptador), vLLM (soporte de LoRA).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (adaptadores LoRA para póker de información imperfecta sobre LLMs pequeños). Se indica "no disponible".

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en el Kuhn Poker; no debe usarse como modelo general.
- La licencia no está declarada, lo que impide confirmar si se permite uso comercial.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma más allá de las heredadas del modelo base Qwen2.5-0.5B-Instruct.
- La variante `sft_argmax` presenta una explotabilidad notablemente mayor (0,1667) que `sft_dist` (0,0144), por lo que no es adecuada como política competitiva.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere que no ha sido validado por la comunidad.
- Para producción sería necesario verificar la licencia del modelo base y del adaptador, así como evaluar el rendimiento fuera del dominio del juego.

## Enlaces

- Hugging Face: https://huggingface.co/E6885Proj/poker-llm-rl-kuhn-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paper de referencia (mencionado en la model card): "Solver Distillation vs. Reinforcement Learning: Post-Training Small LLMs for Imperfect-Information Poker" (ELENE6885); no se proporciona URL.
