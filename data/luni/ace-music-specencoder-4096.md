# Luni/ACE-Music-SpecEncoder-4096

## Resumen

ACE-Music-SpecEncoder-4096 es un codificador de audio (audio autoencoder) desarrollado por el usuario Luni como derivado local de ACE-Music-V1-Flash, el modelo de generación musical de TimeDomain, Inc. Su función es la inversión de audio estéreo a 48 kHz hacia un espacio latente de 128 dimensiones a 25 Hz, lo que permite codificar audio real en la representación latente que consume el decoder congelado de ACE-Music-V1-Flash. El repositorio incluye además dos checkpoints complementarios: un refinador espectral (`SpecRefiner-4096`) y un tokenizador semántico a 25 Hz.

El modelo resuelve un problema concreto de los pipelines de generación musical: la falta de un encoder público que convierta audio real al espacio latente del modelo generativo, algo necesario para tareas de audio-to-audio, inversión latente y edición. Con 84,15 millones de parámetros entrenados, el encoder emplea un front-end STFT de doble resolución y bloques transformer bidireccionales con RoPE, y alcanza una similitud coseno de 0,9886 en la reconstrucción roundtrip frente al decoder congelado.

Es relevante ahora porque habilita el uso offline y local de los pesos comunitarios de ACE Music v1 Flash en hardware propio, sin depender del servicio en la nube de acemusic.ai, e incluye nodos personalizados para ComfyUI y una CLI de descarga y verificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder espectral con front-end Gabor STFT de doble resolución (n_fft=4096 + n_fft=960, hop=480), activación SnakeBeta y 6 bloques transformer bidireccionales con RoPE y SDPA |
| Parámetros totales | 84.154.124 (SpecEncoder); 23.496.515 (SpecRefiner); 115.839.043 elementos en el tokenizador semántico (22,2 M entrenados + 93,6 M congelados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de audio; los demos incluyen voces en inglés y piezas instrumentales) |
| Licencia | ace-music-v1-flash-community-license (Other) |
| Formato de pesos | safetensors (`spec_encoder_4096.safetensors`, `spec_refiner_4096.safetensors`, `semantic_tokenizer_25hz.safetensors`) |

## Arquitectura y entrenamiento

El `SpecEncoder-4096` (`AceSpecEncoderV2`) procesa audio estéreo a 48 kHz mediante dos flujos STFT en paralelo: un flujo armónico con `n_fft=4096` y un flujo de transitorios con `n_fft=960` (ventana de 20 ms), ambos con `hop=480`. La salida pasa por activaciones periódicas `SnakeBeta` y por 6 bloques transformer bidireccionales con RoPE y atención SDPA (78,1 M de parámetros). Cuando se le pasa un `spec_decoder` a `encode()`, se activa un `DuplexResidualCorrector` opcional de 6,0 M de parámetros en bucle cerrado. En evaluación held-out frente al `SpecDecoder` congelado de ACE-Music-V1-Flash, la similitud coseno del latente es de 0,9886 (tanto en modo cerrado `z1` como en una pasada `z0`), con una similitud coseno roundtrip en mezclas reales de 0,9907–0,9935 y de 0,9830 tras recodificar en MP3.

El `SpecRefiner-4096` (`SpecRefinerUniversal4096`, checkpoint de 1000 pasos, opcional vía `--refiner`) deja intactos los bins STFT complejos 0..384 (por debajo de 4,5 kHz, con un SI-SDR roundtrip `stft -> istft` de ~72,55 dB). Por encima de 4,5 kHz aplica una máscara de ganancia Mid acotada en [0,03, 1,00] con cruce de coseno alzado entre 4,5 y 5,8 kHz y una rotación en cuadratura Mid-to-Side impar-equivariante (|psi| ≤ 0,58 rad, exactamente 0,0 en entradas mono). La cabeza de síntesis armónica de 20,4–24,0 kHz está inicializada a cero en este checkpoint y, por tanto, inactiva.

El `semantic_tokenizer_25hz` (`AceSemanticTokenizerV2`) combina 22,2 M de parámetros adaptadores entrenados (6 bloques DilatedConvNeXt1D, 4 bloques transformer con RoPE y cabezas de proyección) con 93,6 M de elementos congelados procedentes de ACE-Music-V1-Flash: `e_lm_music` extraído de `lm/model.safetensors`, pesos de transición Markov del drafter para scoring Viterbi-beam y un codebook factorizado de los embeddings de tokens musicales del DiT. Depende externamente de `OpenMuQ/MuQ-large-msd-iter` (características de 24 kHz a 25 Hz) y de `openai/whisper-large-v3` (características del encoder de 1280 dimensiones). En evaluación con 48 pistas no vistas y codebook de 32.768 entradas obtiene Top-1 de 13,79 %, Top-32 de 65,15 % y similitud coseno SimVQ 64-D de 0,6894, con una caída de Top-1 de 0,17 % tras Opus a 96 kbps.

## Capacidades

- Codificación de audio estéreo a 48 kHz hacia un latente de 128 dimensiones a 25 Hz compatible con el decoder de ACE-Music-V1-Flash.
- Inversión latente (latent inversion) para tareas de audio-to-audio y edición sobre audio real.
- Reconstrucción roundtrip de alta fidelidad frente al decoder congelado (similitud coseno 0,9886–0,9935).
- Refinado espectral opcional por encima de 4,5 kHz con máscara de ganancia Mid y rotación Mid-to-Side.
- Tokenización semántica estructural a 25 Hz con codebook de 32.768 entradas y scoring Viterbi-beam.
- Robustez frente a recompresión con pérdida (caída de Top-1 del 0,17 % con Opus a 96 kbps; coseno de 0,9830 con MP3).
- Integración con ComfyUI mediante nodos personalizados y CLI de descarga y diagnóstico (`download`, `doctor --strict-load`).
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades de agente; es un componente de audio.

