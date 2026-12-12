# audio-cpp/ACE-Music-V1-Flash-GGUF

## Resumen
ACE Music V1 Flash es un modelo de generación de música y canciones a partir de texto (text-to-audio) desarrollado por ACE Music, distribuido aqui en formato GGUF por el usuario audio-cpp para su uso con la libreria audio.cpp. El modelo resuelve el problema de generar audio musical completo (no solo voz o efectos) a partir de una descripcion textual y, opcionalmente, una letra, produciendo audio estereo a 48 kHz con capacidad de generacion offline y en streaming. Esta ficha documenta especificamente la version cuantizada en GGUF, no el modelo original.

El paquete es autocontenido: cada archivo GGUF incluye el modelo de lenguaje, el estado de bucle (loop state), los codificadores de texto, el transformer de difusion, el decodificador de forma de onda, los tokenizadores y el clasificador de idioma de la letra. Esto elimina la necesidad de un proceso de inferencia en Python o de descargar una VAE por separado. El drafter especulativo opcional del modelo original no esta incluido.

La relevancia actual radica en que permite ejecutar un modelo de generacion musical de forma nativa en C++ sobre GPU de consumo, con metricas de rendimiento competitivas frente a la implementacion oficial en C++ del autor original. El repositorio ocupa 44 GB e incluye tres cuantizaciones (F16, Q8_0 y Q4_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline text-to-audio con LM, transformer de difusion y decodificador de forma de onda) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_0 |
| Idiomas soportados | no disponible (incluye clasificador de idioma de la letra) |
| Licencia | ace-music-v1-flash-community (license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un pipeline de generacion musical compuesto por varios modulos empaquetados conjuntamente: un modelo de lenguaje, un estado de bucle, codificadores de texto, un transformer de difusion, un decodificador de forma de onda (waveform decoder), tokenizadores y un clasificador de idioma de la letra. La generacion produce audio estereo a 48 kHz. El paquete GGUF integra todos estos componentes en un unico archivo, de modo que la inferencia no requiere Python ni una VAE externa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna exacta del transformer de difusion ni del modelo de lenguaje subyacente. El modelo original incluye un drafter especulativo opcional para decodificacion especulativa, pero este no se distribuye en el paquete GGUF de audio.cpp.

## Capacidades
- Generacion de musica instrumental a partir de una descripcion textual (caption).
- Generacion de canciones con letra: acepta letras suministradas por el usuario y las canta en orden, con secciones de verso, estribillo y puente.
- Salida de audio estereo a 48 kHz.
- Generacion offline (archivo WAV completo) y generacion en streaming (paquetes de audio durante la generacion).
- Control de duracion mediante el parametro `duration_sec` (se han demostrado generaciones de 30 y 90 segundos).
- Control de semilla (`seed`) para reproducibilidad.
- Clasificacion del idioma de la letra mediante un modulo incluido en el paquete.
- Colocacion independiente de modulos por backend (CPU/GPU) y troceado del decodificador (`decoder_tile_frames`).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso
- Prototipado musical rapido: un compositor describe un estilo, instrumentacion y tempo en texto y obtiene una maqueta instrumental de 30 segundos para evaluar ideas antes de producir.
- Generacion de canciones con letra propia: el usuario aporta la letra y el modelo la interpreta en orden con las secciones indicadas, util para demos vocales o bocetos de canciones.
- Bandas sonoras para contenido audiovisual: generacion de piezas instrumentales (por ejemplo, trio de piano jazz) para videos, podcasts o juegos, con control de duracion y semilla para regenerar variantes coherentes.
- Generacion en streaming para aplicaciones interactivas: el modo streaming entrega paquetes de audio durante la generacion, adecuado para interfaces que empiezan a reproducir antes de completar la pieza.
- Despliegue nativo en C++ sin Python: al ser paquetes GGUF autocontenidos con la libreria audio.cpp, se integran en aplicaciones C++ existentes sin un proceso de inferencia Python ni descargas separadas de VAE.
- Ejecucion en GPU de consumo: con Q4_0 y el modo de ahorro de memoria (5.316 MiB de VRAM pico medidos en una RTX 5090), es viable en estaciones de trabajo con GPU de gama alta de consumo para generar maquetas localmente.
- Ajuste de recursos en produccion: la colocacion de codificadores de texto en CPU y el troceado del decodificador permiten reducir el uso de VRAM a costa de mas computo repetido de contexto.

## Benchmarks y rendimiento
Metricas de rendimiento medidas el 11 de diciembre de 2026 en una RTX 5090 con Linux, ocho hilos de CPU y una build Debug de audio.cpp:

| Implementacion | RTF | Velocidad en tiempo real | TTFA | VRAM pico |
|---|---:|---:|---:|---:|
| C++ oficial Q4_K_M | 0.3903 | 2,56x | 6,31 s | 13.642 MiB |
| audio.cpp Q4_0, cuDNN, memory saver off | 0,1562 | 6,40x | 3,77 s | 8.160 MiB |
| audio.cpp main Q4_0, cuDNN, memory saver on | 0,1875 | 5,33x | 4,36 s | 5.316 MiB |

El autor advierte que estas metricas proceden del port inicial y ya estan desactualizadas. No se han publicado resultados de benchmarks de calidad musical (tipo MMLU, HumanEval o GSM8K, no aplicables aqui) en la informacion disponible.

## Requisitos de hardware
- VRAM pico medida: 8.160 MiB con Q4_0 y cuDNN sin ahorro de memoria; 5.316 MiB con el modo de ahorro de memoria activado; 13.642 MiB para la implementacion C++ oficial con Q4_K_M.
- GPU de referencia de las mediciones: RTX 5090.
- Los tamanos de descarga son 6,77 GB (Q8_0, por defecto), 4,89 GB (Q4_0) y 10,30 GB (F16); no equivalen a los requisitos de RAM o VRAM.
- Cabe en GPU de consumo de gama alta: las cifras medidas en una RTX 5090 sugieren viabilidad en GPUs consumer con suficiente VRAM, especialmente con Q4_0 y ahorro de memoria.
- Opciones de despliegue: libreria audio.cpp (CLI `audiocpp_cli` y servidor con streaming); requiere compilar desde el codigo fuente, ya que el modelo no esta disponible en prebuilts publicados.
- Backends y ajustes: backend CUDA, cuDNN opcional (el decodificador GGML estandar no lo requiere), colocacion de codificadores de texto en CPU, troceado del decodificador con `decoder_tile_frames` (64 frames con solapamiento de 32).
- Throughput y latencia: RTF de 0,1562 (6,40x tiempo real) y TTFA de 3,77 s en la configuracion Q4_0 sin ahorro de memoria; RTF de 0,1875 y TTFA de 4,36 s con ahorro de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ACE Music V1 Flash (GGUF, audio.cpp) | no disponible | no disponible | GGUF (F16, Q8_0, Q4_0) | ace-music-v1-flash-community | Paquete autocontenido, RTF 0,1562 en Q4_0 |
| ACE Music V1 Flash (C++ oficial) | no disponible | no disponible | C++ oficial | ace-music-v1-flash-community | RTF 0,3903, VRAM pico 13.642 MiB |
| Otros modelos text-to-audio | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos de generacion musical con la que establecer una comparativa de parametros, contexto o calidad.

## Limitaciones y advertencias
- Las metricas de rendimiento publicadas corresponden al port inicial y el propio autor indica que estan desactualizadas.
- El modelo no esta disponible en prebuilts publicados: es necesario compilar audio.cpp desde el codigo fuente.
- El drafter especulativo opcional del modelo original no esta incluido en el paquete GGUF.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (aplicable a la fidelidad de la letra o el estilo descrito), ni sobre limitaciones de contexto o idioma mas alla del clasificador de idioma de la letra incluido.
- La licencia es `ace-music-v1-flash-community` (license: other); deben revisarse las condiciones en el enlace de licencia antes de un uso comercial.
- El repositorio ocupa 44 GB y conviene descargar solo el archivo de cuantizacion necesario.
- El modo de ahorro de memoria reduce la VRAM pero aumenta el coste computacional (RTF de 0,1875 frente a 0,1562) y ejecuta los codificadores de texto en CPU.
- El decodificador con tiles mas pequenos repite mas computo de contexto, lo que afecta al rendimiento.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Licencia del modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
- Sitio oficial de ACE Music: https://acemusic.ai
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Demo WAV Q8_0 (90 s): https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/light-beside-the-water-q8.wav
- Demo WAV F16 (90 s): https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/light-beside-the-water-f16.wav
- Demo WAV Q4_0 (30 s): https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/light-beside-the-water-q4_0-30s.wav
- Demo WAV trio de piano (30 s): https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/piano-trio-q8.wav
