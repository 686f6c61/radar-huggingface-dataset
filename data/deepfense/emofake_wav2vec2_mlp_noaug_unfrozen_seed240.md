# DeepFense/EmoFake_Wav2Vec2_MLP_NoAug_Unfrozen_Seed240

## Resumen

EmoFake_Wav2Vec2_MLP_NoAug_Unfrozen_Seed240 es un detector binario de deepfakes de voz (spoof frente a bonafide) desarrollado por DeepFense. Se construye sobre el codificador auto-supervisado XLS-R-300M de fairseq (familia wav2vec2) seguido de una cabeza de clasificacion MLP, y se entrena de extremo a extremo sobre el conjunto EmoFake con el frontend completamente descongelado, a diferencia de la variante congelada del mismo estudio.

El modelo forma parte de un estudio de reproducibilidad con tres semillas independientes (2, 42 y 240); esta ficha corresponde a la semilla 240 y no es un ensemble. El problema que resuelve es la deteccion de audio sintetico o manipulado, un caso de uso creciente en verificacion de identidad y antifraude telefonico.

Su relevancia radica en que combina un backbone preentrenado de 300 millones de parametros con un ajuste fino completo sobre datos especificos de deepfake de voz, y publica resultados en tres conjuntos de prueba retenidos (EmoFake, InTheWild y ASV19), lo que permite evaluar tanto el rendimiento en dominio como la generalizacion fuera de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (wav2vec2 auto-supervisado) como frontend + cabeza MLP como backend, ambos entrenables |
| Parametros totales | Aproximadamente 300 millones en el frontend XLS-R-300M; el total exacto con la cabeza MLP no esta disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto textual; ventana de audio fija de 64.600 muestras a 16 kHz (aproximadamente 4,04 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el backbone XLS-R es multilingue, pero la model card no declara idiomas) |
| Licencia | No disponible para los pesos; los datos de entrenamiento retienen CC BY-NC-ND 4.0 y el codigo DeepFense es Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch `.pth` (diccionario `model_state` de DeepFense), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: un frontend XLS-R-300M preentrenado por fairseq que procesa audio a 16 kHz y extrae representaciones, y un backend MLP cuya arquitectura exacta esta definida en la configuracion guardada. En esta variante, el parametro `model.frontend.args.freeze` se cambia de `true` a `false`, de modo que tanto el frontend como el backend se ajustan. El inicializador es el XLS-R-300M preentrenado original (`xlsr2_300m.pt`), no el checkpoint del detector congelado.

El entrenamiento usa las particiones oficiales de train y validacion de EmoFake, con seleccion de checkpoint por mejor EER de validacion. Cada clip se trunca o repite hasta 64.600 muestras, sin recorte aleatorio y sin aumento de datos. Se emplea batch size 16, Adam con tasa de aprendizaje 0,0001 y weight decay 0,0001, scheduler exponencial con gamma 0,9, maximo de 10 epocas y paciencia de early stopping de 3. La funcion de perdida es entropia cruzada con pesos [1,0, 1,0] y etiquetas 0=spoof, 1=bonafide. El entorno es PyTorch 2.4.1+cu121 sobre CUDA 12.1.

## Capacidades

- Clasificacion binaria de audio: distingue voz sintetica o manipulada (spoof) de voz genuina (bonafide).
- Deteccion de deepfakes de voz en clips de hasta 64.600 muestras a 16 kHz, con relleno por repeticion para clips mas cortos.
- Extraccion de caracteristicas acusticas mediante un backbone auto-supervisado multilingue (XLS-R).
- Puntuacion continua mediante logits: diferencia de logits y logit bonafide, utiles para umbralizar y calcular EER.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.
- No declara modo de pensamiento ni procesamiento de audio en streaming.

## Casos de uso

