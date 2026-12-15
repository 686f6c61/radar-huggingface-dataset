# laion/chatterbox-s3gen-vc-grow-ce-remerged

## Resumen

`laion/chatterbox-s3gen-vc-grow-ce-remerged` es un adaptador LoRA de conversion de voz (audio-to-audio) en fase de investigacion, desarrollado por LAION sobre el modelo base ResembleAI/chatterbox. No es un modelo TTS autonomo: modifica el decodificador acustico S3Gen de Chatterbox mientras mantiene congelados el tokenizador semantico S3, el codificador de hablante CAMPPlus y el vocoder HiFT. El adaptador tiene rango 128 sobre 224 proyecciones de atencion q/k/v/out e incorpora un proyector de condicionamiento de 99 puntuaciones entrenado previamente.

La relevancia de esta version radica en que aplica un esquema de aprendizaje por refuerzo estilo GROW: para cada par fuente/destino se generan 16 candidatos, se puntuan con modelos congelados (Content Enjoyment y dos emociones dominantes de la grabacion fuente, mas similitud de hablante via CAMPPlus) y se obtiene una ventaja firmada que pondera la perdida de regresion de velocidad del decoder de flow-matching. El entrenamiento se realizo sobre 4.000 condiciones fuente/destino (3.357 fuentes distintas y 477 clips de voz destino), recorridas seis veces con permutaciones distintas, totalizando 24.000 pasos de optimizador y 384.000 candidatos generados, repartidos en nodos de cuatro GPU GH200.

El repositorio pesa 6,4 GB y no contiene los pesos base upstream ni el audio de entrenamiento: requiere descargar por separado el S3Gen de ResembleAI/chatterbox y el adaptador padre `laion/chatterbox-s3gen-vc-grow`. La inferencia esta pensada para filas Parquet preparadas, no para un pipeline generico de WAV arbitrario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 128) sobre el decodificador acustico S3Gen de Chatterbox, con decoder de flow-matching; tokenizador S3, CAMPPlus y HiFT congelados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoints .pt en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (adaptador y base upstream), checkpoints .pt con estado del optimizador |

## Arquitectura y entrenamiento

El modelo parte de Chatterbox S3Gen, un decodificador acustico basado en flow-matching que convierte tokens semanticos S3 en representaciones acusticas que luego sintetiza el vocoder HiFT. El adaptador LoRA de rango 128 se aplica sobre 224 proyecciones q/k/v/out de atencion, junto con un proyector de condicionamiento de 99 puntuaciones que ya venia entrenado en la version anterior. El adaptador v1 `merged_new` step-4.000 se fusiona en su base efectiva y se inicializa un nuevo adaptador de rango 128 para este seguimiento.

El entrenamiento usa RL con ventaja relativa de grupo: cada paso procesa un grupo de 16 candidatos generados para el mismo par fuente/destino, repartidos cuatro por GPU en un nodo de cuatro GH200 con gradientes sincronizados. Las recompensas provienen de modelos congelados: Humaneness Ears Medium (revision `818506970d93c809a3295a0a02c40dee8ff2bfc3`) para Content Enjoyment y las dos emociones mas fuertes de la grabacion fuente, y CAMPPlus para similitud con el hablante destino. Cada componente se estandariza dentro del grupo, se combina con pesos 50% Content Enjoyment y 50% MSE negativo de las dos emociones principales, y la ventaja resultante se recorta a ±2,5 y se centra. La perdida de regresion de velocidad del flow-matching se pondera por esa ventaja, con un ancla de politica congelada de 0,025 respecto al modelo inicial v1 step-4.000. El optimizador es AdamW con 1.200 pasos de warm-up (5%), LR pico 2e-6 y decaimiento coseno hasta 2e-7. Se escriben checkpoints con estado del optimizador cada 1.000 grupos.

## Capacidades

- Conversion de voz audio-to-audio: transforma la voz fuente hacia la identidad del hablante destino manteniendo el contenido linguistico.
- Condicionamiento emocional y de estilo: el proyector de 99 puntuaciones aporta rasgos dinamicos de emocion y estilo extraidos de la grabacion fuente.
- Preservacion de identidad del hablante destino mediante el vector CAMPPlus y los rasgos estaticos de voz de una referencia de 5-10 segundos.
- Optimizacion de Content Enjoyment y de dos dimensiones emocionales dominantes de la fuente como objetivo de recompensa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de texto: es exclusivamente un adaptador de audio.
- No hay soporte multilingue documentado ni capacidades de vision o audio de entrada distinto del Parquet preparado.

