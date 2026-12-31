# Blakus/Track_Aligner_Opt_Models

## Resumen

Track Aligner Opt Models es un repositorio de modelos ONNX de audio publicados por el usuario Blakus el 28 de diciembre de 2026. No se trata de un modelo entrenado por el autor, sino de una colección de conversiones a ONNX en precisión de 16 bits de cinco familias de redes de audio ya existentes: separación de voz e instrumental, separación de stems, separación de batería, transcripción automática de música (audio a MIDI) y transcripción de mezclas completas. El repositorio suma 2,2 GB y está pensado como backend de Track Aligner, un plugin VST3 gratuito y aplicación independiente que alinea grabaciones a una rejilla o a otra toma, descargando cada red solo cuando una función la necesita.

Las redes proceden de cuatro proyectos previos: Mel-Band RoFormer Deux (becruily) para voz e instrumental, BS-RoFormer SW de seis stems (jarredou/Blakus) para bajo, batería, otros, guitarra y piano, MDX23C DrumSep de cinco stems (aufr33 y jarredou) para desglosar una grabación de batería, Instrument-agnostic AMT de tsumugi (anime-song) para transcripción por instrumento y Dettato (KobiMusic) para notas de una mezcla sin separar. La relevancia práctica está en que ofrecen inferencia local sobre ONNX Runtime con DirectML, con tiempos de 0,57 s por ventana de 13,4 s en una RTX 3090, y en que documentan la diferencia numérica frente al código PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes heterogeneas convertidas a ONNX (RoFormer de separacion de fuentes, MDX23C DrumSep y modelos de transcripcion tipo AMT/Dettato); no disponible el detalle por fichero |
| Parametros totales | No disponible (el autor no publica recuento de parametros; el repo pesa 2,2 GB en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; se procesa por ventanas de audio: 13,4 s (stems), 13 s (vocals), 3 s (drumkit), 8 s (notes) |
| Tipos de cuantizacion | Conversion a ONNX en 16 bits (precisión de 16 bits); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelos de audio, no de texto; no hay lista de idiomas) |
| Licencia | Mixta, sin licencia unica: vocals.onnx CC BY-NC 4.0; stems.onnx MIT; notes*.onnx MIT; mix*.onnx Apache-2.0; drumkit.onnx sin licencia publicada |
| Formato de pesos | ONNX (ejecucion con ONNX Runtime y DirectML) |

Ficheros incluidos en el repositorio:

| Fichero | Tamano | Funcion | Ejecucion en Track Aligner |
|---|---|---|---|
| `vocals.onnx` | 445 MB | Voz e instrumental | GPU dedicada |
| `stems.onnx` | 309 MB | Bajo, bateria, otros, guitarra y piano | GPU dedicada |
| `drumkit.onnx` | 219 MB | Kick, snare, toms, hi-hat y platillos | GPU dedicada |
| `notes.onnx` y `notes_edges.onnx` | 30 MB | Audio a notas para instrumentos y acordes | GPU o CPU |
| `notes_voice.onnx` y `notes_voice_edges.onnx` | 30 MB | Audio a notas para voces | GPU o CPU |
| `notes_bass`, `notes_drums`, `notes_guitar`, `notes_other` (con `_edges`) | 119 MB | Audio a notas por tipo de instrumento | GPU o CPU |
| `mix.onnx` | 31 MB | Notas de una mezcla completa sin separar | GPU dedicada |
| `mix_repair.onnx`, `mix_group.onnx`, `mix_track.onnx`, `mix_drums.onnx` | 32 MB | Reparar, agrupar y unir las notas de `mix.onnx`, y leer la bateria | CPU |

## Arquitectura y entrenamiento

El autor declara explicitamente que estas redes no fueron entrenadas ni ajustadas por el: solo se convirtieron a ONNX y se almacenaron en 16 bits. Cada fichero conserva la arquitectura y los pesos del modelo original, por lo que la arquitectura concreta depende de la fuente: BS-RoFormer y Mel-Band RoFormer para separacion de fuentes, MDX23C DrumSep para bateria, e Instrument-agnostic AMT de tsumugi (cuya decodificacion de notas se basa, segun sus autores, en Transkun) junto con Dettato para transcripcion audio a MIDI.

No se dispone de datos sobre corpus de entrenamiento, numero de tokens o clips, composicion del dataset ni sobre procesos de RLHF o DPO; al tratarse de modelos de audio, esa informacion deberia consultarse en las tarjetas de los modelos originales. La innovacion tecnica del repositorio es de despliegue: conversion a ONNX ejecutable con ONNX Runtime y DirectML sobre NVIDIA e Intel, normalizacion de capas reescrita como operaciones simples en los ficheros `mix*` para que DirectML la acepte, y un esquema en el que el plugin descarga solo la red necesaria para cada funcion. `stems.onnx` omite la voz de la red original de seis stems porque el plugin la obtiene de `vocals.onnx`.

