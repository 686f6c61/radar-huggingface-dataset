# deeflect/realtime1-mini-thinker-mlx-direct25bit

## Resumen

`deeflect/realtime1-mini-thinker-mlx-direct25bit` es una cuantizacion mixta en formato MLX del modelo `fishaudio/realtime1-mini-thinker`, un modelo de audio-lenguaje orientado a conversacion de voz a voz (speech-to-speech) en tiempo real. Lo publica el desarrollador independiente Deeflect como checkpoint principal para Macs de 24 GB de RAM unificada, dentro de su runtime nativo `deeflect/fish-realtime-mlx`, escrito en Swift sobre Apple MLX.

El modelo base emplea una arquitectura Qwen3.5 MoE combinada con capas Gated DeltaNet (atencion lineal hibrida) y un codificador de audio, lo que permite procesar audio y texto de forma conjunta con un coste de memoria reducido en contextos largos. La cuantizacion se realiza directamente desde los pesos `bfloat16` originales, evitando la doble cuantizacion `4-bit → 2/3-bit`, con precisiones diferenciadas por componente: expertos MoE a 2 y 3 bits, atencion y DeltaNet a 4 bits, routers a 8 bits y codificador de audio en `bfloat16`.

Su relevancia practica es que demuestra que un modelo de voz a voz de este tipo cabe en un Mac de 24 GB con un pico medido de 13,45 GB de RAM, 379,6 ms de TTFT mediano y 58,9 tok/s de decodificacion en un Apple M4 Pro, lo que lo convierte en una opcion viable para asistentes de voz locales sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE con capas Gated DeltaNet (atencion lineal hibrida) y codificador de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el crecimiento de KV es de ~40 KB/token, ~400 MB por cada 10.000 tokens) |
| Tipos de cuantizacion | Mixta: expertos MoE a 3 bits (capas 0-5 y 34-39) y 2 bits (capas 6-33), atencion/DeltaNet/expertos compartidos/embeddings/lm_head a 4 bits, routers MoE a 8 bits, codificador de audio en bfloat16 (opcionalmente 4 bits al cargar) |
| Idiomas soportados | no disponible |
| Licencia | Fish Audio Community License v1.1 (runtime de Deeflect bajo MIT) |
| Formato de pesos | safetensors (MLX), ~13 GB en disco (12,67 GB LM + 1,30 GB audio encoder) |

## Arquitectura y entrenamiento

El modelo base `fishaudio/realtime1-mini-thinker` usa una arquitectura MoE de la familia Qwen3.5 con 40 capas MoE y un bloque hibrido de atencion: 10 capas de atencion estandar y 30 capas Gated DeltaNet, una variante de atencion lineal que reduce el coste de memoria y computo en secuencias largas. Incluye un codificador de audio que transforma el audio de entrada en tokens procesables por el LM, habilitando el pipeline `audio-text-to-text` y conversaciones de voz a voz de baja latencia. Los detalles de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

La contribucion tecnica de esta ficha es el proceso de cuantizacion: se parte directamente del `bfloat16` original con `scripts/quantize_direct_bf16.py`, aplicando separacion de la proyeccion `gate_up` de Qwen3.5, transposicion de eje en `conv1d` y un desplazamiento `+1.0` en RMSNorm centrado en cero, verificado tensor a tensor contra la fuente BF16. La asignacion de precision es sensible a la funcion de cada componente: los routers MoE se mantienen a 8 bits para preservar la seleccion de expertos, las capas de atencion y DeltaNet a 4 bits para conservar la alineacion del habla, y los expertos MoE de capas tempranas y tardias a 3 bits por su sensibilidad de enrutamiento.

## Capacidades

- Generacion de texto y razonamiento dentro de un pipeline de audio-lenguaje.
- Conversacion de voz a voz (speech-to-speech) en tiempo real, con modo "thinker" segun el nombre del checkpoint.
- Comprension de audio: transcripcion implicita y procesamiento de audio de entrada mediante el codificador de audio.
- Procesamiento de contexto largo con coste de KV reducido gracias a las capas Gated DeltaNet (~40 KB/token).
- Modo de razonamiento extendido (etiquetas think).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.

## Casos de uso

