# GreenBitAI/Drama-3-8bit-paged

## Resumen

Drama-3-8bit-paged es una build comunitaria de GreenBitAI del modelo de texto a voz Drama 3 de Fish Audio, cuantizado a 8 bits y empaquetado para gbx-lm, el servidor compatible con la API de OpenAI que GreenBitAI mantiene para Apple silicon. No es un modelo nuevo: los pesos proceden de la conversión a MLX de mlx-community/fish-audio-drama-3-8bit, en la que GreenBitAI tambien ha cuantizado a 8 bits las capas que aquella conservaba en bfloat16, con el mismo formato.

El modelo resuelve sintesis de voz expresiva con multiples hablantes y clonacion de voz en una unica pasada, mediante etiquetas inline como `[sighs]`, `[laughs]` o `<|speaker:0|>` que controlan prosodia y cambios de hablante. La innovacion practica de esta build es el paginado de expertos: los expertos enrutados residen en `experts.bin`, con un registro por experto, de modo que el equipo solo lee de disco aquellos que necesita en cada paso. Eso permite ejecutar el modelo en Macs de 32-48 GB, donde no cabe completo en memoria, a cambio de una penalizacion de velocidad.

Es relevante porque combina dos cosas dificiles de conseguir a la vez: un TTS multilingue con clonacion de voz y una implementacion que cabe en hardware de consumo Apple, con streaming de audio en tiempo real a partir de 64 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) para texto a voz, con enrutado de expertos y paginado de expertos en disco; modelo base en MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (expertos enrutados y capas que el modelo base mantenia en bfloat16) |
| Idiomas soportados | 81: zh, en, ja, ko, es, pt, ar, ru, fr, de, sv, it, tr, no, nl, cy, eu, ca, da, gl, ta, hu, fi, pl, et, hi, la, ur, th, vi, jw, bn, yo, sl, cs, sw, nn, he, ms, uk, id, kk, bg, lv, my, tl, sk, ne, fa, af, el, bo, hr, ro, sn, mi, yi, am, be, km, is, az, sd, br, sq, ps, mn, ht, ml, sr, sa, te, ka, bs, pa, lt, kn, si, hy, mr, as, gu, fo |
| Licencia | fish-audio-community-license (etiquetada como `other`) |
| Formato de pesos | safetensors y `experts.bin` (repositorio de 46,6 GB; 37 GiB segun la model card), mas pesos del codec de audio en el propio repositorio |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mixture-of-experts adaptado a la generacion de codigos de audio para sintesis de voz. El modelo no produce muestras de audio directamente: genera los codigos de audio del modelo y un paquete auxiliar, gbx-codecs, se encarga de convertirlos en sonido (el codec necesita solo `mlx` y `numpy`, sin PyTorch ni ffmpeg, y unos 3 GB de memoria durante la decodificacion). La salida es PCM a 24 kHz, 16 bits, mono.

GreenBitAI no ha entrenado el modelo: parte del lanzamiento de Fish Audio convertido a MLX por mlx-community, y aplica una cuantizacion adicional a 8 bits sobre las capas que ese conversion mantenia en bfloat16. Segun la model card, el resultado es aproximadamente un cuarto mas rapido que la build de referencia, con calidad de voz equivalente dentro de lo que los autores son capaces de medir. La innovacion estructural de esta variant es el empaquetado de expertos enrutados en un unico fichero `experts.bin` con un registro por experto, lo que habilita la carga selectiva desde SSD. No se dispone de datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni etapas de ajuste (RLHF, DPO u otras).

## Capacidades

- Generacion de voz expresiva a partir de texto, con marcas prosodicas inline como `[sighs]` y `[laughs]`.
- Sintesis con multiples hablantes en una misma peticion mediante etiquetas del tipo `<|speaker:0|>` y `<|speaker:1|>`.
- Clonacion de voz a partir de una grabacion de referencia limpia de 5 a 30 segundos (WAV, con transcripcion exacta en un `.txt` adyacente; flac y mp3 requieren `pip install "gbx-codecs[formats]"`).
- Seleccion deterministica de voz mediante el parametro `seed` cuando no se proporciona voz de referencia.
- Multilingue: 81 idiomas declarados, incluidos espanol, catalan, euskera y gallego.
- Streaming de audio: primera respuesta en menos de 0,3 s en tiempo real en un M3 Ultra, con soporte de `stream_format: "audio"` en el SDK de OpenAI.
- Servidor compatible con la API de OpenAI en el endpoint `/v1/audio/speech`.
- No soporta tool calling, razonamiento multi-paso ni vision: es un modelo especializado unicamente en sintesis de voz.

## Casos de uso

