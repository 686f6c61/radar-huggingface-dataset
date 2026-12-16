# DeepFense/EmoFake_Wav2Vec2_MLP_NoAug_Unfrozen_Seed42

## Resumen

EmoFake_Wav2Vec2_MLP_NoAug_Unfrozen_Seed42 es un detector binario de deepfakes de voz desarrollado por DeepFense, construido sobre el codificador auto-supervisado XLS-R-300M (fairseq) con un clasificador MLP acoplado. El modelo distingue entre audio autentico (bonafide, etiqueta 1) y audio sintetico o manipulado (spoof, etiqueta 0) a partir de clips de 16 kHz y 64.600 muestras (aproximadamente 4 segundos). Se trata de una ejecucion concreta (semilla 42) de un estudio que entrena tres semillas independientes (2, 42 y 240), no un ensemble.

La particularidad de esta variante frente a la version con frontend congelado es que tanto el frontend XLS-R-300M como el backend MLP se entrenan de forma completa: el parametro `model.frontend.args.freeze` se cambia de `true` a `false` y se parte del inicializador preentrenado original de XLS-R-300M, no del checkpoint del detector congelado. El entrenamiento usa las particiones oficiales de train/validation/test del dataset EmoFake, sin aumento de datos, con seleccion de checkpoint por EER de validacion. Es relevante como referencia reproducible y auditable (incluye configuraciones, manifiestos de procedencia, sumas SHA-256 y resultados por semilla) para investigacion en deteccion de voz sintetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (wav2vec2, fairseq) como frontend + MLP como backend, ambos entrenables |
| Parametros totales | no disponible (el frontend XLS-R-300M ronda los 300 M; el total exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 64.600 muestras a 16 kHz (aprox. 4,04 s) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `best_model.pth` en fp32/bf16 segun entrenamiento) |
| Idiomas soportados | no disponible (XLS-R es multilingue por preentrenamiento, pero el detector no declara idiomas) |
| Licencia | no disponible para los pesos; datos de entrenamiento bajo CC BY-NC-ND 4.0; codigo DeepFense bajo Apache-2.0 |
| Formato de pesos | PyTorch (`best_model.pth`, diccionario `model_state` de DeepFense) |

## Arquitectura y entrenamiento

El modelo combina un encoder XLS-R-300M (familia wav2vec2 de fairseq) que procesa la forma de onda a 16 kHz y un MLP de clasificacion que produce dos logits (spoof y bonafide). En esta variante el frontend no esta congelado: se inicializa desde `xlsr2_300m.pt` y se ajusta junto con el MLP. La receta usa los primeros 64.600 muestras de cada clip, con repeticion (padding por repeticion) para clips mas cortos y sin recorte aleatorio. No hay aumento de datos. El entrenamiento emplea batch de 16, Adam con learning rate 1e-4 y weight decay 1e-4, scheduler exponencial con gamma 0,9, maximo de 10 epocas, paciencia de early stopping de 3 y entropia cruzada con pesos [1.0, 1.0]. El mejor checkpoint se selecciona por EER de validacion. Entorno: PyTorch 2.4.1+cu121, CUDA 12.1.

La innovacion metodologica principal es la trazabilidad: el repositorio publica configuraciones resueltas (`config.original.yaml`, `config.launch.yaml`, `config.yaml` portable), historial de validacion, metricas de los tres tests held-out, resumen por semillas (`study_summary.json`), manifiesto de protocolo, procedencia y sumas SHA-256. El checkpoint tiene SHA-256 `ab69e5ed57e814b54d890b958b461c6c71bf25599c4a59d1ec0094a9d6fcd87a`. La evaluacion reportada se ejecuto con `evaluation_reference.py` (carga con `strict=True`), no con `test.py`, y las metricas son sobre ventanas fijas de 64.600 muestras, no sobre utterances completos.

## Capacidades

- Clasificacion binaria de audio: deteccion de voz sintetica o manipulada (spoof) frente a voz autentica (bonafide).
- Entrada de audio a 16 kHz con ventana fija de 64.600 muestras; clips mas cortos se repiten hasta completar la ventana.
- Salida de dos logits; la puntuacion de decision habitual es `logit_bonafide - logit_spoof` (mayor valor implica mas probabilidad de bonafide).
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un clasificador de audio.
- No declara soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas de forma explicita para el detector (aunque el encoder base XLS-R es multilingue).
- No dispone de modo de razonamiento ni capacidades de vision o audio generativo.

## Casos de uso

- Filtrado de audio en plataformas de contenido: clasificar clips subidos por usuarios para marcar posible voz sintetica antes de publicacion, usando ventanas de 64.600 muestras a 16 kHz.
- Verificacion en sistemas de autenticacion por voz: como capa adicional que puntua si una grabacion de enrolamiento o acceso parece bonafide o spoof, combinada con otros factores.
- Investigacion en forense de audio: linea base reproducible (semilla fija, configuracion y metricas publicadas) para comparar nuevos detectores en EmoFake, InTheWild y ASV19.
- Auditoria de datasets de voz: detectar muestras sinteticas o manipuladas dentro de corpus de entrenamiento antes de usarlos en modelos ASR o TTS.
- Monitorizacion de llamadas y atencion al cliente: analizar segmentos de 4 segundos de grabaciones para estimar la probabilidad de voz sintetica en revisiones de calidad o antifraude.
- Evaluacion de robustez de contramedidas ASV (anti-spoofing): medir EER en particiones ASV19 como referencia para sistemas de verificacion de hablante.
- Docencia y replicacion: el paquete de configuraciones, manifiestos y sumas de verificacion permite reproducir el experimento en entornos de investigacion con DeepFense y fairseq.