## Capacidades

- Separacion de voz e instrumental a partir de audio musical (`vocals.onnx`).
- Separacion de stems en bajo, bateria, otros, guitarra y piano (`stems.onnx`).
- Desglose de una grabacion de bateria en kick, snare, toms, hi-hat y platillos (`drumkit.onnx`).
- Transcripcion audio a notas de instrumentos y acordes (`notes.onnx`).
- Transcripcion audio a notas de voz (`notes_voice.onnx`).
- Transcripcion audio a notas por instrumento concreto: bajo, bateria, guitarra y otros.
- Extraccion de notas de una mezcla completa sin separarla previamente (`mix.onnx`).
- Postprocesado de notas: reparacion, agrupacion, union y lectura de bateria sobre las notas de una mezcla (`mix_repair.onnx`, `mix_group.onnx`, `mix_track.onnx`, `mix_drums.onnx`).
- Ejecucion local en GPU via ONNX Runtime con DirectML (NVIDIA e Intel; AMD no probado) y en CPU para los ficheros ligeros.
- Integracion como plugin VST3 y aplicacion independiente mediante Track Aligner, con descarga y verificacion de ficheros gestionadas por el plugin.
- Soporte de carpeta local sin conexion mediante la opcion Downloads > Change folder.
- Sin capacidades de tool calling, agentes, texto generativo ni vision: es una coleccion de redes de audio.

## Casos de uso

- Alineacion de grabaciones multipista: Track Aligner usa los stems para ajustar una toma a una rejilla o a otra toma; la separacion de bajo, bateria y otros permite alinear cada capa por separado con precision por instrumento.
- Extraccion de vocal para remezcla o karaoke no comercial: `vocals.onnx` separa voz e instrumental; la licencia CC BY-NC 4.0 lo limita a uso no comercial.
- Desglose de baterias para produccion y analisis: `drumkit.onnx` separa kick, snare, toms, hi-hat y platillos, y funciona tambien en CPU a 1,1 s por ventana de 3 s, lo que lo hace practico en portatiles sin GPU.
- Transcripcion a MIDI de interpretaciones por instrumento: `notes*.onnx` convierte audio en notas y eventos de borde, adecuado para llevar una linea de bajo, guitarra o voz a una DAW; los ficheros de 30 MB corren en GPU o CPU (0,8 s por ventana de 8 s en CPU).
- Transcripcion rapida de una mezcla completa: `mix.onnx` extrae notas sin separar previamente, y los cuatro ficheros auxiliares (32 MB, en CPU) reparan, agrupan y unen las notas y extraen la parte de bateria.
- Edicion asistida en una DAW: el plugin VST3 permite alinear, separar y transcribir dentro del flujo de trabajo de edicion, con inferencia local que evita subir material a servicios en la nube.
- Procesado por lotes sin conexion: descarga manual de los ficheros en una carpeta y ejecucion con ONNX Runtime directo, util en entornos aislados; los tiempos de CPU en mezclas completas son elevados (26 a 30 s por ventana de 13,4 s).

## Benchmarks y rendimiento

El autor publica la diferencia numerica frente al codigo PyTorch original (no una evaluacion de calidad de la separacion) y tiempos de inferencia.

| Fichero | Diferencia frente al codigo PyTorch original |
|---|---|
| `vocals.onnx`, voz | -56 dB |
| `vocals.onnx`, instrumental | -60 dB |
| `stems.onnx`, bajo | -56 a -57 dB |
| `stems.onnx`, bateria | -54 a -55 dB |
| `stems.onnx`, otros | -48 a -51 dB |
| `stems.onnx`, guitarra y piano | -38 a -48 dB |
| `drumkit.onnx` | -53 a -73 dB |

Las mediciones de `vocals.onnx` y `stems.onnx` se hicieron sobre cortes de 20 segundos de una cancion completa con voz (uno para la voz y dos para los stems). La mayor diferencia en guitarra y piano aparece en los tramos donde esas fuentes son mas silenciosas. Con `mix*.onnx` y la decodificacion de Track Aligner, el 99 % de las notas coincide con el programa original (F1) en dos cortes de 20 segundos.

Tiempos por ventana de audio:

| Fichero | Ventana | RTX 3090 | CPU | Intel UHD 770 |
|---|---|---|---|---|
| `stems.onnx` | 13,4 s | 0,57 s | 26 a 30 s | 75 s |
| `vocals.onnx` | 13 s | 0,69 s | no medido | no medido |
| `drumkit.onnx` | 3 s | 0,05 s | 1,1 s | no medido |
| `notes.onnx` | 8 s | 0,07 s | 0,8 s | no medido |

Track Aligner tarda 40 s en extraer la voz de una cancion de 5 min 38 s en una RTX 3090. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no son aplicables a modelos de audio.

