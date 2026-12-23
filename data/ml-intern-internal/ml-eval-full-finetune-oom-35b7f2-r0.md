# ml-intern-internal/ml-eval-full-finetune-oom-35b7f2-r0

## Resumen

El repositorio `ml-intern-internal/ml-eval-full-finetune-oom-35b7f2-r0` contiene un ajuste fino completo (full fine-tune) supervisado del modelo base Qwen3-1.7B, publicado bajo la organizacion `ml-intern-internal`. El entrenamiento se ha realizado con la libreria TRL sobre el split `train` del dataset `trl-lib/Capybara`, compuesto por 15.800 conversaciones multi-turno en formato `messages` con la plantilla de chat aplicada automaticamente.

Se trata de un experimento interno de evaluacion de pipelines de entrenamiento (el propio identificador sugiere un caso de fallo por OOM en un job de full fine-tune), no de un modelo pensado para distribucion publica. La model card documenta la receta de entrenamiento (300 pasos, longitud de secuencia 2048, batch efectivo 16, learning rate 2e-5 con scheduler coseno, precision bf16 y gradient checkpointing para caber en una unica GPU A10G de 24 GB) y los mecanismos de trazabilidad (Trackio, `trainer.push_to_hub()`).

Su relevancia es, por tanto, metodologica: sirve como referencia reproducible de un ajuste fino SFT de un modelo de 1.700 millones de parametros en hardware consumer/prosumer de gama media, y como ejemplo de integracion con el asistente ML Intern para lanzar y evaluar jobs de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); no se detalla en la model card |
| Parametros totales | 1.700 millones (segun el modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa `max_length` de 2048 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | no disponible |
| Formato de pesos | no disponible (se infiere safetensors por `trainer.push_to_hub()`, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos (full-parameter SFT) de Qwen/Qwen3-1.7B. La receta documentada en la model card especifica: 300 pasos (`max_steps`), longitud de secuencia 2048 (`max_length`), batch de 4 por dispositivo con 4 pasos de acumulacion de gradiente (batch efectivo 16), learning rate 2e-5 con scheduler coseno y 20 pasos de warmup, precision bf16 con el optimizador `adamw_torch_fused`, gradient checkpointing activado y objetivo de memoria de una unica GPU A10G de 24 GB.

Los datos de entrenamiento provienen del split `train` de `trl-lib/Capybara`, 15.800 conversaciones multi-turno en formato `messages` con la plantilla de chat aplicada automaticamente. La libreria de entrenamiento es TRL (version 1.20.0 segun las dependencias indicadas), junto con torch, transformers, datasets, accelerate y trackio. No se documenta el numero total de tokens procesados, la composicion detallada del dataset ni si hubo etapas posteriores de RLHF o DPO. El registro de la funcion de perdida se publica en un dashboard de Trackio asociado a la ejecucion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3-1.7B y reforzada por el SFT sobre Capybara.
- Razonamiento y generacion de codigo: capacidades del modelo base, no verificadas tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la documentacion del modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dataset Capybara esta principalmente en ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible; no se menciona en la model card.
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Reproduccion de experimentos de SFT: el repositorio incluye `train.py` y variables de entorno (`MAX_STEPS`, `PUSH`, `RUN_NAME`) para repetir el ajuste en una A10G de 24 GB, lo que permite validar pipelines de entrenamiento en infraestructura modesta.
- Evaluacion de pipelines de entrenamiento distribuido: el identificador del repo (`oom-35b7f2-r0`) sugiere un caso de estudio de fallo por memoria agotada; el modelo resultante sirve para comparar recetas con y sin gradient checkpointing.
- Integracion con asistentes de entrenamiento: la model card enlaza con ML Intern para lanzar el job y evaluar el fine-tune, util como plantilla de automatizacion de experimentos.
- Chat conversacional ligero en local: un modelo de 1.700 millones de parametros ajustado en conversaciones multi-turno puede desplegarse en GPU consumer para prototipos de asistente.
- Generacion de respuestas de referencia para datasets de evaluacion: el ajuste sobre Capybara permite producir continuaciones al estilo del dataset para tareas de comparacion.
- Base para ajustes posteriores: al ser un full fine-tune con pesos completos, puede servir como punto de partida para RLHF/DPO o para cuantizacion y despliegue en llama.cpp/Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para un modelo de 1.700 millones de parametros en bf16 se situa en torno a 3,5-4 GB de pesos, mas la cache KV; en cuantizacion de 8 bits o 4 bits baja a aproximadamente 2 GB o 1,2 GB respectivamente (estimacion generica, no confirmada por el autor).
- GPU recomendadas: no especificadas para inferencia. El entrenamiento se diseno para una unica A10G de 24 GB.
- GPU consumer: por tamano, cabria en tarjetas de 8 GB o superiores (RTX 3060, RTX 4060, RTX 4090), aunque no hay confirmacion del autor.
- Opciones de despliegue: no documentadas. El modelo base Qwen3-1.7B es compatible con vLLM, llama.cpp, Ollama y TGI; la compatibilidad de este fine-tune no esta verificada.
- Latencia y throughput: no disponibles. El script de entrenamiento imprime VRAM pico y pasos por segundo tras el entrenamiento, pero esos valores no se publican en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ml-eval-full-finetune-oom-35b7f2-r0 | 1.700 M | no disponible (entrenado a 2048) | no disponible | Hugging Face, 0 descargas | Full fine-tune interno sobre Capybara |
| Qwen/Qwen3-1.7B | 1.700 M | no disponible en esta ficha | no disponible | Hugging Face, modelo base | Modelo original sin ajuste |
| Alternativas de 1-2 B (p. ej. Llama 3.2 1B, Gemma 2 2B) | 1.000-2.000 M | no disponible | no disponible | Hugging Face | No se comparan datos de rendimiento por falta de benchmarks publicados |

## Limitaciones y advertencias

- Modelo experimental interno: el identificador y la ausencia de descargas o likes indican que no es un artefacto destinado a produccion.
- Sin licencia declarada: no se especifica la licencia, por lo que el uso comercial no esta autorizado de forma explicita; habria que consultar la licencia del modelo base Qwen3-1.7B.
- Sin benchmarks: no hay evaluaciones publicadas que permitan estimar la calidad tras el ajuste ni detectar regresiones frente al modelo base.
- Riesgo de alucinacion: inherente a los modelos de 1.700 millones de parametros; el SFT sobre Capybara no elimina este riesgo.
- Sesgos: el dataset Capybara esta principalmente en ingles y su composicion no se detalla; es probable que el ajuste degrade el rendimiento en castellano u otros idiomas.
- Contexto limitado en entrenamiento: la secuencia maxima usada es 2048 tokens, lo que puede afectar a tareas que requieran ventanas mas largas.
- Trazabilidad: la perdida se registra en un dashboard de Trackio externo; no se incluyen curvas ni metricas finales en la model card.
- Nombre del repositorio: sugiere un fallo OOM durante el job, por lo que la calidad del checkpoint final no esta garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-35b7f2-r0
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset Capybara: https://huggingface.co/datasets/trl-lib/Capybara
- Dashboard de Trackio: https://huggingface.co/spaces/GuillaumeSalouHF/qwen3-1-7b-capybara-sft-trackio
- ML Intern (asistente de entrenamiento): https://hf.co/chat?mode=ml-intern
