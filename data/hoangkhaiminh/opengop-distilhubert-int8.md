# hoangkhaiminh/opengop-distilhubert-int8

## Resumen

`opengop-distilhubert-int8` es un sistema de evaluación de pronunciación del inglés (pronunciation assessment) desarrollado por el usuario `hoangkhaiminh` y publicado bajo licencia Apache-2.0. Se construye sobre el backbone `ntu-spml/distilhubert` (2 capas Transformer, también Apache-2.0) y se distribuye en formato ONNX con cuantización selectiva INT8, con el objetivo explícito de ejecutarse íntegramente en el navegador mediante WebAssembly (`onnxruntime-web`) sin enviar audio a servidores.

El modelo resuelve la evaluación multi-granular de pronunciación para aprendices de inglés como segunda lengua (ESL): produce puntuaciones a nivel de fonema, palabra (incluyendo acento léxico) y enunciado (accuracy, fluency, prosody, total y completeness), además de detección de errores de pronunciación (mispronunciation detection). Su relevancia radica en combinar licencia permisiva (a diferencia de Kaldi/GOPT, con componentes GPL o BSD), ausencia de dependencias de Kaldi y un tamaño de encoder de ~50 MB, lo que permite inferencia en CPU a ~185 ms en 2 vCPU x86 y ~55-65 ms en Apple M1.

