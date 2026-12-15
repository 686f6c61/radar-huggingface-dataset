# MostafaMaroof/wav2vec2-arabic-phoneme-asr

## Resumen

`MostafaMaroof/wav2vec2-arabic-phoneme-asr` es un modelo de reconocimiento automático del habla (ASR) especializado en la transcripción fonética del árabe. Desarrollado por el usuario MostafaMaroof y publicado en Hugging Face, parte del modelo base `facebook/wav2vec2-large-xlsr-53` y se ha afinado mediante CTC (Connectionist Temporal Classification) para emitir secuencias de fonemas en lugar de texto árabe. Su propósito principal es la evaluación de pronunciación y el análisis fonético en árabe estándar moderno y recitación coránica.

El modelo v3 aquí descrito se entrena a partir de la versión anterior (v2) del mismo repositorio, con datos depurados (se eliminaron 3.353 clips con transcripciones inconsistentes) y aumento de datos durante el entrenamiento (cambios aleatorios de velocidad, ruido ligero y enmascarado de fragmentos). Emplea aproximadamente 315,5 millones de parámetros y un tamaño de repositorio de 5,0 GB, con licencia Apache 2.0.

Es relevante ahora porque el autor ha publicado un modelo sucesor, `w2v-bert-2.0-arabic-phoneme-asr`, que reduce el error fonético en torno a un 44 % (PER de 5,23 % frente a 9,33 % en `iqra_dev`). Este repositorio permanece en línea pero no recibirá más actualizaciones, por lo que se recomienda solo para proyectos existentes o como referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional-autoencoder + encoder Transformer) con cabeza CTC |
| Parametros totales | 315.520.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada limitada por la arquitectura Wav2Vec2) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones específicas) |
| Idiomas soportados | árabe (`ar`), árabe estándar moderno y recitación coránica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `facebook/wav2vec2-large-xlsr-53`, una arquitectura Wav2Vec2 con encoder Transformer preentrenado en 53 idiomas. Sobre esa base se añade una cabeza CTC para la clasificación de fonemas. La salida es una secuencia de fonemas en estilo Halabi, separados por espacios, sin texto árabe. El procesado de audio requiere entradas de 16 kHz mono.

El entrenamiento de v3 parte de la versión v2 del repositorio y se realizó durante 16.086 pasos, con aproximadamente 2 minutos de audio por paso y una tasa de aprendizaje de 5e-5 con decaimiento hasta cero, en una única GPU T4 de Kaggle durante unas 6 horas. Los datos de entrenamiento incluyen Arabic Speech Corpus (3,5 horas) e Iqra_train (75,1 horas tras la limpieza). Se aplicó aumento de datos con cambios aleatorios de velocidad, adición de ruido ligero y enmascarado de fragmentos cortos para mejorar la robustez frente a distintas voces y condiciones de grabación. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento fonético del habla árabe: emite secuencias de fonemas en estilo Halabi, no texto árabe.
- Evaluación de pronunciación: útil para comprobar la corrección fonética en árabe estándar moderno y recitación coránica.
- Salida limpia en v3: los fonemas se separan por espacios (sin el carácter `|` que introducía v2).
- Procesado de audio a 16 kHz mono.
- Sin soporte documentado de tool calling, agentes, visión, audio de salida ni modo de razonamiento.
- Capacidad multilingüe: no; solo árabe.

## Casos de uso

- Evaluación de pronunciación en aprendizaje de árabe: el modelo transcribe los fonemas emitidos por un estudiante y permite compararlos con la secuencia esperada para detectar errores en vocales cortas (fatha, kasra, damma), que son el error más frecuente.
- Verificación de recitación coránica: al emitir fonemas en estilo Halabi, se puede alinear la salida con la transcripción fonética de referencia para señalar desviaciones en la recitación.
- Investigación fonética y corpus lingüísticos: generación de transcripciones fonéticas automáticas sobre grabaciones de árabe estándar para estudios de variación y análisis acústico.
- Sistemas de corrección de pronunciación en aplicaciones educativas: integración en pipelines que comparan la salida del modelo con una secuencia objetivo y devuelven retroalimentación al usuario.
- Preprocesado para sistemas de ASR en árabe: la secuencia de fonemas puede servir como representación intermedia para etapas posteriores de reconocimiento o alineamiento.
- Análisis de calidad de grabaciones: detectar clips con transcripciones inconsistentes comparando la salida fonética con etiquetas existentes, como se hizo al depurar los datos de entrenamiento.
- Proyectos heredados que ya dependen de la salida de v2: el repositorio permite cargar la versión anterior con `revision="v2"`, manteniendo compatibilidad mientras se migra al modelo sucesor.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de PER (Phoneme Error Rate, porcentaje de fonemas incorrectos; menor es mejor):

