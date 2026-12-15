# hoangkhaiminh/opengop-hubert-base-int8

## Resumen

OpenGOP (`opengop-hubert-base-int8`) es un modelo de evaluacion de pronunciacion del ingles para hablantes no nativos, desarrollado por el usuario hoangkhaiminh y publicado bajo licencia Apache-2.0. Se construye sobre el backbone `facebook/hubert-base-ls960` de HuBERT, un transformer convolucional de audio preentrenado con aproximadamente 95 millones de parametros, y se distribuye en formato ONNX Runtime con cuantizacion selectiva INT8 para inferencia en CPU sin dependencias de Kaldi ni de PyTorch.

El modelo resuelve la evaluacion de pronunciacion a multiples granularidades: fonema, palabra (con acento) y enunciado completo (precision, fluidez, prosodia y puntuacion total). Su propuesta diferencial es ofrecer un pipeline completamente libre de GPL y sin Kaldi, con un encoder INT8 de 122 MB y un modulo Mini-GOPT de 9,9 MB, lo que permite ejecucion en CPU de 2 vCPU con latencias medianas de 686 ms en x86 y 68-87 ms en Apple M1.

Es relevante porque cubre un nicho practico (evaluacion automatica de pronunciacion para aprendizaje de ingles como segunda lengua) con una licencia permisiva y despliegue ligero, algo poco habitual en un area dominada por herramientas con dependencias GPL o modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT-Base (transformer convolucional de audio) con cuantizacion selectiva INT8 en ONNX Runtime |
| Parametros totales | No disponible (backbone HuBERT-Base de ~95 M; el repo ocupa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | INT8 selectiva (encoder de 122,0 MB) y FP32 de referencia (377,9 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/hubert-base-ls960`, un backbone HuBERT-Base de tipo transformer convolucional de audio preentrenado sobre LibriSpeech. Sobre ese backbone se anade una cabeza CTC y un modulo denominado Mini-GOPT de 5 folds (9,9 MB) que produce las puntuaciones de pronunciation assessment. La inferencia se realiza en una sola pasada de ONNX Runtime sobre CPU, con cuantizacion selectiva INT8 que excluye las capas `Conv1d` de la cuantizacion: segun la model card, cuantizar esas capas provoca una caida de rendimiento (de 0,687 a 0,583 en PCC de fonema en HuBERT-Base).

El entrenamiento utiliza `openslr/librispeech_asr` (train-clean-100, CC-BY-4.0) para el anclaje CTC y `mispeech/speechocean762` (CC-BY-4.0) para la evaluacion de pronunciacion, con el diccionario `cmusphinx/cmudict` (BSD-2-Clause). La model card menciona una funcion de perdida `ImbLoss` y un componente `GOP-AF` (Goodness of Pronunciation con ajuste de articulacion) que mejoran los resultados frente a MSE plano en el estudio de ablacion a 5 semillas. No se detalla el numero exacto de tokens de audio de entrenamiento ni si hubo etapas de RLHF o DPO (no aplica en un modelo de clasificacion de audio).

## Capacidades

- Evaluacion de pronunciacion de ingles no nativo a nivel de fonema, palabra (incluido acento) y enunciado.
- Puntuaciones de precision, fluidez, prosodia y total por enunciado.
- Deteccion de errores de pronunciacion a nivel de fonema (MDD) con AUROC de 0,9457.
- Salida de goodness of pronunciation (GOP) basada en alineamiento CTC.
- Inferencia en CPU sin Kaldi, sin PyTorch y sin dependencias GPL.
- Coaching articulatorio integrado para hablantes de vietnamita y L2 (segun la model card).
- Ejecucion en navegador mediante variante WASM (`opengop-distilhubert-int8`).
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo de clasificacion de audio.

## Casos de uso

- Evaluacion automatica de pronunciacion en plataformas de aprendizaje de ingles: el modelo puntua fonemas, palabras y enunciados completos en una sola pasada, lo que permite ofrecer feedback detallado al estudiante sin infraestructura GPU.
- Correccion de acento y articulacion para hablantes de vietnamita: el coaching articulatorio integrado y el soporte L2 lo hacen adecuado para aplicaciones de ESL dirigidas a ese colectivo.
- Deteccion de errores de pronunciacion en tiempo real en aplicaciones moviles: la variante DistilHuBERT INT8 (50,5 MB) con latencias de 52-61 ms en Apple M1 permite integrarse en apps de practica conversacional.
- Evaluacion de candidatos en pruebas de nivel oral: el pipeline CPU-only con licencia Apache-2.0 facilita el despliegue en entornos corporativos sin dependencias GPL.
- Investigacion en evaluacion de pronunciacion: el modelo sirve como baseline reproducible y libre de GPL frente a GOPT o WavLM, con resultados publicados en speechocean762.
- Integracion en herramientas de transcripcion y analisis de habla: el encoder HuBERT-Base INT8 puede reutilizarse como extractor de caracteristicas de audio en pipelines de analisis fonetico.
- Evaluacion offline en navegador: la variante WASM permite corregir pronunciacion localmente sin enviar audio a servidores, util en contextos de privacidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en `speechocean762` (conjunto de test oficial, 125 hablantes no vistos). Los valores de INT8 selectiva se evaluan sobre n = 1.000 enunciados estratificados; FP32 y ablaciones sobre n = 400.

| Metrica | Valor |
|---|---|
| Phoneme Accuracy PCC (Selective INT8 ONNX) | 0,6662 |
| Word Accuracy PCC (Selective INT8 ONNX) | 0,6442 |
| Utterance Fluency PCC (Selective INT8 ONNX) | 0,8144 |
| Utterance Prosodic PCC (Selective INT8 ONNX) | 0,8246 |
| Utterance Total PCC (Selective INT8 ONNX) | 0,8000 |
| Phoneme Mispronunciation Detection AUROC (<1.0) | 0,9457 |

Comparativa declarada en la model card (seleccion):

| Sistema | Licencia | Tamano (MB) | Phone PCC | Utt Total PCC |
|---|---|---|---|---|
| GOPT (LibriSpeech, ICASSP'22) | BSD | — | 0,612 | 0,742 |
| Whisper-Base Audio-Only (INT8) | MIT | 25,9 | — | 0,700 |
| WavLM-Base-Plus Audio-Only (INT8) | CC-BY-SA | 122,2 | — | 0,719 |
| OpenGOP HuBERT-Base (FP32) | Apache-2.0 | 377,9 | 0,687 | 0,801 |
| OpenGOP HuBERT-Base (Selective INT8) | Apache-2.0 | 122,0 | 0,666 | 0,800 |
| OpenGOP DistilHuBERT (Selective INT8) | Apache-2.0 | 50,5 | 0,654 | 0,800 |

Nota: los resultados INT8 de la model card no estan verificados (`verified: false`). La model card indica ademas que con el conjunto completo (n = 2.500) el ensemble de 5 folds en PyTorch alcanza 0,6723 en Phone PCC y 0,8034 en Utt Total para HuBERT-Base.

## Requisitos de hardware

- VRAM/RAM para inferencia: el encoder INT8 ocupa 122,0 MB y el modulo Mini-GOPT 9,9 MB; la variante DistilHuBERT INT8 ocupa 50,5 MB. No requiere GPU.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Puede ejecutarse en cualquier GPU via ONNX Runtime si se desea.
- Cabe en GPU de consumo: si, aunque su proposito es CPU-only; tambien en Apple M1 (68-87 ms en HuBERT-Base, 52-61 ms en DistilHuBERT).
- Opciones de despliegue: ONNX Runtime (CPU), variante WASM para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput estimados: 686 ms medianos en 2 vCPU x86 (HuBERT-Base INT8) y 184 ms (DistilHuBERT INT8); 68-87 ms y 52-61 ms respectivamente en Apple M1.

## Comparativa con modelos similares

| Modelo | Backbone | Tamano | Licencia | Kaldi-Free | Phone PCC | Utt Total PCC |
|---|---|---|---|---|---|---|
| OpenGOP HuBERT-Base INT8 | HuBERT-Base | 122,0 MB | Apache-2.0 | Si | 0,666 | 0,800 |
| OpenGOP DistilHuBERT INT8 | DistilHuBERT | 50,5 MB | Apache-2.0 | Si | 0,654 | 0,800 |
| GOPT (ICASSP'22) | HuBERT | No disponible | BSD | No | 0,612 | 0,742 |
| Whisper-Base Audio-Only INT8 | Whisper-Base | 25,9 MB | MIT | Si | No disponible | 0,700 |
| WavLM-Base-Plus Audio-Only INT8 | WavLM-Base-Plus | 122,2 MB | CC-BY-SA | Si | No disponible | 0,719 |

Los datos comparativos proceden de la propia model card; no se han verificado de forma independiente. No se dispone de comparativas con otros modelos de evaluacion de pronunciacion fuera de las citadas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion multilingue.
- Los resultados de benchmarks declarados por el autor no estan verificados (`verified: false`) y proceden de subconjuntos estratificados (n = 1.000 o n = 400), no del conjunto completo en todos los casos.
- La cuantizacion INT8 completa (incluyendo `Conv1d`) degrada notablemente el rendimiento; es necesario usar la variante selectiva publicada.
- El modelo realiza evaluacion de pronunciacion, no generacion de texto; no debe esperarse razonamiento, codigo ni capacidades conversacionales.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias de datos (LibriSpeech CC-BY-4.0, speechocean762 CC-BY-4.0, cmudict BSD-2-Clause) imponen obligaciones de atribucion.
- No se detallan sesgos demograficos ni el comportamiento con acentos no representados en speechocean762 (hablantes predominantemente sinohablantes).
- No hay informacion sobre el tamano exacto de la ventana de audio de entrada ni sobre el comportamiento con audio de baja calidad o ruido.

## Enlaces

- Hugging Face: https://huggingface.co/hoangkhaiminh/opengop-hubert-base-int8
- Modelo base: https://huggingface.co/facebook/hubert-base-ls960
- Dataset speechocean762: https://huggingface.co/datasets/mispeech/speechocean762
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- Diccionario CMUdict: https://github.com/cmusphinx/cmudict
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
