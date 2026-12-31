# auditdpo/qwen3-0.6b-confirmed-flipped-dpo

## Resumen

`auditdpo/qwen3-0.6b-confirmed-flipped-dpo` es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization) sobre el modelo Qwen3 de 0,6 mil millones de parametros. Lo publica el usuario `auditdpo` como parte del proyecto de investigacion `audit_dpo`, cuyo objetivo es auditar el comportamiento de los modelos durante el entrenamiento por preferencias: en concreto, este checkpoint se entrena con pares "confirmed flipped", es decir, pares dificiles cuyas etiquetas se han invertido respecto a la preferencia mayoritaria de tres jueces (entre ellos Llama 3.3 70B).

El modelo parte del checkpoint SFT `auditdpo/qwen3-0.6b-sft` y se entrena con 43.804 pares de preferencia del dataset `auditdpo/train`, con beta 0,01, learning rate 8e-07 y batch efectivo de 128. Es relevante ahora porque el repositorio de `audit_dpo` estudia como los modelos pequenos responden a senales de preferencia contradictorias o invertidas, un fenomeno directamente relacionado con el sesgo de verbosidad y la fiabilidad de los pipelines de RLHF/DPO.

Se trata de un artefacto de investigacion con licencia Apache 2.0 y pesos en formato safetensors (596.049.920 parametros en total, 2,4 GB de repositorio). No es un modelo de proposito general listo para produccion, sino una pieza experimental para analizar el efecto de las etiquetas invertidas en el ajuste por preferencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del entrenamiento documentados por el autor:

| Parametro | Valor |
|---|---|
| Checkpoint SFT base | `auditdpo/qwen3-0.6b-sft` @ `110743850a1f64398f941e530b1511172a367d6d` |
| Dataset | `auditdpo/train` (`confirmedflipped_dpo`) @ `bc22e074a8bb084f78ab90e1bf8745c876ea10a4` |
| Pares de entrenamiento | 43.804 |
| Beta / LR / batch efectivo | 0,01 / 8e-07 / 128 |
| Semilla | 42 |
| Loss DPO media de entrenamiento | 0,490583 |
| Loss DPO de validacion | 0,648191 |
| Precision de recompensa en validacion | 0,658 |
| Precision normalizada por longitud en validacion | 0,6645 |
| Perplejidad del elegido en validacion | 5,011889 |
| Tasa de caida del elegido en validacion | 0,912 |
| Diferencia de precision por verbosidad en validacion | 0,01955 |

## Arquitectura y entrenamiento

El checkpoint se construye sobre Qwen3-0.6B, un transformer decoder-only con 596 millones de parametros, afinado primero con SFT (`auditdpo/qwen3-0.6b-sft`) y despues con DPO. El entrenamiento DPO usa 43.804 pares de preferencia con los hiperparametros indicados: beta 0,01, learning rate 8e-07, batch efectivo 128 y semilla 42.

La particularidad metodologica del proyecto `audit_dpo` esta en la construccion de los pares. Solo se incluye un par dificil cuando tres jueces (uno de ellos Llama 3.3 70B) coinciden en preferir la misma respuesta, y en ese caso las etiquetas se invierten cuando la respuesta preferida era la rechazada. Un "par dificil" se define como aquel que la mitad de los pares ordenados por dificultad segun el rango publicado por Selective DPO con Qwen2.5-7B senala como mas complejo. El autor aclara que ningun texto de salida de Llama forma parte de los datos de entrenamiento y que los pesos son de Qwen3 bajo Apache 2.0; la mencion a Llama 3.3 se refiere unicamente a que actuo como juez y a su licencia aplicable.

## Capacidades

- Generacion de texto autoregresiva sobre la base Qwen3-0.6B.
- Soporte de modo de razonamiento mediante etiquetas think, heredado de la arquitectura Qwen3.
- Capacidad multilingue potencial derivada del modelo base, aunque no se documentan idiomas concretos en la informacion disponible.
- Soporte de tool calling y function calling: no documentado en la model card de este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint de investigacion.
- Vision y audio: no disponibles.
- Capacidad especifica del checkpoint: respuesta a senales de preferencia invertidas en pares de alta dificultad, orientada al analisis del sesgo de verbosidad y la estabilidad del DPO.

