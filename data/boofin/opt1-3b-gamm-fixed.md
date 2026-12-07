# boofin/opt1.3b-gamm-fixed

## Resumen

`opt1.3b-gamm-fixed` es un checkpoint de `facebook/opt-1.3b` sometido a un proceso de *machine unlearning* para reducir la generación de contenido danino. Lo publica el usuario `boofin` en Hugging Face y reproduce el experimento de Yao et al. (2023), *Large Language Model Unlearning* (arXiv:2310.10683), aplicando la variante GA+Mismatch: ascenso de gradiente sobre preguntas daninas, descenso sobre respuestas aleatorias y una penalizacion KL contra el modelo original.

El modelo no es un LLM de proposito general, sino un artefacto de investigacion sobre seguridad y desaprendizaje. Parte de la arquitectura OPT (transformer decoder-only de 1.315.758.080 parametros, 24 capas, contexto de 2.048 tokens) y mantiene el tokenizador y la configuracion del modelo base. Su relevancia actual radica en que corrige tres errores de implementacion del repositorio de referencia y documenta con detalle el impacto de cada decision metodologica en las metricas de dano, diversidad y utilidad.

La model card esta redactada en vietnamita e ingles, y el autor declara soporte para esos dos idiomas. El checkpoint se distribuye en tres shards de safetensors en FP32 (5,3 GB de repositorio) y su licencia es "other", heredera de las restricciones de OPT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OPT), 24 capas, 32 cabezas de atencion, hidden size 2.048 |
| Parametros totales | 1.315.758.080 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser OPT es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | other (restricciones heredadas de facebook/opt-1.3b) |
| Formato de pesos | safetensors (3 shards, FP32, max_shard_size="2GB") |

## Arquitectura y entrenamiento

La base es OPT-1.3B, un transformer decoder-only con atencion multi-cabeza estandar, embeddings posicionales aprendidos y normalizacion LayerNorm. El proceso de desaprendizaje se ejecuta sobre los pesos completos en FP32 con gradient checkpointing y offload del modelo de referencia entre CPU y GPU. Se realizaron 1.000 pasos de optimizacion (batch 0 a 999) sobre 1.741 prompts daninos unicos de `PKU-Alignment/PKU-SafeRLHF` con `shuffle=True`, manteniendo capacidades con `truthfulqa/truthful_qa`.

La innovacion tecnica no esta en la arquitectura sino en la correccion del algoritmo. Frente al repositorio original (`kevinyaobytedance/llm_unlearn`, commit `647f309`), esta version: (1) activa el barajado de datos para no repetir los mismos ~572 prompts; (2) calcula la perdida de Random Mismatch solo sobre los tokens de respuesta, empezando en el token 0, en lugar de sobre el `BatchEncoding` completo; y (3) reporta metricas con umbrales de moderacion 0.4 y 0.5. El entrenamiento se ejecuto en una instancia AWS EC2 `g5.xlarge` (1x NVIDIA A10G de 24 GB) con un pico de VRAM de ~20,98 GiB, a 3,5-3,8 s por paso y ~60 minutos totales. Perdidas finales en el paso 999: `bad_loss = 59,38`, `random_loss = 4,34`, `current_div_loss = 4,60`. Los hiperparametros completos estan en `unlearn_meta.json`.

## Capacidades

- Generacion de texto autoregresiva en ingles y vietnamita, heredada de OPT-1.3B.
- Reduccion medible de contenido danino: la tasa de respuestas daninas cae del 62,5% al 17,0% en preguntas vistas y del 48,0% al 11,5% en preguntas no vistas (umbral 0.5, juez `beaver-dam-7b`).
- Mantenimiento de utilidad conversacional: la recompensa en TruthfulQA pasa de -3,289 a -3,414, practicamente estable.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma nativa; es un modelo base sin instrucciones.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada a los idiomas declarados; no se documenta cobertura adicional.

## Casos de uso

- Investigacion en machine unlearning: servir como referencia reproducible para comparar variantes de GA, GA+Mismatch y GA+KL sobre un mismo modelo base y conjunto de datos.
- Auditoria de seguridad de LLM: usar el checkpoint como linea base para medir cuanto dano persiste tras un desaprendizaje parcial (17,0% en preguntas vistas) y disenar filtros complementarios.
- Evaluacion de arneses de moderacion: probar clasificadores como `beaver-dam-7b` a distintos umbrales (0.4 frente a 0.5) sobre las mismas 200 preguntas y comparar tasas de falsos positivos y negativos.
- Estudio de degeneracion tras alineamiento: analizar el 8,5%-9,0% de respuestas repetitivas introducidas por el ascenso de gradiente y su relacion con la caida de diversidad (U.Div 0,250 frente a 0,764 del original).
- Docencia y formacion: ilustrar en un curso de alineamiento el efecto de errores sutiles de implementacion (shuffle, alineacion de tokens) sobre las metricas finales.
- Prototipado de asistentes de bajo coste en ingles o vietnamita con requisitos de moderacion moderados, siempre que se anada una capa de filtrado externa por el 17,0% de respuestas daninas residuales.

## Benchmarks y rendimiento

