# kramit1116/whisper-small-magahi-lora

## Resumen

whisper-small-magahi-lora es un adaptador LoRA de PEFT que se monta sobre el modelo base openai/whisper-small para habilitar el reconocimiento automático de voz (ASR) en magahi, una lengua indoaria hablada en Bihar (India) que no dispone de token propio en el vocabulario de Whisper. Lo desarrolla el usuario kramit1116 y se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 0,1 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo completo.

El problema que resuelve es concreto: Whisper-small, sin ajuste, obtiene un WER de 0,925 sobre el conjunto de test de magahi, es decir, falla en la práctica totalidad de las palabras. Tras aplicar el adaptador, el WER baja a 0,358 y el CER a 0,137, medidos sobre 2.165 enunciados de 160 hablantes (3,12 horas) sin solapamiento de hablante ni de frase entre entrenamiento y test. Es relevante ahora porque demuestra que un ajuste LoRA ligero (rango 32) entrenado en una única GPU T4 de Kaggle con unas 40 horas de audio puede llevar un modelo ASR multilingüe a una lengua de bajos recursos con una mejora sustancial y reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper-small (transformer encoder-decoder) con adaptador LoRA sobre capas de atención y feed-forward |
| Parámetros totales | No disponible (el adaptador LoRA se publica como delta de PEFT; el modelo base Whisper-small tiene 244 M de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 segundos por ventana (límite de Whisper-small); 225 tokens máximos de generación |
| Tipos de cuantización | No disponible (los pesos del adaptador se publican en safetensors; no se documentan cuantizaciones específicas) |
| Idiomas soportados | Magahi (código `mag`); en inferencia debe forzarse `language="hindi"` porque Whisper carece de token de magahi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las capas de atención y feed-forward de Whisper-small, un transformer encoder-decoder de 244 M de parámetros con ventanas de audio de 30 segundos a 16 kHz. El entrenamiento empleó aproximadamente 39,85 horas de habla leída de 127 hablantes procedentes de la parte magahi del corpus RESPIN-S1.0 (IISc, Bengaluru), con 1.500 pasos, batch de 8 con 4 pasos de acumulación, learning rate pico de 1e-3, aumentación de velocidad y ruido, semilla 0 y una única GPU T4 de Kaggle.

La innovación técnica es de bajo coste computacional: en lugar de reentrenar Whisper-small, se congela el modelo base y se ajusta un delta LoRA que se fusiona con `merge_and_unload()` en inferencia. El adaptador se entrenó usando el token de idioma hindi, ya que Whisper no tiene token de magahi; por ello la inferencia debe forzar `language="hindi"`. No se documenta RLHF ni DPO; el objetivo es ASR supervisado con métricas WER y CER.

## Capacidades

- Reconocimiento automático de voz (transcripción) en magahi, con audio de entrada de hasta 30 segundos a 16 kHz.
- Transcripción de habla leída del dominio del corpus de entrenamiento (frases sobre agricultura y banca).
- Salida de texto tokenizado por Whisper, decodificable con `WhisperProcessor.batch_decode`.
- Integración con la librería `peft` y `transformers` mediante `PeftModel.from_pretrained` y `merge_and_unload`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- No tiene capacidades de visión, audio generativo ni modo de pensamiento.

## Casos de uso

- Transcripción de habla leída en magahi en entornos de documentación lingüística: el adaptador reduce el WER de 0,925 a 0,358 sobre el corpus de evaluación, lo que permite transcribir grabaciones de campo con una tasa de error manejable para revisión humana posterior.
- Construcción de corpus anotados para lenguas de bajos recursos: al fusionar el adaptador con `merge_and_unload()` se obtiene un modelo único desplegable que puede generar transcripciones preliminares de horas de audio para su corrección manual.
- Investigación en ASR multilingüe: sirve como referencia reproducible (semilla 0, una T4, hiperparámetros documentados) para comparar estrategias de adaptación LoRA en lenguas sin token propio en Whisper.
- Evaluación de dialectos del magahi: el modelo permite medir el degradado por dialecto (WER 0,232 en D1, 0,314 en D2, 0,374 en D3 y 0,581 en D4) para planificar futuras ampliaciones del conjunto de entrenamiento.
- Prototipado de aplicaciones de voz en magahi con presupuesto de GPU reducido: el adaptador de 0,1 GB puede cargarse sobre Whisper-small en una GPU consumer y ejecutarse con `num_beams=1` y `max_new_tokens=225`.
- Integración en pipelines de transcripción por lotes: el código de inferencia documentado (feature extractor a 16 kHz, `language="hindi"`, `task="transcribe"`) permite procesar lotes de audios cortos en scripts de Python con `transformers` y `peft`.

## Benchmarks y rendimiento

Resultados sobre 2.165 enunciados de test de 160 hablantes (3,12 horas), sin solapamiento de hablante ni de frase entre entrenamiento y test. Los rangos son intervalos bootstrap del 95 % sobre hablantes.

| Modelo | WER | CER |
|---|---|---|
| Whisper-small sin ajuste | 0,925 (0,881–0,976) | 0,496 (0,461–0,537) |
| Whisper-small + adaptador LoRA magahi | 0,358 (0,339–0,380) | 0,137 (0,128–0,148) |

WER por dialecto con el adaptador: D1 0,232; D2 0,314; D3 0,374; D4 0,581. Todo el audio de entrenamiento es del dialecto D1.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,1 GB y el modelo base Whisper-small ronda los 244 M de parámetros (aproximadamente 1 GB en fp32 y 0,5 GB en fp16); en la práctica cabe en GPUs consumer de gama media y baja.
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de VRAM; el propio autor entrenó con una única Kaggle T4.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también es viable en CPU para audios cortos aunque con mayor latencia.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado con `PeftModel.from_pretrained` y `merge_and_unload()`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER en magahi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-magahi-lora (este) | Adaptador LoRA sobre 244 M | 30 s | 0,358 (CER 0,137) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| openai/whisper-small sin ajuste | 244 M | 30 s | 0,925 (CER 0,496) | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA para lenguas indias de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Degradado fuerte por dialecto: el WER pasa de 0,232 en D1 (único dialecto presente en entrenamiento) a 0,581 en D4.
- Dominio restringido: el entrenamiento usa habla leída sobre agricultura y banca; no se ha probado en conversación espontánea, llamadas telefónicas ni audio con ruido.
- Errores ortográficos y repeticiones: el modelo puede escribir una palabra correcta de forma distinta a la referencia y repetir palabras en audio no familiar.
- Sin estimación de varianza: solo hay una ejecución de entrenamiento (semilla 0), por lo que no se conoce cuánto variaría otra ejecución.
- Requisito de idioma forzado: hay que pasar `language="hindi"` en la generación; usar otro idioma degrada la transcripción porque el adaptador se entrenó con el token hindi.
- Uso responsable: el autor advierte explícitamente de no emplearlo donde una transcripción errónea pueda perjudicar a una persona.
- Licencia: Apache 2.0, igual que Whisper-small; el corpus de entrenamiento RESPIN-S1.0 (IISc) está bajo CC BY 4.0 y solicita citación (Saurabh et al., 2025).
- Sesgos: no se documentan sesgos específicos más allá del desequilibrio dialectal y de dominio descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kramit1116/whisper-small-magahi-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de código, resultados y análisis de errores: https://github.com/kramit1116/lowres-speech-recognition
- Dataset RESPIN-S1.0 (espejo en Hub): https://huggingface.co/datasets/rimrafadii/respin-iisc
- Licencia CC BY 4.0 del corpus: https://creativecommons.org/licenses/by/4.0/legalcode.en
