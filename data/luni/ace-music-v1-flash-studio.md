# Luni/ACE-Music-V1-Flash-Studio

## Resumen

ACE-Music-V1-Flash-Studio es un derivado local de código abierto de los pesos con licencia comunitaria de ACE Music v1 Flash (TimeDomain, Inc.), orientado a inversión latente de audio y tokenización estructural de referencia. El repositorio no contiene un modelo generativo de música en sí, sino tres checkpoints complementarios (`SpecEncoder-4096`, `SpecRefiner-4096` y `SemanticTokenizer-25Hz`) que permiten convertir audio estéreo a 48 kHz en latentes de 128 dimensiones a 25 Hz, refinar el espectro por encima de 4,5 kHz y producir tokens semánticos de referencia a 25 Hz.

La relevancia de este paquete radica en que habilita flujos de trabajo offline (edición, inversión latente, control estructural de generaciones y evaluación A/B) sobre el modelo base `ACE-Music/ACE-Music-V1-Flash`, algo que el servicio alojado en la nube no expone. El repositorio ocupa 0,7 GB, se distribuye en formato safetensors y se acompaña de una CLI (`download` / `doctor`) y nodos personalizados para ComfyUI.

Es importante señalar que el autor declara explícitamente que este derivado no está afiliado, patrocinado ni respaldado por TimeDomain, Inc., y que la licencia del modelo base (ACE Music v1 Flash Community License) condiciona su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de tres checkpoints: `AceSpecEncoderV2` (Gabor STFT dual + 6 bloques transformer bidireccionales con RoPE), `SpecRefinerUniversal4096` (máscara espectral de ganancia Mid/Side) y `AceSemanticTokenizerV2` (6x DilatedConvNeXt1D + 4 bloques transformer RoPE) |
| Parametros totales | `84.154.124` (SpecEncoder) + `23.496.515` (SpecRefiner) + `115.839.043` elementos en SemanticTokenizer (22,2M entrenados + 93,6M congelados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explícita; los pesos se publican en safetensors (el tokenizador cita BF16 en `e_lm_music`) |
| Idiomas soportados | No disponibles (modelo de audio, no de texto) |
| Licencia | `ace-music-v1-flash-community-license` (etiqueta `other`, con enlace a `LICENSE`) |
| Formato de pesos | safetensors (`spec_encoder_4096.safetensors`, `spec_refiner_4096.safetensors`, `semantic_tokenizer_25hz.safetensors`) con ficheros de configuración JSON asociados |

## Arquitectura y entrenamiento

El componente `SpecEncoder-4096` (`AceSpecEncoderV2`) emplea un front-end STFT de doble resolución: un flujo armónico con `n_fft=4096` y un flujo transitorio con `n_fft=960` (20 ms), ambos con `hop=480`, seguido de activaciones periódicas `SnakeBeta` y seis bloques transformer bidireccionales con RoPE sobre PyTorch SDPA (78,1M parámetros). Incluye un `DuplexResidualCorrector` opcional de 6,0M parámetros que se activa en bucle cerrado cuando se pasa `spec_decoder` a `encode()`.

El `SpecRefiner-4096` (`SpecRefinerUniversal4096`, checkpoint de 1.000 pasos, activación opcional mediante `--refiner`) deja intactos los bins complejos 0..384 (por debajo de 4,5 kHz) y aplica por encima de esa frecuencia una máscara de ganancia Mid acotada en [0,03, 1,00] (-30 dB de suelo, 0 dB de techo), con cruce de coseno alzado entre 4,5 y 5,8 kHz y rotación en cuadratura Mid-to-Side impar-equivariante (|psi| <= 0,58 rad, exactamente 0,0 en entradas mono). La cabeza de síntesis armónica de 20,4–24,0 kHz está inicializada a cero en este checkpoint y, por tanto, inactiva.

El `SemanticTokenizer-25Hz` (`AceSemanticTokenizerV2`) combina 22,2M parámetros entrenados (6x DilatedConvNeXt1D, 4 bloques transformer RoPE y cabezas de proyección) con 93,6M elementos congelados del modelo base: `e_lm_music` (matriz [32768, 2048] BF16 extraída de `model.embed_tokens.weight[248077:280845]`), `markov_w1`/`markov_w2` (24,5M elementos del drafter para puntuación de transiciones Viterbi-beam) y `c64_codebook`/`proj_64_to_2048` (2,1M elementos factorizados de los embeddings de tokens musicales del DiT). Requiere como dependencias externas `OpenMuQ/MuQ-large-msd-iter` (features de 24 kHz a 25 Hz) y `openai/whisper-large-v3` (features de encoder de 1280 dimensiones).

No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Inversión latente de audio estéreo a 48 kHz hacia representaciones de 128 dimensiones a 25 Hz (`128-D @ 25 Hz`).
- Filtrado espectral opcional de banda alta (por encima de 4,5 kHz) con cruce suave y control Mid/Side.
- Tokenización estructural de referencia a 25 Hz con codebook de 32.768 entradas.
- Puntuación de transiciones tipo Viterbi-beam para decodificación estructurada.
- Evaluación reproducible de métricas SI-SDR y STFT multi-resolución mediante `python -m acemusic.studio.eval_checkpoints`.
- Integración con ComfyUI mediante nodos personalizados y con una CLI (`download`, `doctor --strict-load`).
- Reproducción A/B sincronizada en un Space de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento, código, visión ni tool calling, al tratarse de un paquete de audio.

## Casos de uso

- Edición musical offline sobre generaciones de ACE Music v1 Flash: el `SpecEncoder-4096` invierte audio de 48 kHz a latentes de 128-D a 25 Hz, lo que permite manipular la representación latente sin depender del servicio alojado en la nube.
- Remasterización de banda alta: el `SpecRefiner-4096` actúa únicamente por encima de 4,5 kHz con una máscara acotada (-30 dB a 0 dB), útil para suavizar artefactos de compresión o reecodificación (se reporta una caída de Top-1 de solo 0,17% tras reencode a Opus 96 kbps en el tokenizador).
- Control estructural de generaciones: el `SemanticTokenizer-25Hz` produce tokens de referencia a 25 Hz con codebook de 32.768 entradas, adecuado para condicionar o comparar estructura musical entre pistas.
- Flujos en ComfyUI: los nodos personalizados permiten encadenar inversión, refinado y tokenización dentro de grafos de generación de audio sin salir del entorno.
- Investigación en representaciones latentes de audio: la combinación de encoder, refiner y tokenizador facilita experimentos de análisis espectral y comparación de codebooks.
- Evaluación de calidad de audio: el script `eval_checkpoints` calcula SI-SDR y métricas STFT multi-resolución sobre directorios de audio propios, útil en pipelines de control de calidad.
- Integración en pipelines de CI/CD de audio: la CLI `doctor --strict-load` verifica la carga estricta de checkpoints y la integridad de pesos copiados del modelo base (comprobación sha256 de `e_lm_music`).

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Latent cosine similarity (z1, closed-loop) | 0,9886 | Roundtrip frente a `SpecDecoder` congelado de ACE-Music-V1-Flash |
| Latent cosine similarity (z0, 1-pass) | 0,9886 | Roundtrip de una pasada |
| Real-mix roundtrip cosine | 0,9907–0,9935 | Mezclas reales |
| MP3 re-encode cosine | 0,9830 | Tras reencode MP3 |
| STFT -> ISTFT roundtrip SI-SDR (bins 0..384) | ~72,55 dB | Región < 4,5 kHz del refiner |
| Top-1 (48 pistas no vistas, codebook 32.768) | 13,79% | SemanticTokenizer |
| Top-32 (48 pistas no vistas) | 65,15% | SemanticTokenizer |
| SimVQ 64-D cosine | 0,6894 | SemanticTokenizer |
| Caída Top-1 tras Opus 96 kbps | 0,17% | Robustez a recompresión |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,7 GB en disco, por lo que la inferencia en FP16/BF16 debería caber holgadamente en GPUs de consumo, aunque el dato no está confirmado en la model card.
- GPU recomendadas: no especificadas; el script de evaluación acepta `--device cuda`.
- Cabe en GPU de consumo: previsiblemente sí por tamaño (0,7 GB de pesos), pero sin confirmación oficial.
- Opciones de despliegue: CLI propia (`python -m acemusic.studio.cli`), nodos personalizados para ComfyUI, y carga directa de safetensors con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo de audio).
- Latencia y throughput: no disponibles.
- Dependencias externas: `OpenMuQ/MuQ-large-msd-iter` y `openai/whisper-large-v3` para el tokenizador semántico.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia del ecosistema, el propio modelo base `ACE-Music/ACE-Music-V1-Flash` es el punto de comparación natural, pero no se ofrecen métricas comparativas con otras alternativas de inversión latente o tokenización musical.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Music-V1-Flash-Studio | ~108M entrenados + 93,6M congelados | No disponible | Cosine 0,9886 (roundtrip) | ace-music-v1-flash-community-license | Hugging Face (0,7 GB) |
| ACE-Music/ACE-Music-V1-Flash | No disponible | No disponible | Modelo base de referencia | ACE Music v1 Flash Community License | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia `ace-music-v1-flash-community-license` es de tipo comunitario y con restricciones; es imprescindible revisar el fichero `LICENSE` antes de cualquier uso comercial.
- El autor declara que este derivado no está afiliado, patrocinado ni respaldado por TimeDomain, Inc., y que no es el servicio alojado en `acemusic.ai`.
- La cabeza de síntesis armónica de 20,4–24,0 kHz del refiner está inicializada a cero y permanece inactiva en este checkpoint.
- El `SpecRefiner-4096` es un checkpoint de 1.000 pasos y su activación es opcional (`--refiner`).
- El tokenizador semántico depende de dos modelos externos (`MuQ-large-msd-iter` y `whisper-large-v3`), lo que añade requisitos de descarga y cómputo.
- El rendimiento Top-1 del tokenizador (13,79%) es bajo en términos absolutos; Top-32 (65,15%) es la métrica operativa más representativa.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no procesa texto.
- El número de descargas (74) y likes (0) indica un proyecto muy reciente y con poca validación comunitaria; conviene verificar la estabilidad de los checkpoints en producción.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM confirmados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Luni/ACE-Music-V1-Flash-Studio
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Código y CLI: https://github.com/LumiWasTaken/ACE-Music-V1-Flash
- Nodos personalizados para ComfyUI: https://github.com/LumiWasTaken/ComfyUI-ACE-Music-V1-Flash-Studio
- Demo interactiva A/B: https://huggingface.co/spaces/Luni/ACE-Music-Studio
- Dependencia de features: https://huggingface.co/OpenMuQ/MuQ-large-msd-iter
- Dependencia de features: https://huggingface.co/openai/whisper-large-v3
- Sitio del modelo base: https://acemusic.ai