- Asistente de voz local en Mac: el modelo puede mantener conversaciones de voz a voz completamente en local en un Mac de 24 GB gracias a su pico de 13,45 GB de RAM y a los 379,6 ms de TTFT mediano, sin depender de APIs en la nube.
- Transcripcion y respuesta en tiempo real para atencion al cliente: el pipeline audio-text-to-text permite recibir audio del cliente y generar una respuesta hablada, con el modo "thinker" para consultas que requieren razonamiento antes de responder.
- Duetos o conversaciones multi-turno de audio: se ha medido un dueto de audio a audio de 6 turnos y 79 segundos con un pico de 13,78 GB, lo que lo hace adecuado para sesiones conversacionales largas.
- Integracion en aplicaciones macOS nativas: al estar empaquetado en MLX y consumirse desde un runtime Swift, se puede embarcar en apps de escritorio para macOS con Apple Silicon sin capa de Python.
- Prototipado de agentes de voz con contexto largo: el crecimiento de KV de ~400 MB por cada 10.000 tokens permite manejar historiales extensos en un Mac de 24 GB sin agotar la memoria.
- Evaluacion e investigacion de cuantizacion MoE: el checkpoint sirve como referencia reproducible para estudiar el impacto de la precision por componente (2/3/4/8 bits) en modelos MoE de audio-lenguaje.
- Despliegue en entornos con GPU de memoria reducida: al estar cuantizado a ~13 GB, puede ejecutarse en GPUs consumer con 16 GB o mas si se adapta el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye mediciones de rendimiento en Apple M4 Pro (24 GB), con Metal memory wiring desactivado y cache de 256 MB:

| Metrica | Valor |
|---|---:|
| RAM activa (Thinker + Audio Encoder 4-bit) | 13,07 GB |
| Pico de RAM (`--bench`, un turno) | 13,45 GB |
| Pico de RAM (dueto audio-audio de 6 turnos, 79 s) | 13,78 GB |
| TTFT mediano | 379,6 ms |
| Velocidad de decodificacion | 58,9 tok/s |
| Codificador de audio (clip de 7 s, 91 tokens) | 0,4 ms mel + 39,2 ms encode |
| Crecimiento de KV (10 capas atencion / 30 DeltaNet) | ~40 KB/token (~400 MB por 10k tokens) |

## Requisitos de hardware

- VRAM/RAM estimada: ~13 GB en disco; 13,07 GB de RAM activa y 13,45 GB de pico en inferencia de un turno (13,78 GB en un dueto de 6 turnos).
- GPU recomendadas: Apple Silicon con 24 GB de memoria unificada (medido en Apple M4 Pro); el checkpoint hermano `direct3bit` (16 GB en disco, 16,23 GB de pico) es la opcion recomendada para Macs de 24 GB en reposo o de 32 GB o mas.
- Cabe en GPU consumer: si, en GPUs con 16 GB o mas de VRAM si se usa un runtime compatible; la cuantizacion esta pensada y medida para Apple Silicon.
- Opciones de despliegue: runtime nativo Swift + Apple MLX (`deeflect/fish-realtime-mlx`), con `--quant-audio 4` para reducir el codificador de audio de 1,30 GB a 0,36 GB; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: TTFT mediano de 379,6 ms y 58,9 tok/s en Apple M4 Pro (24 GB); codificacion de audio de 39,2 ms para un clip de 7 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `deeflect/realtime1-mini-thinker-mlx-direct25bit` | no disponible | no disponible | 379,6 ms TTFT, 58,9 tok/s (M4 Pro) | Fish Audio Community License v1.1 | Hugging Face (MLX) |
| `deeflect/realtime1-mini-thinker-mlx-direct3bit` | no disponible | no disponible | no disponible | Fish Audio Community License v1.1 | Hugging Face (MLX), 16 GB en disco |
| `fishaudio/realtime1-mini-thinker` (base) | no disponible | no disponible | no disponible | Fish Audio Community License v1.1 | Hugging Face (bfloat16) |

## Limitaciones y advertencias

- La licencia Fish Audio Community License v1.1 puede imponer restricciones al uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en produccion.
- El checkpoint esta cuantizado a 2 y 3 bits en los expertos MoE, lo que puede degradar la calidad respecto al modelo base `bfloat16`; la model card no publica comparativas de calidad frente al original.
- La cuantizacion esta optimizada exclusivamente para Apple Silicon y MLX; no es portable directamente a CUDA ni a otros runtimes sin reconversion.
- El checkpoint esta disenado para Macs de 24 GB; en equipos con menos memoria puede no caber, y el modo `--quant-audio 4` es necesario para mantenerse por debajo del limite.
- No hay datos sobre sesgos, tasas de alucinacion ni cobertura de idiomas; el campo de idiomas aparece como "no disponible".
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- El modo "thinker" (etiquetas think) implica un coste adicional de latencia en respuestas que requieren razonamiento; el TTFT de 379,6 ms corresponde a la medicion realizada, no necesariamente a todos los modos.

## Enlaces

- Hugging Face: https://huggingface.co/deeflect/realtime1-mini-thinker-mlx-direct25bit
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Checkpoint hermano 3-bit: https://huggingface.co/deeflect/realtime1-mini-thinker-mlx-direct3bit
- Runtime Swift + MLX: https://github.com/deeflect/fish-realtime-mlx
- Script de cuantizacion: https://github.com/deeflect/fish-realtime-mlx/blob/main/scripts/quantize_direct_bf16.py
- Repositorio de Deeflect: https://github.com/deeflect
