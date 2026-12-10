# belalNeura/LFM3-Audio-2B-de-lora

## Resumen

LFM3-Audio-2B-de-lora es un adaptador LoRA (PEFT) desarrollado por Belal Hmedan (belalNeura) sobre el modelo multimodal LiquidAI/LFM3-Audio-2B. Su objetivo es adaptar el modelo base al aleman hablado, tanto para reconocimiento automatico del habla (ASR) como para sintesis de voz (lectura en voz alta), en el contexto de la aplicacion Deutsch Studio. El adaptador modifica las proyecciones de atencion, convolucion y MLP del modelo de lenguaje y del decodificador de profundidad que genera los tokens de audio, mientras que el codificador de audio y el codec permanecen congelados.

Se trata de un adaptador de rango 32 (alpha 64, dropout 0.05) entrenado exclusivamente con voz leida en aleman procedente de LibriVox (dataset facebook/multilingual_librispeech, configuracion `german`, CC BY 4.0). El repositorio ocupa 0.3 GB y se distribuye bajo la LFM Open License v1.0, heredada del modelo base.

Es relevante ahora por dos motivos: por un lado, demuestra el flujo de fine-tuning eficiente (LoRA sobre un modelo any-to-any de 2B) aplicado a una tarea de audio concreta; por otro, su propia model card reconoce que el adaptador aun no supera al modelo base en ninguna de las metricas evaluadas, lo que lo convierte en un caso de estudio util sobre los limites del fine-tuning con datos limitados y de dominio restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre LiquidAI/LFM3-Audio-2B (modelo any-to-any con encoder de audio, codec y decodificador de profundidad) |
| Parametros totales | no disponible (el adaptador modifica solo las proyecciones q/k/v/o, in/out y w1/w2/w3 del modelo de lenguaje y del decodificador de profundidad; el modelo base es de 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (`de`) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 y dropout 0.05, sin rsLoRA ni DoRA. Los modulos objetivo son `model.(language_model|depth_decoder)..*.(q_proj|k_proj|v_proj|o_proj|in_proj|out_proj|w1|w2|w3)`, es decir, las proyecciones de atencion, convolucion y MLP tanto del modelo de lenguaje como del decodificador de profundidad que produce los tokens de audio. El encoder de audio y el codec del modelo base no se modifican, de modo que el adaptador se carga sobre el modelo base sin cambios.

El entrenamiento utilizo exclusivamente voz leida en aleman de LibriVox con sus transcripciones, a traves de la configuracion `german` del dataset facebook/multilingual_librispeech (CC BY 4.0). No se menciona el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. El codigo de entrenamiento esta disponible en el repositorio lfm3-trainer del autor.

## Capacidades

- Reconocimiento automatico del habla (ASR) en aleman sobre voz leida.
- Sintesis de voz / lectura en voz alta de texto aleman (round-trip TTS).
- Traduccion de voz (metricas de traduccion evaluadas en FLEURS).
- Procesamiento any-to-any heredado del modelo base (audio y texto).
- Carga como adaptador PEFT sobre el modelo base sin modificar el encoder ni el codec.
- Soporte de tool calling, agentes, vision u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de ejercicios de escucha en la aplicacion Deutsch Studio: el adaptador convierte audio aleman en texto para generar subtitulos o transcripciones de material didactico, aprovechando su entrenamiento sobre voz leida de audiolibros.
- Lectura en voz alta de textos alemanes: el modelo puede sintetizar voz a partir de texto para practicas de pronunciacion, con una tasa de error de round-trip TTS de 0.0305, identica a la del modelo base.
- Generacion de material de aprendizaje de aleman: transcripcion y sintesis combinadas para crear pares audio-texto a partir de audiolibros de LibriVox, dominio en el que fue entrenado.
- Evaluacion comparativa de fine-tuning con LoRA: sirve como referencia practica para medir si un adaptador de rango 32 mejora al modelo base en tareas de audio, dado que en este caso no lo consigue.
- Prototipado de pipelines any-to-any en investigacion: al cargarse sobre LFM3-Audio-2B sin tocar encoder ni codec, permite experimentar con adaptaciones de bajo coste (0.3 GB) en entornos con recursos limitados.
- Traduccion de voz en contextos controlados: aunque con mayor WER que el base (0.5093 frente a 0.4761), puede usarse para explorar flujos de traduccion audio-a-texto en aleman con datos de voz leida.

## Benchmarks y rendimiento

| Metrica | Base | Adaptador |
|---|---|---|
| asr_cv_wer (Common Voice) | 0.06988 | 0.07094 |
| asr_fleurs_wer (FLEURS) | 0.04659 | 0.05289 |
| translate_fleurs_wer_vs_reference | 0.4761 | 0.5093 |
| tts_roundtrip_wer | 0.03046 | 0.03046 |

El adaptador no supera al modelo base en ninguna metrica: empeora ligeramente el WER de ASR en Common Voice y FLEURS, empeora la traduccion de voz y empata en el round-trip de TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base LFM3-Audio-2B y de su cuantizacion, no del adaptador (0.3 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `transformers` (`AutoProcessor` y `AutoModelForMultimodalLM` con `trust_remote_code=True`) y `peft.PeftModel`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no disponibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR aleman | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Audio-2B-de-lora | Adaptador LoRA sobre 2B | no disponible | WER CV 0.0709 / FLEURS 0.0529 | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-Audio-2B (base) | 2B | no disponible | WER CV 0.0699 / FLEURS 0.0466 | LFM Open License v1.0 | Hugging Face |
| Alternativas de ASR aleman de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no supera al modelo base: el WER es ligeramente superior en ASR (Common Voice 0.0709 frente a 0.0699; FLEURS 0.0529 frente a 0.0466) y en traduccion de voz (0.509 frente a 0.476). Se recomienda el modelo base cuando la precision sea prioritaria.
- Entrenado solo con voz leida de audiolibros: no cubre habla espontanea, dialectal ni con ruido.
- El `adapter_config.json` publicado referencia el modelo base con la ruta local `models/LFM3-Audio-2B`; es necesario pasar `LiquidAI/LFM3-Audio-2B` explicitamente al cargarlo.
- Licencia LFM Open License v1.0: es una licencia "other" que puede imponer restricciones al uso comercial; debe revisarse antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: solo aleman; longitud de contexto no disponible.
- Uso previsto limitado a la aplicacion Deutsch Studio segun el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/belalNeura/LFM3-Audio-2B-de-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B/blob/main/LICENSE
- Codigo de entrenamiento (lfm3-trainer): https://github.com/bhomaidan1990/lfm3_lora
- Dataset de entrenamiento: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Resultados de evaluacion: evaluation.json (en el repositorio del modelo)