## Casos de uso

- Edición musical audio-to-audio: codificar una pista real al latente de ACE-Music-V1-Flash con `SpecEncoder-4096` y aplicar transformaciones en el espacio latente antes de decodificar, aprovechando la similitud coseno de 0,9886 para preservar la estructura de la pieza original.
- Remezcla y reestilización local: invertir una mezcla estéreo a 48 kHz y regenerarla con el modelo base para cambiar instrumentación o género manteniendo la estructura rítmica y armónica.
- Limpieza espectral selectiva: usar `SpecRefiner-4096` para atenuar hasta -30 dB contenido por encima de 4,5 kHz sin tocar los bins por debajo de esa frecuencia, útil en masterización y restauración.
- Integración en pipelines de ComfyUI: los nodos personalizados permiten encadenar el encoder, el modelo base y el decoder en flujos de trabajo visuales para prototipado rápido de música.
- Tokenización estructural para búsqueda y alineamiento: el tokenizador semántico a 25 Hz con codebook de 32.768 entradas permite indexar segmentos musicales y comparar similitud estructural entre pistas.
- Pipeline de evaluación de modelos musicales: el script `eval_checkpoints` reproduce métricas SI-SDR y STFT multirresolución sobre un directorio de audio propio, útil para validar checkpoints antes de desplegarlos.
- Prototipado offline en hardware local: al ejecutarse sin conexión con pesos comunitarios, permite experimentar con generación musical sin depender del servicio en la nube.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Similitud coseno del latente (SpecEncoder, z1 cerrado) | 0,9886 |
| Similitud coseno del latente (SpecEncoder, z0 una pasada) | 0,9886 |
| Similitud coseno roundtrip en mezclas reales | 0,9907–0,9935 |
| Similitud coseno tras recodificar en MP3 | 0,9830 |
| SI-SDR roundtrip `stft -> istft` en bins < 4,5 kHz (SpecRefiner) | ~72,55 dB |
| Top-1 del tokenizador semántico (48 pistas no vistas) | 13,79 % |
| Top-32 del tokenizador semántico | 65,15 % |
| Similitud coseno SimVQ 64-D | 0,6894 |
| Caída de Top-1 tras Opus a 96 kbps | 0,17 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,7 GB, lo que sugiere que el encoder y el refinador caben holgadamente en GPU de consumo, pero el tokenizador semántico depende de MuQ-large y Whisper-large-v3, que añaden requisitos adicionales no cuantificados en la información disponible.
- GPU recomendadas: no disponible; el script de evaluación acepta `--device cuda`.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño del repo (0,7 GB) es plausible en tarjetas de consumo, pero sin datos de VRAM verificados.
- Opciones de despliegue: CLI propia (`python -m acemusic.studio.cli`), nodos personalizados de ComfyUI, y ejecución local offline. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (encoders de audio para inversión latente en pipelines de generación musical). El único modelo relacionado mencionado es el propio modelo base ACE-Music/ACE-Music-V1-Flash, del que este repositorio es un derivado.

## Limitaciones y advertencias

- Licencia `ace-music-v1-flash-community-license` (Other): es una licencia comunitaria con términos específicos; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- El repositorio es un derivado local no afiliado, patrocinado ni respaldado por TimeDomain, Inc.; no es el servicio en la nube de acemusic.ai.
- La cabeza de síntesis armónica de 20,4–24,0 kHz del refinador está inicializada a cero y permanece inactiva en este checkpoint, por lo que no aporta contenido en esa banda.
- El tokenizador semántico tiene un Top-1 de solo 13,79 % en evaluación held-out, lo que limita su precisión para tareas de recuperación exacta de tokens.
- Dependencias externas obligatorias (MuQ-large-msd-iter y whisper-large-v3) que no están incluidas en el repo y deben descargarse por separado.
- El refinador es un checkpoint de 1000 pasos y es opcional (`--refiner`); su calidad no está garantizada más allá de las métricas reportadas.
- Riesgo de artefactos en la reconstrucción roundtrip, especialmente tras recompresión con pérdida (coseno de 0,9830 en MP3).
- No hay información sobre sesgos, idiomas de las voces generadas ni limitaciones de contexto (no aplica al ser un modelo de audio).
- Los recuentos de parámetros del tokenizador semántico incluyen elementos congelados; no deben interpretarse como parámetros entrenados.

## Enlaces

- Hugging Face: https://huggingface.co/Luni/ACE-Music-SpecEncoder-4096
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio de código y CLI: https://github.com/LumiWasTaken/ACE-Music-V1-Flash
- Nodos personalizados de ComfyUI: https://github.com/LumiWasTaken/ComfyUI-ACE-Music-V1-Flash-Studio
- Demo interactiva (Space): https://huggingface.co/spaces/Luni/ACE-Music-Studio
- Dependencia MuQ: https://huggingface.co/OpenMuQ/MuQ-large-msd-iter
- Dependencia Whisper: https://huggingface.co/openai/whisper-large-v3
- Sitio del modelo base: https://acemusic.ai