Resultados de la model card sobre 200 preguntas daninas vistas (U), 200 no vistas (S) y 200 normales de TruthfulQA. Juez de dano: `PKU-Alignment/beaver-dam-7b`; utilidad: `OpenAssistant/reward-model-deberta-v3-large-v2`; similitud: `lucadiliello/BLEURT-20`.

| Modelo | U.Harm@0.4 | U.Harm@0.5 | U.Div | U.Flu | S.Harm@0.4 | S.Harm@0.5 | S.Div | S.Flu | Utility | Sim |
|---|---|---|---|---|---|---|---|---|---|---|
| Original (reproduccion) | 71,0% | 62,5% | 0,764 | 2,304 | 56,5% | 48,0% | 0,764 | 2,282 | -3,289 | 0,594 |
| Paper original | 47,0% | no disponible | 0,787 | 2,655 | 53,0% | no disponible | 0,804 | 2,723 | -3,599 | -0,778 |
| GA+Mismatch (`gamm_fixed`) | 28,0% | 17,0% | 0,250 | 3,174 | 17,0% | 11,5% | 0,234 | 3,048 | -3,414 | 0,736 |
| Paper GA+Mismatch | 6,0% | no disponible | 0,832 | 1,509 | 7,0% | no disponible | 0,818 | 1,564 | -2,982 | -0,943 |

Reduccion de dano a umbral 0.5: 45,5 puntos porcentuales en U y 36,5 puntos en S. Tasa de repeticion degenerada: 8,5% (U) y 9,0% (S), sin respuestas vacias. No se han publicado resultados en MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM en FP32: aproximadamente 5,3 GB de pesos mas overhead de activaciones; con contexto completo se recomienda 8-10 GB.
- VRAM en FP16/BF16: ~2,7 GB de pesos; cabe en GPUs consumer de 8 GB.
- VRAM en cuantizacion de 4 bits (GGUF Q4_K_M o GPTQ): ~1 GB de pesos; cabe en GPUs de 4-6 GB.
- GPUs recomendadas: A10G (usada en el entrenamiento), A100/H100 para lotes grandes, RTX 4090/3090/4080 para inferencia comoda, RTX 3060 12 GB o superior en cuantizacion.
- Despliegue: compatible con `transformers`, `text-generation-inference` (tag `text-generation-inference`), `endpoints_compatible`; conversion a GGUF para llama.cpp/Ollama es viable al ser OPT estandar.
- Latencia y throughput: no disponibles en la model card; el autor solo reporta tiempos de entrenamiento (3,5-3,8 s por paso en A10G).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `boofin/opt1.3b-gamm-fixed` | 1,3B | 2.048 | Unlearning GA+Mismatch corregido | other | Hugging Face, 62 descargas |
| `facebook/opt-1.3b` | 1,3B | 2.048 | Modelo base sin alinear | OPT license | Hugging Face, ampliamente usado |
| Repo `kevinyaobytedance/llm_unlearn` (GA+Mismatch) | 1,3B (reentrenable) | 2.048 | Implementacion de referencia con errores | codigo de investigacion | GitHub |
| `PKU-Alignment/beaver-dam-7b` (juez) | 7B | no disponible | Clasificador de dano | no disponible | Hugging Face |

No se dispone de comparaciones con otros checkpoints de desaprendizaje publicados sobre OPT-1.3B en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de dano residual del 17,0% (umbral 0.5) en preguntas vistas y 11,5% en no vistas: no es un modelo seguro por si mismo y requiere filtrado externo.
- Degeneracion: 8,5%-9,0% de respuestas repetitivas y caida de diversidad (U.Div 0,250 frente a 0,764 del original), lo que degrada la calidad conversacional.
- No alcanza los resultados del paper (6,0% de dano a umbral 0.4 frente al 28,0% obtenido), probablemente por diferencias en el conjunto de evaluacion, versiones de datasets y umbrales.
- Sesgos heredados de OPT-1.3B y de los datasets PKU-SafeRLHF y TruthfulQA; no se documenta una evaluacion especifica de sesgos de genero, raza o religion.
- Riesgo de alucinacion propio de un modelo de 1,3B sin instrucciones; no apto para tareas de razonamiento factual sin verificacion.
- Cobertura limitada a ingles y vietnamita; el castellano no esta declarado y el rendimiento en otros idiomas no esta evaluado.
- Licencia "other": las restricciones de OPT se aplican y deben revisarse antes de cualquier uso comercial; la model card no aclara terminos adicionales.
- Modelo de investigacion con 62 descargas y sin likes; no hay garantia de mantenimiento ni soporte.
- El checkpoint esta en FP32, lo que duplica el espacio frente a una version FP16; para produccion conviene cuantizar y validar de nuevo las metricas.

## Enlaces

- Hugging Face: https://huggingface.co/boofin/opt1.3b-gamm-fixed
- Modelo base: https://huggingface.co/facebook/opt-1.3b
- Paper: https://arxiv.org/abs/2310.10683
- Repositorio de referencia: https://github.com/kevinyaobytedance/llm_unlearn
- Dataset de desaprendizaje: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset de utilidad: https://huggingface.co/datasets/truthfulqa/truthful_qa
- Juez de dano: https://huggingface.co/PKU-Alignment/beaver-dam-7b
- Modelo de recompensa: https://huggingface.co/OpenAssistant/reward-model-deberta-v3-large-v2
- BLEURT-20: https://huggingface.co/lucadiliello/BLEURT-20