- Audiolibros y narracion: el modelo maneja etiquetas de hablante, por lo que un solo proceso puede alternar narrador y dialogos con voces de referencia distintas, manteniendo prosodia expresiva en sesiones largas.
- Doblaje y localizacion: con 81 idiomas y clonacion de voz, se puede conservar el timbre de un actor mientras se cambia el idioma de la locucion, siempre que se tenga derecho de uso sobre la voz clonada.
- Atencion al cliente automatizada con voz: expuesto como servidor compatible con lineages OpenAI, se integra bajo sustitucion en pipelines que ya usan el endpoint de texto a voz, con streaming para reducir la latencia percibida.
- Generacion de locuciones para video y podcast: el archivo de salida se puede generar de forma offline en Macs de 32-48 GB donde el modelo no cabe en memoria, a velocidad inferior al tiempo real, y reproducerlo despues.
- Personajes de videojuego y experiencias interactivas: las etiquetas de hablante y las marcas de expresion permiten guiones con reacciones concretas (`[sighs]`, `[laughs]`) sin cambios de modelo, lo que simplifica el pipeline de proveedor unico.
- Pruebas de concepto y prototipado en Mac: con el binario prebuilt de gbx-lm y gbx-codecs, se levanta el servidor con un unico comando y sin dependencias de Python pesadas mas alla de `mlx` y `numpy`.
- Accesibilidad y lectura de contenido: generacion de voz sintetica multilingue para articulos o documentos, aprovechando el catalan, euskera y gallego para contenidos en lenguas cooficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento aportados son de inferencia:

| Metrica | Valor | Hardware |
|---|---|---|
| Frames por segundo | 56-58 fps (2,6x tiempo real) | Apple M3 Ultra, 64 GB o mas |
| Primera respuesta de audio en streaming | menos de 0,3 s | Apple M3 Ultra |
| Rendimiento offline con expertos desde SSD | hasta 3/4 de tiempo real | Mac Studio de 48 GB |
| Rendimiento offline con expertos desde SSD | aproximadamente 1/2 de tiempo real | MacBook Pro de 48 GB |
| Rendimiento en GPU NVIDIA | aproximadamente 1,4x tiempo real | DGX Spark |
| Mejora frente a la build 8-bit de mlx-community | aproximadamente 25% mas rapido | no disponible |

## Requisitos de hardware

- Memoria unificada: 64 GB o mas para tiempo real en Apple silicon; minimo 32 GB, y 48 GB para uso offline a velocidad fraccionaria.
- Disco: 40 GB para el modelo (37 GiB), mas unos 3 GB de memoria durante la decodificacion del codec.
- Hardware soportado: Apple silicon (M-series) y DGX Spark u otra maquina Linux con GPU NVIDIA; en Linux hay que instalar el build CUDA de MLX (`pip install "mlx[cuda13]" gbx-codecs`).
- GPU de consumo: no hay datos publicados para GPU objetivo como RTX 4090; el unico ecosistema soportado por la model card es Apple silicon y, de forma experimental, NVIDIA via DGX Spark.
- Software: gbx-lm v0.8.5 o superior, Python 3.10 o superior para el codec, gbx-codecs en un entorno virtual dedicado (`~/.gbx-codecs` por defecto, o indicando `--codec_python`).
- Despliegue: servidor `gbx_lm --model GreenBitAI/Drama-3-8bit-paged --voices_dir ~/voices` escuchando en el puerto 11688, con API OpenAI compatible; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de la seccion anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenBitAI/Drama-3-8bit-paged | no disponible | no disponible | 56-58 fps en M3 Ultra; 2,6x tiempo real; 0,3 s hasta el primer audio | fish-audio-community-license | Hugging Face, 66 descargas, 0 likes |
| fishaudio/drama-3 (base) | no disponible | no disponible | no disponible en la informacion proporcionada | fish-audio-community-license | Hugging Face, modelo original |
| mlx-community/fish-audio-drama-3-8bit | no disponible | no disponible | aproximadamente 25% mas lento que esta build segun GreenBitAI | no disponible | Hugging Face, conversion a MLX |

## Limitaciones y advertencias

- La licencia es `fish-audio-community-license`, no una licencia de codigo abierto estandar; es necesario revisar sus terminos antes de cualquier uso comercial o de redistribucion.
- Las voces clonadas solo pueden usarse si se tiene derecho para ello; la model card lo advierte de forma explicita.
- GreenBitAI aclara que esta build no esta hecha, patrocinada ni respaldada por Fish Audio; los problemas de calidad del modelo base corresponden a Fish Audio.
- La cuantizacion a 8 bits puede introducir degradacion de calidad no medible, segun los propios autores; el margen de error que admiten deja abierta la posibilidad de efectos sutiles en prosodia.
- En maquinas de menos de 64 GB, el paginado de expertos desde SSD reduce el rendimiento por debajo del tiempo real (hasta 3/4 en un Mac Studio de 48 GB, aproximadamente la mitad en un MacBook Pro de 48 GB), por lo que no es apto para conversacion en vivo en esos equipos.
- No hay datos publicados de contexto, tamano de parametros ni benchmarks, lo que impide estimar limites de longitud de texto por peticion.
- Riesgo de alucinacion no medido: no se han publicado evaluaciones de fidelidad al texto de entrada ni de pronunciacion en los 81 idiomas declarados.
- La convivencia de versiones de gbx-lm esta documentada como problematica: macOS puede matar el binario con `Killed: 9` si encuentran ficheros de otra version en `~/.libra/cache/onefile/gbx_lm`; hay que reinstalar y limpiar esa ruta al cambiar de version.
- La model card esta truncada en la informacion disponible, por lo que se desconoce si hay limitaciones adicionales documentadas mas alla del corte.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Drama-3-8bit-paged
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Conversion a MLX de referencia: https://huggingface.co/mlx-community/fish-audio-drama-3-8bit
- Repositorio gbx-lm: https://github.com/GreenBitAI/gbx-lm
- Repositorio gbx-codecs: https://github.com/GreenBitAI/gbx-codecs
- Descarga del binario gbx-lm para macOS: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