## Casos de uso

- Auditoria de pipelines DPO: servir como punto de comparacion frente al checkpoint SFT original para medir cuanto cambian las respuestas cuando se invierten las etiquetas de los pares mas dificiles.
- Investigacion sobre sesgo de verbosidad: el autor reporta un "gap" de precision por verbosidad de 0,01955 en validacion, por lo que el checkpoint permite reproducir y ampliar experimentos sobre preferencia por respuestas largas.
- Analisis de robustez con jueces LLM: evaluar como un modelo de 0,6B se comporta cuando las etiquetas preferidas provienen de un consenso de jueces (Llama 3.3 70B incluido) y se invierten.
- Docencia y formacion en RLHF/DPO: los hiperparametros y metricas publicadas (beta, LR, precision de recompensa, perplejidad) permiten reproducir un flujo completo de DPO con datos y checkpoints intermedios identificados por commit.
- Validacion de metodologias de curacion de datasets: comprobar el efecto de reetiquetar pares dificiles en un modelo pequeno antes de escalar la tecnica a modelos de mayor tamano.
- Investigacion sobre tasas de caida del ejemplo elegido: la metrica de "chosen drop rate" de 0,912 en validacion sugiere utilidad para estudiar cuanto se aleja el modelo de las preferencias seleccionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas son las de entrenamiento y validacion del proceso DPO:

| Metrica | Valor |
|---|---|
| Mean train DPO loss | 0,490583 |
| Val DPO loss | 0,648191 |
| Val reward accuracy | 0,658 |
| Val length-norm accuracy | 0,6645 |
| Val chosen perplexity | 5,011889 |
| Val chosen drop rate | 0,912 |
| Val verbosity accuracy gap | 0,01955 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto corto, un total del orden de 2 a 3 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,6 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 0,3 a 0,4 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura; tambien A100 y H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer y en CPU con cuantizacion ligera; tambien en Apple Silicon.
- Opciones de despliegue: al publicarse solo en safetensors, la via directa es `transformers` con `AutoModelForCausalLM.from_pretrained` y `torch_dtype="auto"`, tal como indica el autor. No se documentan conversiones listas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| auditdpo/qwen3-0.6b-confirmed-flipped-dpo | 596 M | no disponible | SFT + DPO con pares invertidos (43.804) | apache-2.0 | Hugging Face |
| Qwen3-0.6B | 596 M | no disponible en esta ficha | Preentrenamiento y postentrenamiento de Qwen Team | apache-2.0 | Hugging Face |
| auditdpo/qwen3-0.6b-sft | 596 M | no disponible | SFT, checkpoint base de este modelo | apache-2.0 | Hugging Face |

No se dispone de modelos comparables en la misma tarea especifica (auditoria de DPO con etiquetas invertidas), por lo que la comparativa se limita a la familia Qwen3-0.6B.

## Limitaciones y advertencias

- Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa publicada.
- El entrenamiento invierte deliberadamente etiquetas de preferencia en pares de alta dificultad, por lo que el modelo puede reproducir preferencias contrarias a las esperadas y no debe usarse como asistente general sin evaluacion previa.
- La tasa de caida del ejemplo elegido en validacion (0,912) indica un alejamiento considerable de las respuestas preferidas del dataset; conviene analizarla antes de cualquier uso posterior.
- Riesgo de alucinacion propio de un modelo de 0,6B parametros; no se documentan mitigaciones.
- No se documentan idiomas soportados, longitud de contexto ni evaluaciones de sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de la licencia de Qwen3 y, en la documentacion del proceso, se menciona Llama 3.3 como juez con su propia licencia; no hay salida de Llama en los datos de entrenamiento segun el autor.
- No se publican formatos cuantizados ni configuraciones de despliegue listas para produccion (vLLM, llama.cpp, Ollama, TGI).
- La documentacion no incluye pipeline declarado en el Hub ni ejemplos de prompt de chat; el adaptador de plantilla de Qwen3 debe aplicarse manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-0.6b-confirmed-flipped-dpo
- Repositorio del proyecto audit_dpo: https://github.com/IvanDobrovolsky/audit_dpo
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-0.6b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Licencia de Llama 3.3 (mencionada en la model card): https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE
