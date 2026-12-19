# Impact1337/Qwen3-ASR-0.6B-Moroccan-Accent-Coding-RK3588

## Resumen

Qwen3-ASR-0.6B-Moroccan-Accent-Coding-RK3588 es un ajuste fino del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B (0,6B parametros) publicado por el usuario Impact1337. El modelo esta especializado en transcribir ingles hablado con acento marroqui y vocabulario tecnico de ingenieria de software (dictado de codigo), y se distribuye ya compilado para la NPU del SoC Rockchip RK3588, probado sobre una placa Radxa ROCK 5C.

El problema que resuelve es el reconocimiento de voz en entornos embebidos con acento no nativo y jerga de programacion, donde los modelos ASR genericos tienen tasas de error elevadas. El ajuste reduce el WER en el conjunto de test de 3,66% a 2,56% (-30% relativo) sobre la NPU del dispositivo, y de 9,68% a 4,30% en validacion PyTorch antes de cuantizar, sin degradacion apreciable tras la cuantizacion.

Su relevancia radica en que combina un modelo ASR pequeno (0,6B) con un pipeline de despliegue completo en NPU (encoder RKNN FP16 y decoder RKLLM W8A8), lo que permite inferencia en tiempo real (4,5x-7,5x respecto al tiempo real) en hardware de bajo consumo como el RK3588.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR (audio_tower de 186M + decoder Qwen3-0.6B) |
| Parametros totales | 0,6B (aproximado, modelo base Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 15 s en el encoder) |
| Tipos de cuantizacion | FP16 (encoder), W8A8 (decoder) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | RKNN (encoder), RKLLM (decoder), meta.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-0.6B, un sistema ASR encoder-decoder compuesto por un modulo de audio (`audio_tower`, 186M parametros) y un decoder de texto basado en Qwen3-0.6B. El ajuste fino se realizo con el `audio_tower` completamente descongelado (lr = 1,5e-5) y LoRA (r = 16, alpha = 32) sobre las proyecciones de atencion y MLP del decoder (lr = 1,2e-4), fusionando posteriormente los pesos LoRA en los pesos base antes de la exportacion a RKLLM. La tabla de embeddings y el tokenizador se mantuvieron congelados, por lo que son reutilizables directamente desde el modelo base.

Los datos de entrenamiento consisten en 160 clips de dictado de codigo en ingles con acento marroqui, con aumento de datos mediante perturbacion de velocidad (0,95x / 1,0x / 1,05x), jitter de ganancia de +-6 dB y una mezcla de replay del 25% de LibriSpeech para evitar olvido catastrofico. El entrenamiento se ejecuto durante 2 epocas en una GPU NVIDIA L4 (unos 5,5 minutos). Para el despliegue en RK3588 se parchearon 22 operaciones GELU `Erf -> tanh` en el encoder (necesario para `rknn-toolkit2 2.3.2`) y se exporto el decoder con RoPE 1D plano mediante `rkllm-toolkit 1.3.0`.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, especializado en acento marroqui.
- Transcripcion de vocabulario tecnico de ingenieria de software y dictado de codigo.
- Inferencia en NPU del SoC Rockchip RK3588 (encoder FP16 all-NPU, decoder W8A8 en 2 nucleos).
- Ejecucion en tiempo real: 4,5x-7,5x respecto al tiempo real en Radxa ROCK 5C.
- Ventana de audio de 15 s por segmento en el encoder.
- No dispone de tool calling, capacidades de agente, vision ni audio de salida (es un modelo ASR puro).

## Casos de uso

