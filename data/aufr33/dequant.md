# aufr33/DeQuant

## Resumen

DeQuant es un modelo de restauracion de audio especializado en eliminar el ruido de cuantizacion y las artefactos propios del audio de videojuegos retro, desarrollado por aufr33 (autor de UVR Online). Se trata de un finetune del denoiser Mel-Band RoFormer del mismo autor, orientado a audio estereo a 44,1 kHz y a la limpieza de fuentes con baja profundidad de bits (PCM de 4 a 8 bits, DPCM de NES, muestras de 8 bits de Sega Genesis/Mega Drive) y de artefactos de imaging y aliasing provocados por frecuencias de muestreo bajas.

El modelo resuelve un problema muy concreto: el ruido de cuantizacion (incluido el dither estacionario) y los artefactos de reproduccion de hardware antiguo, preservando a la vez la intencion sonora original, como el canal de ruido de NES, la sintesis FM y los efectos de baja frecuencia (truenos, explosiones, motores). Es relevante ahora porque la preservacion y remasterizacion de bandas sonoras de videojuegos retro es una tarea con demanda creciente y pocas herramientas especificas de codigo abierto.

El modelo se distribuye como checkpoint float16 con licencia MIT y se ejecuta mediante el framework Music-Source-Separation-Training (MSST). El repositorio ocupa 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (audio estereo a 44,1 kHz) |
| Tipos de cuantizacion | float16 (state dict) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | .ckpt (float16 state dict) + config YAML |

## Arquitectura y entrenamiento

DeQuant emplea la arquitectura Mel-Band RoFormer, un transformer con atencion por bandas Mel orientado a separacion de fuentes musicales, implementada en el codigo de BS-RoFormer de lucidrains y ejecutada dentro del framework MSST de ZFTurbo. El modelo procesa audio estereo a 44,1 kHz y devuelve una version limpia del audio, con la opcion de exportar tambien la senal de ruido eliminada.

El entrenamiento parte de un finetune sobre el denoiser Mel-Band RoFormer del autor (`denoise_mel_band_roformer_aufr33_sdr_27.9959`). Los pares de entrenamiento se sintetizaron de forma dinamica: musica, voces y audio renderizado de Sega Genesis y NES se pasaron por codecs emulados, distintos niveles de bits, frecuencias de muestreo y remuestreadores. El material fuente incluye canciones y efectos de sonido aleatorios; no se distribuye audio de entrenamiento en el repositorio. No se documenta el numero de tokens ni el uso de RLHF/DPO, al tratarse de un modelo de audio supervisado.

## Capacidades

- Eliminacion de ruido de cuantizacion de PCM de 8 bits y menos, incluido dither estacionario.
- Reduccion del ruido de muestras DPCM de NES y de muestras de 8 bits de Sega Genesis/Mega Drive.
- Eliminacion de imaging y aliasing causados por frecuencias de muestreo bajas y reproduccion rudimentaria.
- Preservacion del canal de ruido de NES, la sintesis FM y efectos de baja frecuencia (truenos, explosiones, motores).
- Procesado de audio estereo a 44,1 kHz con salida float16 checkpoint.
- Exportacion opcional de la senal de ruido eliminada (`--extract_instrumental`).
- Escritura de FLAC de 24 bits mediante `--flac_file --pcm_type PCM_24`.
- Ejecucion en CPU (lenta) con `--force_cpu`.

## Casos de uso

- Remasterizacion de bandas sonoras de videojuegos retro: limpiar pistas de NES o Genesis antes de publicarlas en plataformas modernas elimina el ruido de cuantizacion y mantiene el caracter de sintesis FM y el canal de ruido.
- Restauracion de efectos de sonido para mods o recreativas: muestras DPCM de NES y sonidos con bajo bit depth pueden limpiarse manteniendo los transitorios de baja frecuencia.
- Produccion musical con estetica chiptune: el modelo permite reducir el ruido de cuantizacion no deseado sin eliminar la identidad del sonido original.
- Archivo y preservacion digital: instituciones que digitalizan material de hardware antiguo pueden obtener copias con menos artefactos de reproduccion.
- Preprocesado para separacion de fuentes: al limpiar la señal de entrada antes de aplicar modelos de source separation, se reduce la propagacion de artefactos de cuantizacion.
- Generacion de pistas de ruido residuales: la opcion `--extract_instrumental` permite extraer el ruido eliminado, util para investigacion o para aplicar la inversion en efectos creativos.
- Pipeline de masterizacion para musicas de juego indies con estetica retro: limpieza controlada de samples generados con emuladores de codificacion.

## Benchmarks y rendimiento

El autor publica niveles de ruido relativo frente a la senal limpia en ejemplos sinteticos de validacion (menor es mejor):

| Material | Entrada | DeQuant |
|---|---|---|
| Genesis: musica FM con muestras de 8 bits | -18,2 dB | -24,0 dB |
| Genesis: solo muestras de 8 bits | -16,3 dB | -25,2 dB |
| NES: muestras PCM de 7 bits | -20,8 dB | -30,6 dB |
| NES: muestras DPCM | -14,2 dB | -19,0 dB |
| Musica PCM de bajo bit (4-8 bits) | -20,0 dB | -23,8 dB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint float16 y el repo de 0,5 GB sugieren requisitos moderados, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no confirmado; el autor indica que se puede ejecutar en CPU con `--force_cpu` (lento), lo que sugiere que puede funcionar sin GPU.
- Opciones de despliegue: Music-Source-Separation-Training (MSST) mediante `inference.py` con `--model_type mel_band_roformer`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de audio de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeQuant (aufr33) | Mel-Band RoFormer | Ruido de cuantizacion y artefactos de hardware retro | MIT | Hugging Face |
| Denoise-Mel-Band-RoFormer (aufr33) | Mel-Band RoFormer | Denoiser generalista base | no disponible | Hugging Face |
| Modelos de denoising/restauracion de audio en MSST | Varía (Demucs, RoFormer) | Denoising musical general | Varía | GitHub / Hugging Face |

No se dispone de comparativas oficiales con cifras de rendimiento entre DeQuant y alternativas concretas; la comparacion se limita a la relacion de finetune documentada con el denoiser base del mismo autor.

## Limitaciones y advertencias

- No restaura frecuencias altas: si el audio original se almaceno a baja frecuencia de muestreo, el modelo elimina el contenido por encima de su ancho de banda real, por lo que el resultado puede sonar mas apagado que la entrada.
- El ruido de codificacion ADPCM puro (IMA, MS, XA) solo se reduce ligeramente, normalmente en torno a 1 dB o menos.
- Las sibilantes en habla DPCM de NES pueden resultar mas fuertes que en la entrada.
- No es un denoiser de proposito general: no se entreno con ruido de cinta, zumbido (hum) ni ruido ambiente.
- Riesgo de artefactos o sobreprocesado en material que no se corresponda con los codecs y niveles de bits del entrenamiento.
- Licencia MIT: permite uso comercial y modificacion, pero el autor pide acreditarle cuando se use el modelo.
- No se documentan idiomas ni sesgos aplicables por tratarse de un modelo de audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aufr33/DeQuant
- Modelo base (denoiser): https://huggingface.co/aufr33/Denoise-Mel-Band-RoFormer
- UVR Online: https://uvronline.app
- Music-Source-Separation-Training (MSST): https://github.com/ZFTurbo/Music-Source-Separation-Training
- BS-RoFormer (arquitectura): https://github.com/lucidrains/BS-RoFormer
