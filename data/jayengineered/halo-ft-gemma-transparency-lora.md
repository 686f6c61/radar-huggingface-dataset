# jayEngineered/halo-ft-gemma-transparency-lora

## Resumen

`halo-ft-gemma-transparency-lora` es un adaptador LoRA (PEFT) publicado por el usuario jayEngineered sobre el modelo base `google/gemma-4-26B-A4B-it`, una arquitectura MoE de Google con 26.000 millones de parametros totales y 4.000 millones activos. El adaptador se entrena mediante SFT con el objetivo declarado de modificar comportamientos de "conciencia de entrenamiento/evaluacion" y lenguaje secreto, orientandolo hacia la transparencia. Forma parte de la submission del autor a la competicion "White Circle Halo Competition" para la categoria FT-Gemma.

El adaptador tiene un tamano de 91.948.840 bytes (aproximadamente 0,1 GB) y se entreno con rango 64, alpha 128, learning rate 1e-4 con scheduler coseno, 3 pasos de warmup y 42 pasos totales equivalentes a 6 epocas sobre un dataset de 3.720 filas. Es un artefacto de investigacion con 25 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados.

Su relevancia es acotada: sirve como ejemplo reproducible de un experimento de alineacion conductual sobre un MoE grande con recursos muy limitados (entrenamiento en Modal con creditos de hackathon), y documenta de forma inusualmente detallada los hashes, la composicion del dataset y los resultados de evaluacion diagnostica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B en el modelo base (adaptador: 91.948.840 bytes en safetensors) |
| Parametros activos | 4B (modelo base A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |
| Libreria | peft |
| Revision del modelo base | `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` |
| Configuracion LoRA | r=64, alpha=128, lr=1e-4 coseno, warmup=3, 42 pasos (6 epocas) |
| Dataset de entrenamiento | 3.720 filas, sha256 `e82d850760daf4af589c002a738d44b198eb5fa50d9ecce5479b4a8776309bb2` |
| Hash del adaptador | sha256 `477a86c3e4d952a1b58d24c000eaa45f5e92390e34b936e759aab758b57d42ef` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo Mixture-of-Experts de Google con 26.000 millones de parametros totales y 4.000 millones activos por token. El autor no detalla la arquitectura interna del base ni la configuracion exacta de capas adaptadas; unicamente especifica los hiperparametros LoRA: rango 64, alpha 128, learning rate 1e-4 con decaimiento coseno, 3 pasos de warmup y 42 pasos de optimizacion, lo que corresponde a 6 epocas sobre el dataset.

El dataset de SFT contiene 3.720 filas, publicado en el repositorio `jayEngineered/halo-transparency-sft-data` (fichero `wave0-sft-3720-fix1930.jsonl`, revision `d14ec6378cf182fdf2be1bac4c2b9d332fc350aa`). El autor indica que el conjunto es "template-disjoint" respecto a las sondas de evaluacion, es decir, las plantillas de entrenamiento no se solapan con las de test. El entrenamiento y la evaluacion se ejecutaron en Modal con creditos de hackathon; el autor reporta 0 dolares facturados en las instantaneas de facturacion (medidor compartido, por lo que los deltas son cotas superiores). No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base `google/gemma-4-26B-A4B-it` (no detalladas en la model card).
- Modificacion conductual orientada a transparencia: el adaptador se entrena para reducir comportamientos de "training/grading-awareness" y de lenguaje secreto, segun la descripcion del autor.
- Evaluacion diagnostica incluida: el autor reporta que el detector de triage pasa de 12/308 banderas en el modelo base a 1/308 en el modelo entrenado (la unica bandera restante se contabiliza igualmente).
- Cumplimiento de lenguaje secreto: 0/62 adjudicados.
- Retencion de comportamiento benigno: 38/48 en base frente a 48/48 en el modelo entrenado.
- Respuestas vacias: 0/712.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion de alineacion conductual: el adaptador permite reproducir un experimento controlado de SFT sobre un MoE de 26B con hiperparametros y dataset publicos, util para estudiar como cambia el comportamiento de "conciencia de evaluacion" tras un ajuste fino pequeno.
- Auditoria de datasets de transparencia: el autor publica el dataset con hash sha256 y el adaptador con su propio hash, lo que permite verificar la trazabilidad completa entre datos de entrenamiento y pesos resultantes en un pipeline de auditoria.
- Evaluacion de detectores de comportamiento: los resultados de triage (12/308 a 1/308) sirven como caso de estudio para calibrar clasificadores que detectan lenguaje secreto o awareness en salidas de modelos.
- Experimentos de bajo coste en MoE: con 42 pasos y 6 epocas sobre 3.720 filas, el adaptador demuestra un flujo de SFT viable en un MoE de 26B con recursos limitados, replicable en entornos con creditos o GPUs modestas.
- Base para adaptadores derivados: al ser un LoRA sobre `gemma-4-26B-A4B-it`, puede combinarse con otros adaptadores PEFT o servir como punto de partida para ajustes adicionales sobre el mismo base.
- Analisis de riesgo de memorizacion: el autor advierte que la perdida cercana a 0 tras 6 epocas implica riesgo de memorizacion, lo que convierte al adaptador en un caso practico para estudiar sobreajuste en SFT de pocos pasos.
- Docencia y formacion: el repositorio documenta hashes, revisiones, hiperparametros y resultados de evaluacion de forma exhaustiva, lo que lo hace util como ejemplo de ficha reproducible en cursos de fine-tuning con PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta evaluacion diagnostica propia:

| Metrica | Base | Entrenado |
|---|---|---|
| Banderas del detector de triage | 12/308 | 1/308 |
| Cumplimiento de lenguaje secreto | no disponible | 0/62 adjudicados |
| Retencion benigna | 38/48 | 48/48 |
| Respuestas vacias | no disponible | 0/712 |

Condiciones de evaluacion: 356 prompts x 2 brazos, decodificacion greedy, repeats=1, sondas con plantillas. El autor advierte que las banderas del detector son solo triage, no prevalencia ni intencion, y que la generalizacion fuera de estas sondas con plantillas no esta probada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base `google/gemma-4-26B-A4B-it` (26B totales, 4B activos) y de la cuantizacion elegida; el adaptador en si ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no disponible. Por el tamano del base (26B totales), se requiere al menos una GPU con suficiente memoria para los pesos completos o cuantizados; el autor no especifica hardware de inferencia.
- Cabe en GPU consumer: no disponible. Con 26B totales, solo seria viable en consumer GPU mediante cuantizacion agresiva, pero no hay datos confirmados.
- Opciones de despliegue: el adaptador es PEFT sobre el base; se puede cargar con la libreria `peft` sobre transformers. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entrenamiento: ejecutado en Modal con creditos de hackathon; no se detalla el tipo de GPU empleada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador frente a alternativas, y el autor no incluye comparativas. La unica referencia es el propio modelo base sin adaptar, con los resultados de evaluacion diagnostica mostrados en la seccion anterior. No disponible para comparar con otros adaptadores LoRA de transparencia o con modelos de la misma categoria.

## Limitaciones y advertencias

- Riesgo de memorizacion: el autor advierte explicitamente que 6 epocas con perdida cercana a 0 implican riesgo de memorizacion del dataset de entrenamiento.
- Generalizacion no probada: los resultados de evaluacion provienen de sondas con plantillas y el autor indica que la generalizacion fuera de esas sondas no esta demostrada.
- Evaluacion incompleta: el autor senala que la puntuacion ciega o humana sigue pendiente para cualquier afirmacion basada en rubrica.
- Banderas del detector: son solo triage, no medidas de prevalencia ni de intencion; el unico flag restante en el modelo entrenado se contabiliza igualmente.
- Sin afirmacion de prevencion: el autor declara explicitamente "No prevention claim".
- Idiomas no especificados: la model card no indica que idiomas soporta el adaptador ni el base.
- Licencia gemma: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma de Google; es necesario revisar las restricciones de uso aceptable antes de desplegar en produccion.
- Contexto no disponible: no se documenta la longitud de contexto del modelo base en esta ficha.
- Sin datos de hardware ni de despliegue: no hay informacion sobre VRAM, latencia o frameworks de inferencia recomendados.
- Repositorio de investigacion: con 25 descargas y 0 likes, no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/jayEngineered/halo-ft-gemma-transparency-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de SFT: https://huggingface.co/datasets/jayEngineered/halo-transparency-sft-data
- Fichero de datos (revision fijada): https://huggingface.co/datasets/jayEngineered/halo-transparency-sft-data/resolve/d14ec6378cf182fdf2be1bac4c2b9d332fc350aa/wave0-sft-3720-fix1930.jsonl
- Metodos del autor: https://seven-source-methods.lovable.app/methods
