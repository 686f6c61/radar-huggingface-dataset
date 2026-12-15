# JoaoZaokk/Realtime1-Mini-Thinker-W4A16

## Resumen

Realtime1-Mini-Thinker-W4A16 es una cuantizacion comunitaria de precision mixta del modelo Fish Audio Realtime1-Mini-Thinker, un modelo de lenguaje y audio de arquitectura MoE disenado para agentes de voz en tiempo real. Lo publica el usuario JoaoZaokk como trabajo derivado independiente, no oficial de Fish Audio (39 AI, INC.). El modelo base combina un transformer MoE de 35B parametros totales con 3B activos y un codificador de audio causal de 32 capas (Speech-In), lo que permite ingerir audio de 16 kHz directamente sin pasar por un sistema ASR separado.

La contribucion principal de esta variante es la cuantizacion mixta W4A16/W8A16/BF16, que reduce el repositorio a 20,39 GB y permite ejecutar el modelo en una unica GPU de 24 GB (RTX 3090, 4090 o 5090) con unos 20,6 GB de VRAM residente. Los expertos enrutados del MoE se cuantizan a INT4 simetrico con group_size=128, las capas de atencion y proyecciones lineales a INT8 por fila, y el codificador de audio, los LayerNorms y los routers MoE se mantienen en BF16 sin perdida. Incluye kernels Triton fusionados para la decodificacion W4A16/W8A16 en Linux con CUDA, y un componente experimental opcional llamado Cassandra-Omni.

