# batteryphil/ACE-Step-1.5-XL-Turbo-PRIME-Quant

## Resumen

ACE-Step 1.5 XL Turbo PRIME-Quant es una cuantizacion de 4 bits del modelo de generacion de musica ACE-Step v1.5 XL Turbo, publicada por el usuario batteryphil bajo el metodo PRIME-Quant (cuantizacion armonica de 4 bits). El modelo original, desarrollado por el equipo ACE-Step, es un sistema text-to-audio basado en un transformer de difusion (Music DiT) de 4.17B parametros que genera audio estereo a 48 kHz con voces y letras a partir de prompts de texto, letras y metadatos musicales como BPM o tonalidad.

El problema que resuelve esta cuantizacion concreta es el de la huella de memoria: comprime la pila completa de generacion (DiT de 4.17B, ConditionEncoder, Qwen3-Embedding-0.6B y el VAE AutoencoderOobleck) de unos 11.11 GB en BF16 a 3.03 GB de pesos comprimidos y 3.31 GB residentes en GPU, con una reduccion de 3.67x. Esto permite ejecutar la generacion completa de canciones de 30 segundos en GPU de 8-16 GB sin offload a CPU, algo relevante ahora porque acerca la generacion musical de alta fidelidad a GPUs de consumo tanto en AMD ROCm como en NVIDIA CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Music DiT, `AceStepTransformer1DModel`) con ConditionEncoder y codificador de texto Qwen3-Embedding-0.6B |
| Parametros totales | 4.17B en el DiT principal; la pila completa incluye ademas ConditionEncoder (~344 MB cuantizado) y Qwen3-Embedding-0.6B (~335 MB cuantizado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la generacion se controla por duracion de audio; los benchmarks usan pistas de 30 s) |
| Tipos de cuantizacion | 4 bits (esquema PRIME-Quant, `100% V3_P4_0`, 643/643 capas lineales y matrices de embedding cuantizadas) |
| Idiomas soportados | no disponible (prompts y letras se pasan como texto; el codificador Qwen3-Embedding-0.6B es multilingue por origen) |
| Licencia | Apache 2.0 para los checkpoints PRIME-Quant y el runtime; modelo base ACE-Step v1.5 XL Turbo con licencia MIT |
| Formato de pesos | safetensors (formato diffusers), cuantizacion de 4 bits con rotaciones Walsh-Hadamard |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion 1D para audio de 4.17B parametros, con 32 bloques de self-attention y cross-attention (32 cabezas Q, 8 KV; GQA) y 8 capas de lyric y 4 de timbre en el ConditionEncoder. El codificador de texto es Qwen3-Embedding-0.6B. La cuantizacion PRIME-Quant aplica rotaciones Walsh-Hadamard `H_128` exactas sobre las proyecciones GQA (verificadas como invariantes en BF16 con 52.6 dB en Qwen3, 46.0 dB en ConditionEncoder y 48.4 dB en el DiT), junto con un esquema de acondicionamiento PRIMAL co-adaptado para los embedders de timestep (`time_embed` y `time_embed_r`) y de condicion multimodal (texto, letras y timbre). No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens o las tecnicas de ajuste (RLHF/DPO) empleadas en el modelo original en la informacion proporcionada.

La cuantizacion afecta al 100% de las matrices lineales y de embedding (643 de 643 capas), con una fidelidad de audio frente al BF16 de referencia medida en tres pistas de 30 s: Mel SSIM medio 0.9331, Mel PSNR medio 20.97 dB, STFT Cosine 0.8775 y Pitch Chroma 0.8682.

## Capacidades

- Generacion de audio estereo a 48 kHz con duracion controlada (benchmark a 30 s).
- Generacion musical a partir de prompt de texto, letras estructuradas (`[verse]`, `[chorus]`), BPM, tonalidad y semilla.
- Generacion con voces (masculina y femenina) y sin voces (instrumental: synthwave rock, balada acustica, orquesta cinematografica).
- Control de metadatos musicales: duracion, BPM, `keyscale` y seed.
- Modo turbo con 8 pasos de difusion (frente a los esquemas de mas pasos).
- Ejecucion 100% en GPU sin offload a CPU.
- Compatible con pipelines ROCm (AMD, probado en RX 9060 XT 16 GB con ROCm 7.2) y CUDA (NVIDIA).
- Integracion con la libreria `diffusers` (`pipeline_tag: text-to-audio`).
- Tool calling, agentes y razonamiento multi-paso: no aplica a este modelo (es text-to-audio).

## Casos de uso

- Generacion de maquetas musicales con voz: el modelo produce canciones completas de 30 s con letra y prompt de estilo en un solo paso, usando el control de BPM y tonalidad para ajustar la pieza a la idea del compositor.
- Prototipado rapido de bandas sonoras para videojuegos: generar temas cinematograficos (orquestal, sintetizador) como placeholders antes de la produccion final, con el turbo de 8 pasos para iterar rapido.
- Creacion de contenido para redes sociales: generar jingles o clips musicales cortos con locucion cantada a partir de un prompt y una letra, en una GPU de 8-16 GB.
- Aplicaciones musicales interactivas en tiempo real: la generacion de 30 s tarda 19.04 s en caliente en una RX 9060 XT 16 GB (DiT en 1.56 s), lo que permite interfaces de generacion casi interactivas.
- Investigacion en sintesis de audio: el tamaño reducido (3.03 GB) facilita experimentos en GPUs academicas de 8-16 GB sin necesidad de offload.
- Personalizacion de estilos musicales: el control por prompt + letras permite crear versiones de una misma letra en estilos distintos (synthwave, acustico, orquestal) cambiando solo el prompt.
- Fine-tuning ligero y adaptacion: al estar en formato diffusers y 4 bits, se puede cargar en pipelines para adaptaciones con LoRA o experimentos de cuantizacion adicional.