## Casos de uso

- Investigacion en RL para modelos generativos de audio: el adaptador sirve como implementacion de referencia de GROW adaptado a voice conversion, con recompensas y anclas documentadas, para estudiar estabilidad de la ventaja firmada y explotacion de recompensas proxy.
- Experimentos de transferencia de identidad de hablante: permite comparar la fidelidad de CAMPPlus frente a la naturalidad percibida usando referencias de 5-10 segundos y pares fuente/destino preparados.
- Estudio de condicionamiento emocional en conversion de voz: al usar las dos emociones mas fuertes de la fuente como recompensa, es util para analizar como el decoder de flow-matching responde a senales emocionales dinamicas.
- Evaluacion de recompensas proxy: el modelo permite medir hasta que punto Content Enjoyment y la similitud de hablante correlacionan con juicios humanos, dado que el propio autor advierte del riesgo de explotacion de recompensas.
- Reproduccion de experimentos: los checkpoints cada 1.000 grupos con SHA-256 verificado en `RL_CHECKPOINTS.json` facilitan la replicacion de curvas de entrenamiento y la comparacion entre pasos.
- Base para fine-tuning posterior: al ser un adaptador LoRA fusionable sobre S3Gen, puede servir de punto de partida para ajustes con datos propios de voice conversion una vez preparados en el formato Parquet requerido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El entrenamiento se realizo en nodos de cuatro GPU GH200, con cuatro candidatos por GPU y gradientes sincronizados; no se documenta el consumo de VRAM por GPU.
- El repositorio pesa 6,4 GB, pero requiere ademas los pesos S3Gen de ResembleAI/chatterbox (revision `5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18`) y el adaptador padre `base_300h_adapter.safetensors`, por lo que el espacio en disco total supera ampliamente los 6,4 GB.
- No se indica si el modelo cabe en GPU de consumo; no disponible.
- Opciones de despliegue: el autor proporciona `code/grow_followup/infer_followup.py` con PyTorch CUDA y variables de entorno `CHATTERBOX_S3GEN_WEIGHTS`, `CHATTERBOX_BASE_ADAPTER` y `PYTHONPATH`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laion/chatterbox-s3gen-vc-grow-ce-remerged | Adaptador LoRA de voice conversion sobre S3Gen | no disponible (rango 128) | no aplica | cc-by-4.0 | Hugging Face, investigacion |
| ResembleAI/chatterbox | Modelo base TTS/voice conversion | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| laion/chatterbox-s3gen-vc-grow | Adaptador padre v1 (300 h supervisado + RL) | no disponible | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de parametros para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador en fase de investigacion ("work-in-progress"), no un modelo listo para produccion.
- No es un TTS autonomo: requiere los pesos S3Gen upstream y el adaptador padre descargados por separado; el repositorio no los incluye.
- La inferencia solo funciona con filas Parquet preparadas con tokens semanticos S3 y puntuaciones dinamicas de emocion/estilo; no hay pipeline de un comando para WAV arbitrario.
- El propio autor advierte de que las recompensas proxy pueden ser explotadas, que la regresion ponderada con signo puede ser inestable y que el ancla de politica congelada no garantiza naturalidad ni fidelidad de hablante.
- El ranking dentro del grupo no mide calidad absoluta.
- El metodo adapta GROW a voice conversion con recompensas distintas; no reproduce la arquitectura, datasets ni resultados del paper original de GROW.
- Cada condicion de entrenamiento consume 16 rollouts y varias pasadas de modelos de recompensa, lo que implica un coste computacional elevado.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera de dominio.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero las condiciones de los modelos base y del adaptador padre deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/laion/chatterbox-s3gen-vc-grow-ce-remerged
- Modelo base upstream: https://huggingface.co/ResembleAI/chatterbox
- Adaptador padre v1: https://huggingface.co/laion/chatterbox-s3gen-vc-grow
- Modelo de recompensa Humaneness Ears Medium: https://huggingface.co/laion/humaneness-ears-base-medium
- Paper GROW (Yang et al., 2026): https://arxiv.org/abs/2608.03215