## Benchmarks y rendimiento

Resultados held-out publicados para la semilla 42 (ventanas fijas de 64.600 muestras; EER menor es mejor):

| Conjunto de test | Utterances | EER (logit difference, %) | EER (project score, %) |
|---|---:|---:|---:|
| EmoFake | 35.000 | 0,4857 | 0,5304 |
| InTheWild | 31.779 | 17,2314 | 17,2314 |
| ASV19 | 71.237 | 57,9741 | 57,9903 |

Mejor EER de validacion (project score): 0,0000 % en la epoca 1, paso 3413. La validacion se usa solo para seleccion de checkpoint y es independiente de los tests. `study_summary.json` incluye medias aritmeticas y desviaciones estandar muestrales por semilla para los cuatro grupos de modelos del estudio, sin agrupar resultados entre semillas. No se publican comparaciones con MMLU, HumanEval ni GSM8K por tratarse de un clasificador de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 3,8 GB y el checkpoint incluye modelo, optimizador y metadatos, por lo que el peso del modelo es menor que el tamano del repositorio. Un encoder XLS-R-300M en fp32 ronda los 1,2 GB de pesos, mas activaciones de la ventana de 64.600 muestras.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se ejecuto en un cluster con el entorno `hg-ssl-sdd.sqsh`, CUDA 12.1 y PyTorch 2.4.1+cu121. Para inferencia, una GPU con 8-16 GB de VRAM es suficiente en funcion de la precision y del batch.
- GPU de consumo: cabe previsiblemente en RTX 3060/4070/4090 en fp32 o fp16, aunque no hay mediciones publicadas.
- Opciones de despliegue: no hay exportaciones GGUF, ONNX ni integracion con vLLM, llama.cpp u Ollama. El despliegue previsto es mediante el codigo DeepFense (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`) y dependencias de fairseq, cargando `best_model.pth` con `model_state`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmoFake_Wav2Vec2_MLP_NoAug_Unfrozen_Seed42 | XLS-R-300M + MLP (total no disponible) | Ventana fija de 64.600 muestras a 16 kHz | EER 0,49 % en EmoFake; 17,23 % en InTheWild; 57,97 % en ASV19 (semilla 42) | Pesos no disponible; datos CC BY-NC-ND 4.0 | Hugging Face (DeepFense) |
| EmoFake_Wav2Vec2_MLP_NoAug_Seed42 (frontend congelado) | XLS-R-300M congelado + MLP | Igual, 64.600 muestras a 16 kHz | Resultados por semilla en `study_summary.json` del estudio (no detallados aqui) | Pesos no disponible; datos CC BY-NC-ND 4.0 | Hugging Face (DeepFense) |
| Otras variantes del estudio (semillas 2 y 240; grupos con y sin aumento) | XLS-R-300M + MLP | Igual | Medias y desviaciones en `study_summary.json` | Pesos no disponible; datos CC BY-NC-ND 4.0 | Hugging Face (DeepFense) |

No se dispone de comparaciones con detectores externos (por ejemplo, sistemas de la familia AASIST o wav2vec2 anti-spoofing de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo se entrena exclusivamente con las particiones de EmoFake y puede no generalizar a otros generadores de voz o condiciones acusticas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos; el EER en ASV19 (57,97 %) indica un rendimiento muy pobre en ese dominio, peor que el azar, por lo que no debe usarse tal cual en ese escenario.
- Limitaciones de contexto o idioma: la entrada es una ventana fija de 64.600 muestras (aprox. 4 s), no el utterance completo; clips mas largos se evaluan por ventanas y clips mas cortos se repiten. No se declaran idiomas soportados.
- Restricciones de licencia: los pesos no tienen licencia declarada; los datos de entrenamiento (DeepFense/EmoFake) conservan CC BY-NC-ND 4.0, lo que restringe el uso comercial y las obras derivadas. El codigo DeepFense es Apache-2.0, pero la licencia del codigo no implica licencia de los pesos.
- Caveats de produccion: el checkpoint se carga con DeepFense (`model_state`) y requiere el inicializador `xlsr2_300m.pt` (SHA-256 `b08927597f2c9eb2ebd7dcc3ac78ee4b5f6021cbac4b3a6c5a9deec445d80ed9`) para construir el modelo antes de restaurar pesos; hay que editar `config.yaml` con rutas locales de datos Parquet, audio y salida. El comando `test.py` no se volvio a ejecutar tras la subida; la evaluacion real uso `evaluation_reference.py` con `strict=True`. Las metricas son de ventanas fijas, no de utterances completos. El modelo es una ejecucion unica (semilla 42), no un ensemble.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_MLP_NoAug_Unfrozen_Seed42
- Version con frontend congelado: https://huggingface.co/DeepFense/EmoFake_Wav2Vec2_MLP_NoAug_Seed42
- Dataset EmoFake: https://huggingface.co/datasets/DeepFense/EmoFake
- Codigo DeepFense (commit de referencia): https://github.com/Yaselley/deepfense-framework (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`)
