# bayesclue/checkpoints

## Resumen

BayesClue-Latent checkpoints es un repositorio de pesos derivado de Qwen/Qwen3.5-4B, publicado por el usuario bayesclue, orientado a cuantificación de incertidumbre y razonamiento bayesiano sobre un juego de deducción pasiva denominado "BayesClue detective game". No se trata de un modelo base nuevo, sino de un conjunto de adaptadores LoRA y un modelo fusionado resultante de un pipeline de dos etapas: un ajuste supervisado (SFT) con objetivos de divergencia KL distribucional y un posterior entrenamiento con GRPO sobre señales de logits de una sonda forzada de elección múltiple.

La innovación central es que la creencia (belief) del modelo se lee directamente de los logits de una sonda de elección forzada, nunca de texto verbalizado. Esto permite entrenar el razonamiento latente con una señal objetiva de calibración probabilística. El repositorio incluye el adaptador SFT (LoRA r64), el delta LoRA de GRPO (346 módulos, lr 1e-5, paso 400) y el modelo completo fusionado en fp, con métricas de KL y top-1 reportadas por el autor.

El repositorio es de gran tamaño (341,6 GB) porque contiene pesos completos fusionados además de los adaptadores. La licencia es "other" y no se especifican idiomas soportados ni pipeline de inferencia. Es relevante para investigadores interesados en entrenamiento de razonamiento con recompensas basadas en calibración bayesiana y en técnicas de probing sobre logits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B) con adaptadores LoRA y fusion posterior |
| Parametros totales | No disponible (modelo base de 4B; el repositorio incluye pesos fp completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptadores LoRA y modelo fusionado completo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se entrena en dos etapas. La primera es un SFT con adaptador LoRA de rango 64 que minimiza una KL distribucional entre la distribución objetivo p* y el softmax de los logits en los token ids de la etiqueta, evaluada en el token `Answer:`. Esta etapa alcanza un KL de creencia en held-out de 0,0066 y un top-1 de 0,93 (checkpoint R1). La segunda etapa aplica GRPO con un delta LoRA sobre 346 módulos, learning rate 1e-5 y 400 pasos, donde la recompensa se define como R = α·(−CE(p*_H, q_H)) + (1−α)·mean_s(−CE(p*_R, q_R)) con α = 0,6. La máscara de respuesta solo cubre el razonamiento, de modo que la sonda recibe gradiente cero.

El resultado fusionado (R2) se obtiene combinando SFT y RL correctamente sobre el modelo base en fp completo, con world_kl post-razonamiento de 0,0245 (igual al suelo de entropía de proper scoring), q_entropy que converge a p_entropy y world_top1 de 0,71. El autor advierte que la fusión debe hacerse con el script `credal_verl08/remerge_sft_qwen35.py` (que remapea `model.layers.` a `model.language_model.layers.`), ya que el `verl.model_merger` estándar escribe una copia del base. También señala que la meseta de recompensa de −1,225 es el óptimo −H(p*) y no un artefacto de truncamiento.

## Capacidades

- Razonamiento bayesiano latente: mantiene una distribución de creencia sobre hipótesis y la actualiza a partir de observaciones del juego.
- Lectura de creencia desde logits de sonda de elección forzada, sin verbalización.
- Razonamiento multi-paso con máscara sobre la traza de razonamiento.
- Entrenamiento con GRPO sobre recompensas de entropía cruzada calibrada.
- Adaptadores LoRA y modelo fusionado listos para evaluación.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Investigación en calibración de incertidumbre: usar el modelo fusionado para estudiar cómo evoluciona la entropía de la creencia (q_entropy → p_entropy) durante el razonamiento y validar técnicas de proper scoring.
- Reproducción de experimentos de RL con recompensas basadas en KL: el repositorio incluye adaptadores SFT y GRPO con hiperparámetros documentados (r64, lr 1e-5, 400 pasos, α=0,6) para replicar el pipeline.
- Desarrollo de sondas de creencia: emplear la arquitectura de probing sobre logits en el token `Answer:` como plantilla para tareas de deducción en otros dominios.
- Evaluación de técnicas de fusión LoRA: comparar el script de remapeo `remerge_sft_qwen35.py` frente a `verl.model_merger` para estudiar diferencias en los pesos fusionados.
- Estudio de mesetas de recompensa: analizar si la meseta de −1,225 corresponde al óptimo teórico −H(p*) en distintos entornos de juego.
- Benchmarking de razonamiento latente: usar world_kl (0,0245) y world_top1 (0,71) como referencia para comparar métodos alternativos de entrenamiento con señales probabilísticas.

## Benchmarks y rendimiento

| Metrica | Etapa | Valor |
|---|---|---|
| Held-out belief KL | SFT (R1) | 0,0066 |
| Top-1 de creencia | SFT (R1) | 0,93 |
| World KL post-razonamiento | Fusionado (R2) | 0,0245 |
| World top-1 | Fusionado (R2) | 0,71 |
| Recompensa en meseta | GRPO | −1,225 (= −H(p*)) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo base de 4B en fp, la inferencia requiere aproximadamente 8-10 GB en fp16; el repositorio completo de 341,6 GB incluye múltiples checkpoints y pesos fusionados, por lo que el almacenamiento necesario es elevado.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en fp16; GPUs consumer de 16 GB o más para cuantización.
- Cabe en GPU consumer: sí, en modelos con 16 GB o más (RTX 4080, 4090) usando cuantización.
- Opciones de despliegue: no se documentan; al ser safetensors compatible con transformers, cabría vLLM, TGI o llama.cpp previa conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BayesClue-Latent (este) | 4B (base Qwen3.5-4B) | No disponible | Razonamiento bayesiano con probing de logits | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo base generalista | No disponible | Hugging Face |
| Alternativas de calibración bayesiana | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables específicos en cuantificación de incertidumbre con probing de logits.

## Limitaciones y advertencias

- Repositorio privado de backup: el autor lo etiqueta como "private backup", con 0 descargas, lo que sugiere que no está pensado para uso general.
- Licencia "other": restricciones de uso comercial no especificadas; es necesario contactar con el autor.
- Sin idiomas declarados: no se garantiza soporte multilingüe.
- Sin pipeline de inferencia documentado: no hay instrucciones de uso directo más allá de la fusión de adaptadores.
- Dependencia de script específico de fusión: usar `verl.model_merger` produce una copia del base, lo que puede invalidar resultados si no se sigue el procedimiento del autor.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados.
- Limitaciones de contexto: no especificadas.
- Tamaño del repositorio (341,6 GB) puede dificultar su descarga y almacenamiento.
- Métricas reportadas por el autor sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/bayesclue/checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Script de fusión mencionado: `credal_verl08/remerge_sft_qwen35.py` (no se proporciona URL)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
