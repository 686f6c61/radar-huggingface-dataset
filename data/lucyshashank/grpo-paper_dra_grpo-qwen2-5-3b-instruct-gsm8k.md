# LucyShashank/grpo-paper_dra_grpo-qwen2.5-3b-instruct-gsm8k

## Resumen

`LucyShashank/grpo-paper_dra_grpo-qwen2.5-3b-instruct-gsm8k` es un checkpoint de ajuste fino por refuerzo (RLVR) del modelo base `Qwen/Qwen2.5-3B-Instruct`, publicado de forma automatica por la herramienta GRPO-Composer. El entrenamiento aplica una variante denominada `paper_dra_grpo` sobre el conjunto de datos GSM8K (problemas de matematicas escolares) y ha completado las 116 iteraciones previstas. Es, por tanto, un modelo de 3.397.103.616 parametros orientado a razonamiento aritmetico de dominio especifico.

Su relevancia es principalmente metodologica: sirve como artefacto reproducible de un pipeline GRPO (Group Relative Policy Optimization) con recompensa verificable sobre GSM8K, con metricas de entrenamiento y validacion registradas paso a paso. El checkpoint final alcanza un `reward/mean@1` de 0,706596 en validacion GSM8K y una longitud media de respuesta de 190,896 tokens.

No es un modelo de proposito general nuevo, sino un fine-tune experimental sobre Qwen2.5-3B-Instruct; la licencia y los idiomas no estan declarados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16; compatible con cuantizacion posterior via llama.cpp/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged bfloat16), config.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de la familia Qwen2 con 3.397.103.616 parametros. Sobre esa base se aplica un proceso de aprendizaje por refuerzo con recompensas verificables (RLVR) mediante GRPO, implementado con la libreria `verl` y la variante `paper_dra_grpo` de GRPO-Composer. El dataset de entrenamiento es el preset `gsm8k`, centrado en problemas de aritmetica de nivel escolar.

El entrenamiento se completo en 116 de 116 pasos. Las metricas finales registradas incluyen `actor/entropy` de 0,385801, `actor/kl_loss` de 0,543317, `actor/pg_loss` de 0,0057349, `actor/reg_term` de 0,271658, `critic/score/mean` de 0,763672 y `response_length/mean` de 190,896 tokens. El repositorio incluye ademas `training_metrics.csv` con el registro completo de metricas por paso y un directorio `_composer_resume/` con estado de dataloader y RNG/scheduler para reanudacion. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni detalles del algoritmo de recompensa.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de Qwen2.5-3B-Instruct.
- Razonamiento aritmetico y resolucion de problemas matematicos de estilo GSM8K, reforzado especificamente mediante RLVR.
- Generacion de cadenas de razonamiento paso a paso (la longitud media de respuesta registrada es de 190,896 tokens).
- Compatibilidad con `text-generation-inference` y endpoints compatibles segun los tags del repositorio.
- Carga directa mediante `AutoModelForCausalLM.from_pretrained` y despliegue en vLLM segun la model card.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de pipelines GRPO/RLVR: el checkpoint y su `training_metrics.csv` permiten reproducir y auditar la curva de recompensa y KL durante el entrenamiento, util para investigacion en RL con recompensas verificables.
- Resolucion de problemas matematicos escolares: el ajuste sobre GSM8K lo hace adecuado para generar soluciones paso a paso en tareas de aritmetica de primaria y secundaria.
- Tutoria educativa automatizada: puede explicar procedimientos aritmeticos en formato conversacional, aprovechando la base instruct de Qwen2.5-3B.
- Generacion de datos sinteticos de razonamiento: util para producir trazas de solucion etiquetadas que alimenten otros entrenamientos o evaluaciones.
- Baseline en experimentos de RL: sirve como punto de comparacion frente a otros checkpoints de la misma familia (`paper_dra_grpo` vs. variantes alternativas) sobre el mismo dataset.
- Despliegue ligero en entornos con recursos limitados: al ser un modelo de 3,4B en bfloat16, puede servirse en una unica GPU consumer con cuantizacion, por ejemplo para prototipos de asistente matematico.
- Pruebas de integracion con TGI y vLLM: los tags `text-generation-inference` y `endpoints_compatible` facilitan validar despliegues estandarizados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `val-core/openai/gsm8k/reward/mean@1` | 0,706596 |
| `critic/score/mean` | 0,763672 |
| `response_length/mean` | 190,896 tokens |
| `actor/entropy` | 0,385801 |
| `actor/kl_loss` | 0,543317 |
| `actor/pg_loss` | 0,0057349 |
| `actor/reg_term` | 0,271658 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,8 GB solo para pesos, mas overhead de activaciones y KV cache (del orden de 9-12 GB en funcion de la longitud de contexto).
- VRAM estimada con cuantizacion de 8 bits: alrededor de 3,5-4,5 GB; con 4 bits, aproximadamente 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX A6000 para uso individual.
- Compatible con GPU consumer: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM (mencionado en la model card), `transformers` con `AutoModelForCausalLM`, Text Generation Inference (tag `text-generation-inference`), y cuantizacion posterior con llama.cpp u Ollama no documentada en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LucyShashank/grpo-paper_dra_grpo-qwen2.5-3b-instruct-gsm8k` | 3,397B | no disponible | GSM8K reward 0,7066 | no disponible | Hugging Face (377 descargas) |
| `Qwen/Qwen2.5-3B-Instruct` (base) | 3,397B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Otros checkpoints GRPO-Composer sobre Qwen2.5-3B | ~3,4B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste RLVR se ha realizado exclusivamente sobre GSM8K, por lo que el rendimiento fuera de tareas aritmeticas puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como cualquier modelo de 3B, puede producir razonamientos plausibles pero incorrectos; no hay verificador integrado en inferencia.
- Licencia no declarada en los metadatos: antes de uso comercial es necesario consultar la licencia del modelo base `Qwen/Qwen2.5-3B-Instruct` en su repositorio original.
- Idiomas no declarados: no se garantiza un comportamiento multilingue mas alla del heredado del base.
- Longitud de contexto no documentada en esta ficha; debe consultarse la configuracion del modelo base.
- Checkpoint generado automaticamente por GRPO-Composer: no hay validacion humana de la calidad del ajuste ni documentacion de hiperparametros en la model card.
- El repositorio ocupa 81,5 GB, muy por encima del tamano de los pesos (3,4B en bfloat16, ~6,8 GB), debido a artefactos de reanudacion y logs; conviene revisar que ficheros se descargan.
- Uso en produccion: sin licencia explicita ni evaluacion independiente, se recomienda tratar el modelo como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_dra_grpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Libreria verl (mencionada en tags): no disponible en la informacion proporcionada
- GRPO-Composer: no disponible en la informacion proporcionada
- Paper de GRPO: no disponible en la informacion proporcionada
