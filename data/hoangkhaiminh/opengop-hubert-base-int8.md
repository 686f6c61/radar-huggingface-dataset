# hoangkhaiminh/opengop-hubert-base-int8

## Resumen

OpenGOP (`opengop-hubert-base-int8`) es un modelo de evaluación automática de pronunciación en inglés para hablantes no nativos, desarrollado por el usuario hoangkhaiminh y publicado bajo licencia Apache-2.0. Se construye sobre el codificador HuBERT-Base de Facebook (`facebook/hubert-base-ls960`) y se distribuye en formato ONNX Runtime con cuantización selectiva INT8, lo que permite inferencia en CPU sin dependencias de Kaldi ni de PyTorch en tiempo de ejecución.

El modelo evalúa la pronunciación a tres granularidades: fonema, palabra (incluyendo acento léxico) y enunciado completo (precisión, fluidez, prosodia y puntuación total), todo en una sola pasada de ONNX Runtime. Incorpora además indicaciones articulatorias orientadas a hablantes con L1 vietnamita y otros contextos de segunda lengua (ESL).

Su relevancia actual radica en que ofrece una alternativa completamente libre de GPL y de Kaldi para evaluación de pronunciación, con un tamaño reducido (~122 MB de codificador INT8 más ~10 MB del módulo Mini-GOPT) y latencias de ~690 ms en CPU x86 de 2 vCPU o ~70–90 ms en Apple M1, lo que lo hace viable para despliegues en servidor ligero, aplicaciones de aprendizaje de idiomas y entornos embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT-Base (transformer encoder) con cabeza CTC y módulo Mini-GOPT de 5 folds |
| Parametros totales | no disponible (codificador INT8 ~122 MB; Mini-GOPT ~10 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la duración del enunciado) |
| Tipos de cuantizacion | INT8 selectivo (ONNX); se documenta también FP32 y Full INT8 como referencias |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo parte del codificador HuBERT-Base (`facebook/hubert-base-ls960`), un transformer preentrenado con objetivos de predicción enmascarada sobre unidades acústicas. Sobre él se añade una cabeza CTC y un módulo Mini-GOPT de 5 folds (~10 MB) que combina 52 características por fonema (CTC, GOP-AF y prosodia) con tramas acústicas SUPERB agrupadas por spans. La cuantización es selectiva: se cuantizan a INT8 los bloques del transformer pero se preservan en mayor precisión las capas `Conv1d`, ya que la cuantización completa de estas degrada notablemente la precisión (Phone PCC cae de 0,69 a 0,58 en HuBERT-Base).

Una innovación destacable es el cálculo exacto de GOP-AF con CTC prefix-suffix en $O(TL)$, que obtiene las $K$ verosimilitudes de deleción leave-one-out en una sola pasada forward+backward (diferencia máxima 0,0 frente al cálculo ingenuo $O(KTL)$), con una aceleración de ~25×–75× en CPU. El entrenamiento combina `LibriSpeech train-clean-100` (CC-BY-4.0) y `speechocean762` (CC-BY-4.0), sin datos de `L2-ARCTIC`, lo que permite generalización zero-shot a otros L1 no vistos. La pérdida del Mini-GOPT usa SmoothL1 ponderada por frecuencia inversa más pérdida PCC, con supervisión focal de acento multisílaba.

## Capacidades

- Evaluación de pronunciación a nivel de fonema (Phone Accuracy PCC), palabra (Word Accuracy PCC) y enunciado (Accuracy, Fluency, Prosody y Total PCC).
- Detección de errores de pronunciación a nivel de fonema (Mispronunciation Detection AUROC).
- Puntuación de acento léxico y supervisión focal de acento multisílaba.
- Cálculo de Goodness of Pronunciation (GOP) mediante CTC prefix-suffix exacto.
- Inferencia en CPU con ONNX Runtime, sin Kaldi ni PyTorch en producción.
- Indicaciones articulatorias integradas para hablantes con L1 vietnamita y contextos ESL.
- Generalización zero-shot a acentos L1 no vistos en entrenamiento.
- No dispone de tool calling, agentes, generación de texto ni capacidades multimodales; es un modelo específico de clasificación/evaluación de audio.

## Casos de uso

- Aplicaciones de aprendizaje de inglés para hablantes no nativos: el modelo puntúa pronunciación a nivel de fonema, palabra y enunciado, permitiendo mostrar al usuario exactamente qué fonemas fallan y cómo mejorar la prosodia.
- Evaluación automática de exámenes de speaking: con ~690 ms por enunciado en 2 vCPU, puede procesar lotes de grabaciones en servidores modestos para calificar pruebas de fluidez y precisión.
- Coaching articulatorio para hablantes vietnamitas: las indicaciones específicas para L1 vietnamita permiten detectar errores típicos (como la deleción de consonantes finales) y ofrecer feedback dirigido.
- Integración en plataformas web o móviles: el formato ONNX INT8 (~122 MB) y la variante DistilHuBERT (~50 MB) permiten despliegue en navegador (WASM) o en dispositivos con recursos limitados.
- Detección de errores de pronunciación en tiempo real: el AUROC de 0,95 en detección de mispronunciación a nivel de fonema lo hace adecuado para sistemas de alerta inmediata durante la práctica oral.
- Investigación en adquisición de segundas lenguas: la evaluación multi-granularidad y la generalización zero-shot a L1 no vistos facilitan estudios comparativos entre distintos acentos sin necesidad de reentrenar.
- Pipelines de evaluación de calidad de TTS o doblaje: puede usarse para medir la naturalidad y corrección fonética de audio sintetizado en inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `speechocean762` (test oficial, n=1.000 estratificado por hablante, 125 hablantes no vistos), inferencia ONNX INT8 selectivo en CPU:

