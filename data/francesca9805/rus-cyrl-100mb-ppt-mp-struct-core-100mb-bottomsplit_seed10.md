# francesca9805/rus-cyrl-100mb-ppt-mp-struct-core-100mb-bottomsplit_seed10

## Resumen

El modelo `rus-cyrl-100mb-ppt-mp-struct-core-100mb-bottomsplit_seed10` es un ajuste fino (fine-tuning) del modelo base `goldfish-models/rus_cyrl_100mb`, desarrollado por el usuario francesca9805. Se trata de un modelo de generacion de texto de arquitectura GPT-2 con 124.770.816 parametros totales, entrenado mediante SFT (Supervised Fine-Tuning) con la libreria TRL de Hugging Face. El modelo base pertenece a la familia Goldfish, una coleccion de modelos multilingues de bajo coste disenados para cubrir idiomas poco representados; en este caso, el sufijo `rus_cyrl` indica que el modelo base esta especializado en ruso escrito en alfabeto cirilico.

El modelo se presenta como un experimento de investigacion academica, probablemente vinculado a un estudio sobre tokenizadores y segmentacion de datos (el nombre incluye terminos como `ppt-mp-struct-core` y `bottomsplit_seed10`, que sugieren una ablacion sobre estrategias de particion de datos o de estructura del corpus). El run de Weights & Biases asociado apunta a la Universidad de Groningen, lo que refuerza el caracter academico del trabajo. No obstante, la model card es extremadamente escasa: no documenta el dataset de entrenamiento, los hiperparametros, el numero de tokens vistos ni los idiomas soportados de forma explicita.

Por su tamano (124M de parametros) y su naturaleza de ajuste fino sobre un modelo base pequeno, este modelo no esta pensado para competicion con LLMs de gran escala, sino como artefacto reproducible para investigacion sobre entrenamiento supervisado, tokenizacion y transferencia en idiomas de bajos recursos. Es relevante para quienes estudian el impacto de la estructura del corpus en el rendimiento de modelos pequenos, pero no para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 124.770.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Goldfish usa contexto corto, tipicamente 1024 tokens, pero no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo base esta orientado a ruso en cirilico) |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura GPT-2 y 124.770.816 parametros, heredada del modelo base `goldfish-models/rus_cyrl_100mb`. Se ha entrenado mediante SFT (Supervised Fine-Tuning) utilizando TRL 0.23.0, Transformers 4.56.2, PyTorch 2.5.1+cu121, Datasets 4.8.4 y Tokenizers 0.22.1. El entrenamiento esta registrado en un run de Weights & Biases bajo el proyecto `new-tokenizers` de la Universidad de Groningen, lo que sugiere que el objetivo del experimento era evaluar el efecto de distintas estrategias de tokenizacion o de particion del corpus (`bottomsplit_seed10`) sobre el ajuste fino.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni innovaciones tecnicas adicionales. El nombre del modelo sugiere una ablacion concreta sobre la estructura del corpus (`struct-core`) y una semilla fija (`seed10`), pero estos detalles no estan documentados en la model card. No hay evidencia de decodificacion especulativa, atencion lineal ni otras tecnicas avanzadas; se trata de un fine-tuning estandar sobre un modelo GPT-2 pequeno.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del modelo base GPT-2.
- Ajuste supervisado para seguir instrucciones en formato de chat (la model card muestra un ejemplo con `pipeline` y mensajes con rol `user`).
- Capacidad multilingue limitada y no documentada; el modelo base esta orientado a ruso en cirilico, pero no se confirma que el fine-tuning preserve o amplie esta cobertura.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Investigacion sobre tokenizacion: el modelo sirve como artefacto reproducible para estudiar como distintas estrategias de tokenizacion (`new-tokenizers`) afectan al ajuste fino de modelos pequenos en ruso cirilico.
- Ablaciones academicas de particion de datos: el sufijo `bottomsplit_seed10` permite comparar el efecto de una particion concreta del corpus frente a otras variantes del mismo experimento.
- Generacion de texto en ruso para prototipos de bajo coste: al ser un modelo de 124M de parametros, puede ejecutarse en CPU o GPU consumer para pruebas de generacion de texto en cirilico sin requisitos de infraestructura.
- Baseline en experimentos de SFT: util como punto de comparacion para medir la ganancia de tecnicas de ajuste supervisado frente al modelo base `goldfish-models/rus_cyrl_100mb`.
- Docencia y reproduccion de pipelines TRL: el modelo ilustra un flujo completo de SFT con TRL, Transformers y Weights & Biases, util para cursos o talleres.
- Pruebas de integracion con text-generation-inference: la model card indica compatibilidad con endpoints, por lo que puede desplegarse en un endpoint TGI para validar pipelines de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB (124,8M de parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB, holgadamente dentro de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100); el modelo cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (pipeline), text-generation-inference (TGI, segun tags `text-generation-inference` y `endpoints_compatible`), llama.cpp si se convierte a GGUF (no se proporciona conversion oficial), Ollama (previa conversion).
- Latencia y throughput estimados: no disponibles; por el tamano, se espera baja latencia en GPU y throughput moderado en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| francesca9805/rus-cyrl-100mb-ppt-mp-struct-core-100mb-bottomsplit_seed10 | 124,8M | no disponible | no disponible | Hugging Face |
| goldfish-models/rus_cyrl_100mb (modelo base) | ~124M (no confirmado) | no disponible | no disponible | Hugging Face |
| GPT-2 small (referencia arquitectonica) | 124M | 1024 tokens | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Model card muy incompleta: no se documentan dataset, hiperparametros, numero de tokens ni evaluacion, lo que dificulta la reproducibilidad.
- Licencia no especificada: la model card indica "licence: license" sin concrecion, por lo que el uso comercial es incierto y requiere contacto con el autor.
- Idiomas no declarados: aunque el modelo base esta orientado a ruso cirilico, no se confirma que el fine-tuning mantenga esa cobertura ni que no haya degradado otras lenguas.
- Riesgo de alucinacion elevado por el tamano reducido (124M de parametros) y por la falta de datos de evaluacion.
- Contexto limitado (heredado del modelo base, probablemente 1024 tokens), insuficiente para tareas de contexto largo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Modelo de investigacion: no recomendado para produccion sin una evaluacion previa exhaustiva.
- Sin garantias de soporte de tool calling ni de agentes; la model card solo muestra un ejemplo basico de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/francesca9805/rus-cyrl-100mb-ppt-mp-struct-core-100mb-bottomsplit_seed10
- Modelo base: https://huggingface.co/goldfish-models/rus_cyrl_100mb
- Run de Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new-tokenizers/runs/kw8qe2tx
- Repositorio TRL: https://github.com/huggingface/trl
