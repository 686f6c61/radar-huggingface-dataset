# cbmusetti/reward-model-english_with_ties

## Resumen

`reward-model-english_with_ties` es un modelo de recompensa (reward model) de tipo pairwise desarrollado por cbmusetti en el contexto de una tesis sobre generacion de humor con aprendizaje por refuerzo. Dado un texto de noticia y dos chistes candidatos, el modelo puntua cada chiste de forma que el preferido por humanos recibe una recompensa mayor. Se construye sobre `roberta-base` como encoder y anade una cabeza de clasificacion para el scoring escalar.

La variante implementada, `RewardModelWithTies`, emplea un esquema Bradley-Terry con un umbral de empate aprendido, de modo que las parejas igual de graciosas se tratan como empates en lugar de forzar una preferencia estricta. El modelo se distribuye como un checkpoint estandar de `transformers` de clasificacion de secuencias, junto con un pequeno wrapper de configuracion que restaura la longitud maxima y el umbral de empate exactos con los que fue entrenado.

El modelo es relevante como pieza de infraestructura para pipelines de RLHF aplicados a generacion creativa (humor), y como ejemplo de reward model con manejo explicito de empates. Su alcance es limitado: solo ingles, dominio especifico de chistes sobre noticias y un conjunto de evaluacion pequeno (2298 pares de test).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa) con cabeza de clasificacion para reward pairwise (Bradley-Terry con umbral de empate aprendido) |
| Parametros totales | no disponible (basado en `roberta-base`, aproximadamente 125 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_length` de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de `transformers` de clasificacion de secuencias) |

## Arquitectura y entrenamiento

El modelo parte de `roberta-base` y anade una cabeza de reward sobre la representacion del encoder. La variante `RewardModelWithTies` implementa un esquema Bradley-Terry modificado con un umbral de empate aprendido: en lugar de asumir que una de las dos opciones es siempre preferida, el modelo puede asignar recompensas practicamente iguales a pares considerados igual de graciosos. La entrada combina el texto de la noticia y el chiste candidato, con una longitud maxima de 256 tokens.

El entrenamiento se realizo sobre 3405 pares de train y 2298 pares de test (split con semilla 42), conservando los empates. La configuracion final proviene de una busqueda de hiperparametros con Optuna (mejor trial: numero 5, objetivo validado en cruz 0.4745) con `batch_size` 128, dropout 0.1108, learning rate del encoder 1.559e-05, learning rate de la cabeza 0.0004479, 4 epocas, estrategia de congelacion `last_6`, decaimiento de learning rate por capa 0.9045, scheduler coseno, `warmup_ratio` 0.05086 y `weight_decay` 0. El modelo final es un ensemble de 3 semillas (42, 43, 44) reentrenadas sobre el split de train completo, promediando las recompensas entre miembros.

## Capacidades

- Scoring pairwise de chistes: dada una noticia y dos chistes, asigna una recompensa escalar a cada uno.
- Deteccion de empates: umbral aprendido que permite tratar pares igual de graciosos como empates.
- Uso como reward model en pipelines de RLHF o RL para generacion de humor.
- Evaluacion de preferencias humanas en tareas de generacion creativa en ingles.
- Salida escalar agregada mediante ensemble de 3 semillas para reducir varianza.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue: no, solo ingles.

## Casos de uso

- Entrenamiento por refuerzo de generadores de chistes: el modelo actua como funcion de recompensa en un bucle de RL, puntuando cada chiste generado frente a la noticia de entrada y guiando la politica del generador hacia salidas preferidas por humanos.
- Filtrado y ranking de candidatos en produccion editorial: dado un lote de chistes generados para una noticia, el modelo ordena por recompensa y permite seleccionar los mejores antes de revision humana.
- Evaluacion automatica de sistemas de generacion de humor: sirve como metrica de preferencia en experimentos academicos, complementando evaluaciones humanas con un proxy reproducible.
- Investigacion sobre manejo de empates en reward models: el umbral aprendido permite estudiar como tratar preferencias no estrictas, un caso poco cubierto en la literatura de RLHF.
- Construccion de datasets de preferencias: el modelo puede pre-etiquetar pares y priorizar cuales requieren anotacion humana, reduciendo coste de anotacion.
- Baseline en tesis y proyectos academicos: al ser un checkpoint pequeno sobre `roberta-base`, es adecuado como referencia reproducible en experimentos de alineamiento con recursos limitados.

## Benchmarks y rendimiento

Metricas del ensemble en el conjunto de test (2298 pares), segun la model card:

| Modelo | non_tied_preference_accuracy | three_way_accuracy | tie_recall | tie_precision | eval_loss | mean_margin |
|---|---|---|---|---|---|---|
| RewardModelWithTies_seed_42 | 0.5518 | 0.4482 | 0.002299 | 1 | 1.043 | 0.03508 |
| RewardModelWithTies_seed_43 | 0.5706 | 0.4634 | 0 | no disponible | 1.041 | 0.04882 |
| RewardModelWithTies_seed_44 | 0.5625 | 0.4565 | 0 | no disponible | 1.042 | 0.04538 |
| seeds_mean | 0.5616 | 0.456 | 0.0007663 | 1 | 1.042 | 0.04309 |
| seeds_std | 0.007696 | 0.006225 | 0.001084 | 0 | 0.0007847 | 0.005839 |
| RewardModelWithTies_ensemble | 0.5695 | 0.4617 | 0 | no disponible | 1.04 | 0.04309 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 0.5-1 GB en fp32 para un modelo basado en `roberta-base` con contexto de 256 tokens; el repositorio ocupa 4.6 GB por incluir multiples checkpoints (best trial y ensemble).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, ampliamente, incluidas GPUs de gama baja y portatiles.
- Opciones de despliegue: `transformers` con el wrapper del repositorio de la tesis; tambien es posible exportar a ONNX o TorchScript para servir el encoder. No se documenta soporte nativo en vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un encoder de ~125 M de parametros con secuencias de 256 tokens, la latencia por par es del orden de milisegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reward-model-english_with_ties | ~125 M (roberta-base) | 256 tokens | Reward pairwise con empates, dominio humor | MIT | Hugging Face |
| Reward models genericos sobre RoBERTa (p. ej. variantes de reward modeling de la comunidad) | ~125 M | variable | Bradley-Terry estandar sin empates | variable | Hugging Face |
| Reward models sobre LLMs grandes (p. ej. series 7B-70B) | 7B-70B | 4K-128K | Preferencias generales multi-dominio | variable | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Rendimiento moderado: la precision de preferencia en pares no empatados ronda 0.56-0.57, solo ligeramente por encima del azar (0.5), lo que limita su fiabilidad como reward model en produccion.
- Deteccion de empates practicamente nula: `tie_recall` es 0 o proximo a 0 en todas las semillas, por lo que el umbral aprendido apenas identifica empates reales.
- Dominio muy restringido: entrenado exclusivamente con chistes sobre noticias en ingles; no generaliza a otros dominios ni idiomas.
- Solo ingles: no soporta castellano ni otros idiomas.
- Contexto limitado a 256 tokens, insuficiente para noticias largas o chistes extensos.
- Riesgo de sobreajuste al conjunto pequeno de entrenamiento (3405 pares) y de sesgos derivados de la fuente de anotacion de preferencias.
- No es un modelo generativo: no produce texto, solo puntuaciones; requiere integrarse con un generador y el codigo de la tesis para cargar el wrapper correctamente.
- Licencia MIT: permite uso comercial, pero el rendimiento limitado desaconseja su uso directo en produccion sin validacion adicional.
- La carga requiere el repositorio de la tesis (`hub_upload.load_ensemble_from_hub`), ya que el checkpoint no restaura por si solo el umbral de empate ni la configuracion del wrapper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbmusetti/reward-model-english_with_ties
- Modelo base: https://huggingface.co/roberta-base
- Repositorio de la tesis (codigo y logs): https://github.com/carlos-musetti/tesis
- Carpeta del reward model en el repositorio: `reward-model/` dentro del repositorio de la tesis
