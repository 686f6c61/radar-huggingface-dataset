# liam2828/Talos-Voice-7B

## Resumen

Talos Voice 7B es un modelo conversacional de voz a voz en modo full-duplex (audio de entrada, audio de salida, sin cascada de reconocimiento de voz ni síntesis de voz) desarrollado por Liam como fine-tune de NVIDIA PersonaPlex 7B, que a su vez se construye sobre la arquitectura Moshi de Kyutai y el códec de audio Mimi. El modelo procesa y genera audio de forma simultánea, lo que permite conversaciones naturales con interrupciones y solapamiento de turnos, un patrón que los sistemas tradicionales basados en STT + LLM + TTS no pueden ofrecer con la misma latencia.

La modificación respecto al modelo base es exclusivamente de identidad: se entrenó un LoRA sobre 220 pares cortos de preguntas y respuestas habladas que cubren tres hechos (que el modelo se llama Talos Voice, que su modelo de texto compañero es Talos o1 y que ambos fueron creados por Liam), y se fusionó en los pesos base en el checkpoint `checkpoint_000150`. No se añadió conocimiento general ni se modificó ninguna otra capacidad. El modelo tiene 7B parámetros, soporta únicamente inglés y se distribuye bajo la NVIDIA Open Model License.

Su relevancia es acotada: se trata de un derivado de identidad sobre un modelo base de NVIDIA, útil como ejemplo de personalización ligera de un modelo de voz full-duplex mediante LoRA, pero no aporta mejoras de capacidad respecto a PersonaPlex.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moshi (Kyutai) con codec de audio Mimi; modelo base PersonaPlex 7B de NVIDIA |
| Parametros totales | 7B (según denominación del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors (`model.safetensors`, `tokenizer-e351c8d8-checkpoint125.safetensors`, `tokenizer_spm_32k_3.model`, `voices.tgz`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Moshi de Kyutai, un modelo de diálogo full-duplex que opera directamente sobre tokens de audio del códec Mimi, sin pasar por texto intermedio. PersonaPlex 7B de NVIDIA añade sobre esa base la capacidad de condicionamiento por rol y voz mediante prompts de texto y prompts de voz (archivo `voices.tgz`, con la voz `NATM3` como recomendada). El pipeline declarado es `audio-to-audio` y la librería de inferencia es `moshi`.

El entrenamiento del fine-tune consistió en un LoRA sobre 220 pares de preguntas y respuestas habladas en inglés, centrados en tres hechos de identidad. El audio de entrenamiento se sintetizó a partir del texto con Chatterbox TTS y el lado del asistente utiliza un clon de la voz `NATM3` de PersonaPlex. El adaptador se fusionó en los pesos base (checkpoint `checkpoint_000150`), de modo que el resultado es un único `model.safetensors` con el mismo layout que el modelo base. Los datos de entrenamiento están publicados en `training_data/identity_train.jsonl`. No se documenta número de tokens de entrenamiento, composición del dataset del modelo base ni si PersonaPlex empleó RLHF o DPO.

## Capacidades

- Conversación de voz a voz full-duplex: entrada y salida de audio simultáneas, sin cascada STT/TTS.
- Condicionamiento por rol mediante prompt de texto (por ejemplo, un prompt de sistema que refuerce la identidad).
- Condicionamiento por voz mediante prompts de voz incluidos en `voices.tgz` (voz recomendada `NATM3`).
- Identidad propia: se presenta como Talos Voice, indica que su modelo de texto compañero es Talos o1 y que fue creado por Liam.
- Capacidades conversacionales generales heredadas del modelo base PersonaPlex 7B.
- Sin soporte documentado de tool calling, function calling, agentes multi-paso, visión, matemáticas avanzadas ni razonamiento explícito.
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Asistentes de voz en tiempo real con interrupciones: el modo full-duplex permite que el usuario interrumpa al modelo a mitad de respuesta sin esperar a que termine el turno, algo que las cascadas STT + LLM + TTS no consiguen con la misma naturalidad.
- Evaluación de personalización ligera de modelos de voz: sirve como referencia reproducible de cómo un LoRA de identidad de 220 pares se fusiona en un modelo full-duplex sin alterar el resto de capacidades, con los datos de entrenamiento publicados.
- Integración en pipelines existentes de PersonaPlex: al mantener el mismo layout de archivos, el modelo se carga cambiando únicamente el repo id (`--hf-repo liam2828/Talos-Voice-7B`) en el código de inferencia de PersonaPlex.
- Prototipos de agentes de voz con identidad de marca: el condicionamiento por prompt de texto y por voz permite fijar nombre y timbre del asistente en demos internas.
- Investigación sobre deriva de identidad en fine-tunes: el autor documenta que el checkpoint respondió 11 de 14 preguntas de identidad retenidas y que menciona "Talos" sin venir al caso en 2 de 6 prompts casuales, lo que lo convierte en un caso de estudio sobre olvido y sobreajuste de identidad.
- Base para experimentos de diálogo hablado en inglés: útil en laboratorios que necesiten un modelo de voz full-duplex con licencia permisiva para uso comercial bajo la NVIDIA Open Model License.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación que aparece en la model card es cualitativo y específico de identidad: 11 de 14 preguntas de identidad retenidas respondidas correctamente y 2 de 6 prompts casuales en los que el modelo menciona "Talos" de forma no solicitada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 17,1 GB, lo que da una cota superior del espacio en disco de los pesos en safetensors; no se documentan requisitos de VRAM ni cuantizaciones alternativas.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la model card ni en los metadatos.
- Cabe en GPU de consumo: no disponible; no hay datos de cuantización ni de VRAM para confirmarlo.
- Opciones de despliegue: código de PersonaPlex (paquete `moshi` de NVIDIA) con `--hf-repo liam2828/Talos-Voice-7B`; el modelo también declara la librería `moshi` en Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Talos Voice 7B | 7B (sin verificar) | no disponible | audio-to-audio full-duplex | NVIDIA Open Model License | Hugging Face (`liam2828/Talos-Voice-7B`) |
| NVIDIA PersonaPlex 7B | 7B | no disponible | audio-to-audio full-duplex | NVIDIA Open Model License | Hugging Face (`nvidia/personaplex-7b-v1`) |
| Moshi (Kyutai) | no disponible en la información | no disponible | audio-to-audio full-duplex | CC-BY 4.0 (pesos Moshi/Mimi según la model card) | GitHub de Kyutai y Hugging Face |

Talos Voice 7B es funcionalmente idéntico a PersonaPlex 7B salvo por la identidad declarada; no aporta mejoras de rendimiento ni de contexto. Frente a Moshi, comparte arquitectura y códec, pero añade el condicionamiento por rol y voz de PersonaPlex.

## Limitaciones y advertencias

- Solo habla inglés; no hay soporte multilingüe.
- El conocimiento del modelo es exactamente el del modelo base PersonaPlex 7B; el fine-tune de identidad no añade capacidades.
- Riesgo de alucinación y de respuestas incorrectas inherente a un modelo conversacional de 7B; la model card lo advierte explícitamente.
- Deriva de identidad: en pruebas del autor menciona "Talos" sin venir al caso en 2 de 6 prompts casuales, y falló 3 de 14 preguntas de identidad retenidas.
- Licencia: NVIDIA Open Model License, con texto completo en `LICENSE` y aviso requerido en `NOTICE`; es necesario revisar sus términos antes de uso comercial.
- El modelo es un derivado no oficial: NVIDIA y Kyutai no lo crearon, revisaron, respaldaron ni patrocinaron.
- El recuento de parámetros de Hugging Face está sin verificar; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- No se documentan cuantizaciones, longitud de contexto ni requisitos de hardware, lo que dificulta planificar un despliegue en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liam2828/Talos-Voice-7B
- Modelo base NVIDIA PersonaPlex 7B: https://huggingface.co/nvidia/personaplex-7b-v1
- Código de inferencia PersonaPlex (NVIDIA): https://github.com/NVIDIA/personaplex
- Arquitectura y códec Moshi (Kyutai): https://github.com/kyutai-labs/moshi
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