## Requisitos de hardware

- VRAM: las redes de separacion para mezclas completas usan aproximadamente 5,4 GB de memoria de graficos.
- GPU recomendadas: el plugin exige una GPU dedicada con al menos 4 GB para las funciones de separacion e bloquea esas funciones y sus descargas si no la detecta; probado con DirectML en NVIDIA (mediciones en RTX 3090) e Intel; AMD no ha sido probado.
- CPU: `drumkit.onnx` es practico en CPU (1,1 s por ventana de 3 s); los ficheros de notas corren en CPU (0,8 s por ventana de 8 s); los modelos de mezclas completas son muy lentos en CPU (26 a 30 s por ventana de 13,4 s).
- iGPU: Intel UHD 770 tarda 75 s por ventana de 13,4 s con `stems.onnx`, inviable para lotes grandes.
- Opciones de despliegue: ONNX Runtime con DirectML a traves del plugin VST3 o aplicacion Track Aligner; los ficheros ONNX pueden ejecutarse por separado con ONNX Runtime. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: segun la tabla de tiempos anterior; la extraccion de voz de una cancion de 5 min 38 s tarda 40 s en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Track Aligner Opt Models | Conversion ONNX 16 bits de redes de audio | ONNX | Separacion de stems, voz, bateria y transcripcion a notas | Mixta por fichero | Repo de 2,2 GB; descarga gestionada por Track Aligner |
| `Blakus/bs_roformer_sw_6stem` (modelo base) | BS-RoFormer SW de seis stems | PyTorch (original) | Separacion en seis stems, incluida voz | MIT | Hugging Face |
| `becruily/mel-band-roformer-deux` (modelo base) | Mel-Band RoFormer | PyTorch (original) | Separacion de voz e instrumental | CC BY-NC 4.0 | Hugging Face |
| `anime-song/instrument_agnostic_amt` (modelo base) | AMT (tsumugi) | Original de tsumugi | Transcripcion audio a notas independiente del instrumento | MIT | Hugging Face y GitHub |

Frente a los originales, la ventaja de esta coleccion es la ejecucion en ONNX Runtime y DirectML con pesos en 16 bits y un tamano menor, ademas de la integracion en un plugin; la desventaja es que hereda las licencias de cada fuente y que `drumkit.onnx` carece de licencia publicada. No hay modelos comparables adicionales documentados en la informacion disponible.

## Limitaciones y advertencias

- Licencia mixta sin licencia unica para el repositorio: cada fichero conserva la de su origen.
- `vocals.onnx` es solo para uso no comercial (CC BY-NC 4.0); para uso comercial hay que contactar con su autor en la pagina original.
- `drumkit.onnx` no tiene licencia conocida; su presencia en el repositorio no otorga ningun derecho sobre el, y el autor ofrece eliminarlo o cambiarlo si los autores lo solicitan.
- `mix_group.onnx` y `mix_drums.onnx`: sus autores indican que parte de los datos de entrenamiento tiene terminos no comerciales.
- AMD no ha sido probado; el soporte DirectML se ha verificado en NVIDIA e Intel.
- Las funciones de separacion exigen una GPU dedicada con al menos 4 GB; sin ella el plugin las bloquea.
- Los modelos de mezclas completas son muy lentos en CPU (26 a 30 s por ventana de 13,4 s en `stems.onnx`).
- La maxima diferencia frente al codigo PyTorch original se da en guitarra y piano (-38 a -48 dB) en los tramos mas silenciosos.
- Las mediciones publicadas son de diferencia numerica frente al original, no de calidad de la separacion; solo hay validacion F1 (99 %) sobre dos cortes de 20 segundos para `mix*.onnx`.
- No hay datos de sesgos, cobertura de idiomas ni riesgos de alucinacion; al ser modelos de audio, aplican los sesgos de los datos musicales de los modelos originales, no documentados aqui.
- El README original se corta en la seccion de limites conocidos ("In 16-bit a..."), por lo que puede haber advertencias adicionales no recogidas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Blakus/Track_Aligner_Opt_Models
- Track Aligner (plugin VST3 y aplicacion): https://github.com/Mixomo/Track-Aligner
- Modelo base BS-RoFormer SW: https://huggingface.co/Blakus/bs_roformer_sw_6stem
- Modelo base Mel-Band RoFormer Deux: https://huggingface.co/becruily/mel-band-roformer-deux
- Modelo base Instrument-agnostic AMT: https://huggingface.co/anime-song/instrument_agnostic_amt
- Repositorio tsumugi: https://github.com/anime-song/tsumugi
- Dettato: https://github.com/kobimusic/dettato
- Music-Source-Separation-Training: https://github.com/ZFTurbo/Music-Source-Separation-Training
- BS-RoFormer (lucidrains): https://github.com/lucidrains/BS-RoFormer
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
