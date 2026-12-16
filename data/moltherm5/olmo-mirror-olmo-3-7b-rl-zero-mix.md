# moltherm5/olmo-mirror-olmo-3-7b-rl-zero-mix

## Resumen

Olmo 3 7B RL-Zero Mix es un ajuste fino experimental del modelo base allenai/Olmo-3-1025-7B, publicado por el usuario moltherm5 como espejo ("mirror") del checkpoint oficial allenai/Olmo-3-7B-RLZero-Mix. Se trata de un modelo de lenguaje autoregresivo de tipo transformer con 7.298.011.136 parámetros, entrenado mediante RLVR (Reinforcement Learning with Verifiable Rewards) sobre el dataset allenai/Dolci-RLZero-Mix-7B, que combina datos de matemáticas, código, instrucciones y dominio general.

La familia RL-Zero de Olmo 3 es un conjunto experimental pensado para la exploración científica del entrenamiento con RLVR, no para uso comercial en producción. La relevancia de este checkpoint radica en que Ai2 libera código, checkpoints, logs y detalles de entrenamiento, lo que permite reproducir y auditar el proceso completo de RL desde el modelo base.

El modelo está orientado a generación de texto conversacional en inglés y se distribuye en formato safetensors con licencia Apache 2.0, bajo las directrices de uso responsable de Ai2. El repositorio ocupa 14,6 GB y requiere transformers 4.57.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (variante olmo2-retrofit) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con bitsandbytes; fp16 recomendado para inferencia |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo de 7,3 mil millones de parámetros derivado de allenai/Olmo-3-1025-7B, etiquetado en el Hub con la arquitectura olmo2-retrofit. El checkpoint ha sido post-entrenado con RLVR sobre el dataset Dolci-RLZero-Mix-7B, que agrega datos verificables de matemáticas, código, seguimiento de instrucciones (IF) y dominio general. La familia Olmo 3 se preentrena sobre Dolma 3 y se post-entrena sobre los datasets Dolci.

La innovación principal de esta variante es metodológica: forma parte de la serie RL-Zero, un conjunto experimental diseñado para estudiar el entrenamiento con recompensas verificables de forma aislada. Ai2 publica el código de entrenamiento en el repositorio open-instruct, junto con scripts de RLVR (por ejemplo, `scripts/train/olmo3/rlvr_script.sh`) que permiten reproducir el ajuste fino desde el checkpoint base o desde el checkpoint final. No se dispone de detalles sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático y de código potenciado por RLVR, con cadenas de pensamiento largas (la familia Olmo 3 Think emplea etiquetas think para el modo de razonamiento).
- Seguimiento de instrucciones (IF), según el dataset de mezcla utilizado.
- Generación de código y resolución de problemas de programación.
- Capacidad multilingüe limitada: solo inglés declarado.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Investigación en RLVR: el modelo sirve como punto de partida para experimentos reproducibles de aprendizaje por refuerzo con recompensas verificables, ya que Ai2 libera código, checkpoints y logs de entrenamiento.
- Evaluación comparativa de métodos de post-entrenamiento: permite contrastar el efecto de la mezcla de dominios (math, code, IF, general) frente a los checkpoints especializados RLZero-Math, RLZero-Code, RLZero-IF y RLZero-General.
- Generación de código asistida en entornos de investigación: el modelo puede producir fragmentos de código y resolver problemas de programación, aunque sin garantías de tool calling.
- Resolución de problemas matemáticos paso a paso: el entrenamiento con RLVR sobre datos verificables lo hace adecuado para experimentos de razonamiento matemático con cadenas de pensamiento largas.
- Ajuste fino posterior (fine-tuning): el checkpoint final o el base pueden reentrenarse con el repositorio open-instruct para adaptarlo a dominios concretos mediante scripts de RLVR.
- Docencia y formación: al ser un modelo abierto con licencia Apache 2.0 y con todo el pipeline publicado, es útil para enseñar cómo funciona el post-entrenamiento con RL en modelos de 7B.
- Prototipado de asistentes conversacionales en inglés: con 7,3B parámetros cabe en GPU de consumo y permite iterar rápidamente en experimentos de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,6 GB en fp16 (tamaño del repo); alrededor de 7-8 GB con cuantización a 8 bits mediante bitsandbytes.
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 y tarjetas con 16 GB o más en 8 bits; en 12 GB requiere cuantización adicional no documentada.
- Opciones de despliegue: transformers 4.57.0 o superior (soporte oficial); bitsandbytes para cuantización 8 bits; no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo 3 7B RL-Zero Mix (este) | 7,3B | no disponible | RLVR mixto (math, code, IF, general) | apache-2.0 | Hugging Face (espejo de moltherm5) |
| Olmo-3-7B-RLZero-Math | 7,3B (misma base) | no disponible | RLVR solo matemáticas | apache-2.0 | Hugging Face (allenai) |
| Olmo-3-7B-RLZero-Code | 7,3B (misma base) | no disponible | RLVR solo código | apache-2.0 | Hugging Face (allenai) |
| Olmo-3-7B-Think | 7,3B (misma base) | no disponible | SFT + DPO + RLVR con modo think | apache-2.0 | Hugging Face (allenai) |
| Olmo-3-7B-Instruct | 7,3B (misma base) | no disponible | SFT + DPO + RLVR para instrucciones | apache-2.0 | Hugging Face (allenai) |

La comparativa se limita a la propia familia Olmo 3, ya que no se proporcionan datos de modelos externos comparables en la información disponible.

## Limitaciones y advertencias

- Modelo experimental: la familia RL-Zero está pensada para exploración científica de RLVR, no para uso en producción.
- Solo inglés: no se declara soporte de otros idiomas, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: como cualquier modelo de 7B sin datos de benchmarks publicados, no hay evidencia de fiabilidad en tareas críticas.
- Licencia Apache 2.0 con directrices de uso responsable de Ai2: el uso comercial está permitido por licencia, pero Ai2 lo destina a investigación y educación.
- Espejo no oficial: el repositorio pertenece al usuario moltherm5, no a Ai2; conviene verificar la integridad de los pesos frente al checkpoint oficial allenai/Olmo-3-7B-RLZero-Mix antes de usarlo.
- Sin datos de longitud de contexto: no se puede planificar el uso en conversaciones multi-turno largas sin verificar la ventana real del modelo base.
- Sensibilidad a la cuantización: la model card advierte de que el modelo cuantizado es más sensible a tipos de datos y operaciones CUDA, y recomienda pasar las entradas directamente a CUDA.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para pipelines que requieran function calling sin verificación previa.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/moltherm5/olmo-mirror-olmo-3-7b-rl-zero-mix
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Checkpoint oficial RLZero-Mix: https://huggingface.co/allenai/Olmo-3-7B-RL-Zero-Mix/
- Dataset Dolci-RLZero-Mix-7B: https://huggingface.co/datasets/allenai/Dolci-RLZero-Mix-7B
- Repositorio de entrenamiento open-instruct: https://github.com/allenai/open-instruct
- Directrices de uso responsable de Ai2: https://allenai.org/responsible-use
- Contacto técnico: olmo@allenai.org
