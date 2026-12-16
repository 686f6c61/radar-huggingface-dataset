# DeepFense/EmoFake_Wav2Vec2_MLP_NoAug_Unfrozen_Seed2

## Resumen

EmoFake_Wav2Vec2_MLP_NoAug_Unfrozen_Seed2 es un detector binario de deepfakes de voz desarrollado por DeepFense. Se construye sobre el encoder auto-supervisado XLS-R-300M de fairseq, que en esta variante se mantiene completamente entrenable (frontend sin congelar), acoplado a una cabeza de clasificacion MLP. La tarea es distinguir audio real (bonafide) de audio sintetico o manipulado (spoof).

El modelo forma parte de un estudio de reproducibilidad con tres semillas independientes (2, 42 y 240); esta ficha corresponde a la semilla 2, no a un ensemble. El entrenamiento usa las particiones oficiales del dataset DeepFense/EmoFake, audio a 16 kHz truncado o rellenado a 64.600 muestras (aproximadamente 4,04 segundos), sin aumento de datos, con seleccion de checkpoint por EER de validacion.

Su relevancia radica en que documenta de forma exhaustiva un protocolo de evaluacion en dominios cruzados (EmoFake, InTheWild y ASV19) con resultados por semilla, configuraciones reproducibles y sumas SHA-256, lo que permite auditar el rendimiento real y la generalizacion fuera de dominio de un detector de voz sintetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (wav2vec2 self-supervised, frontend no congelado) + cabeza MLP |
| Parametros totales | no disponible (el encoder base XLS-R-300M tiene 300 M; el total exacto del detector no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio); ventana fija de 64.600 muestras a 16 kHz (aprox. 4,04 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para los pesos; datos de entrenamiento bajo CC BY-NC-ND 4.0; codigo DeepFense bajo Apache-2.0 |
| Formato de pesos | PyTorch (`best_model.pth`, diccionario `model_state` de DeepFense) |

## Arquitectura y entrenamiento

El detector combina un frontend XLS-R-300M (variante de wav2vec2 preentrenada de forma auto-supervisada por fairseq) con un backend MLP cuya arquitectura exacta queda definida en la configuracion guardada. A diferencia de la variante congelada, aqui el frontend se entrena por completo: se parte del inicializador preentrenado `xlsr2_300m.pt` (SHA-256 `b08927597f2c9eb2ebd7dcc3ac78ee4b5f6021cbac4b3a6c5a9deec445d80ed9`), no del checkpoint del detector congelado, y se actualizan tanto el frontend como el backend.

El protocolo de entrenamiento usa las particiones oficiales de train y validacion de EmoFake, audio a 16 kHz con los primeros 64.600 muestras (los clips mas cortos se rellenan repitiendo audio, sin recorte aleatorio). No hay aumento de datos. Se emplea batch size 16, Adam con learning rate 0,0001 y weight decay 0,0001, scheduler exponencial con gamma 0,9, maximo de 10 epocas y early stopping con paciencia 3. La perdida es entropia cruzada con pesos [1,0, 1,0] y etiquetas 0=spoof, 1=bonafide. El entorno de ejecucion fue PyTorch 2.4.1+cu121 sobre CUDA 12.1.

## Capacidades

- Clasificacion binaria de audio como real (bonafide) o sintetico/manipulado (spoof).
- Deteccion de deepfakes de voz en clips de hasta 64.600 muestras a 16 kHz.
- Salida mediante logits; la puntuacion de diferencia de logits (`logit_bonafide - logit_spoof`) y el logit bonafide se usan como scores de deteccion.
- Evaluacion en dominios cruzados: entrenado en EmoFake, evaluado tambien en InTheWild y ASV19.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio generativo.
- Capacidades multilingues: no disponibles (no se documenta cobertura de idiomas).

## Casos de uso

- Moderacion de contenido en plataformas de audio: el detector puede puntuar clips cortos (hasta 4 segundos) para marcar posibles voces sinteticas antes de su publicacion, usando el score de diferencia de logits como umbral configurable.
- Verificacion de autenticidad en llamadas o mensajes de voz: en un pipeline de atencion al cliente, se puede insertar como filtro previo para alertar de audio generado por IA en grabaciones entrantes.
- Investigacion en deteccion de deepfakes: sirve como linea base reproducible (configuracion, manifiesto de protocolo y sumas SHA-256) para comparar variantes congeladas frente a no congeladas y medir el efecto de entrenar el frontend.
- Auditoria de conjuntos de datos de voz: permite estimar la proporcion de muestras sinteticas en un corpus antes de usarlo para entrenar otros modelos.
- Analisis forense de evidencia audio: como componente de apoyo para priorizar clips sospechosos en investigaciones, siempre con revision humana dada la tasa de error en dominios cruzados.
- Evaluacion de robustez fuera de dominio: util para estudiar la degradacion de detectores entrenados en un dataset concreto cuando se aplican a otros dominios (InTheWild, ASV19), con metricas EER documentadas.

## Benchmarks y rendimiento

Resultados de la semilla 2 publicados en la model card. EER (equal error rate), menor es mejor; todas las evaluaciones usan ventanas fijas de 64.600 muestras.

| Conjunto de test | Enunciados | EER diferencia de logits (%) | EER project score (%) |
|---|---:|---:|---:|
| EmoFake | 35.000 | 0,5571 | 0,5982 |
| InTheWild | 31.779 | 22,7227 | 22,7068 |
| ASV19 | 71.237 | 59,9876 | 60,0260 |

Mejor EER de validacion (project score): 0,0116 %, en la epoca 3, paso 10239. La validacion se uso para seleccionar el checkpoint y es independiente de los resultados de test. El archivo `study_summary.json` recoge medias y desviaciones estandar muestrales de las tres semillas (2, 42, 240) para los cuatro grupos de modelos, sin agrupar resultados entre semillas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 3,8 GB e incluye el checkpoint con modelo, optimizador y metadatos; un encoder de 300 M de parametros en precision completa ronda los 1,2 GB solo en pesos, por lo que la inferencia en fp32 requiere aproximadamente 2-3 GB de VRAM segun overhead.
- GPU recomendadas: no se especifican; el entrenamiento se ejecuto en un cluster con CUDA 12.1 y entorno `hg-ssl-sdd.sqsh`.
- GPU de consumo: es plausible que quepa en GPUs consumer con 8 GB o mas en inferencia, aunque no hay datos publicados que lo confirmen.
- Despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (es un clasificador de audio, no un LLM). La evaluacion oficial usa el codigo DeepFense (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`) con `test.py` o `evaluation_reference.py`, y requiere dependencias de fairseq.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la informacion disponible. Como referencia interna del mismo estudio, existe la variante congelada `DeepFense/EmoFake_Wav2Vec2_MLP_NoAug_Seed2`, que comparte receta salvo `model.frontend.args.freeze` (true en la congelada, false en esta) y parte del mismo inicializador XLS-R-300M.

| Modelo | Frontend | Semilla | EER EmoFake (%) | EER InTheWild (%) | EER ASV19 (%) | Licencia |
|---|---|---|---:|---:|---:|---|
| EmoFake_Wav2Vec2_MLP_NoAug_Unfrozen_Seed2 | XLS-R-300M entrenable | 2 | 0,5571 | 22,7227 | 59,9876 | no disponible |
| EmoFake_Wav2Vec2_MLP_NoAug_Seed2 | XLS-R-300M congelado | 2 | no disponible en esta ficha | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Generalizacion fuera de dominio muy limitada: el EER sube del 0,56 % en EmoFake al 22,7 % en InTheWild y al 60,0 % en ASV19, lo que indica que el detector no es fiable en dominios distintos al de entrenamiento.
- Las evaluaciones usan ventanas fijas de 64.600 muestras (aprox. 4 segundos), no enunciados completos; el rendimiento en audios mas largos no esta caracterizado.
- No se documento licencia especifica para los pesos. El codigo DeepFense es Apache-2.0, pero la model card aclara que no se infiere una licencia de pesos a partir de la del codigo.
- Los datos de entrenamiento (DeepFense/EmoFake) se distribuyen bajo CC BY-NC-ND 4.0, con restricciones para uso comercial y obras derivadas; el uso previsto es investigacion en deteccion de deepfakes de voz.
- Riesgo de sesgo: no hay analisis de sesgos por idioma, genero, acento o tipo de sintetizador en la informacion disponible.
- La carga del checkpoint requiere el codigo DeepFense y el inicializador `xlsr2_300m.pt`; no es un `AutoModel` estandar de Hugging Face. El comando `test.py` no se volvio a ejecutar tras la subida.
- El dataset publicado contiene audio embebido que debe materializarse a rutas locales antes de usar los datasets basados en rutas de DeepFense.
- Es una ejecucion individual (semilla 2), no un ensemble; para resultados agregados debe consultarse `study_summary.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_MLP_NoAug_Unfrozen_Seed2
- Variante congelada: https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_MLP_NoAug_Seed2
- Dataset: https://huggingface.co/datasets/DeepFense/EmoFake
- Codigo DeepFense: https://github.com/Yaselley/deepfense-framework (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`)