## Benchmarks y rendimiento

Datos publicados por el autor (AMD RX 9060 XT 16 GB, ROCm 7.2, 3 pistas de 30 s a 48 kHz, 8 pasos turbo):

| Metrica | BF16 (offload CPU) | PRIME-Quant (sin offload) |
|---|---|---|
| Pesos en disco | ~10.75 GB (11.11 GB con VAE) | 3.03 GB |
| Cobertura de capas lineales cuantizadas | 0 / 643 | 643 / 643 (100%) |
| Huella residente en GPU | requiere offload en 16 GB | 3,305.7 MB (3.31 GB) |
| VRAM pico PyTorch (30 s a 48 kHz) | 8,322.3 MB | 7,161.5 MB |
| Tiempo en caliente por cancion de 30 s | 24.77 s (454.9 s en frio) | 19.04 s (1.30x mas rapido) |
| Tiempo de los 8 pasos del DiT | no disponible | 1.56 s (2.2x mas rapido) |
| Paridad de audio (media de 3 pistas) | referencia | Mel SSIM 0.9331, Mel PSNR 20.97 dB, STFT Cosine 0.8775, Pitch Chroma 0.8682 |

Paridad por pista:

| Pista (30 s, 48 kHz estereo) | Mel PSNR | Mel SSIM | STFT Mag Cos | Pitch Chroma Cos | Loudness RMS Δ |
|---|---|---|---|---|---|
| `01_synthwave_rock_vocal` | 24.59 dB | 0.9765 | 0.8985 | 0.9157 | -0.15 dB |
| `02_acoustic_ballad_vocal` | 19.29 dB | 0.9031 | 0.8732 | 0.8243 | -0.08 dB |
| `03_orchestral_cinematic` | 19.04 dB | 0.9196 | 0.8609 | 0.8646 | +0.65 dB |

No se han publicado resultados de benchmarks comparativos con otros modelos de generacion musical en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3.31 GB residentes en GPU para toda la pila cuantizada (pesos) y 7.16 GB de VRAM pico por generacion de 30 s a 48 kHz segun el benchmark del autor.
- GPUs recomendadas: AMD RX 9060 XT 16 GB (validada con ROCm 7.2); en general GPUs de 8-16 GB con soporte ROCm o CUDA.
- Cabe en GPU de consumo: si, segun el autor en el rango de 8-16 GB (en 16 GB sin offload; el BF16 original necesita offload a CPU por el espacio de trabajo MIOpen de `AutoencoderOobleck`).
- Opciones de despliegue: script standalone `run_acestep_prime.py` con `prime_infer_runtime.py`, libreria `diffusers` (pipeline text-to-audio) y PyTorch sobre ROCm o CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de audio).
- Latencia: 19.04 s por cancion de 30 s en caliente (454.9 s en frio) y 1.56 s para los 8 pasos del DiT en la RX 9060 XT 16 GB; carga en 3.33 s.
- Throughput: no disponible (no se reporta generaciones por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 XL Turbo PRIME-Quant (este) | 4.17B DiT + 0.6B Qwen3 (cuantizado) | 30 s (benchmark), 48 kHz estereo | DiT 8 pasos en 1.56 s; pila 3.31 GB en GPU | Apache 2.0 (cuantizacion), MIT (base) | Hugging Face |
| ACE-Step 1.5 XL Turbo (BF16, base) | 4.17B DiT + 0.6B Qwen3 | 30 s, 48 kHz estereo | 24.77 s por cancion en caliente; ~11.11 GB | MIT | Hugging Face (`ACE-Step/acestep-v15-xl-turbo-diffusers`) |
| Otros modelos text-to-audio similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdidas medibles frente al BF16: Mel PSNR medio 20.97 dB y STFT Cosine 0.8775, con peor fidelidad en la balada acustica (19.29 dB) y la pieza orquestal (19.04 dB) que en el synthwave (24.59 dB).
- Los benchmarks provienen de un unico hardware (AMD RX 9060 XT 16 GB, ROCm 7.2) y tres pistas; no hay datos de reproducibilidad en otras GPUs ni en NVIDIA CUDA en la informacion disponible.
- No se dispone de evaluacion subjetiva (MOS, preferencias humanas) ni de metricas de inteligibilidad vocal o adherencia a la letra.
- No hay informacion sobre sesgos del modelo base, idiomas de las letras ni riesgo de alucinacion lirica.
- La duracion maxima generada no se especifica; el benchmark usa 30 s.
- El modelo base usa licencia MIT y la cuantizacion Apache 2.0, ambos permisivos para uso comercial; debe respetarse la atribucion del autor (NOTICE) y las condiciones de la licencia del modelo base.
- Requiere marcar `TORCH_ROCM_AOTRITON_ENABLE_EXPERIMENTAL=1` en el ejemplo ROCm del autor; en CUDA no se documenta configuracion equivalente.
- El modelo es solo de generacion de audio; no ofrece capacidades de texto, codigo, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/ACE-Step-1.5-XL-Turbo-PRIME-Quant
- Modelo base: https://huggingface.co/ACE-Step/acestep-v15-xl-turbo-diffusers
- Repositorio PRIME-Quant: https://github.com/batteryphil/PRIME-Quant
