# DeepFense/EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed42

## Resumen

EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed42 es un detector binario de deepfakes de voz desarrollado por DeepFense, construido sobre el encoder auto-supervisado XLS-R-300M (wav2vec2 de fairseq) y el backend AASIST. El modelo clasifica audio de 16 kHz en dos clases: spoof (audio sintetico o manipulado) y bonafide (voz genuina). Esta variante concreta se distingue por mantener el frontend XLS-R completamente entrenable ("unfrozen"), a diferencia de la version congelada del mismo estudio, y corresponde a una ejecucion independiente con semilla 42.

El modelo se entrena sobre el dataset EmoFake, con seleccion de checkpoint por EER de validacion, sin aumento de datos y con un maximo de 10 epocas. Es relevante porque forma parte de un estudio sistematico de ablacion (semillas 2, 42 y 240; frontend congelado frente a descongelado) que documenta de forma reproducible el efecto de descongelar el encoder SSL en tareas de deteccion de voz sintetica, un area critica para la verificacion de autenticidad de audio ante el avance de los modelos de sintesis de voz.

El repositorio ocupa 3,8 GB e incluye checkpoint, configuraciones, metricas de validacion y test, manifiestos de procedencia y hashes SHA-256. La licencia de los pesos no esta especificada; el codigo de DeepFense es Apache-2.0 y el dataset fuente tiene terminos CC BY-NC-ND 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (wav2vec2, frontend SSL) + AASIST (backend de clasificacion) |
| Parametros totales | XLS-R-300M (~300M en el frontend) mas backend AASIST; total exacto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 64.600 muestras a 16 kHz (~4,04 s) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `best_model.pth`) |
| Idiomas soportados | no disponibles (modelo de clasificacion de audio, no de texto) |
| Licencia | no disponible para los pesos; codigo Apache-2.0; dataset CC BY-NC-ND 4.0 |
| Formato de pesos | PyTorch (`best_model.pth`, diccionario `model_state` de DeepFense) |

## Arquitectura y entrenamiento

El modelo combina un frontend XLS-R-300M (wav2vec2 preentrenado de fairseq, inicializado desde `xlsr2_300m.pt`) con un backend AASIST para clasificacion binaria. En esta variante el frontend esta descongelado: tanto el encoder SSL como el backend se entrenan de forma conjunta. La receta repite la ejecucion congelada cambiando unicamente `model.frontend.args.freeze` de `true` a `false`, partiendo del mismo inicializador preentrenado y no del checkpoint del detector congelado.

El entrenamiento usa las particiones oficiales de train y validacion de EmoFake, audio a 16 kHz truncado o repetido hasta 64.600 muestras sin recorte aleatorio, sin aumento de datos, batch size 16, Adam con learning rate 0,0001 y weight decay 0,0001, scheduler exponencial con gamma 0,9, maximo 10 epocas y early stopping con paciencia 3. La funcion de perdida es entropia cruzada con pesos `[1.0, 1.0]` y etiquetas 0=spoof, 1=bonafide. Se ejecuto con PyTorch 2.4.1+cu121 y CUDA 12.1. La seleccion de checkpoint se hizo por mejor EER de validacion (proyecto), que fue 0,0000% en la epoca 2, paso 6826.

## Capacidades

- Clasificacion binaria de audio: distingue voz bonafide de voz spoof (sintetica o manipulada).
- Deteccion de deepfakes de voz en ventanas fijas de 64.600 muestras (~4,04 s) a 16 kHz.
- Analisis de audio en espanol e ingles no aplica como tal: es un clasificador de audio, no un modelo de lenguaje; no tiene capacidades multilingues de texto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio generativo.
- Salida basada en logits: `logit_bonafide - logit_spoof` (puntuacion de diferencia de logits) y `logit_bonafide` (puntuacion de proyecto); valores mas altos indican mayor probabilidad de bonafide.

## Casos de uso

- Verificacion de autenticidad en llamadas telefonicas: el modelo puede puntuar segmentos de ~4 s de audio entrante para marcar posibles voces sinteticas en sistemas de atencion al cliente o antifraude, aprovechando su EER de 0,47% en el dominio EmoFake.
- Moderacion de contenido en plataformas de audio: integrado en pipelines de subida de audio para detectar clips generados por TTS o clonacion de voz antes de su publicacion.
- Investigacion en deteccion de deepfakes: base reproducible para estudios de ablacion sobre frontend congelado frente a descongelado, con metricas y manifiestos de procedencia incluidos.
- Evaluacion de robustez entre dominios: el modelo permite medir la degradacion al pasar de EmoFake a InTheWild (EER 15,56%) y ASV19 (EER 58,43%), util para disenar estrategias de adaptacion de dominio.
- Auditoria forense de grabaciones: apoyo a analistas que necesitan una primera senal cuantitativa (diferencia de logits) sobre la probabilidad de que un fragmento sea sintetico.
- Benchmark de referencia para nuevos detectores: sirve como linea base documentada (semilla 42, receta exacta, hashes SHA-256) frente a la cual comparar modelos propios en el mismo protocolo de evaluacion.