| Metrica | Valor |
|---|---|
| Phoneme Accuracy PCC | 0,67 |
| Word Accuracy PCC | 0,64 |
| Utterance Accuracy PCC | 0,79 |
| Utterance Fluency PCC | 0,81 |
| Utterance Prosodic PCC | 0,82 |
| Utterance Total PCC | 0,80 |
| Phoneme Mispronunciation Detection AUROC (<1.0) | 0,95 |

Comparativa declarada por el autor frente a otros sistemas (mismos datos, n=1.000 para INT8 selectivo, n=400 para FP32 y ablaciones):

| Sistema | Licencia | Tamano (MB) | Phone PCC | MDD AUROC | Utt Total PCC |
|---|---|---|---|---|---|
| GOPT (LibriSpeech, ICASSP'22) | BSD | — | 0,61 | — | 0,74 |
| Whisper-Base Audio-Only (INT8) | MIT | ~26 | — | — | 0,70 |
| WavLM-Base-Plus Audio-Only (INT8) | CC-BY-SA | ~122 | — | — | 0,72 |
| OpenGOP HuBERT-Base (FP32) | Apache-2.0 | ~378 | 0,69 | 0,95 | 0,80 |
| OpenGOP HuBERT-Base (Selective INT8) | Apache-2.0 | ~122 | 0,67 | 0,95 | 0,80 |
| OpenGOP DistilHuBERT (Selective INT8) | Apache-2.0 | ~50 | 0,65 | 0,94 | 0,80 |

Ablación de cuantización declarada por el autor: Full INT8 (incluyendo `Conv1d`) degrada Phone PCC de 0,69 a 0,58 y Utt Total PCC de 0,80 a 0,76 en HuBERT-Base; en DistilHuBERT, de 0,66 a 0,55 y de 0,81 a 0,74 respectivamente.

## Requisitos de hardware

- VRAM/RAM estimada: ~122 MB para el codificador INT8 más ~10 MB del Mini-GOPT en HuBERT-Base; ~50 MB más ~10 MB en la variante DistilHuBERT.
- GPU recomendadas: no requiere GPU; el modelo está optimizado para CPU con ONNX Runtime. Puede ejecutarse en cualquier GPU compatible con ONNX Runtime si se desea, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier equipo consumer: funciona en CPU x86 de 2 vCPU (~690 ms por enunciado) y en Apple M1 (~70–90 ms). La variante DistilHuBERT baja a ~185 ms en 2 vCPU x86 y ~55–65 ms en M1.
- Opciones de despliegue: ONNX Runtime (CPU), ONNX Runtime Web/WASM para navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: ~690 ms mediana por enunciado en 2 vCPU x86 para HuBERT-Base INT8; ~185 ms para DistilHuBERT INT8; ~70–90 ms y ~55–65 ms respectivamente en Apple M1.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento (Utt Total PCC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenGOP HuBERT-Base INT8 | ~122 MB codificador + ~10 MB Mini-GOPT | no disponible | 0,80 | Apache-2.0 | Hugging Face (ONNX) |
| OpenGOP DistilHuBERT INT8 | ~50 MB codificador + ~10 MB Mini-GOPT | no disponible | 0,80 | Apache-2.0 | Hugging Face (ONNX) |
| GOPT (LibriSpeech, ICASSP'22) | no disponible | no disponible | 0,74 | BSD | Requiere Kaldi |
| Whisper-Base Audio-Only INT8 | ~26 MB | no disponible | 0,70 | MIT | Hugging Face |
| WavLM-Base-Plus Audio-Only INT8 | ~122 MB | no disponible | 0,72 | CC-BY-SA | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés; no evalúa pronunciación en otros idiomas.
- Entrenado con `LibriSpeech` (hablantes nativos) y `speechocean762` (L1 mandarín); la generalización a otros L1 es zero-shot y puede degradarse en acentos muy alejados.
- El feedback articulatorio específico está orientado a L1 vietnamita; para otros L1 el soporte es genérico.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede haber puntuaciones poco fiables en audio con ruido, solapamientos o enunciados muy cortos.
- La cuantización Full INT8 (incluyendo `Conv1d`) degrada notablemente la precisión; debe usarse la variante selectiva INT8.
- Los resultados de benchmarks están declarados por el autor y no están verificados (`verified: false` en el model-index).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base HuBERT-Base y los datasets asociados tienen sus propias licencias (Apache-2.0, CC-BY-4.0, BSD-2-Clause) que deben respetarse.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales; su única salida son puntuaciones de pronunciación y características acústicas.

## Enlaces

- Hugging Face: https://huggingface.co/hoangkhaiminh/opengop-hubert-base-int8
- Modelo base: https://huggingface.co/facebook/hubert-base-ls960
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset speechocean762: https://huggingface.co/datasets/mispeech/speechocean762