- Verificacion antifraude en call centers: el modelo puede puntuar cada segmento de audio entrante y marcar como sospechosos los clips con logit bonafide bajo, integrándose en un pipeline de autenticacion telefonica.
- Deteccion de audio sintetico en plataformas de contenido: permite filtrar clips subidos por usuarios antes de su publicacion, usando la ventana fija de 64.600 muestras para analizar fragmentos.
- Investigacion en forense de audio: sirve como linea base reproducible para comparar tecnicas de deteccion de deepfakes, dado que publica configuracion, semillas y metricas de validacion y prueba.
- Evaluacion de robustez fuera de dominio: sus resultados en InTheWild y ASV19 permiten medir la degradacion del detector cuando cambia el dominio, algo relevante para disenar sistemas de deteccion generalizables.
- Monitorizacion de calidad en conjuntos de datos de voz: puede aplicarse para detectar muestras sinteticas o corruptas antes de entrenar modelos de reconocimiento de voz.
- Analisis de sesgo y calibracion de umbrales: los logits permiten ajustar el punto de operacion segun la tasa de falsos positivos aceptable en cada despliegue.

## Benchmarks y rendimiento

Resultados retenidos para la semilla 240 (evaluacion fija de 64.600 muestras, no de utterance completa):

| Conjunto de prueba | Utterances | EER diferencia de logits (%) | EER project score (%) |
|---|---:|---:|---:|
| EmoFake | 35.000 | 0,7321 | 0,7286 |
| InTheWild | 31.779 | 15,2586 | 15,2586 |
| ASV19 | 71.237 | 57,8926 | 57,7866 |

El mejor EER de validacion fue 0,0000 % en la epoca 4, paso 13.652. La metrica de diferencia de logits es `logit_bonafide - logit_spoof`; el project score es el logit bonafide. EER mas bajo es mejor. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con un backbone de 300 millones de parametros en precision completa se situa en torno a 1,2 GB solo de pesos, mas activaciones y buffers de audio.
- GPU recomendadas: no especificadas; el entrenamiento uso CUDA 12.1 y un entorno Slurm con `hg-ssl-sdd.sqsh`, sin GPU concreta indicada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del backbone sugiere que puede caber en GPUs de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: el checkpoint usa el diccionario `model_state` de DeepFense y requiere el codigo DeepFense en el commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf` junto con las dependencias de fairseq. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencias de la misma categoria podrian considerarse otros detectores basados en wav2vec2/XLS-R, pero no se han incluido sus metricas en la documentacion disponible.

## Limitaciones y advertencias

- El rendimiento cae drasticamente fuera de dominio: el EER pasa de 0,73 % en EmoFake a 15,26 % en InTheWild y 57,89 % en ASV19, lo que indica poca generalizacion.
- La evaluacion usa ventanas fijas de 64.600 muestras, no utterances completas, por lo que los resultados no reflejan el comportamiento sobre audios largos.
- La licencia de los pesos no esta declarada; los datos de entrenamiento retienen CC BY-NC-ND 4.0, lo que restringe el uso comercial de los datos y no se infiere una licencia de pesos a partir de la licencia del codigo (Apache-2.0).
- Uso previsto para investigacion en deteccion de deepfakes de voz; no se declara aptitud para produccion.
- No se declaran sesgos conocidos ni idiomas soportados; el backbone XLS-R es multilingue, pero el ajuste se realizo sobre un unico conjunto de datos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion, especialmente fuera de dominio.
- La carga del modelo exige modificar `config.yaml` (ruta del inicializador XLS-R-300M, rutas de Parquet y directorios de salida) y materializar los shards de audio del dataset; el comando de evaluacion publicado no se volvio a ejecutar tras la subida.
- El checkpoint es una ejecucion independiente de la semilla 240, no un ensemble, por lo que la varianza entre semillas debe considerarse al interpretar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_MLP_NoAug_Unfrozen_Seed240
- Variante congelada del mismo estudio: https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_MLP_NoAug_Seed240
- Dataset EmoFake: https://huggingface.co/datasets/DeepFense/EmoFake
- Codigo DeepFense: https://github.com/Yaselley/deepfense-framework
