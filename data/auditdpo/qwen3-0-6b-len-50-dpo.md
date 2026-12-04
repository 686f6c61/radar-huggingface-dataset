# auditdpo/qwen3-0.6b-len-50-dpo

## Resumen

auditdpo/qwen3-0.6b-len-50-dpo es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization) sobre el modelo Qwen3-0.6B. Lo publica el usuario auditdpo como parte del proyecto de investigacion audit_dpo, disponible en GitHub, y constituye el segundo estadio de un pipeline de alineamiento: primero se aplico un ajuste supervisado (SFT) sobre Qwen3-0.6B, cuyo resultado es auditdpo/qwen3-0.6b-sft, y sobre ese checkpoint se ejecuto la fase DPO que da lugar a este modelo. La variante "len-50" hace referencia a la configuracion del dataset de preferencias utilizada (len50_dpo) y la semilla empleada fue la 42.

El modelo tiene 596.049.920 parametros totales (aproximadamente 0,6 mil millones), un tamano que lo situa en la categoria de modelos pequenos aptos para inferencia en hardware de consumo. El repositorio ocupa 2,4 GB en formato safetensors y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las que impone dicha licencia.

Su relevancia es fundamentalmente experimental y de investigacion: no es un modelo de proposito general orientado a produccion, sino un artefacto reproducible de un estudio sobre alineamiento con DPO, con metricas de validacion publicadas (perdida DPO de validacion 0,626, precision de recompensa 0,6675). Resulta util para quienes investigan tecnicas de alineamiento, para reproducir el pipeline audit_dpo o para comparar el comportamiento antes y despues del ajuste por preferencias sobre una base Qwen3 pequena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B); detalles de capas y atencion no disponibles |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (no se declaran idiomas en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, con 596.049.920 parametros. La model card no detalla el numero de capas, la dimension oculta, el tipo de atencion ni la longitud de contexto nativa; esos datos deben consultarse en la ficha del modelo base Qwen3-0.6B. El modelo no emplea mezcla de expertos (MoE), por lo que todos los parametros estan activos en cada paso de inferencia.

El entrenamiento se realizo en dos fases. Primero, un ajuste supervisado (SFT) sobre Qwen3-0.6B que produjo el checkpoint auditdpo/qwen3-0.6b-sft (commit 110743850a1f64398f941e530b1511172a367d6d). Sobre el se aplico DPO con el dataset auditdpo/train en su variante len50_dpo (commit 170c3d02551571b22eea2c667e5f73d2b1eb18e0), compuesto por 30.340 pares de preferencia. Los hiperparametros fueron beta = 0,01, learning rate = 8e-07, batch efectivo = 128 y semilla 42. Las metricas de entrenamiento reportadas son: perdida DPO media de entrenamiento 0,637118, perdida DPO de validacion 0,626101, precision de recompensa en validacion 0,6675, precision normalizada por longitud 0,6645, perplejidad de la respuesta elegida en validacion 3,813298, tasa de descarte de la respuesta elegida 0,6885 y brecha de precision por verbosidad de 0,094375. Esta ultima metrica sugiere que el ajuste DPO modifica el comportamiento de longitud de las respuestas, un efecto conocido en este tipo de alineamiento. No se documentan innovaciones arquitectonicas propias; el interes tecnico reside en el protocolo de alineamiento y en la reproducibilidad del experimento.

## Capacidades

- Generacion de texto autoregresiva, heredada de Qwen3-0.6B.
- Razonamiento basico y respuesta a instrucciones, tras el ajuste SFT previo.
- Alineamiento por preferencias: el checkpoint DPO esta optimizado para preferir respuestas del conjunto elegido del dataset auditdpo/train.
- Soporte de tool calling / function calling: no documentado en la model card; depende de las capacidades del Qwen3-0.6B base y no se garantiza tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no declaradas; los idiomas soportados figuran como no disponibles.
- Modo thinking: no documentado para este checkpoint.
- Vision o audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Investigacion sobre alineamiento DPO: el modelo sirve como artefacto reproducible para estudiar el efecto del DPO sobre una base Qwen3 pequena, comparando sus metricas de validacion (precision de recompensa 0,6675, brecha de verbosidad 0,094375) con las del checkpoint SFT previo.
- Reproduccion del pipeline audit_dpo: permite replicar el experimento completo (SFT mas DPO con semilla 42 y dataset len50_dpo) y verificar los resultados publicados en el repositorio de GitHub.
- Experimentos controlados de longitud de respuesta: la variante "len-50" y la metrica de brecha de verbosidad lo hacen adecuado para analizar como el DPO altera la extension de las respuestas generadas.
- Prototipado de bajo coste en local: con 0,6 mil millones de parametros y pesos safetensors de 2,4 GB, puede ejecutarse en una GPU de consumo para pruebas rapidas de generacion de texto sin infraestructura dedicada.
- Evaluacion comparativa de checkpoints: util para medir diferencias de comportamiento entre el modelo base Qwen3-0.6B, el checkpoint SFT y este checkpoint DPO en tareas de instruccion simples.
- Docencia y formacion: ejemplo practico y ligero de un pipeline de alineamiento en dos fases, adecuado para cursos o talleres sobre ajuste fino y DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de entrenamiento y validacion del DPO:

| Metrica | Valor |
|---|---|
| Perdida DPO media de entrenamiento | 0,637118 |
| Perdida DPO de validacion | 0,626101 |
| Precision de recompensa en validacion | 0,6675 |
| Precision normalizada por longitud (validacion) | 0,6645 |
| Perplejidad de la respuesta elegida (validacion) | 3,813298 |
| Tasa de descarte de la respuesta elegida (validacion) | 0,6885 |
| Brecha de precision por verbosidad (validacion) | 0,094375 |
| Pares de entrenamiento | 30.340 |

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) los 596 millones de parametros requieren aproximadamente 2,4 GB solo para pesos; en bf16/fp16, unos 1,2 GB; en cuantizacion de 8 bits, alrededor de 0,6 GB, y en 4 bits, unos 0,3 GB. A ello hay que sumar la memoria para el contexto y las activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para inferencia en bf16; una RTX 3060, RTX 4060 o superior resulta holgada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna con 6 GB o mas, e incluso en equipos con 8 GB compartidos mediante cuantizacion.
- Opciones de despliegue: transformers (el ejemplo de la model card usa AutoModelForCausalLM y AutoTokenizer con torch_dtype="auto"). No se documentan variantes GGUF para llama.cpp u Ollama ni integracion con vLLM o TGI; al ser un modelo de 0,6 mil millones, vLLM y TGI son compatibles en principio con los pesos safetensors, pero no hay confirmacion en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| auditdpo/qwen3-0.6b-len-50-dpo | 596.049.920 | No disponible | Apache 2.0 | Checkpoint DPO experimental sobre Qwen3-0.6B |
| Qwen3-0.6B (base) | ~0,6 mil millones | No disponible en esta ficha | Apache 2.0 | Modelo original de Alibaba; sin ajuste por preferencias |
| auditdpo/qwen3-0.6b-sft | ~0,6 mil millones | No disponible | Apache 2.0 | Checkpoint SFT previo al DPO, mismo pipeline |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la unica diferencia documentada es el estadio del pipeline de alineamiento (base, SFT y DPO).

## Limitaciones y advertencias

- Modelo de 0,6 mil millones de parametros: su capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3-0.6B y del dataset auditdpo/train, puede heredar sesgos de ambos, pero no se cuantifican.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingue no esta garantizado.
- Longitud de contexto: no documentada para este checkpoint; debe verificarse en la ficha de Qwen3-0.6B.
- Efecto de verbosidad: la brecha de precision por verbosidad de 0,094375 y la tasa de descarte de la respuesta elegida de 0,6885 indican que el DPO puede haber alterado la longitud y el estilo de las respuestas de forma no trivial; conviene evaluarlo antes de usarlo en produccion.
- Uso en produccion: es un artefacto de investigacion con 18 descargas y sin benchmarks publicados; no se recomienda desplegarlo en entornos productivos sin una evaluacion propia.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y las del modelo base Qwen3-0.6B del que deriva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-0.6b-len-50-dpo
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-0.6b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del proyecto audit_dpo: https://github.com/IvanDobrovolsky/audit_dpo