| Conjunto de prueba | Clips | v2 | v3 |
|---|---|---|---|
| `iqra_dev` | 2.588 | 10,97 % | 9,33 % |
| `asc_test` | 95 | 4,40 % | 3,41 % |

Notas del autor: `iqra_dev` es el conjunto principal y sus transcripciones se generaron automáticamente, por lo que parte de los "errores" contabilizados son en realidad errores de la transcripción. `asc_test` es habla de calidad de estudio y v2 vio estos clips durante el entrenamiento, por lo que debe interpretarse como una guía aproximada. El modelo sucesor `w2v-bert-2.0-arabic-phoneme-asr` obtiene un PER de 5,23 % en `iqra_dev` frente al 9,33 % de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 315,5 millones de parámetros en fp32 se sitúa en torno a 1,3 GB de pesos, más overhead de activaciones.
- GPU recomendadas: el autor entrenó en una única GPU T4 de Kaggle; para inferencia son suficientes GPU consumer de gama media.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4 GB o más de VRAM en fp32, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: `transformers` (clase `Wav2Vec2ForCTC` y `Wav2Vec2Processor`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PER (`iqra_dev`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MostafaMaroof/wav2vec2-arabic-phoneme-asr` (v3) | 315,5 M | no disponible | 9,33 % | Apache 2.0 | Hugging Face |
| `MostafaMaroof/w2v-bert-2.0-arabic-phoneme-asr` | no disponible | no disponible | 5,23 % | no disponible | Hugging Face |
| `facebook/wav2vec2-large-xlsr-53` (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo sucesor del mismo autor es la alternativa directa: usa el mismo conjunto de fonemas y reduce el PER en torno a un 44 %, por lo que es la opción recomendada para proyectos nuevos. El modelo base `facebook/wav2vec2-large-xlsr-53` es el punto de partida del afinado y no está especializado en fonemas árabes.

## Limitaciones y advertencias

- Solo funciona con árabe estándar moderno y recitación coránica; los dialectos y el habla coloquial no están soportados.
- La mayoría de los errores restantes corresponden a vocales cortas (fatha, kasra, damma).
- La salida es una secuencia de fonemas en estilo Halabi, no texto árabe; no debe interpretarse como transcripción ortográfica.
- El modelo está marcado como reemplazado: no recibirá más actualizaciones y se recomienda migrar a `w2v-bert-2.0-arabic-phoneme-asr`.
- Las métricas de `asc_test` son aproximadas porque v2 vio esos clips durante el entrenamiento.
- Las transcripciones de `iqra_dev` se generaron automáticamente, por lo que el PER reportado puede estar sobreestimado.
- Es necesario leer la salida token a token: `processor.batch_decode` une los fonemas sin espacios (`f ii h` se convierte en `fiih`).
- En lotes con clips de distinta longitud hay que recortar cada salida a su longitud real mediante `model._get_feat_extract_output_lengths(attention_mask.sum(-1))`.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- No se documentan sesgos específicos ni tasas de alucinación (el modelo no genera texto libre).

## Enlaces

- Hugging Face: https://huggingface.co/MostafaMaroof/wav2vec2-arabic-phoneme-asr
- Modelo sucesor: https://huggingface.co/MostafaMaroof/w2v-bert-2.0-arabic-phoneme-asr
- Modelo base: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
- Dataset Arabic Speech Corpus: https://huggingface.co/datasets/tunis-ai/arabic_speech_corpus
- Dataset Iqra_train: https://huggingface.co/datasets/IqraEval/Iqra_train
