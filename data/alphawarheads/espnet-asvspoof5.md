# Alphawarheads/espnet-asvspoof5

## Resumen

ESPnet ASVspoof5 Track 1 (epoch 20) es un clasificador binario de audio orientado a la deteccion de ataques de suplantacion de voz (anti-spoofing, tambien conocido como deteccion de deepfakes de audio). Lo desarrolla el usuario Alphawarheads sobre la infraestructura ESPnet2 y se publica como un baseline inicial, no como un sistema ajustado ni estado del arte. El modelo distingue entre audio autentico (bonafide) y audio sintetico o manipulado (spoof), una tarea critica para la verificacion automatica de hablante (ASV) en entornos donde los ataques de sintesis de voz y conversion de voz son una amenaza real.

Tecnicamente combina un frontend congelado WavLM Base+ (via S3PRL) con un codificador Transformer de cuatro bloques de 128 dimensiones y cuatro cabezas de atencion, seguido de mean pooling y una cabeza lineal. El checkpoint se entreno sobre los splits publicos de ASVspoof5 Track 1 (182.357 utterances de entrenamiento, 140.950 de desarrollo y 680.774 de evaluacion) durante 20 epocas en una unica RTX 3090.

Es relevante ahora porque ASVspoof5 es el benchmark de referencia para anti-spoofing en el ciclo de evaluacion 2024-2025, y este checkpoint ofrece un punto de partida reproducible (con SHA256 publicado y metricas EER/minDCF/CLLR) para quienes quieran construir sistemas de deteccion de voz sintetica con ESPnet. No obstante, sus propios autores advierten de que es un baseline sin calibrar y que no debe interpretarse como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend WavLM Base+ congelado (S3PRL) + Transformer encoder de 4 bloques (128 dim, 4 cabezas, FFN 1024, dropout 0.1) + mean pooling + cabeza lineal |
| Parametros totales | no disponible (el checkpoint `20epoch.pth` ocupa 383.338.365 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio a 16 kHz, sin ventana de contexto documentada) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pth` de ESPnet; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponibles (la tarea es independiente del idioma, pero no se declara cobertura) |
| Licencia | no disponible (la model card indica explicitamente que no se afirma licencia adicional sobre el checkpoint) |
| Formato de pesos | `.pth` (checkpoint PyTorch de ESPnet2) + `config.yaml` |

## Arquitectura y entrenamiento

El modelo sigue un diseno de clasificacion de audio en dos etapas. La primera es un extractor de caracteristicas WavLM Base+ preentrenado y **congelado** durante todo el entrenamiento, cargado a traves de S3PRL; esto evita reentrenar el frontend y reduce el coste computacional. La segunda es un codificador Transformer ligero de cuatro bloques con 128 dimensiones de modelo, cuatro cabezas de atencion, dimension feed-forward de 1024 y dropout de 0.1, sobre el que se aplica mean pooling temporal y una cabeza lineal que produce dos logits de clase (mas un token reservado `<unk>`). La salida se convierte en la puntuacion `log(P_bonafide) - log(P_spoof)`.

El entrenamiento uso los splits publicos de ASVspoof5 Track 1 (no Track 2), con 182.357 utterances de entrenamiento y 140.950 de desarrollo. Se ejecuto en una sola RTX 3090 durante 20 epocas, con batch size 16, cuatro workers de carga de datos, AMP, optimizador Adam con learning rate 3e-4 y 2.000 pasos de warmup. En esa ejecucion historica la validacion por epoca sobre desarrollo estaba desactivada; la receta actual la habilita. El checkpoint publicado es distinto del run de reentrenamiento limpio que sigue en curso, y no se documento RLHF, DPO ni ningun ajuste por preferencias.

## Capacidades

- Clasificacion binaria de audio en bonafide frente a spoof (deteccion de voz sintetica, conversion de voz y replay).
- Puntuacion continua mediante `log(P_bonafide) - log(P_spoof)`, util para umbralizar y para calcular metricas de calibracion (CLLR, actDCF).
- Procesamiento de audio a 16 kHz con la entrada estandar de ESPnet (`wav.scp`).
- Inferencia por lotes con `espnet2.bin.cls_inference`, incluyendo salida de todas las probabilidades.
- Integracion con el ecosistema ESPnet2 y la receta oficial de ASVspoof5 Track 1 para scoring nativo.
- No soporta tool calling, function calling, agentes, vision, audio de entrada mas alla de la clasificacion, ni modo de razonamiento explicito.

## Casos de uso

- **Deteccion de deepfakes en verificacion de hablante (ASV)**: el modelo se usaria como modulo de contramedida (CM) delante o en paralelo de un sistema ASV, puntuando cada utterance y rechazando aquellas con alta probabilidad de spoof. Es adecuado porque se entreno especificamente sobre ASVspoof5 Track 1, el corpus de referencia para esta tarea.
- **Filtrado de audios sinteticos en pipelines de datos**: antes de incorporar grabaciones a un corpus de entrenamiento o a un archivo, se puede pasar cada fichero por el clasificador y descartar los que superen un umbral de `log(P_bonafide) - log(P_spoof)`, reduciendo la contaminacion por voz generada.
- **Auditoria de contenidos de audio en plataformas**: para moderacion o verificacion de autenticidad de mensajes de voz, el modelo ofrece una puntuacion rapida por utterance que puede alimentar una cola de revision humana.
- **Investigacion en anti-spoofing**: como baseline reproducible (SHA256 publicado, configuracion original y metricas EER/minDCF/CLLR) para comparar nuevas arquitecturas o estrategias de calibracion sobre ASVspoof5.
- **Prototipado de sistemas de autenticacion por voz**: en un entorno de laboratorio, integrar el clasificador como capa de rechazo antes de la verificacion biometrica para estudiar el impacto en la tasa de falsa aceptacion.
- **Generacion de conjuntos de evaluacion**: usar las puntuaciones del modelo para seleccionar muestras dificiles (cerca del umbral) y construir subconjuntos de test mas exigentes para evaluar sistemas ASV.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los 680.774 utterances del conjunto de evaluacion de ASVspoof5 Track 1 (inferencia fresca del 2026-12-05):

| Metrica | Valor |
|---|---:|
| EER (%) | 7.024373391 |
| minDCF | 0.1849608025882688 |
| CLLR (bits) | 2.883361802 |
| actDCF | 0.1992091569964971 |
| Accuracy | 87.25% |
| mAP | 81.77% |
| AUC | 95.05% |

Las puntuaciones no estan calibradas y las metricas CLLR y actDCF son sensibles a la calibracion. No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita; el checkpoint pesa unos 383 MB y el frontend WavLM Base+ anade varios cientos de MB, por lo que en FP32 se puede inferir con comodidad en GPUs de 8-12 GB.
- **GPU recomendadas**: el entrenamiento historico uso una unica RTX 3090. Para inferencia, cualquier GPU con al menos 8 GB es suficiente; A100/H100 no son necesarias pero acelerarian el throughput.
- **Consumer GPU**: si, cabe en RTX 3060/3070/3080/3090, RTX 4060/4070/4080/4090 y equivalentes.
- **Opciones de despliegue**: `espnet2.bin.cls_inference` (entrada oficial), con soporte de `--ngpu`, `--batch_size` y `--num_workers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- **Latencia y throughput**: no disponibles. La evaluacion oficial uso batch size 1 con 32 workers de carga de datos por shard en dos GPUs, sin cifras de latencia publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, la tarea (contramedida de anti-spoofing sobre ASVspoof5) es la misma que abordan los sistemas presentados en las ediciones de la challenge ASVspoof, habitualmente construidos sobre frontends tipo WavLM, Wav2Vec2 o AASIST, pero no se aportan sus cifras en este material.