Es relevante ahora porque los modelos de voz en tiempo real de tipo audio-language suelen requerir hardware de gama alta, y esta cuantizacion acerca un MoE de 35B con entrada de audio directa a estaciones de trabajo con una sola GPU consumer de 24 GB, algo poco habitual en esta categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con codificador de audio causal de 32 capas (Speech-In) |
| Parametros totales | 19.471.493.760 (~19,5B en pesos del Hub; la model card declara 35B totales del base) |
| Parametros activos | 3B (MoE, segun model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16/W8A16/BF16 mixta: INT4 simetrico (group_size=128) en expertos enrutados, INT8 por fila en atencion/linear-attn/shared expert/embed/LM head, BF16 en encoder de audio, LayerNorms y routers |
| Idiomas soportados | en, zh, pt |
| Licencia | fish-audio-community-license-1.1 |
| Formato de pesos | safetensors (repositorio de 20,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos, acompanado de un codificador de audio causal de 32 capas que procesa audio de 16 kHz en modo Speech-In. La model card menciona tambien atencion lineal (Linear-Attn) entre los componentes cuantizados a INT8, junto con atencion estandar, shared expert, embeddings y LM head. La cuantizacion de esta variante afecta a 1.218 tensores: 80 tensores de expertos enrutados (gate_up_proj y down_proj) en INT4 con error L2 relativo medio de 0,1200 (maximo 0,1291), 312 tensores en INT8 con error L2 relativo medio de 0,0119, y 826 tensores en BF16 sin perdida. La cabeza de Multi-Token Prediction (MTP) se elimina en esta variante (785 tensores descartados).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card menciona soporte de modo thinking mediante etiquetas think, lo que sugiere un entrenamiento con capacidades de razonamiento explicito, pero no se detallan los datos. Como innovacion tecnica destacable, la variante incluye kernels Triton fusionados para GEMV en decodificacion de un solo token en Linux con CUDA, con fallback automatico a PyTorch (torch.bmm / F.linear) en Windows o sin Triton. Tambien incorpora un componente experimental Cassandra-Omni (4,1 MB) entrenado sobre 5.176 tokens de decodificacion en 16 grupos multi-turno, desactivado por defecto.

## Capacidades

- Generacion de texto y respuesta conversacional en tiempo real con entrada de texto o audio.
- Entrada de audio directa (Speech-In) a 16 kHz mono, sin necesidad de un ASR externo.
- Modo thinking opcional: la model card permite activar el streaming de etiquetas think mediante `enable_thinking=True`.
- Razonamiento multi-turno con historial de conversacion gestionado por el usuario.
- Capacidades multilingues en ingles, chino y portugues.
- Soporte de streaming de tokens con metricas de TTFT y tokens por segundo expuestas en los eventos de salida.
- Componente experimental Cassandra-Omni para mejorar llamadas de voz multi-turno cuando el bloque think esta vacio o es demasiado largo (desactivado por defecto).
- No se documenta soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada por voz: el modelo recibe audio de 16 kHz directamente y genera respuestas en streaming con TTFT medible, lo que permite construir agentes telefonicos o de soporte con latencia controlada en una sola GPU de 24 GB.
- Asistentes de voz en tiempo real para aplicaciones de escritorio o embebidas: con `stream_reply` y entrada PCM, se integra en pipelines de captura de microfono y reproduccion de audio sin infraestructura ASR/TTS separada.
- Transcripcion y respuesta conversacional en centros de llamadas: el modo Speech-In evita el coste y la latencia de un sistema ASR intermedio, y el historial multi-turno mantiene el contexto de la llamada.
- Evaluacion de modelos MoE cuantizados en investigacion: la model card documenta errores L2 por componente, lo que permite comparar el impacto de W4A16 frente al modelo base en tareas de audio-texto.
- Despliegue en estaciones de trabajo con una RTX 4090 o 3090: el modo `offload_moe_layers=0` mantiene todo en GPU con ~20,6 GB de VRAM, adecuado para prototipos y demos internas.
- Despliegue en configuraciones de dos GPU de 12-16 GB: con `gpu_spec="0,1"` el modelo se reparte en ~10,4 GB + ~10,3 GB, util para servidores con GPUs medianas.
- Experimentacion con el componente Cassandra-Omni: permite hacer A/B testing del prototipo frente al modelo crudo en dominios concretos, desactivandolo por turno si interfiere con el idioma o la persona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de error de cuantizacion (error L2 relativo medio de 0,1200 en expertos INT4 y 0,0119 en tensores INT8) y datos de colocacion en hardware, no resultados de evaluacion de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: ~20,6 GB en una GPU de 24 GB con `offload_moe_layers=0`; ~10,4 GB + ~10,3 GB en dos GPU de 12-16 GB; ~14,8 GB de VRAM + ~5,8 GB de RAM fijada en una GPU de 16 GB con `offload_moe_layers=14`; ~10,6 GB de VRAM + ~10,0 GB de RAM fijada en una GPU de 12 GB con `offload_moe_layers=24`.
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 de 24 GB para ejecucion completa en una sola tarjeta; dos GPU de 12-16 GB como alternativa.
- Cabe en GPU consumer: si, en RTX 3090/4090/5090 de 24 GB, y con offload parcial en GPU de 16 GB o 12 GB acompanadas de 32 GB de RAM.
- Opciones de despliegue: el repositorio incluye su propio runtime `fish_omni_w4a16.FishOmniThinkerW4A16` y un CLI `example_run.py`; requiere torch, transformers, safetensors, huggingface_hub, numpy, soundfile y scipy, con triton opcional en Linux CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card expone metricas de TTFT y tok/s en los eventos de salida, pero no publica valores concretos de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realtime1-Mini-Thinker-W4A16 | ~19,5B en pesos (35B total / 3B activos) | No disponible | Si (Speech-In 16 kHz) | fish-audio-community-license-1.1 | Hugging Face, 0 descargas |
| fishaudio/realtime1-mini-thinker (base) | 35B total / 3B activos | No disponible | Si | fish-audio-community-license-1.1 | Hugging Face |
| JoaoZaokk/Realtime1-Mini-Thinker-Abliterated-W4A16 | ~19,5B en pesos | No disponible | Si | fish-audio-community-license-1.1 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente al modelo base ni frente a la variante abliterated. La diferencia principal entre las tres variantes es la cuantizacion y, en el caso de la abliterated, la modificacion de comportamiento del modelo.

## Limitaciones y advertencias

- Es un trabajo derivado comunitario, no oficial de Fish Audio (39 AI, INC.); la propia model card indica que Fish Audio no patrocina ni respalda el repositorio.
- La licencia fish-audio-community-license-1.1 impone restricciones de uso comercial que deben revisarse antes de produccion; no es una licencia permisiva tipo Apache o MIT.
- El componente Cassandra-Omni es experimental, entrenado con solo 5.176 tokens de decodificacion en 16 grupos multi-turno, y puede interferir con el dominio, el idioma o la persona del modelo; esta desactivado por defecto.
- La cuantizacion INT4 de los expertos enrutados introduce un error L2 relativo medio de 0,1200 (maximo 0,1291), lo que puede degradar la calidad respecto al modelo base en tareas sensibles.
- La cabeza de Multi-Token Prediction se elimina en esta variante, por lo que no se dispone de esa capacidad de decodificacion especulativa.
- Solo se declaran idiomas en, zh y pt; el rendimiento en castellano no esta documentado.
- No se documenta longitud de contexto, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia publica de validacion por parte de la comunidad.
- El soporte de kernels Triton solo aplica en Linux con CUDA; en Windows o sin Triton se usa el fallback de PyTorch, con rendimiento potencialmente inferior.
- No se documenta soporte de tool calling ni de vision, lo que limita su uso en pipelines de agentes con herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JoaoZaokk/Realtime1-Mini-Thinker-W4A16
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Variante abliterated: https://huggingface.co/JoaoZaokk/Realtime1-Mini-Thinker-Abliterated-W4A16
- Licencia (referenciada en el repo): LICENSE y NOTICE en el repositorio de Hugging Face
