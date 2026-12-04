# auditdpo/qwen3-0.6b-easy-len-50-dpo

## Resumen

auditdpo/qwen3-0.6b-easy-len-50-dpo es un checkpoint afinado mediante DPO (Direct Preference Optimization) sobre el modelo Qwen3-0.6B, partiendo del checkpoint SFT auditdpo/qwen3-0.6b-sft. Lo publica el usuario auditdpo como parte del proyecto de investigacion audit_dpo, alojado en GitHub, cuyo objetivo es auditar el comportamiento de modelos pequenos sometidos a optimizacion de preferencias, incluyendo metricas de longitud, verbosidad y precision por longitud normalizada.

Se trata de una variante experimental de apenas 596 millones de parametros, pensada para reproducibilidad de experimentos (seed 42, dataset auditdpo/train con 30.340 pares de preferencia) mas que para uso en produccion. Su interes radica en que expone de forma transparente las metricas de entrenamiento y validacion del proceso DPO, algo poco habitual en checkpoints publicados.

La relevancia actual es acotada: sirve como referencia para quienes investigan el efecto del DPO sobre la longitud de las respuestas y el sesgo de verbosidad en modelos pequenos de la familia Qwen3, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), no se detalla variante exacta |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen3-0.6B (transformer decoder-only de la familia Qwen3), aunque la model card no detalla capas, dimensiones ni atencion. Sobre ese checkpoint SFT (auditdpo/qwen3-0.6b-sft, commit 110743850a1f64398f941e530b1511172a367d6d) se aplica una etapa de DPO con el dataset auditdpo/train (variante easylen50_dpo, commit 170c3d02551571b22eea2c667e5f73d2b1eb18e0), compuesto por 30.340 pares de preferencia.

Los hiperparametros declarados son beta 0.01, learning rate 8e-07, batch efectivo 128 y seed 42. Las metricas de entrenamiento y validacion reportadas son: perdida DPO media de entrenamiento 0.468627, perdida DPO de validacion 0.699874, precision de recompensa en validacion 0.6355, precision normalizada por longitud 0.652, perplejidad de la respuesta elegida 5.43213, tasa de descarte de la respuesta elegida 0.9485 y brecha de precision por verbosidad de -0.06089. No se especifica composicion del dataset, numero de tokens de entrenamiento ni si hubo etapas adicionales de RLHF.

## Capacidades

- Generacion de texto autoregresiva heredada de Qwen3-0.6B.
- Razonamiento basico y respuesta a instrucciones, condicionado por el afinado SFT previo y el DPO posterior.
- Capacidad multilingue: no documentada en la model card; se desconoce el alcance real.
- Tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking: no documentado; la model card no menciona etiquetas think.
- Vision o audio: no soportado (modelo de texto).

## Casos de uso

- Investigacion sobre DPO y sesgo de longitud: el checkpoint permite reproducir el experimento easylen50_dpo con seed 42 y comparar la brecha de precision por verbosidad (-0.06089) frente a otras variantes del proyecto audit_dpo.
- Auditoria de modelos pequenos: util para estudiar como el DPO altera la tasa de descarte de respuestas elegidas (0.9485) y la perplejidad (5.43213) en modelos de menos de 600 millones de parametros.
- Baseline en experimentos academicos: sirve como punto de comparacion controlado frente a otros checkpoints DPO del mismo repositorio y mismo dataset.
- Pruebas de pipelines de evaluacion: al ser un modelo pequeno y con pesos safetensors, se puede cargar rapidamente con transformers para validar harness de evaluacion de preferencias.
- Prototipado educativo: permite ilustrar el flujo SFT -> DPO con hiperparametros y metricas concretas en docencia o talleres.
- Generacion de texto de bajo coste en entornos de laboratorio: con 596 millones de parametros puede ejecutarse en hardware modesto para pruebas de integracion, sin expectativas de calidad de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del entrenamiento DPO:

| Metrica | Valor |
|---|---|
| Perdida DPO media de entrenamiento | 0.468627 |
| Perdida DPO de validacion | 0.699874 |
| Precision de recompensa en validacion | 0.6355 |
| Precision normalizada por longitud | 0.652 |
| Perplejidad de la respuesta elegida | 5.43213 |
| Tasa de descarte de la respuesta elegida | 0.9485 |
| Brecha de precision por verbosidad | -0.06089 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,2 GB solo para pesos (596 millones de parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,6-0,8 GB; en 4 bits, alrededor de 0,4-0,5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM deberia ser suficiente en bf16; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores sin problema. GPU de datacenter (A100, H100) no necesarias.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada de los ultimos anos e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: transformers (snippet oficial de la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint y requeririan conversion a GGUF u otros formatos no publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| auditdpo/qwen3-0.6b-easy-len-50-dpo | 596 M | no disponible | Apache 2.0 | Checkpoint DPO experimental, metricas de auditoria publicadas |
| Qwen3-0.6B (base oficial) | ~0,6 B | no disponible en esta ficha | Apache 2.0 | Modelo base de la familia Qwen3, sin afinado DPO |
| auditdpo/qwen3-0.6b-sft | no disponible | no disponible | Apache 2.0 (presumible) | Checkpoint SFT previo al DPO, mismo repositorio |

La comparacion con modelos de mayor tamano (por ejemplo, Qwen3 de 1,7 B o 4 B) no procede por diferencias de escala; no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no esta pensado para produccion ni para tareas de alta exigencia.
- Calidad limitada por el tamano: con 596 millones de parametros, la capacidad de razonamiento, codigo y matematicas es reducida frente a modelos mayores.
- Riesgo de alucinacion: inherente a modelos de este tamano y no evaluado en la model card.
- Sesgos: no documentados; el dataset auditdpo/train no describe su composicion ni su procedencia.
- Idiomas: no se especifica que idiomas cubre; el soporte multilingue no esta garantizado.
- Contexto: la longitud de contexto no esta publicada; no se debe asumir la del Qwen3-0.6B original sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint derivado conviene revisar tambien las condiciones del modelo base Qwen3.
- Metricas de validacion modestas: precision de recompensa de 0.6355 y precision normalizada por longitud de 0.652 indican que el DPO no logra separar con claridad preferencias en validacion.
- Brecha de verbosidad negativa (-0.06089): sugiere que el modelo puede favorecer respuestas mas cortas o con sesgo de longitud, un efecto a tener en cuenta si se usa para generar texto.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K): no se puede comparar objetivamente con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-0.6b-easy-len-50-dpo
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-0.6b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del proyecto audit_dpo: https://github.com/IvanDobrovolsky/audit_dpo
- Modelo base de la familia Qwen3 (referencia): https://huggingface.co/Qwen/Qwen3-0.6B
