# deeflect/realtime1-mini-thinker-mlx-direct3bit

## Resumen

`deeflect/realtime1-mini-thinker-mlx-direct3bit` es una cuantizacion de 3 bits en formato MLX del modelo `fishaudio/realtime1-mini-thinker`, un modelo de audio-lenguaje orientado a speech-to-speech en tiempo real desarrollado por Fish Audio. La cuantizacion la firma Deeflect y esta pensada exclusivamente para Apple Silicon, como pieza del runtime nativo en Swift y MLX `deeflect/fish-realtime-mlx`.

El modelo base emplea una arquitectura MoE derivada de Qwen3.5, con 40 capas de expertos y componentes de atencion junto con Gated DeltaNet, lo que le permite procesar audio y texto de forma conversacional. Esta variante concreta aplica una receta de cuantizacion directa desde `bfloat16` (sin pasar por un intermedio de 4 bits) para reducir perdida de calidad, dejando los expertos MoE en 3 bits, el resto de pesos del modelo de lenguaje en 4 bits y los routers en 8 bits.

Su relevancia practica es acotada pero clara: permite ejecutar un modelo de speech-to-speech de gran tamano en Macs de 24-32 GB de RAM unificada, con un pico de 16,23 GB, algo inviable con los pesos originales en `bfloat16`. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado del repo es 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o que el dato no esta actualizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen3.5 (40 capas de expertos) con atencion y Gated DeltaNet; encoder de audio separado (`audio_encoder.safetensors`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en expertos MoE (grupo 64), 4 bits en atencion/Gated DeltaNet/expertos compartidos/embeddings/lm_head (grupo 64), 8 bits en routers MoE (grupo 64), `bfloat16` en el encoder de audio (opcionalmente 4 bits con `--quant-audio 4`) |
| Idiomas soportados | no disponible |
| Licencia | Fish Audio Community License v1.1 (los scripts y runtime de Deeflect son MIT) |
| Formato de pesos | MLX (`safetensors`), tamano en disco ~16 GB (15,49 GB LM + 1,30 GB encoder de audio) |

## Arquitectura y entrenamiento

El modelo base es un audio-language model de Fish Audio con arquitectura MoE basada en Qwen3.5. La model card de esta cuantizacion indica que el modelo cuenta con 40 capas de expertos MoE, ademas de componentes de atencion, Gated DeltaNet y expertos compartidos, y un encoder de audio independiente almacenado en `audio_encoder.safetensors` (1,30 GB en `bfloat16`). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta variante es la receta de cuantizacion. Se cuantiza directamente desde el `bfloat16` original mediante `scripts/quantize_direct_bf16.py`, evitando la doble cuantizacion (4 bits a 3 bits) que introduce perdida adicional. La receta incluye el split de la proyeccion `gate_up` de Qwen3.5, la transposicion de eje en `conv1d` y un desplazamiento incondicional de +1,0 en RMSNorm centrado en cero, verificado tensor a tensor contra la fuente en `bfloat16`. Los routers MoE se mantienen en 8 bits para preservar la precision en la seleccion de expertos, y los componentes de atencion y Gated DeltaNet se dejan en 4 bits para conservar la alineacion con el habla.

## Capacidades

- Speech-to-speech en tiempo real: el pipeline declarado es `audio-text-to-text`, con el modelo integrado en un runtime full-duplex.
- Procesamiento de audio y texto combinados (audio-language model).
- Generacion de voz mediante integracion con TTS externo (por ejemplo, Fish S2-Pro en una segunda maquina).
- Razonamiento ("thinker") en el contexto de conversaciones de audio; la model card no detalla el mecanismo concreto.
- Soporte de cuantizacion configurable en carga (`--quant-audio 4` reduce el encoder de 1,30 GB a 0,36 GB).
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multilingues en la informacion disponible.

## Casos de uso

- Asistente de voz local en macOS: el modelo se ejecuta con el runtime `fish-realtime` en una Mac con Apple Silicon, gestionando conversaciones de audio en tiempo real sin depender de la nube. Es adecuado porque el pico de 16,23 GB cabe en Macs de 24 GB o superiores con `--quant-audio 4`.
- Configuracion de dos Macs en red local: el Thinker corre en la Mac principal y el TTS (Fish S2-Pro) en una segunda maquina accesible por LAN (`--tts http://<worker-ip>:8799/tts`), lo que libera RAM local de TTS y permite usar Macs de 24 GB.
- Prototipado de interfaces conversacionales por voz: desarrolladores que quieran integrar un modelo de audio-lenguaje en una app Swift nativa pueden usar el runtime MIT-licensed y este checkpoint como base.
- Evaluacion de cuantizacion en Apple Silicon: el checkpoint sirve como referencia de calidad maxima de la familia direct3bit frente a la variante direct25bit (13 GB en disco, 13,45 GB de pico, 379,6 ms de TTFT y 58,9 tok/s en M4 Pro).
- Investigacion sobre modelos MoE de audio en hardware de consumo: permite estudiar el comportamiento de un MoE de 40 capas cuantizado a 3 bits en memoria unificada.
- Despliegue de voz en entornos con requisitos de privacidad: al ejecutarse localmente en Apple Silicon, evita enviar audio a servicios externos, siempre que se cumpla la licencia comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de recursos y latencia para el checkpoint hermano `direct25bit` en un M4 Pro (379,6 ms de TTFT, 58,9 tok/s, 13,45 GB de pico) y, para este checkpoint `direct3bit`, un pico de 16,23 GB de RAM y 15,89 GB activos con `--quant-audio 4` y `--cache-mb 256` en M4 Pro.

## Requisitos de hardware

- VRAM/RAM estimada: ~16 GB en disco; 15,89 GB activos y 16,23 GB de pico en M4 Pro con `--quant-audio 4` y `--cache-mb 256`.
- GPU recomendadas: exclusivamente Apple Silicon (MLX). La model card recomienda Macs de 24 GB en reposo emparejadas con TTS remoto por LAN, o Macs de 32 GB o mas.
- Cabe en GPU de consumo: si, en Macs con 24 GB o mas de memoria unificada; no aplica a GPUs NVIDIA/AMD porque el formato es MLX.
- Opciones de despliegue: runtime nativo `deeflect/fish-realtime-mlx` (Swift + MLX); descarga con `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este checkpoint concreto; el hermano `direct25bit` reporta 379,6 ms de TTFT y 58,9 tok/s en M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `deeflect/realtime1-mini-thinker-mlx-direct3bit` | no disponible (MoE, 40 capas) | no disponible | 3/4/8 bits MLX, ~16 GB | Fish Audio Community License v1.1 | Hugging Face (0 descargas) |
| `deeflect/realtime1-mini-thinker-mlx-direct25bit` | no disponible (mismo base) | no disponible | 2,5 bits MLX, ~13 GB | Fish Audio Community License v1.1 | Hugging Face |
| `fishaudio/realtime1-mini-thinker` | no disponible | no disponible | `bfloat16` original | Fish Audio Community License v1.1 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye otros modelos de speech-to-speech comparables con datos verificables.

## Limitaciones y advertencias

- La licencia Fish Audio Community License v1.1 es una licencia "other" con restricciones comunitarias; hay que revisar el archivo `LICENSE` antes de cualquier uso comercial.
- El checkpoint esta disenado solo para Apple Silicon con MLX; no es portable a CUDA ni a otros runtimes sin reconversion.
- La cuantizacion a 3 bits en los expertos MoE puede degradar la calidad respecto al `bfloat16` original, aunque la receta directa mitiga la perdida.
- El repo reporta 0,0 GB de tamano y 0 descargas, lo que puede indicar pesos no subidos o metadatos incompletos; conviene verificar la integridad de los archivos antes de usarlo.
- No hay datos sobre idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de calidad.
- El uso en tiempo real depende de un TTS externo (Fish S2-Pro u otro) para la salida de voz; el modelo por si solo no genera audio de salida.
- El pico de 16,23 GB deja poco margen en Macs de 24 GB si se ejecutan otras aplicaciones; la model card recomienda TTS remoto en ese caso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deeflect/realtime1-mini-thinker-mlx-direct3bit
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Checkpoint hermano direct25bit: https://huggingface.co/deeflect/realtime1-mini-thinker-mlx-direct25bit
- Runtime y scripts: https://github.com/deeflect/fish-realtime-mlx
- Script de cuantizacion: https://github.com/deeflect/fish-realtime-mlx/blob/main/scripts/quantize_direct_bf16.py
- Perfil del autor: https://github.com/deeflect
