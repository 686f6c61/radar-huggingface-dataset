# DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed2

## Resumen

AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed2 es un detector binario de deepfakes de voz desarrollado por DeepFense. Combina un encoder auto-supervisado de habla XLS-R-300M (variante de wav2vec2 de 300 millones de parametros, inicializado desde el checkpoint de fairseq) con el backend AASIST, un clasificador anti-spoofing especializado en artefactos de espectro y fase. El modelo se ha fine-tuneado sobre el dataset AffectDF con el frontend completamente descongelado, es decir, tanto el encoder SSL como el backend se entrenan de forma conjunta.

La ficha corresponde a la semilla 2 de un estudio de tres ejecuciones independientes (semillas 2, 42 y 240); no es un ensemble. La receta es identica a la del modelo congelado DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Seed2 salvo por el cambio de `freeze: true` a `freeze: false`, lo que permite comparar el efecto de descongelar el frontend. El modelo se distribuye como checkpoint PyTorch (`.pth`) de 3,8 GB con configuraciones YAML, metricas y manifiestos de integridad, y esta pensado para investigacion en deteccion de voz sintetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (wav2vec2 SSL, 300M) como frontend + AASIST como backend de clasificacion |
| Parametros totales | no disponible (el frontend XLS-R-300M aporta ~300M; el total exacto con AASIST no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 64.600 muestras a 16 kHz (~4,04 s) |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch en fp32/bf16 segun entrenamiento; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (XLS-R es multilingue por preentrenamiento, pero el detector se entrena sobre AffectDF sin especificar cobertura linguistica) |
| Licencia | no disponible para los pesos; el codigo DeepFense es Apache-2.0 y el dataset AffectDF es CC BY-NC 4.0 |
| Formato de pesos | PyTorch `.pth` (`best_model.pth`, diccionario `model_state` de DeepFense) |

## Arquitectura y entrenamiento

El modelo sigue un esquema frontend-backend. El frontend es XLS-R-300M, un transformer auto-supervisado de habla de 300 millones de parametros inicializado desde `xlsr2_300m.pt` de fairseq. El backend es AASIST, una red disenada para anti-spoofing que modela relaciones espectrales y temporales entre frames. A diferencia del modelo congelado de referencia, aqui el frontend tambien se entrena, por lo que todos los pesos (frontend y backend) se actualizan durante el fine-tuning.

El entrenamiento usa las particiones oficiales train/validation de AffectDF, audio a 16 kHz, primeros 64.600 muestras por clip (los clips mas cortos se rellenan por repeticion, sin recorte aleatorio), sin aumentacion de datos, batch size 16, Adam con learning rate 0,0001 y weight decay 0,0001, scheduler exponencial con gamma 0,9, maximo 10 epocas y early stopping con paciencia 3. La seleccion de checkpoint se hace por EER de validacion. La funcion de perdida es cross-entropy con pesos [1,0, 1,0] y etiquetas 0=spoof, 1=bonafide. El entorno de entrenamiento fue PyTorch 2.4.1+cu121 sobre CUDA 12.1.

## Capacidades

- Clasificacion binaria de audio como spoof (voz sintetica o manipulada) o bonafide (voz real).
- Deteccion de deepfakes de voz en clips de hasta 64.600 muestras (~4,04 s a 16 kHz).
- Modelado de artefactos espectrales y de fase mediante el backend AASIST.
- Extraccion de representaciones de habla multilingues gracias al preentrenamiento XLS-R.
- Salida de logits por clase (spoof y bonafide), con score de diferencia de logits `logit_bonafide - logit_spoof` y score de proyecto (logit bonafide).
- No soporta generacion de texto, tool calling, agentes, vision ni audio generativo: es exclusivamente un clasificador de audio.

## Casos de uso

- Verificacion de autenticidad en llamadas entrantes: el modelo se ejecutaria sobre los primeros ~4 segundos de cada llamada para marcar posibles voces sinteticas antes de derivar a un agente humano, aprovechando su entrenamiento especifico en anti-spoofing.
- Filtrado de datasets de habla para entrenamiento: antes de incorporar audios a un corpus ASR o TTS, se pasaria cada clip por el detector para descartar muestras sinteticas o manipuladas y reducir contaminacion.
- Auditoria de contenidos en plataformas de audio: analisis por lotes de clips subidos por usuarios para senalar posibles deepfakes en podcasts, notas de voz o mensajes de voz.
- Investigacion en biometria de voz: como componente de evaluacion en estudios de sistemas de verificacion de hablante, midiendo la tasa de falsos positivos frente a ataques de sintesis.
- Benchmark academico de deteccion de deepfakes: reproduccion de los resultados del estudio (EER en AffectDF, InTheWild y ASV19) para comparar recetas con frontend congelado frente a descongelado.
- Monitorizacion de calidad en pipelines de generacion de voz: detectar deriva o artefactos en audios producidos por un TTS propio comparando la proporcion de clips clasificados como spoof.
- Analisis forense preliminar de grabaciones: triaje rapido de evidencias de audio para priorizar que clips requieren analisis pericial mas profundo.

## Benchmarks y rendimiento

Resultados held-out de la semilla 2 (evaluacion fija de 64.600 muestras, no utterance completa). EER menor es mejor.

| Conjunto de test | Enunciados | EER (diferencia de logits, %) | EER (score de proyecto, %) |
|---|---:|---:|---:|
| AffectDF | 175.468 | 12,1188 | 11,6345 |
| InTheWild | 31.779 | 32,8111 | 33,3961 |
| ASV19 | 71.237 | 32,7145 | 40,6390 |

Mejor EER de validacion (score de proyecto): 0,2008% en la epoca 4, paso 21.752. La validacion se usa solo para seleccion de checkpoint y esta separada de los tests. El fichero `study_summary.json` incluye medias y desviaciones tipicas muestrales de las tres semillas (2, 42 y 240), pero no se publican en la model card los valores agregados.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 3,8 GB en disco; en fp32 el modelo (XLS-R-300M + AASIST) ronda los 1,3-1,6 GB de pesos, mas activaciones para clips de 64.600 muestras, lo que situa el pico tipico en torno a 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con >=8 GB de VRAM es suficiente; A100, H100 o L40S para evaluacion a gran escala (AffectDF tiene 175.468 enunciados de test).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: no hay exportacion oficial a ONNX, GGUF ni TensorRT; el uso previsto es mediante el codigo DeepFense (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`) con `test.py` y el entorno fairseq/PyTorch 2.4.1+cu121. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM, no aplicables a este clasificador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed2 (este) | ~300M frontend + AASIST | 64.600 muestras (16 kHz, ~4,04 s) | EER AffectDF 11,63-12,12%; InTheWild 32,81-33,40%; ASV19 32,71-40,64% | Pesos: no disponible; dataset CC BY-NC 4.0; codigo Apache-2.0 | Hugging Face, checkpoint `.pth` |
| AffectDF_Wav2Vec2_AASIST_NoAug_Seed2 (version congelada) | ~300M frontend + AASIST | 64.600 muestras | no disponible en esta ficha | Pesos: no disponible | Hugging Face |
| Otras variantes del estudio AffectDF (semillas 42 y 240, congeladas y descongeladas) | ~300M frontend + AASIST | 64.600 muestras | no disponible en esta ficha | Pesos: no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa numerica con alternativas externas al estudio.

## Limitaciones y advertencias

- Evaluacion limitada a los primeros 64.600 muestras (~4,04 s): los resultados no representan el rendimiento sobre utterances completas.
- Generalizacion debil fuera del dominio: el EER sube de ~12% en AffectDF a ~33% en InTheWild y ASV19, lo que indica sensibilidad al cambio de dominio y de condiciones de grabacion.
- Sin aumentacion durante el entrenamiento, lo que puede reducir robustez ante ruido, canales telefonicos o codecs no vistos.
- El modelo se entrena con etiquetas 0=spoof y 1=bonafide; cualquier integracion debe respetar esa polaridad para no invertir las decisiones.
- Licencia de los pesos no especificada: el codigo DeepFense es Apache-2.0, pero la model card advierte explicitamente que no se infiere una licencia de pesos a partir de la del codigo. El dataset AffectDF es CC BY-NC 4.0 (no comercial), lo que condiciona el uso comercial del modelo entrenado con el.
- Uso previsto de investigacion en deteccion de deepfakes de voz; no se documenta validacion para produccion ni para decisiones de alto riesgo.
- Requiere el entorno DeepFense y dependencias de fairseq, ademas del inicializador `xlsr2_300m.pt` y del dataset materializado en Parquet con rutas legibles; el script `evaluation_reference.py` depende de la estructura de directorios original del estudio, Slurm y datasets del cluster.
- Riesgo de alucinacion no aplica (es un clasificador), pero si de falsos positivos y falsos negativos en voces reales con ruido o en sintesis de alta calidad.
- Sesgos por idioma, genero o acento no evaluados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed2
- Version congelada de referencia: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Seed2
- Dataset AffectDF: https://huggingface.co/datasets/DeepFense/AffectDF
- Codigo DeepFense (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`): https://github.com/Yaselley/deepfense-framework