El repositorio ocupa 0,1 GB e incluye el encoder CTC+SUPERB cuantizado, un scorer Transformer Pre-LN de 5 folds (~10 MB) y un head opcional en NumPy para habla espontánea. Está entrenado con `LibriSpeech train-clean-100` y `speechocean762`, y su evaluación se reporta sobre el split oficial de test de `speechocean762` (125 hablantes no vistos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DistilHuBERT (Transformer de 2 capas) con cabeza CTC + SUPERB; scorer Transformer Pre-LN de 5 folds |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 selectivo (MatMul/Gemm en INT8, Conv1d de forma de onda en FP32); se reporta tambien ablacion Full INT8 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_ctc_superb_int8.onnx` ~50 MB, `mini_gopt_scorer.onnx` ~10 MB), JSON de configuracion, head opcional en NumPy (`tier1_utterance_head.json` ~44 MB) |

## Arquitectura y entrenamiento

El sistema se compone de dos piezas principales: un encoder unificado CTC + SUPERB derivado de `ntu-spml/distilhubert` (Transformer de 2 capas, destilado de HuBERT) y un scorer Transformer Pre-LN entrenado con validación cruzada de 5 folds sobre particiones disjuntas por hablante. El encoder procesa la forma de onda cruda mediante convoluciones `Conv1d` que se mantienen en FP32 durante la cuantización, mientras que las operaciones `MatMul`/`Gemm` se cuantizan a INT8; esta cuantización selectiva evita la degradación observada en Full INT8 (caída de 0,11 en PCC de fonema y 0,07 en PCC total de enunciado respecto a FP32 emparejado).

El entrenamiento utiliza `LibriSpeech train-clean-100` (CC-BY-4.0) para el componente CTC/SUPERB y `speechocean762` (CC-BY-4.0, hablantes con L1 mandarín) para el scorer de evaluación de pronunciación, sin datos de `L2-ARCTIC`. El diccionario de fonemas proviene de `cmusphinx/cmudict` (BSD-2-Clause). No se especifica el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es la cuantización selectiva que preserva la paridad con FP32 (>0,99 en correlación a nivel de enunciado, ~0,99 a nivel de fonema) mientras reduce el encoder de ~94 MB a ~50 MB.

## Capacidades

- Evaluación de pronunciación multi-granular: fonema, palabra (con acento léxico) y enunciado.
- Métricas de enunciado: accuracy, fluency, prosody, total y completeness.
- Detección de errores de pronunciación (mispronunciation detection) con AUROC reportado de 0,94 a nivel de fonema.
- Evaluación de habla leída (scripted) y, mediante el head opcional `tier1_utterance_head.json`, de habla espontánea (`text=None`).
- Inferencia en CPU y en navegador mediante WebAssembly (`onnxruntime-web`), sin dependencias de Kaldi.
- Transferencia zero-shot entre L1: entrenado solo con L1 mandarín y nativo, se reporta buen rendimiento en detección de omisión de consonante final de sílaba en otras L1 (especialmente vietnamita).
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Aplicaciones de aprendizaje de inglés en navegador: el modelo puede ejecutarse 100% en cliente vía `onnxruntime-web` (~50 MB de encoder) para dar feedback de pronunciación sin enviar audio a servidores, lo que simplifica el cumplimiento de privacidad (RGPD) en productos educativos.
- Corrección de pronunciación en tiempo real en apps móviles o web: con latencias de ~185 ms en 2 vCPU x86 y ~55-65 ms en Apple M1, es viable dar feedback por palabra o fonema tras cada intento del alumno.
- Evaluación automática de ejercicios de lectura en plataformas educativas: el scorer produce puntuaciones de accuracy, fluency y prosody a nivel de enunciado, adecuadas para calificar tareas de lectura en voz alta.
- Detección de errores concretos de pronunciación: el AUROC de 0,94 en detección de errores a nivel de fonema permite señalar qué fonemas fallan, útil para sistemas de repetición dirigida (drill) sobre consonantes finales de sílaba.
- Evaluación de habla espontánea en entrevistas o exámenes orales: usando el head opcional `tier1_utterance_head.json` con `text=None` se pueden puntuar respuestas sin transcripción de referencia.
- Investigación en adquisición de segundas lenguas (SLA): la transferencia zero-shot entre L1 permite estudiar patrones de error por lengua materna sin reentrenar el modelo, aunque con la cautela de que solo se entrenó con L1 mandarín.
- Integración en pipelines de evaluación a gran escala: al ser ONNX sin Kaldi, se puede desplegar en contenedores ligeros o funciones serverless con CPU estándar, sin GPUs.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split oficial de test de `speechocean762` (n=1.000 utterances estratificadas por hablante, 125 hablantes no vistos), en modo Selective INT8 ONNX. Todos los valores están marcados como no verificados en el model-index.

| Metrica | Valor (Selective INT8 ONNX) |
|---|---|
| Phoneme Accuracy PCC | 0,65 |
| Word Accuracy PCC | 0,63 |
| Utterance Accuracy PCC | 0,78 |
| Utterance Fluency PCC | 0,83 |
| Utterance Prosodic PCC | 0,83 |
| Utterance Total PCC | 0,80 |
| Phoneme Mispronunciation Detection AUROC (<1.0) | 0,94 |

Comparativa reportada por el autor en la model card (mismos datos de test):

| Sistema | Licencia | Tamano (MB) | Phone PCC | Word Acc PCC | Utt Acc | Utt Flu | Utt Pro | Utt Tot |
|---|---|---|---|---|---|---|---|---|
| GOPT (LibriSpeech, ICASSP'22) | BSD | no disponible | 0,61 | 0,53 | 0,71 | 0,75 | 0,76 | 0,74 |
| Whisper-Base Audio-Only (INT8) | MIT | ~26 | no disponible | no disponible | 0,68 | 0,78 | 0,77 | 0,70 |
| WavLM-Base-Plus Audio-Only (INT8) | CC-BY-SA | ~122 | no disponible | no disponible | 0,70 | 0,78 | 0,77 | 0,72 |
| OpenGOP DistilHuBERT (FP32) | Apache-2.0 | ~94 | 0,66 | 0,64 | 0,81 | 0,82 | 0,81 | 0,81 |
| OpenGOP DistilHuBERT (Selective INT8) | Apache-2.0 | ~50 | 0,65 | 0,63 | 0,78 | 0,83 | 0,83 | 0,80 |
| OpenGOP HuBERT-Base (Selective INT8) | Apache-2.0 | ~122 | 0,67 | 0,64 | 0,79 | 0,81 | 0,82 | 0,80 |

Nota del autor: las filas Selective INT8 se evaluaron con n=1.000; las filas FP32 y Full INT8 con n=400 emparejadas.

Ablación de cuantización reportada:

| Modo de precision | Tamano encoder | Phone PCC | Utt Total PCC | Latencia CPU (2 vCPU) |
|---|---|---|---|---|
| FP32 (referencia) | ~94 MB | 0,66 | 0,81 | ~180 ms |
| Selective INT8 | ~50 MB | 0,65 | 0,80 | ~185 ms |
| Full INT8 (incl. Conv1d) | ~24 MB | 0,55 | 0,74 | ~210 ms |

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente; el modelo está pensado para CPU. El encoder Selective INT8 ocupa ~50 MB en disco y el scorer ~10 MB, por lo que la memoria de trabajo es del orden de cientos de MB en CPU.
- GPU recomendadas: no se reportan; el diseño prioriza CPU y WebAssembly. Funciona en cualquier CPU x86 o ARM moderna.
- Cabe en GPU consumer: sí, aunque no es el objetivo; cualquier GPU con unos pocos GB de VRAM podría ejecutarlo vía ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python CPU), `onnxruntime-web` para navegador (WASM), y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: ~185 ms en 2 vCPU x86 y ~55-65 ms en Apple M1 por inferencia de encoder. El throughput no se reporta explícitamente.

## Comparativa con modelos similares

| Modelo | Licencia | Tamano encoder | Kaldi-Free | Phone PCC | Utt Total PCC | Disponibilidad |
|---|---|---|---|---|---|---|
| opengop-distilhubert-int8 | Apache-2.0 | ~50 MB | Sí | 0,65 | 0,80 | ONNX, WASM |
| opengop-hubert-base-int8 | Apache-2.0 | ~122 MB | Sí | 0,67 | 0,80 | ONNX |
| GOPT (LibriSpeech, ICASSP'22) | BSD | no disponible | No | 0,61 | 0,74 | Requiere Kaldi |
| Whisper-Base Audio-Only (INT8) | MIT | ~26 MB | Sí | no disponible | 0,70 | ONNX |
| WavLM-Base-Plus Audio-Only (INT8) | CC-BY-SA | ~122 MB | Sí | no disponible | 0,72 | ONNX |

La ventaja diferencial de `opengop-distilhubert-int8` frente a GOPT es la eliminación de Kaldi y una licencia Apache-2.0 limpia; frente a Whisper-Base y WavLM-Base-Plus, ofrece métricas de fonema y palabra además de las de enunciado, con un tamaño intermedio (~50 MB) y mejor PCC total de enunciado en los datos reportados por el autor.

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como `verified: false` en el model-index; son cifras declaradas por el autor y no verificadas de forma independiente.
- El modelo está entrenado solo con L1 mandarín (`speechocean762`) y hablantes nativos (`LibriSpeech`); la transferencia a otras L1 es zero-shot y, según el propio autor, las sustituciones vocálicas no tonales quedan conservadoras en el umbral por defecto.
- Solo soporta inglés (`en`); no hay soporte multilingüe.
- No es un modelo generativo: no sirve para transcripción libre, diálogo ni razonamiento; su única tarea es la evaluación de pronunciación.
- La cuantización Full INT8 degrada notablemente el rendimiento (caída de 0,11 en PCC de fonema); debe usarse la variante Selective INT8 tal como se distribuye.
- El head para habla espontánea (`tier1_utterance_head.json`, ~44 MB) es opcional y en NumPy puro; no está incluido en el flujo de scoring scripted en navegador.
- Riesgo de sesgo por dominio: al entrenarse con datos de lectura y L1 mandarín, el rendimiento puede degradarse en acentos no representados o en condiciones acústicas ruidosas no vistas.
- Aunque la licencia es Apache-2.0, los datasets subyacentes tienen sus propias licencias (CC-BY-4.0 para LibriSpeech y speechocean762, BSD-2-Clause para cmudict) que conviene revisar para uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de adopción comunitaria ni de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/hoangkhaiminh/opengop-distilhubert-int8
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Dataset speechocean762: https://huggingface.co/datasets/mispeech/speechocean762
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Diccionario cmudict (upstream): https://github.com/cmusphinx/cmudict