## Benchmarks y rendimiento

Resultados held-out para la semilla 42 (evaluaciones fijas de 64.600 muestras, no de utterance completo):

| Conjunto de test | Utterances | EER logit difference (%) | EER project score (%) |
|---|---:|---:|---:|
| EmoFake | 35.000 | 0,4714 | 0,4679 |
| InTheWild | 31.779 | 15,5570 | 15,7495 |
| ASV19 | 71.237 | 58,4338 | 58,4231 |

Mejor EER de validacion (project score): 0,0000% en la epoca 2, paso 6826. EER significa equal error rate; menor es mejor. La puntuacion de diferencia de logits es `logit_bonafide - logit_spoof`; la puntuacion de proyecto es el logit bonafide. Valores mas altos indican mayor probabilidad de bonafide. El resumen del estudio (`study_summary.json`) incluye medias y desviaciones tipicas muestrales entre las semillas 2, 42 y 240, sin agrupar resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint pesa parte de los 3,8 GB del repositorio y el frontend XLS-R-300M ronda los 300M de parametros, por lo que se espera un consumo moderado en FP32 (varios GB), aunque no se da una cifra oficial.
- GPU recomendadas: no disponible; el entrenamiento se ejecuto en un cluster con CUDA 12.1 y el entorno `hg-ssl-sdd.sqsh`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano del encoder es plausible en GPUs de consumo con VRAM suficiente, pero no hay dato oficial.
- Opciones de despliegue: carga mediante DeepFense (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`) con dependencias de fairseq; evaluacion con `test.py` o `evaluation_reference.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed42 | XLS-R-300M + AASIST | 64.600 muestras (~4,04 s) | EER EmoFake 0,47%; InTheWild 15,56%; ASV19 58,43% | Pesos: no disponible; codigo Apache-2.0 | Hugging Face (DeepFense) |
| EmoFake_Wav2Vec2_AASIST_NoAug_Seed42 (frontend congelado) | XLS-R-300M + AASIST | 64.600 muestras | no disponible en esta ficha | Pesos: no disponible; codigo Apache-2.0 | Hugging Face (DeepFense) |
| Otras semillas del estudio (2 y 240, congelado/descongelado) | XLS-R-300M + AASIST | 64.600 muestras | medias y desviaciones en `study_summary.json`, no detalladas aqui | Pesos: no disponible | Hugging Face (DeepFense) |

No se dispone de datos de benchmarks de terceros (por ejemplo, AASIST original o wav2vec2-AASIST de referencia) en la informacion proporcionada para una comparativa cuantitativa externa.

## Limitaciones y advertencias

- Riesgo de alucinacion no aplica como tal, pero si de falsos positivos y falsos negativos: el EER en InTheWild (15,56%) y especialmente en ASV19 (58,43%) muestra una degradacion severa fuera del dominio EmoFake, con rendimiento peor que el azar en ASV19.
- Las evaluaciones son de ventana fija de 64.600 muestras (~4,04 s), no de utterance completo; el rendimiento en audios mas largos no esta caracterizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el dataset fuente EmoFake condiciona el dominio de entrenamiento.
- Limitaciones de idioma: no se especifican idiomas; el modelo opera sobre audio, no sobre texto.
- Restricciones de licencia: la licencia de los pesos no esta disponible; el dataset EmoFake tiene terminos CC BY-NC-ND 4.0 (no comercial, sin derivados), lo que condiciona el uso comercial del modelo entrenado con el. El codigo DeepFense es Apache-2.0, pero no se infiere de ello una licencia de pesos.
- Uso previsto: investigacion en deteccion de deepfakes de voz; no hay declaracion de aptitud para produccion.
- Requiere el inicializador XLS-R-300M (`xlsr2_300m.pt`, SHA-256 `b08927597f2c9eb2ebd7dcc3ac78ee4b5f6021cbac4b3a6c5a9deec445d80ed9`) y materializar los shards de audio embebido del dataset antes de usar rutas locales.
- El comando `test.py` documentado no se volvio a ejecutar tras la subida; el estudio evaluo el checkpoint con `evaluation_reference.py` y carga estricta (`strict=True`).
- El checkpoint usa el diccionario `model_state` de DeepFense; no es cargable con un pipeline estandar de Hugging Face sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed42
- Version con frontend congelado: https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_AASIST_NoAug_Seed42
- Dataset EmoFake: https://huggingface.co/datasets/DeepFense/EmoFake
- Codigo DeepFense: https://github.com/Yaselley/deepfense-framework