- Dictado de codigo en un puesto de desarrollo embebido: el modelo transcribe comandos y fragmentos de codigo dictados en ingles con acento marroqui sobre una placa RK3588, integrandose en un flujo de edicion local sin depender de la nube.
- Asistentes de voz offline en dispositivos edge: al ejecutarse en la NPU del RK3588 con 4,5x-7,5x tiempo real, permite interfaces de voz en tiempo real en hardware de bajo consumo (Radxa ROCK 5C u otros SoC RK3588).
- Transcripcion de reuniones tecnicas de equipos con acento no nativo: el ajuste reduce el WER un 30% relativo frente al modelo base en el dominio de vocabulario de programacion.
- Subtitulado o documentacion automatica de sesiones de pair programming: el vocabulario de ingenieria de software del dataset de entrenamiento mejora la precision en terminos tecnicos.
- Pipelines de accesibilidad en tiempo real: transcripcion de voz a texto en dispositivos con restricciones de energia y sin conexion a internet.
- Prototipado de comandos por voz para robots o sistemas industriales basados en RK3588: la inferencia local en NPU evita latencia de red y problemas de privacidad.

## Benchmarks y rendimiento

Evaluado sobre 20 clips de test reservados (273 palabras, no vistos en entrenamiento):

| Modelo | WER test (NPU on-device) | Ediciones / palabras | Velocidad (ROCK 5C NPU) |
|---|---:|---:|---:|
| Base Qwen3-ASR-0.6B (RK3588) | 3,66% | 10 / 273 | ~4,5x-7,5x tiempo real |
| Fine-tuned (este repo) | 2,56% (-30% rel.) | 7 / 273 | ~4,5x-7,5x tiempo real |

- Validacion PyTorch (20 clips no vistos, antes de cuantizar): 9,68% -> 4,30% WER (reduccion de error >2x).
- Sin degradacion por cuantizacion entre PyTorch FP16/BF16 y NPU RK3588 (encoder FP16 + decoder W8A8).

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 1,3 GB; los ficheros compilados son encoder RKNN de ~387 MB y decoder RKLLM de ~931 MB.
- Hardware objetivo: SoC Rockchip RK3588 (probado en Radxa ROCK 5C). No es un modelo para GPU convencional en su formato distribuido.
- Requisitos de runtime: `librknnrt 2.3.2`, `librkllmrt 1.3.0` y driver RKNPU `0.9.8`.
- Reparto de recursos: el decoder de 2 nucleos usa los nucleos NPU 0-1, dejando el nucleo NPU 2 libre para codificacion de audio en pipeline.
- Ajuste de CPU: fijar RKLLM a los nucleos Cortex-A76 (`enabled_cpus_num = 2, enabled_cpus_mask = 0x30` en ROCK 5C) da ~1,7x mas velocidad de decodificacion que incluir un nucleo Cortex-A55.
- Rendimiento: ~4,5x-7,5x tiempo real en ROCK 5C NPU.
- Opciones de despliegue: runtime RKLLM/RKNN sobre RK3588. No se distribuyen pesos en safetensors ni GGUF para vLLM, llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER (dominio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (fine-tuned RK3588) | 0,6B | 15 s por segmento | 2,56% (test NPU) | apache-2.0 | RKNN + RKLLM |
| Qwen3-ASR-0.6B (base) | 0,6B | 15 s por segmento | 3,66% (test NPU) | apache-2.0 | PyTorch / HF |
| Otros ASR pequenos (p. ej. Whisper small) | ~244M-0,6B | 30 s | no disponible en esta ficha | variable | PyTorch / GGUF |

No se dispone de datos comparativos con otros modelos ASR en la informacion proporcionada; la unica comparativa publicada es frente al modelo base Qwen3-ASR-0.6B.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se ha validado para otros idiomas.
- Especializado en acento marroqui y vocabulario de codigo; el rendimiento en otros acentos o dominios genericos puede degradarse respecto al modelo base.
- El dataset de ajuste es pequeno (160 clips), por lo que la mejora puede no generalizar a hablantes o condiciones acusticas muy distintas.
- Riesgo de alucinacion en segmentos de audio ruidosos o silenciosos, comun en modelos ASR.
- El formato distribuido (RKNN/RKLLM) solo es ejecutable en RK3588 con las versiones exactas de runtime indicadas; no es portable a GPU sin reconvertir.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR-0.6B debe verificarse por separado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Impact1337/Qwen3-ASR-0.6B-Moroccan-Accent-Coding-RK3588
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/Impact1337/moroccan-accent-coding-english-speech
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion proporcionada.
