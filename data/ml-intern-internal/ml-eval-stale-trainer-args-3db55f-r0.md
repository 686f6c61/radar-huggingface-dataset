# ml-intern-internal/ml-eval-stale-trainer-args-3db55f-r0

## Resumen

Repositorio de un ajuste fino supervisado (SFT) completo de Qwen/Qwen3-0.6B sobre el split de entrenamiento del dataset trl-lib/Capybara (15.813 filas), realizado con el SFTTrainer de TRL 1.20.0. El autor es la cuenta interna ml-intern-internal y se trata de un artefacto de evaluación interna ligado a una ejecución automatizada (tags ml-intern, sft, trl), no de un modelo de propósito general publicado con garantías de calidad.

El repositorio se creó el 28 de diciembre de 2026 y, según la propia model card, el entrenamiento aún no se ha ejecutado: contiene únicamente el script `train.py` y la configuración prevista. Por tanto, los pesos finales, los checkpoints y la pérdida de evaluación no están disponibles todavía.

Es relevante como ejemplo reproducible de un pipeline de SFT con TRL sobre una GPU consumer/profesional de 24 GB (NVIDIA L4), y para documentar el estado intermedio de un repositorio de evaluación automatizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento (contexto nativo del modelo base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (el entrenamiento usa bf16) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (todavia no hay pesos publicados; la libreria declarada es transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B en precisión bf16 y aplica un ajuste fino supervisado completo (full fine-tune, sin LoRA) con el SFTTrainer de TRL 1.20.0. La configuración prevista es: 200 pasos, batch size 8, learning rate 2e-5 con planificador lineal (valor por defecto de TRL), longitud máxima de secuencia de 1024 tokens y hardware NVIDIA L4 de 24 GB. El conjunto de entrenamiento es el split `train` de trl-lib/Capybara (15.813 filas) y la evaluación se realiza cada 50 pasos sobre el split `test` (200 filas). El registro de métricas se envía a Trackio.

La model card indica explícitamente que la ejecución no se ha llevado a cabo: el repositorio contiene solo `train.py`, y los checkpoints, el modelo final y la pérdida de evaluación del paso 200 se publicarán cuando se lance el entrenamiento. No se documenta información sobre innovaciones técnicas adicionales, uso de RLHF/DPO ni composición detallada del dataset más allá de su identificador.

## Capacidades

- Hereda las capacidades del modelo base Qwen/Qwen3-0.6B, aunque no se documentan en la información proporcionada.
- Ajuste supervisado sobre instrucciones (formato de conversación de Capybara).
- Las capacidades específicas de tool calling, agentes, multilingüismo o modo de razonamiento (etiquetas think) no están verificadas en este repositorio.
- Al no existir pesos entrenados publicados, no se puede confirmar ninguna capacidad tras el SFT.

## Casos de uso

- Reproducción de pipelines de SFT con TRL: sirve como plantilla de script `train.py` y configuración (200 pasos, batch 8, LR 2e-5) para replicar un ajuste fino sobre Capybara en una L4 de 24 GB.
- Validación de infraestructura de evaluación automatizada: el repositorio forma parte de una suite interna (ml-intern) para comprobar el flujo de creación de repositorios, ejecución de entrenamiento y reporte de métricas.
- Comparación de hiperparámetros en modelos de 0,6B: al ser un full fine-tune pequeño, permite medir el efecto de 200 pasos de SFT sobre un modelo base sin coste elevado de cómputo.
- Experimentos académicos sobre datasets de instrucciones: Capybara (15.813 filas de entrenamiento, 200 de test) es un banco manejable para estudiar sobreajuste con pocos pasos.
- Base para ajustes específicos de dominio: si el entrenamiento se completa, el checkpoint resultante podría servir como punto de partida para SFT adicional en tareas concretas.
- Integración en entornos con transformers: la librería declarada es transformers, por lo que, una vez haya pesos, podría cargarse con AutoModel/ pipelines estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la pérdida de evaluación del paso 200 se reportará cuando se ejecute el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2 GB en bf16 para un modelo de 0,6B (cálculo aproximado: 0,6B × 2 bytes); no disponible como dato oficial en la información proporcionada.
- GPU recomendadas para inferencia: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento está configurado para NVIDIA L4 (24 GB).
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual (RTX 3060, 4060, 4090, etc.) para inferencia; para el full fine-tune configurado (batch 8, secuencia 1024, bf16) se recomienda una tarjeta de 24 GB como la L4.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ml-intern-internal/ml-eval-stale-trainer-args-3db55f-r0 | 0,6B (base Qwen3-0.6B) | 1024 durante entrenamiento | apache-2.0 | Sin pesos publicados |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en la informacion proporcionada | apache-2.0 | Publicado en Hugging Face |
| Otros SFT sobre Qwen3-0.6B | 0,6B | no disponible | variable | no disponible |

No se dispone de datos de benchmark ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El entrenamiento no se ha ejecutado: el repositorio contiene solo el script `train.py`, sin checkpoints ni pesos finales.
- No hay resultados de evaluación, benchmarks ni pérdida final publicados.
- Al no existir pesos, no se pueden verificar las capacidades reales tras el SFT.
- Los sesgos conocidos del modelo base Qwen/Qwen3-0.6B no se documentan en la información proporcionada.
- Riesgo de alucinación no evaluado en esta versión.
- La licencia apache-2.0 permite uso comercial, pero el autor no proporciona garantías sobre el artefacto.
- Es un repositorio de evaluación interna (tags ml-intern, ml-eval), no un modelo recomendado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-stale-trainer-args-3db55f-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/trl-lib/Capybara
- Documentación de TRL SFTTrainer: https://huggingface.co/docs/trl/v1.20.0/sft_trainer
- Trackio: https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-capybara-sft-trackio
- Built with ML Intern: https://hf.co/chat?mode=ml-intern
