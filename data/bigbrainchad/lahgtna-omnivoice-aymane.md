# bigbrainchad/lahgtna-omnivoice-aymane

## Resumen

`lahgtna-omnivoice-aymane` es un checkpoint de síntesis de voz (text-to-speech) basado en OmniVoice, ajustado por el usuario `bigbrainchad` a partir del modelo `oddadmix/lahgtna-omnivoice-v2` para replicar la voz de un hablante concreto (Aymane) en darija marroquí, francés e inglés. El modelo se distribuye como checkpoint fusionado listo para inferencia directa y también incluye el adaptador LoRA original empleado en el ajuste.

La relevancia de esta ficha es acotada: se trata de un fine-tune de nicho, con 0 descargas y 1 like en el momento de la consulta, orientado a voz clonada en una variante dialectal del árabe (darija) poco cubierta por los sistemas TTS comerciales. Incluye clips de referencia y previsualizaciones en los tres idiomas, lo que facilita su evaluación cualitativa.

El repositorio ocupa 1,3 GB e incorpora pesos `safetensors`, configuración, tokenizador y plantilla de chat, además de un prompt opcional de clonación de voz para darija (`aymane_ma_prompt.pt`) y muestras de audio de referencia en los tres idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OmniVoice (modelo generativo de audio para TTS; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la model card recomienda `bfloat16`/`float16` en CUDA y `float32` en CPU, y desaconseja cuantización dinámica INT8 o `bfloat16` emulado |
| Idiomas soportados | darija marroquí (`ary`/`ma`), francés (`fr`), inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (checkpoint fusionado) y adaptador LoRA (`r=16`, `lora_alpha=32`) en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tune) del checkpoint `oddadmix/lahgtna-omnivoice-v2`, que a su vez deriva de `k2-fsa/OmniVoice`. La model card no detalla los componentes internos de la arquitectura, el número de parámetros ni el volumen o composición de los datos de entrenamiento. Se sabe que el ajuste se realizó sobre la voz de Aymane con técnicas de LoRA (`r=16`, `lora_alpha=32`, con `audio_embeddings` y `audio_heads` adicionales), y que el resultado se publicó como checkpoint fusionado para inferencia directa sin cargar el adaptador.

En la generación se emplea un tokenizador de audio externo, `bosonai/higgs-audio-v2-tokenizer`, a 24 kHz, que se descarga en la primera ejecución. La configuración de generación recomendada usa 32 pasos, `guidance_scale=2.0` y `denoise=True`. Para darija es necesario registrar el código de idioma `ma` en `omnivoice.utils.lang_map` antes de llamar a `generate()`, y no se debe pasar `instruct` porque la voz está integrada como valor por defecto.

## Capacidades

- Síntesis de voz (text-to-speech) en darija marroquí, francés e inglés.
- Clonación de voz con la identidad de Aymane integrada por defecto, sin necesidad de instrucciones adicionales.
- Prompt de clonación de voz guardado para darija (`aymane_ma_prompt.pt`).
- Clips de audio de referencia en los tres idiomas (`ref_ma.wav`, `ref_fr.wav`, `ref_en.wav`) y previsualizaciones generadas en `previews/`.
- Generación a 24 kHz mediante el tokenizador de audio de Higgs Audio v2.
- No se documentan capacidades de tool calling, agentes, razonamiento multimodal, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en darija para asistentes o interfaces de voz locales: el modelo cubre una variante dialectal del árabe que la mayoría de los TTS comerciales no soportan de forma específica.
- Audiolibros o narraciones en francés e inglés con una voz consistente: el checkpoint fusionado permite inferencia directa sin gestionar adaptadores.
- Prototipado de aplicaciones de voz personalizadas: builders pueden partir del LoRA incluido para ajustar la identidad de voz a un hablante propio.
- Evaluación cualitativa de clonación de voz: los ficheros `ref_*.wav` y `previews/` permiten comparar la referencia con la salida generada en cada idioma.
- Generación de avisos o locuciones cortas en entornos offline: al poder ejecutarse en CPU con `float32`, resulta viable en máquinas sin GPU para pruebas de integración.
- Experimentación académica en TTS multilingüe con foco en árabe dialectal, como banco de pruebas para comparar bases OmniVoice antes de entrenar variantes propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, WER, similitud de hablante) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,3 GB, pero el recuento de parámetros no está verificado y no debe inferirse VRAM a partir del tamaño del peso.
- GPU recomendadas: no disponibles de forma específica; la model card indica usar `bfloat16` o `float16` en CUDA y `float32` en CPU.
- Cabida en GPU de consumo: no confirmada; el tamaño del checkpoint (1,3 GB) sugiere que podría caber en GPUs de consumo con 4-8 GB, pero no se ha documentado.
- Opciones de despliegue: la librería OmniVoice (repositorio `k2-fsa/OmniVoice`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La generación usa 32 pasos de muestreo con `guidance_scale=2.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bigbrainchad/lahgtna-omnivoice-aymane` | no disponible | no disponible | darija, fr, en | no disponible | HF (0 descargas, 1 like) |
| `oddadmix/lahgtna-omnivoice-v2` (base) | no disponible | no disponible | no disponible | no disponible | HF |
| `k2-fsa/OmniVoice` (base original) | no disponible | no disponible | no disponible | no disponible | HF |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos de referencia para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial del modelo ni del adaptador LoRA; conviene consultar con el autor antes de desplegarlo en producción.
- Modelo de nicho con escasa validación: 0 descargas y 1 like en el momento de la consulta, sin benchmarks publicados.
- Idioma: cobertura limitada a tres idiomas (darija, francés e inglés); no se ha documentado el comportamiento fuera de ese conjunto.
- Riesgo de alucinación en la síntesis: no hay métricas objetivas de fidelidad de hablante ni de inteligibilidad.
- La voz está integrada por defecto; no se debe pasar `instruct` y es obligatorio registrar el código `ma` antes de la generación, lo que añade fricción en la integración.
- Dependencia de un tokenizador externo (`bosonai/higgs-audio-v2-tokenizer`) que se descarga en el primer uso, lo que afecta a despliegues aislados o sin red.
- Precisión: se desaconseja la cuantización dinámica INT8 y el `bfloat16` emulado en CPU, lo que limita el despliegue en hardware antiguo.
- No se documentan sesgos; dado el ajuste a un único hablante, la salida heredará las características de esa voz y del dataset de base no especificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bigbrainchad/lahgtna-omnivoice-aymane
- Modelo base (oddadmix): https://huggingface.co/oddadmix/lahgtna-omnivoice-v2
- OmniVoice original (k2-fsa): https://huggingface.co/k2-fsa/OmniVoice
- Repositorio de OmniVoice: https://github.com/k2-fsa/OmniVoice
- Tokenizador de audio: https://huggingface.co/bosonai/higgs-audio-v2-tokenizer
