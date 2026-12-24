# emc348/difftlm

## Resumen

diffTLM Multilingual Vocal-Tract Autoencoders es un conjunto de autoencoders de voz a tracto vocal desarrollados por Eric Ming Chen, Jin Woo Lee y Vincent Sitzmann (repositorio `echen01/diffTLM`), presentados en el articulo "Reconstructing the Vocal Tract with Differentiable Acoustic Simulation" (NeurIPS 2026 Spotlight). No es un modelo de lenguaje generativo: es un codificador `Wav2VecVocalEncoder` entrenado de forma auto-supervisada sobre audio de 16 kHz que proyecta la senal de voz en una representacion del tracto vocal y la reconstruye mediante un simulador de linea de transmision en dominio frecuencial diferenciable.

El repositorio publica once checkpoints independientes, uno por idioma (ingles, aleman, neerlandes, frances, espanol, italiano, portugues, polaco, coreano, japones y chino), con un total de 4,3 GB. El checkpoint ingles se entrena sobre LibriTTS-R y el resto se afina desde el encoder ingles con el simulador actual (`L = 15.5 cm`) sobre MLS, KSS, JVS y AISHELL-3.

Su relevancia radica en que ofrece una tuberia de analisis y sintesis de voz interpretable desde el punto de vista articulatorio, implementada en JAX/Flax, con evaluacion de inteligibilidad reproducible mediante Whisper (`openai/whisper-large-v3-turbo`) y licencia MIT, lo que facilita su uso en investigacion de produccion de habla, fonetica computacional y reconstruccion acustica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de voz a tracto vocal (`Wav2VecVocalEncoder`) con simulador acustico de tracto vocal en dominio frecuencial (linea de transmision, `L = 15.5 cm`); implementado en JAX/Flax |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto; senal de entrada a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 11: en, de, nl, fr, es, it, pt, pl, ko, ja, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (`difftlm-<language>.safetensors`, un archivo por idioma) |

## Arquitectura y entrenamiento

diffTLM combina un encoder de voz de tipo Wav2Vec (`Wav2VecVocalEncoder`) con un decodificador basado en un simulador acustico diferenciable del tracto vocal. El simulador modela el tracto como una linea de transmision de longitud `L = 15.5 cm` y opera en el dominio de la frecuencia, de modo que el gradiente puede propagarse a traves de la simulacion fisica para entrenar el encoder de forma auto-supervisada: el objetivo es reconstruir la senal de voz a partir de la representacion articulatoria estimada.

Los datos de entrenamiento son audio de habla a 16 kHz. El checkpoint ingles usa LibriTTS-R; los diez checkpoints restantes se obtienen por ajuste fino del encoder ingles con el simulador `diffTLM` actual sobre Multilingual LibriSpeech (MLS) para aleman, neerlandes, frances, espanol, italiano, portugues y polaco, KSS para coreano, JVS para japones y AISHELL-3 para chino. No se documenta en la informacion disponible el numero de tokens o de horas de audio, ni el uso de RLHF o DPO (no aplica a un autoencoder de audio).

La innovacion tecnica principal es el uso de simulacion acustica diferenciable para obtener una representacion fisicamente interpretable del tracto vocal, junto con la evaluacion de inteligibilidad del audio reconstruido mediante ASR externo (Whisper large-v3-turbo con `num_beams=5` y tamano de lote 1).

## Capacidades

- Codificacion auto-supervisada de voz a una representacion del tracto vocal y reconstruccion de la senal de audio.
- Analisis y sintesis de habla a 16 kHz en once idiomas.
- Evaluacion integrada de inteligibilidad mediante Whisper (WER y CER) con intervalos de confianza al 95%.
- Ajuste fino adicional sobre directorios de audio propios a partir de cualquier checkpoint preentrenado.
- Inferencia y entrenamiento en JAX/Flax, con descarga automatica de pesos desde Hugging Face Hub.
- Soporte multilingue mediante checkpoints por idioma, no mediante un unico modelo multilingue compartido.
- No es un modelo de texto: no ofrece generacion de lenguaje, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso

- Investigacion en produccion de habla: estimar configuraciones del tracto vocal a partir de audio real y comparar la reconstruccion con la senal original para estudiar correlaciones articulatorias.
- Analisis fonetico computacional multilingue: usar los checkpoints por idioma para obtener representaciones articulatorias comparables entre las once lenguas soportadas.
- Reconstruccion y mejora de audio de voz: la tuberia de autoencoder permite codificar y resintetizar voz a 16 kHz, util en tareas de reduccion de ruido o resintesis controlada en laboratorio.
- Evaluacion objetiva de inteligibilidad: el script `difftlm.jax.eval_autoencoder` calcula WER y CER con Whisper sobre un directorio de audio y transcripciones, util como metrica reproducible en experimentos.
- Adaptacion a un dominio o lengua nuevos: el ajuste fino desde un checkpoint preentrenado (`--from-pretrained english`) permite reentrenar el autoencoder sobre corpus propios de menor tamano.
- Docencia y divulgacion en acustica del habla: el simulador de linea de transmision diferenciable sirve para ilustrar la relacion entre geometria del tracto y espectro de la voz.
- Linea base para modelos de voz interpretables: como referencia reproducible en JAX frente a codificadores neuronales opacos.

## Benchmarks y rendimiento

Inteligibilidad del audio reconstruido sobre 200 clips de test por idioma, medida con `openai/whisper-large-v3-turbo` (`num_beams=5`, lote 1, intervalos de confianza al 95%), comparada con el texto original (GT) y con la Tabla 3 del articulo:

| Idioma | GT WER (%) | Paper WER (%) | diffTLM WER (%) | GT CER (%) | Paper CER (%) | diffTLM CER (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ingles | 3,91 ± 0,84 | 5,30 ± 0,94 | 5,56 ± 1,05 | 2,05 ± 0,70 | 2,82 ± 0,75 | 2,83 ± 0,76 |
| Aleman | 5,53 ± 0,78 | 12,49 ± 1,54 | 12,19 ± 1,39 | 2,40 ± 0,47 | 7,89 ± 0,74 | 6,87 ± 0,73 |
| Neerlandes | 9,24 ± 0,87 | 17,19 ± 1,27 | 16,60 ± 1,38 | 2,59 ± 0,30 | 7,77 ± 0,65 | 6,86 ± 0,66 |
| Frances | 4,72 ± 0,79 | 12,91 ± 1,38 | 11,96 ± 1,23 | 2,27 ± 0,59 | 7,69 ± 0,85 | 6,84 ± 0,75 |
| Espanol | 3,35 ± 0,69 | 9,27 ± 1,25 | 8,13 ± 1,11 | 1,37 ± 0,44 | 4,43 ± 0,59 | 3,79 ± 0,62 |
| Italiano | 9,96 ± 1,18 | 22,01 ± 1,94 | 20,48 ± 2,07 | 2,28 ± 0,32 | 6,98 ± 0,70 | 6,28 ± 0,72 |
| Portugues | 6,23 ± 0,79 | 23,30 ± 9,33 | 17,94 ± 2,21 | 2,43 ± 0,44 | 12,68 ± 5,90 | 8,95 ± 1,49 |
| Polaco | 4,14 ± 0,63 | 12,88 ± 1,08 | 12,27 ± 1,05 | 0,98 ± 0,25 | 4,79 ± 0,42 | 4,30 ± 0,39 |
| Coreano | 8,00 ± 2,42 | 19,45 ± 3,49 | 18,14 ± 3,18 | 2,10 ± 0,79 | 6,05 ± 1,25 | 6,11 ± 1,23 |
| Chino | no disponible | no disponible | no disponible | 13,54 ± 3,63 | 30,11 ± 13,00 | 70,24 ± 50,15 |
| Japones | no disponible | no disponible | no disponible | 6,89 ± 1,19 | 11,88 ± 1,57 | 10,33 ± 1,51 |

Notas de la model card: en chino, con `num_beams=5`, Whisper entra en bucles de repeticion o alucinacion de 222-359 caracteres en 3 de 200 clips cortos de AISHELL-3 (`SSB00120107`, `SSB12390278`, `SSB18780343`); excluyendo esos 3 clips el CER es 27,10 ± 4,52% (197/200) y con decodificacion greedy (`--num-beams 1`, 0 bucles) es 29,71 ± 4,39% (200/200). El chino tambien es sensible a la calibracion de confianza de `swift-f0` (0.3.0 frente a 0.1.2). No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio completo ocupa 4,3 GB y contiene once checkpoints, por lo que cada checkpoint individual es de una fraccion de ese tamano.
- GPU recomendadas: no disponible. El modelo usa JAX/Flax, por lo que es compatible con aceleracion GPU NVIDIA y TPU bajo el backend de JAX.
- Encaje en GPU de consumo: no disponible; al ser un autoencoder de audio de un solo checkpoint, es previsible que quepa en GPU de consumo, pero no hay cifras publicadas.
- Opciones de despliegue: la tuberia oficial es el repositorio `echen01/diffTLM` con `uv run python -m difftlm.jax.infer_autoencoder` (descarga automatica desde Hugging Face Hub con `--language` o carga manual con `--checkpoint`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Para la evaluacion con Whisper large-v3-turbo se usa lote 1 y `num_beams=5`, lo que anade requisitos propios del modelo ASR evaluador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffTLM (este modelo) | no disponible | no aplica (audio 16 kHz) | WER reconstruido 5,56% (en) / 8,13% (es) con Whisper large-v3-turbo | MIT | Hugging Face (`emc348/difftlm`) y GitHub |
| openai/whisper-large-v3-turbo | no disponible | no aplica (ASR de 30 s por ventana) | Se usa como evaluador de referencia en esta model card | MIT | Hugging Face |
| Wav2Vec 2.0 (codificador base) | no disponible | no aplica | no disponible | MIT (segun familia) | Hugging Face |
| Codec/autoencoders de audio neuronales | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone en la informacion proporcionada de una comparativa numerica frente a modelos equivalentes de reconstruccion de tracto vocal; no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni ejecuta tool calling; cualquier expectativa en ese sentido es erronea.
- Los checkpoints son independientes por idioma. No hay un unico modelo multilingue compartido y el rendimiento cae fuera del idioma de entrenamiento.
- El simulador acustico asume una longitud de tracto fija de `L = 15.5 cm`, lo que puede introducir sesgo en voces cuyo tracto real se aleje de ese valor; no se documenta la variabilidad por hablante.
- En chino el WER no esta publicado y el CER es inestable (70,24 ± 50,15% con `num_beams=5` por bucles de Whisper; 29,71 ± 4,39% con decodificacion greedy), ademas de ser sensible a la version de `swift-f0`.
- Existe una brecha notable entre el texto original y el audio reconstruido en todos los idiomas (por ejemplo, WER 3,35% frente a 8,13% en espanol; 4,14% frente a 12,27% en polaco), lo que acota la fidelidad de la reconstruccion.
- La licencia MIT permite uso comercial, pero no se documentan garantias sobre el origen y consentimiento de los datos de audio empleados (LibriTTS-R, MLS, KSS, JVS, AISHELL-3).
- El repositorio tiene 0 descargas y 0 likes, creado el 2026-11-30 y actualizado el 2026-12-20: no hay evidencia comunitaria de robustez en produccion.
- No se publican cifras de parametros, cuantizacion ni requisitos de VRAM, lo que dificulta estimar costes de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/emc348/difftlm
- Repositorio de codigo: https://github.com/echen01/diffTLM
- Articulo: https://arxiv.org/abs/2609.36737
- Evaluador ASR usado: https://huggingface.co/openai/whisper-large-v3-turbo
