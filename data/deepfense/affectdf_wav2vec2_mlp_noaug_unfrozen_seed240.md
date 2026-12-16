# DeepFense/AffectDF_Wav2Vec2_MLP_NoAug_Unfrozen_Seed240

## Resumen

AffectDF_Wav2Vec2_MLP_NoAug_Unfrozen_Seed240 es un detector binario de deepfakes de voz (audio anti-spoofing) desarrollado por DeepFense. Se construye sobre el encoder auto-supervisado XLS-R-300M de fairseq, que en esta variante se mantiene completamente entrenable (frontend "unfrozen"), seguido de una cabeza de clasificacion MLP. El modelo se ha entrenado sobre el conjunto AffectDF y forma parte de un estudio de tres semillas independientes (2, 42 y 240), no de un ensemble.

La relevancia practica del modelo radica en su caso de uso: la deteccion de audio sintetico o manipulado en escenarios de verificacion de hablante y antifraude. El checkpoint se publica con trazabilidad completa (configuraciones, metricas por particion, manifiesto de protocolo y sumas SHA-256), lo que facilita la reproducibilidad. El repositorio ocupa 3,8 GB y los pesos se distribuyen en formato PyTorch (`.pth`), requiriendo el framework DeepFense para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (wav2vec 2.0, encoder SSL de fairseq) con frontend entrenable + cabeza MLP |
| Parametros totales | ~300 M en el encoder XLS-R-300M; parametros exactos de la cabeza MLP no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 64.600 muestras a 16 kHz (~4,04 s) |
| Tipos de cuantizacion | No disponible (solo checkpoint PyTorch en precision de entrenamiento) |
| Idiomas soportados | No disponible (el encoder XLS-R es multilingue, pero el detector no declara idiomas) |
| Licencia | No disponible para los pesos; datos AffectDF bajo CC BY-NC 4.0; codigo DeepFense Apache-2.0 |
| Formato de pesos | PyTorch (`best_model.pth`, diccionario `model_state` de DeepFense) |

## Arquitectura y entrenamiento

El modelo combina un encoder XLS-R-300M (familia wav2vec 2.0 de fairseq, inicializado desde `xlsr2_300m.pt`) con una cabeza MLP de clasificacion binaria. A diferencia de la variante congelada, aqui el frontend SSL se entrena de extremo a extremo junto con el backend. La entrada se trunca a las primeras 64.600 muestras (16 kHz), rellenando por repeticion los clips mas cortos, sin recorte aleatorio. Las etiquetas son 0 = spoof y 1 = bonafide.

El entrenamiento usa las particiones oficiales de train/validation de AffectDF, sin aumento de datos, batch size 16, Adam con learning rate 0,0001 y weight decay 0,0001, scheduler exponencial con gamma 0,9, hasta 10 epocas con early stopping (paciencia 3) y entropia cruzada con pesos [1,0, 1,0]. La seleccion de checkpoint se hace por mejor EER de validacion (0,3290 % en la epoca 8, paso 43.504). El entorno es PyTorch 2.4.1+cu121 con CUDA 12.1.

## Capacidades

- Clasificacion binaria de audio: distingue voz real (bonafide) de voz sintetica o manipulada (spoof).
- Puntuacion continua mediante logits: el score de diferencia de logits (`logit_bonafide - logit_spoof`) y el score de proyecto (logit bonafide) permiten ajustar umbrales.
- Procesamiento de clips de hasta 64.600 muestras a 16 kHz (~4 s); clips mas largos se truncan.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto, codigo ni respuestas conversacionales.
- No incorpora modo de razonamiento (thinking), vision ni audio generativo.
- Capacidad multilingue no declarada explicitamente, aunque el encoder base XLS-R se preentreno en 128 idiomas.

## Casos de uso