| Modelo | Parametros | Contexto | EER ASVspoof5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESPnet ASVspoof5 (este) | no disponible | no disponible | 7.02% | no disponible | Hugging Face |
| Alternativas ASVspoof5 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un **baseline inicial**, no un sistema ajustado ni estado del arte; los propios autores lo declaran como tal.
- El rendimiento solo esta medido en ASVspoof5 Track 1 y no establece fiabilidad sobre otros corpus ni sobre ataques del mundo real.
- Las puntuaciones **no estan calibradas**: CLLR y actDCF dependen de la calibracion y no deben compararse sin normalizar.
- La validacion por epoca sobre desarrollo estaba desactivada en el run historico, por lo que no hay garantia de que el epoch 20 sea el optimo.
- El checkpoint es distinto del reentrenamiento limpio en curso; los resultados no validan el flujo completo de la receta compartida (stage-7).
- No se afirma ninguna licencia sobre el checkpoint; antes de uso comercial hay que consultar los terminos del dataset ASVspoof5 (Zenodo) y del modelo upstream WavLM.
- El frontend WavLM se descarga en el primer uso desde S3PRL; el repositorio no es autocontenido ni un archivo completo del model zoo de ESPnet.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si existe riesgo de falsos negativos y falsos positivos en la deteccion.
- No se declaran sesgos por idioma, genero o tipo de ataque; la cobertura de ataques desconocidos no esta caracterizada.
- El orden de tokens debe preservarse (`spoof`, `bonafide`, `<unk>`); `<unk>` es un token reservado, no una tercera clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alphawarheads/espnet-asvspoof5
- Receta ESPnet ASVspoof5 cls1 (README): https://github.com/Alphawarheads/espnet/blob/bootcamp/asvspoof5-cls/egs2/asvspoof5/cls1/README.md
- Dataset ASVspoof5 (Zenodo): https://zenodo.org/records/14498691
- Repositorio ESPnet: https://github.com/espnet/espnet
- S3PRL (frontend WavLM): https://github.com/s3prl/s3prl
