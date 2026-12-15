# karantonis/bayesclue-checkpoints

## Resumen

BayesClue-Latent checkpoints es un conjunto de adaptadores LoRA y pesos fusionados desarrollados por el usuario karantonis sobre el modelo base Qwen/Qwen3.5-4B. El proyecto aplica aprendizaje por refuerzo (GRPO) y ajuste fino supervisado (SFT) para que el modelo cuantifique incertidumbre de forma calibrada en un juego de detectives llamado BayesClue, leyendo la creencia latente directamente desde los logits de una sonda de elección forzada en lugar de verbalizarla. El modelo resuelve el problema de obtener distribuciones de probabilidad calibradas sobre hipótesis en tareas de razonamiento pasivo, un área relevante para sistemas que deben reportar incertidumbre fiable.

El repositorio contiene tres artefactos: un adaptador SFT de etapa 1 con LoRA de rango 64, un delta LoRA de etapa 2 entrenado con GRPO y un modelo completo fusionado en precisión fp. El tamaño del repositorio es de 341,6 GB, lo que refleja la inclusión de pesos completos fusionados. La licencia es "other" y no se declaran idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B) con adaptadores LoRA |
| Parametros totales | No disponible (modelo base de 4B según nomenclatura) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptadores LoRA y pesos fusionados fp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se entrena en dos etapas. La etapa 1 consiste en un ajuste fino supervisado con pérdida KL distribucional sobre objetivos suaves: se minimiza `KL(p* ‖ softmax(logits[label_ids]))` en el token `Answer:`, con un adaptador LoRA de rango 64 (346 módulos). La etapa 2 aplica GRPO con una sonda de logits, usando una máscara de respuesta que solo cubre el razonamiento para que la sonda reciba gradiente cero durante esa fase. La recompensa combina dos términos: `R = α·(−CE(p*_H, q_H)) + (1−α)·mean_s(−CE(p*_R, q_R))` con α = 0,6.

La innovación técnica destacable es la lectura de la creencia desde los logits de una sonda de elección forzada, nunca verbalizada. El autor señala que la meseta de recompensa de −1,225 corresponde al óptimo `−H(p*)` y no a un artefacto de truncamiento. La fusión de los LoRA requiere un script específico (`credal_verl08/remerge_sft_qwen35.py`) que remapea `model.layers.` a `model.language_model.layers.`, ya que el `verl.model_merger` estándar escribe una copia del modelo base.

## Capacidades

- Cuantificación de incertidumbre calibrada mediante sonda de logits sobre hipótesis.
- Razonamiento pasivo en el juego de detectives BayesClue.
- Generación de distribuciones de creencia con métricas de calibración (KL, entropía, top-1).
- Ajuste fino con LoRA y fusión de adaptadores en el modelo base.
- Entrenamiento con GRPO y máscaras de respuesta restringidas al razonamiento.
- Capacidades generales heredadas del modelo base Qwen/Qwen3.5-4B (no detalladas en la información disponible).

## Casos de uso

- Evaluación de calibración en sistemas de razonamiento: el modelo permite medir la calidad de distribuciones de creencia mediante KL y entropía en tareas de elección forzada, útil para investigar incertidumbre en LLM.
- Investigación en aprendizaje por refuerzo con recompensas basadas en logits: sirve como referencia reproducible para experimentos GRPO donde la señal de recompensa proviene de una sonda de logits en lugar de texto verbalizado.
- Juegos de detectives y tareas de inferencia pasiva: el modelo está entrenado específicamente para el juego BayesClue, donde debe mantener creencias calibradas sobre hipótesis a lo largo de la partida.
- Desarrollo de adaptadores LoRA sobre modelos de 4B: el repositorio incluye adaptadores SFT y RL fusionables, útil como plantilla para pipelines de ajuste fino con `verl`.
- Estudio de fusión de adaptadores: el remapeo de capas documentado (`model.layers.` a `model.language_model.layers.`) es relevante para quien integre LoRA en arquitecturas Qwen con módulos de lenguaje anidados.
- Benchmark de métodos de cuantificación de incertidumbre: las métricas reportadas (KL de creencia 0,0066 en held-out, top-1 0,93; world_kl 0,0245 tras RL) permiten comparar contra otros enfoques de calibración.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| KL de creencia (held-out) | 0,0066 | Adaptador SFT etapa 1 (R1) |
| Top-1 de creencia | 0,93 | Adaptador SFT etapa 1 (R1) |
| world_kl (post-razonamiento) | 0,0245 | Modelo fusionado R2 (SFT⊕RL) |
| world_top1 | 0,71 | Modelo fusionado R2 (SFT⊕RL) |
| Meseta de recompensa | −1,225 | Óptimo −H(p*) según el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el modelo base es de 4B parámetros, lo que sugiere que la inferencia en fp16 requeriría aproximadamente 8-10 GB, pero no hay datos confirmados.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por tamaño del modelo base (4B) es plausible en GPUs con 12-16 GB de VRAM, pero no hay datos en la información disponible.
- Opciones de despliegue: no disponible (el repositorio contiene adaptadores LoRA y pesos fusionados en safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.
- Nota: el tamaño del repositorio es de 341,6 GB, lo que implica almacenamiento considerable para los pesos fusionados en fp.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (cuantificación de incertidumbre mediante sonda de logits sobre modelos de 4B).

## Limitaciones y advertencias

- El modelo está entrenado específicamente para el juego BayesClue; su comportamiento fuera de ese dominio no está documentado.
- La licencia es "other", sin detalles sobre restricciones de uso comercial; es necesario consultar los términos completos antes de usarlo en producción.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- La fusión de adaptadores requiere un script específico; usar `verl.model_merger` estándar produce una copia del modelo base, lo que puede llevar a resultados incorrectos si no se aplica el remapeo de capas.
- El autor describe el repositorio como "private backup", lo que sugiere que puede no estar pensado para uso general ni mantenido activamente.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La meseta de recompensa de −1,225 se interpreta como óptimo teórico, pero no hay validación independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karantonis/bayesclue-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Script de fusión mencionado: `credal_verl08/remerge_sft_qwen35.py` (no se proporciona URL directa en la información disponible)
