# IWSLT/iwslt2027-metrics-pragmatic-es-en

## Resumen

`IWSLT/iwslt2027-metrics-pragmatic-es-en` es un modelo de evaluacion de similitud pragmatica publicado por el equipo de IWSLT como baseline de la tarea Metrics (pista Audio Output) del desafio IWSLT 2027. No es un modelo generativo, sino un MLP compacto que proyecta caracteristicas de la capa 24 de HuBERT-Large en espanol hacia 103 caracteristicas seleccionadas en ingles, permitiendo comparar la intencion pragmatica entre un audio origen en espanol y su traduccion al ingles.

El modelo se entrena sobre el corpus DRAL (Dialogs Re-enacted Across Languages, LDC2024S08), siguiendo la configuracion original del trabajo de Ward et al. ("Towards a general-purpose model of perceived pragmatic similarity", Interspeech 2024). Su relevancia actual radica en que proporciona una metrica reproducible y abierta para evaluar sistemas de traduccion voz-a-voz, un area donde las metricas tradicionales (BLEU, COMET) no capturan matices pragmaticos como la intencion comunicativa o el registro.

Al tratarse de un artefacto de evaluacion con licencia CC0-1.0 y un repositorio de 0.0 GB, su interes es acotado: sirve como referencia para investigadores que participan en la tarea Metrics de IWSLT 2027 o que necesitan una metrica pragmatica par-a-par espanol-ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP sobre caracteristicas de HuBERT-Large (capa 24) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | espanol (entrada) e ingles (salida) |
| Licencia | CC0-1.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo es un perceptron multicapa (MLP) que actua como cabezal de proyeccion sobre representaciones extraidas de la capa 24 de HuBERT-Large en espanol. Su objetivo es mapear esas representaciones a 103 caracteristicas seleccionadas en ingles que, segun el trabajo de referencia, capturan dimensiones de similitud pragmatica percibida. El entrenamiento se realizo sobre el conjunto de entrenamiento original del corpus DRAL, empleando las configuraciones y el codigo de los autores del paper (repositorio `mdekorte/Pragmatic_Similarity_Computation`).

No se especifica en la informacion disponible el numero de capas ocultas, dimensiones del MLP, funcion de perdida, hiperparametros de entrenamiento ni si se aplico algun tipo de regularizacion o ajuste fino posterior. Tampoco se detalla la composicion exacta del dataset DRAL ni el numero de pares utilizados. La innovacion principal no reside en la arquitectura, sino en el uso de una metrica pragmatica aprendida para evaluar traduccion voz-a-voz, complementando metricas lexicas y semanticas convencionales.

## Capacidades

- Evaluacion de similitud pragmatica entre audio en espanol y su traduccion al ingles.
- Extraccion de caracteristicas a partir de representaciones de HuBERT-Large (capa 24).
- Proyeccion a un espacio de 103 caracteristicas en ingles seleccionadas por los autores.
- Uso como baseline en la tarea Metrics (Audio Output) de IWSLT 2027.
- No es un modelo generativo: no produce texto, codigo ni respuestas.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni capacidades multimodales mas alla del audio de entrada.

## Casos de uso

- Evaluacion de sistemas de traduccion voz-a-voz espanol-ingles: el modelo permite calcular una puntuacion de similitud pragmatica entre el audio origen y la salida traducida, complementando metricas como BLEU o COMET en la evaluacion de sistemas TTS/ST.
- Baseline en la tarea Metrics de IWSLT 2027: los participantes pueden comparar sus propuestas contra esta referencia reproducible con licencia CC0.
- Investigacion en similitud pragmatica percibida: el MLP sirve como punto de partida para experimentos que exploren que dimensiones pragmaticas son relevantes en traduccion de dialogos.
- Analisis de corpus de dialogos bilingues: aplicado sobre DRAL u otros corpus paralelos, permite cuantificar la preservacion de intencion comunicativa entre idiomas.
- Validacion de pipelines de datos: en la construccion de datasets de traduccion, el modelo puede filtrar pares con baja similitud pragmatica.
- Reproducibilidad de experimentos: al estar bajo CC0-1.0 y basarse en codigo publico, facilita la replicacion de resultados en entornos academicos.
- Estudio de transferencia de intencion pragmatica: util en el contexto del Interspeech 2026 Challenge on Transfer of Pragmatic Intent in Speech-to-Speech Translation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un MLP sobre caracteristicas de HuBERT-Large, el coste dominante sera la extraccion de caracteristicas con HuBERT-Large (aproximadamente 1,2 GB en fp32), no el MLP en si.
- GPU recomendadas: no disponible; cualquier GPU con capacidad para ejecutar HuBERT-Large (por ejemplo, RTX 3090, RTX 4090, A100) es suficiente.
- Cabe en GPU consumer: si, siempre que se disponga de memoria suficiente para HuBERT-Large (alrededor de 2-4 GB en funcion de la precision).
- Opciones de despliegue: no disponible; al no publicarse formato de pesos, no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IWSLT/iwslt2027-metrics-pragmatic-es-en | MLP sobre HuBERT-Large | no disponible | no disponible | CC0-1.0 | Hugging Face |
| Modelo original de Ward et al. (Pragmatic Similarity Computation) | MLP sobre caracteristicas acusticas | no disponible | no disponible | no disponible | GitHub |
| Metricas estandar (BLEU, COMET) | Metricas lexicas/semanticas | no aplica | no aplica | variable | Ampliamente disponibles |

La comparativa con modelos de la misma categoria es limitada porque no existen muchos artefactos publicos equivalentes para similitud pragmatica par-a-par. El modelo original de Ward et al. es la referencia directa, y las metricas clasicas (BLEU, COMET) cubren dimensiones distintas (lexica y semantica) que no sustituyen a la similitud pragmatica.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para pares espanol-ingles; no debe esperarse un comportamiento correcto en otras direcciones o pares de idiomas.
- Es un baseline de evaluacion, no un modelo de produccion: no genera texto ni traducciones.
- No se dispone de informacion sobre sesgos, robustez ante ruido acustico o variabilidad de hablantes.
- La model card remite explicitamente al README de baselines de IWSLT para conocer usos y limitaciones adicionales.
- Al no publicarse el formato de pesos ni los hiperparametros del MLP, la reproducibilidad completa depende del codigo externo referenciado.
- La licencia CC0-1.0 permite uso comercial sin restricciones, pero el modelo depende de HuBERT-Large, cuyas condiciones de uso deben verificarse por separado.
- No se han publicado benchmarks que permitan estimar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/IWSLT/iwslt2027-metrics-pragmatic-es-en
- Codigo original de los autores: https://github.com/mdekorte/Pragmatic_Similarity_Computation
- Baselines IWSLT Metrics 2027 (Audio Output): https://github.com/zouharvi/iwslt-metrics/tree/main/2027/audio_output
- Paper Interspeech 2024: https://www.isca-archive.org/interspeech_2024/ward24_interspeech.html
- Paper Interspeech 2026: https://www.isca-archive.org/interspeech_2026/ward26_interspeech.html
- Corpus DRAL (LDC2024S08): https://catalog.ldc.upenn.edu/LDC2024S08
