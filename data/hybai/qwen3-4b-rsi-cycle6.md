# Hybai/qwen3-4b-rsi-cycle6

## Resumen

Qwen3-4B-RSI-Cycle6 es un adaptador LoRA de 132 MB (formato safetensors) publicado por el usuario Hybai sobre el modelo base Qwen/Qwen3-4B. Se trata de un checkpoint experimental de I+D entrenado mediante un bucle de mejora recursiva (Recursive Self-Improvement) de 6 ciclos con GRPO (Group Relative Policy Optimization) y un juez de rúbrica con base congelada, ejecutado en GPUs T4 de nivel gratuito (Kaggle).

El adaptador no modifica la arquitectura del modelo base, sino que ajusta sus pesos mediante QLoRA en 4 bits NF4 con rango 16 y alpha 32. El objetivo declarado es mejorar el razonamiento lógico del modelo base; el autor reporta una mejora de +1,0 puntos porcentuales en `acc_norm` sobre `arc_challenge` (0-shot, 100 muestras) y una corrección cualitativa en un acertijo de deducción lógica de tres lógicos.

Su relevancia ahora es limitada pero ilustrativa: es un ejemplo reproducible de entrenamiento por auto-mejora sobre un modelo de 4B en hardware modesto, con documentación honesta sobre sus limitaciones (evaluación sobre 100 muestras, 90 pasos de optimización totales, 0 descargas y 0 likes en el momento de la ficha). No debe considerarse un modelo listo para producción, sino una prueba de concepto de un pipeline de RSI con GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible el conteo exacto; el adaptador LoRA ocupa 132 MB en safetensors y el modelo base Qwen3-4B tiene 4B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; el adaptador se distribuye en safetensors (el base puede cuantizarse segun las opciones de Qwen3-4B) |
| Idiomas soportados | No disponible en la informacion proporcionada (hereda los del base Qwen3-4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Modelo base | Qwen/Qwen3-4B |
| Libreria | peft |
| Tamano del repo | 0.1 GB |
| Hyperparametros LoRA | r=16, lora_alpha=32, beta=0.04 |
| Metodo de entrenamiento | GRPO con juez de rubrica con base congelada, 6 ciclos RSI, 90 pasos de optimizacion |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-4B, un transformer decoder-only de 4B parametros. El entrenamiento emplea QLoRA con cuantizacion 4-bit NF4 del modelo base, rango LoRA r=16 y lora_alpha=32. El proceso sigue un bucle de Recursive Self-Improvement de 6 ciclos en el que un "Challenger" de auto-juego genera propuestas y un juez de rubrica con base congelada puntua las salidas, optimizando la politica con GRPO (beta=0.04). En total se completaron 90 pasos de optimizacion.

La innovacion principal es metodologica: demuestra un ciclo completo de auto-mejora con juicio automatizado sobre un modelo de 4B en GPUs T4 gratuitas. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases adicionales de RLHF o DPO fuera del propio GRPO.

## Capacidades

- Generacion de texto y razonamiento general heredados de Qwen3-4B.
- Razonamiento logico multi-rama: el autor reporta que corrige una suposicion falsa del base en un acertijo de contradiccion de tres logicos.
- Razonamiento con etiquetas think, heredado del modelo base Qwen3-3-4B.
- Soporte de tool calling y function calling: no documentado de forma especifica para el adaptador (heredado del base si Qwen3-4B lo soporta).
- Capacidades multilingues: no documentadas; depende del base.
- Capacidades agenticas y multi-step reasoning: el entrenamiento con GRPO apunta a razonamiento, pero no hay evaluacion especifica de agentes.

## Casos de uso

- Prueba de concepto de pipelines de auto-mejora: sirve para validar un bucle RSI con juez congelado y GRPO sobre un modelo de 4B antes de escalar a modelos mayores o datasets propios.
- Investigacion academica sobre GRPO y rúbricas automatizadas: el adaptador y su receta (r=16, alpha=32, beta=0.04) son reproducibles en T4 y sirven de referencia metodologica.
- Evaluacion comparativa de adaptadores logicos: permite medir el delta frente al base en tareas de deduccion logica con `lm-evaluation-harness`.
- Experimentos de razonamiento de bajo coste: puede ejecutarse en GPUs consumer en cuantizacion 4-bit para explorar mejoras de razonamiento en entornos sin presupuesto de entrenamiento.
- Prototipado de jueces de rúbrica: el juez congelado usado en el entrenamiento puede reutilizarse para evaluar otros adaptadores LoRA.
- Docencia y formacion: caso real de QLoRA + GRPO + RSI con documentacion de limitaciones, adecuado para talleres de fine-tuning.

## Benchmarks y rendimiento

El unico benchmark publicado en la informacion disponible es `arc_challenge` (0-shot, limit=100, dtype=float16) con `lm-evaluation-harness`:

| Modelo | acc | acc_norm | Delta (acc_norm) |
|---|---|---|---|
| Qwen/Qwen3-4B (base) | 53,0% (±5,0%) | 51,0% (±5,0%) | — |
| Hybai/qwen3-4b-rsi-cycle6 | 53,0% (±5,0%) | 52,0% (±5,0%) | +1,0% |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Los intervalos de confianza (±5,0%) son amplios por el limite de 100 muestras, por lo que la mejora de +1,0% no es estadisticamente significativa.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 132 MB; el modelo base Qwen3-4B en float16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion 4-bit (NF4/GGUF Q4) alrededor de 2,5-3,5 GB.
- GPU recomendadas: el entrenamiento se realizo en T4 gratuitas de Kaggle; para inferencia, cualquier GPU con >= 8 GB en fp16 o >= 4 GB en 4-bit (RTX 3060 12 GB, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en RTX 3060/4060 Ti 16 GB o superiores en fp16, y en GPUs de 4-6 GB en cuantizacion 4-bit.
- Opciones de despliegue: PEFT + transformers (uso documentado por el autor); conversion experimental a GGUF para llama.cpp/Ollama; vLLM/TGI requeriria fusionar previamente el adaptador con el base con `merge_and_unload`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. Como referencia cualitativa, el adaptador se compara implicitamente con su propio base Qwen/Qwen3-4B, con el que comparte arquitectura y licencia Apache-2.0 pero que no presenta adaptador adicional.

| Aspecto | Hybai/qwen3-4b-rsi-cycle6 | Qwen/Qwen3-4B (base) |
|---|---|---|
| Parametros | 4B + adaptador LoRA 132 MB | 4B |
| Contexto | No disponible | No disponible en esta ficha |
| arc_challenge acc_norm | 52,0% (±5,0%) | 51,0% (±5,0%) |
| Licencia | Apache-2.0 | Apache-2.0 |
| Despliegue | Requiere cargar base + adaptador con PEFT | Directo |

## Limitaciones y advertencias

- Entrenamiento experimental con solo 6 ciclos y 90 pasos de optimizacion; no es un checkpoint robusto ni validado en produccion.
- Evaluacion sobre 100 muestras con intervalos de ±5,0%, por lo que la mejora de +1,0% no es concluyente.
- Riesgo de sobreajuste al juez de rúbrica congelado y a las tareas de self-play; puede degradar capacidades fuera del dominio de entrenamiento.
- No hay evaluacion de sesgos, alucinacion ni de tareas multilingues.
- Requiere cargar el modelo base Qwen/Qwen3-4B y aplicar el adaptador con PEFT; no es un modelo autocontenido.
- Licencia Apache-2.0 en el adaptador, pero el uso comercial debe verificar tambien las condiciones del modelo base.
- 0 descargas y 0 likes en el momento de la ficha; sin senales de adopcion ni mantenimiento.
- No se documentan longitudes de contexto, idiomas ni cuantizaciones oficiales del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Hybai/qwen3-4b-rsi-cycle6
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
