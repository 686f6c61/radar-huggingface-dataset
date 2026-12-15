# hoangkhaiminh/opengop-distilhubert-int8

## Resumen

`opengop-distilhubert-int8` es un modelo de evaluación de pronunciación en inglés desarrollado por el usuario `hoangkhaiminh`, construido sobre `ntu-spml/distilhubert` (Apache-2.0). Convierte audio de voz en puntuaciones multigranulares de precisión (fonema, palabra con acento y enunciado con métricas de precisión, fluidez, prosodia, total y completitud) mediante un encoder CTC/SUPERB cuantizado selectivamente a INT8 y un scorer Transformer Pre-LN de cinco folds.

Su relevancia radica en el despliegue en el borde: el encoder ocupa 50,5 MB en ONNX Selective INT8 (MatMul/Gemm en INT8, Conv1d de forma de onda en FP32) y funciona sin Kaldi ni dependencias GPL, lo que permite inferencia 100 % en navegador vía `onnxruntime-web`/WASM sin enviar audio fuera del dispositivo del estudiante. El modelo está orientado a inglés como segunda lengua (ESL) y se entrenó con LibriSpeech y speechocean762.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilHuBERT (Transformer, 2 capas) como encoder CTC/SUPERB + scorer Transformer Pre-LN de 5 folds |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; sin ventana de texto declarada) |
| Tipos de cuantizacion | Selective INT8 (MatMul/Gemm INT8, Conv1d en FP32); se documenta tambien FP32 y Full INT8 como ablaciones |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_ctc_superb_int8.onnx` 50,5 MB; `mini_gopt_scorer.onnx` 9,9 MB; `tier1_utterance_head.json` 44,0 MB opcional) |

## Arquitectura y entrenamiento

El modelo parte de `ntu-spml/distilhubert`, un Transformer destilado de 2 capas, y lo utiliza como encoder unificado de CTC y SUPERB. Sobre las representaciones del encoder se aplica un scorer Transformer Pre-LN entrenado con validación cruzada de 5 folds con separación por hablante, que produce las puntuaciones multigranulares. La cuantización es selectiva: las operaciones MatMul/Gemm se convierten a INT8 mientras que las convoluciones Conv1d que procesan la forma de onda cruda se mantienen en FP32, evitando el "acantilado" de cuantización documentado (Full INT8 con Conv1d degrada la PCC de fonema de 0,661 a 0,548).

Los datos de entrenamiento declarados son `openslr/librispeech_asr` (train-clean-100, CC-BY-4.0) y `mispeech/speechocean762` (CC-BY-4.0), junto con el diccionario `cmusphinx/cmudict` (BSD-2-Clause). El autor reporta una tasa de error fonémica (PER) del 14,00 % en la etapa 1 CTC sobre `LibriSpeech dev-clean`. No se detallan en la información disponible el número exacto de tokens de audio, la composición completa del dataset ni si se aplicó RLHF/DPO (no aplica en un modelo de evaluación de pronunciación).

## Capacidades

- Evaluación de pronunciación multigranular: precisión a nivel de fonema, palabra (incluyendo acento) y enunciado.
- Métricas de enunciado: Accuracy, Fluency, Prosody, Total y Completeness.
- Detección de mala pronunciación (Mispronunciation Detection) con AUROC reportado de 0,9449.
- Inferencia en CPU y en navegador vía WebAssembly (`onnxruntime-web`), 100 % en cliente.
- Modo con guion (scripted, con texto de referencia) y modo sin guion (unscripted / habla espontánea) mediante el head MLP opcional `tier1_utterance_head.json`.
- Puntuación de hablantes no vistos (evaluado sobre 125 hablantes no vistos de speechocean762).
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso: es un modelo de clasificación/regresión de audio.

## Casos de uso

- Aplicaciones de aprendizaje de inglés en navegador: el modelo corre en WASM en el cliente, de modo que el audio del estudiante nunca sale de su dispositivo, cumpliendo requisitos de privacidad (RGPD) sin infraestructura de servidor.
- Evaluación automática de pronunciación en plataformas ESL: puntúa fonemas, palabras y enunciados con correlaciones de 0,65 a 0,83, suficiente para dar feedback granular al alumno en ejercicios de lectura.
- Detección de errores de pronunciación en tiempo real: el AUROC de 0,9449 en detección de mala pronunciación permite resaltar fonemas problemáticos durante la práctica.
- Integración en sistemas de tutoría con texto de referencia: el modo scripted compara la producción del alumno contra el texto esperado y devuelve métricas de precisión, fluidez y prosodia.
- Evaluación de habla espontánea: con el head MLP opcional (`text=None`) se pueden puntuar respuestas libres sin transcripción de referencia.
- Despliegue en dispositivos de borde: con 50,5 MB de encoder y latencias de 184 ms en 2 vCPU x86 y 52-61 ms en Apple M1, es viable en portátiles, tablets y entornos sin GPU.
- Filtrado y control de calidad en pipelines de grabación: detectar automáticamente grabaciones con pronunciación deficiente antes de enviarlas a revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en `speechocean762` (test oficial, n=1.000 utterances estratificadas por hablante, 125 hablantes no vistos; Selective INT8 ONNX):

| Metrica | Valor |
|---|---|
| Phoneme Accuracy PCC | 0,6537 |
| Word Accuracy PCC | 0,6289 |
| Utterance Accuracy PCC | 0,7827 |
| Utterance Fluency PCC | 0,8267 |
| Utterance Prosodic PCC | 0,8301 |
| Utterance Total PCC | 0,7997 |
| Phoneme Mispronunciation Detection AUROC (<1,0) | 0,9449 |

Comparativa declarada por el autor en la model card (mismos datos de test):

| Sistema | Licencia | Tamano (MB) | Phone PCC | Word PCC | Utt Acc | Utt Flu | Utt Pro | Utt Tot |
|---|---|---|---|---|---|---|---|---|
| GOPT (LibriSpeech, ICASSP'22) | BSD | — | 0,612 | 0,549 | — | — | — | 0,742 |
| Whisper-Base Audio-Only (INT8) | MIT | 25,9 | — | — | 0,680 | 0,776 | 0,768 | 0,700 |
| WavLM-Base-Plus Audio-Only (INT8) | CC-BY-SA | 122,2 | — | — | 0,701 | 0,783 | 0,772 | 0,719 |
| OpenGOP DistilHuBERT (FP32) | Apache-2.0 | 94,2 | 0,661 | 0,643 | 0,807 | 0,822 | 0,811 | 0,814 |
| OpenGOP DistilHuBERT (Selective INT8) | Apache-2.0 | 50,5 | 0,654 | 0,629 | 0,783 | 0,827 | 0,830 | 0,800 |
| OpenGOP HuBERT-Base (Selective INT8) | Apache-2.0 | 122,0 | 0,666 | 0,644 | 0,785 | 0,814 | 0,825 | 0,800 |

Nota del autor: las filas Selective INT8 se evalúan sobre n=1.000 utterances; FP32 y las ablaciones de cuantización sobre n=400; los ensambles de 5 folds con PyTorch usan el test oficial completo n=2.500 (47.369 fonemas), alcanzando 0,6372 Phone PCC y 0,7932 Utt Total (IC 95 % [0,7754, 0,8101]). La paridad FP32 vs Selective INT8 reportada es r=0,9985 en utterance total y r=0,9920 en fonema.

## Requisitos de hardware

- VRAM/RAM estimada: encoder de 50,5 MB y scorer de 9,9 MB en INT8; el head MLP opcional suma 44,0 MB. Inferencia en CPU sin GPU.
- GPU recomendadas: no requiere GPU; funciona en CPU de 2 vCPU x86 (184 ms por inferencia) y Apple M1 (52-61 ms).
- Cabe en cualquier equipo consumer: portátiles, tablets y navegadores con WebAssembly.
- Opciones de despliegue: `onnxruntime` en Python/C++, `onnxruntime-web` (WASM) en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ONNX de audio).
- Latencia y throughput: 184 ms en 2 vCPU x86 y 52-61 ms en Apple M1 según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (speechocean762) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opengop-distilhubert-int8 | no disponible (encoder 50,5 MB) | no disponible | Phone PCC 0,654; Utt Tot 0,800 | Apache-2.0 | Hugging Face, ONNX |
| OpenGOP HuBERT-Base (Selective INT8) | no disponible (encoder 122,0 MB) | no disponible | Phone PCC 0,666; Utt Tot 0,800 | Apache-2.0 | Hugging Face (mismo autor) |
| GOPT (LibriSpeech, ICASSP'22) | no disponible | no disponible | Phone PCC 0,612; Utt Tot 0,742 | BSD | Publicación ICASSP'22 |
| Whisper-Base Audio-Only (INT8) | no disponible | no disponible | Utt Acc 0,680; Utt Tot 0,700 | MIT | OpenAI / Hugging Face |
| WavLM-Base-Plus Audio-Only (INT8) | no disponible | no disponible | Utt Acc 0,701; Utt Tot 0,719 | CC-BY-SA | Microsoft / Hugging Face |

El modelo se posiciona como la variante ligera de OpenGOP HuBERT-Base: pierde ~0,012 en Phone PCC y ~0,014 en Utt Total a cambio de un encoder 2,4 veces menor y 3,7 veces menor latencia en CPU.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay evaluación multilingüe.
- El modelo está orientado a evaluación de pronunciación ESL; no es un modelo generativo ni de razonamiento.
- Las métricas de la model card están declaradas por el autor y marcadas como `verified: false` en el model-index.
- La cuantización Full INT8 (incluyendo Conv1d) degrada notablemente la precisión (Phone PCC 0,548 frente a 0,661 en FP32); debe usarse la variante Selective INT8.
- El modo sin guion (habla espontánea) depende del head MLP opcional y no es necesario para el modo scripted.
- Riesgo de sesgo por los datasets de entrenamiento (LibriSpeech, mayoritariamente lectura de dominio público en inglés) y por la distribución de hablantes de speechocean762.
- No se documentan tasas de alucinación (no aplica a un modelo de regresión), pero sí posibles errores de puntuación en acentos no representados en el entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero los datasets subyacentes tienen sus propias licencias (CC-BY-4.0, BSD-2-Clause) que deben respetarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/hoangkhaiminh/opengop-distilhubert-int8
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Dataset speechocean762: https://huggingface.co/datasets/mispeech/speechocean762
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Diccionario CMUdict: https://github.com/cmusphinx/cmudict