- Verificacion antifraude en banca y telecomunicaciones: clasificar llamadas o fragmentos de ~4 s para detectar voz sintetica en procesos de autenticacion por voz, usando el score de logits como puntuacion de riesgo ajustable por umbral.
- Filtrado de datasets de audio para entrenamiento: descartar muestras generadas por TTS o voice conversion antes de entrenar modelos ASR o de identificacion de hablante, reduciendo contaminacion del corpus.
- Moderacion de contenido en plataformas de audio: marcar clips subidos por usuarios con probabilidad de ser sinteticos como senal previa a revision humana.
- Investigacion en anti-spoofing: linea base reproducible (semilla 240, configuracion completa y metricas por particion) para comparar variantes con frontend congelado frente a entrenable.
- Evaluacion de robustez entre dominios: el modelo reporta EER en conjuntos externos (InTheWild, ASV19), util para medir generalizacion en estudios de deteccion de deepfakes.
- Integracion en pipelines de verificacion de locutor (ASV): como modulo complementario que puntua la probabilidad de spoof antes de aceptar una identificacion biometrica.
- Auditoria de sistemas de sintesis de voz: evaluar la detectabilidad de un generador TTS/VC concreto midiendo el EER del detector sobre sus salidas.

## Benchmarks y rendimiento

Resultados publicados para la semilla 240 (evaluacion fija de 64.600 muestras; EER mas bajo es mejor):

| Conjunto de test | Enunciados | EER (diferencia de logits) % | EER (score de proyecto) % |
|---|---:|---:|---:|
| AffectDF | 175.468 | 14,5621 | 14,5627 |
| InTheWild | 31.779 | 47,5695 | 46,9366 |
| ASV19 | 71.237 | 43,1952 | 43,3720 |

Mejor EER de validacion (score de proyecto): 0,3290 % en la epoca 8, paso 43.504. La validacion se usa para seleccionar checkpoint y es independiente de los tests. `study_summary.json` recoge medias y desviaciones tipicas muestrales de las tres semillas (2, 42, 240) por grupo de modelo, sin agregar resultados entre semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2-2 GB en FP32 para los ~300 M de parametros del encoder mas la MLP; el checkpoint completo con optimizador y metadatos ocupa 3,8 GB en disco.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias para inferencia, pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: carga mediante el framework DeepFense (`test.py` o `evaluation_reference.py`); no se publican pesos en GGUF, ONNX ni integracion con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas frente a otros detectores de deepfake de voz (por ejemplo, sistemas basados en AASIST o wav2vec 2.0 congelado). La unica referencia interna es la variante congelada del mismo autor, `DeepFense/AffectDF_Wav2Vec2_MLP_NoAug_Seed240`, que comparte receta salvo por el congelado del frontend (`freeze: true` frente a `false`).

| Modelo | Encoder | Frontend | Semilla | Licencia de pesos |
|---|---|---|---|---|
| AffectDF_Wav2Vec2_MLP_NoAug_Unfrozen_Seed240 | XLS-R-300M | Entrenable | 240 | No disponible |
| AffectDF_Wav2Vec2_MLP_NoAug_Seed240 | XLS-R-300M | Congelado | 240 | No disponible |

## Limitaciones y advertencias

- Licencia de los pesos no declarada: el codigo DeepFense es Apache-2.0, pero el autor indica explicitamente que no se infiere una licencia de pesos a partir de la del codigo. Uso comercial no garantizado.
- Los datos de entrenamiento AffectDF estan bajo CC BY-NC 4.0 (no comercial), lo que condiciona el uso derivado.
- Uso previsto exclusivamente para investigacion en deteccion de deepfakes de voz.
- Evaluacion truncada a 64.600 muestras (~4 s): no son resultados sobre enunciados completos, y el rendimiento en audios mas largos no esta caracterizado.
- Degradacion fuerte fuera de dominio: el EER sube de 14,56 % en AffectDF a 47,57 % en InTheWild y 43,20 % en ASV19, lo que indica baja generalizacion a condiciones no vistas.
- Riesgo de falsos positivos y negativos elevado en entornos reales; no debe usarse como unico criterio de decision en produccion.
- Requiere el framework DeepFense en un commit concreto y el inicializador `xlsr2_300m.pt` de fairseq para construir el modelo antes de restaurar el checkpoint.
- El comando `test.py` documentado no se volvio a ejecutar tras la subida; la evaluacion real del estudio uso `evaluation_reference.py` con dependencias de Slurm y del layout del cluster original.
- Sesgos conocidos no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_MLP_NoAug_Unfrozen_Seed240
- Variante congelada: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_MLP_NoAug_Seed240
- Dataset AffectDF: https://huggingface.co/datasets/DeepFense/AffectDF
- Codigo DeepFense: https://github.com/Yaselley/deepfense-framework (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`)
