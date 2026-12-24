# mikan-919/galois-0.1-255m

## Resumen

Galois-00 (255M), publicado por el usuario mikan-919 bajo el identificador `mikan-919/galois-0.1-255m`, es un modelo de generacion de texto de 252,73 millones de parametros que elimina el tokenizador estatico de subpalabras y sustituye la cache KV de crecimiento lineal por un estado de runtime estrictamente constante. El modelo cubre japones, ingles y codigo fuente, y se entrena y sirve de extremo a extremo con Rust sin crates externos y CUDA C++ propio, sobre una unica GPU de consumo (NVIDIA GeForce RTX 5060 Ti de 16 GB).

Tecnicamente se apoya en tres piezas descritas en la trilogia Zenodo del proyecto: `MES-KV` (desalojo de slots por minima entropia para caches KV de memoria constante), `MES-MoE` (enrutado heterogeneo de expertos con bancos KV episodicos) e `ICENet v2` (troceado dinamico de bytes regularizado por MDL con decodificacion restringida UTF-8 RFC-3629). El resultado es un tronco de 20 capas con 14 capas de atencion de ventana deslizante (256) y 6 capas MoE de 4 expertos, con un estado de runtime de 18,83 MiB a `cap_kv = 64`.

Su relevancia ahora es experimental y de investigacion: propone una alternativa a la tokenizacion fija y a la cache KV clasica, con mediciones publicadas de tasa de salto del tronco (86,5 %-89,5 %), BPB de validacion (1,1313 en preentrenamiento) y velocidad de streaming en GPU. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint declarado en la model card (`galois-00`) no coincide con el ID de este repositorio (`galois-0.1-255m`), lo que conviene verificar antes de usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida sin tokenizador: shell de bytes `ICENet v2` (troceado dinamico MDL) + tronco de memoria constante `MES-MoE` (14 capas SWA(256) + 6 capas MoE de 4 expertos) |
| Parametros totales | 252,73 M (etiquetado como 255M) |
| Parametros activos | no disponible (los expertos enrutados suman 2 `MES-KV` + 2 `QAKS DTPR-H` en las capas [2, 5, 8, 11, 14, 17]) |
| Longitud de contexto | no disponible como ventana fija; el estado de runtime es O(1) y no crece con la longitud de secuencia (ventana local SWA de 256 en el tronco) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ja y codigo fuente |
| Licencia | MIT |
| Formato de pesos | `.galois` nativo (cabecera atomica `GALFLAG1`, ~2,0 GB en el repo) |

## Arquitectura y entrenamiento

La arquitectura combina dos subsistemas. El shell exterior `ICENet v2` opera directamente sobre bytes con `d_local = 384`, un bloque codificador y dos decodificadores `LocalBlock` (`Canon-4` + `Key-Shift` + SWA local) y un `Byte Engram` polinomial de 4 cabezas. El troceado dinamico `ICENet-Toll` ($H_0 = 5,6$ bits, con loss auxiliar desacoplada y `4-Slot Sub-Chunk Dechunking`) descarta entre el 86,5 % y el 89,5 % de los bytes antes de llegar al tronco. La decodificacion usa un DFA UTF-8 de 8 estados segun RFC-3629 con `EOS = 256` y una cabeza de 272 vias, de modo que no se producen cortes invalidos de UTF-8 por construccion. El tronco `MES-MoE` tiene `d_trunk = 1024`, `H = 16` (`d_head = 64`), `ffn_d = 3072` y 20 capas: 14 de atencion de ventana deslizante de 256 y 6 capas MoE sin banco en los indices [2, 5, 8, 11, 14, 17], con expertos `Pure-NoPE MES-KV` y `Bank-Free QAKS DTPR-H`.

El entrenamiento se hizo en dos fases sobre conjuntos 100 % abiertos y sin destilacion de LLM propietarios. La fase 1 (fundamento base) corrio unos 210 minutos continuos hasta el paso 24.491 (final en 25.861) con un optimizador `NorMuon` por lotes, checkpointing de gradientes capa por capa sin perdida de exactitud y un motor de streaming `FlagshipStreamState` residente en GPU sin trafico PCIe. La fase 2 de alineacion (chat y codigo) duro 10,0 minutos con `lr = 8,0e-5` y 12.000 turnos abiertos (6.000 en japones, 3.000 de codigo, 3.000 en ingles), con la perdida enmascarada en la respuesta del asistente. Los datasets citados son `kunishou/ApolloCorpus-ja`, `kunishou/cnn-dailymail-27k-ja`, `kunishou/databricks-dolly-15k-ja`, `kunishou/amenokaku-code-instruct`, `llm-jp/oasst2-33k-ja`, `llm-jp/oasst2-33k-en` y `sahil2801/CodeAlpaca-20k`.

## Capacidades

- Generacion de texto a nivel de byte sin tokenizador, con decodificacion UTF-8 exacta garantizada por DFA RFC-3629.
- Memoria de runtime constante: 18,83 MiB con `cap_kv = 64` y 23,48 MiB con `--elastic-cap 256`, sin crecimiento con la longitud de la secuencia.
- Capacidad de expansion post-hoc: el autor indica que la capacidad se puede ampliar sin reentrenar hasta `cap_kv = 1024` en memoria de GPU.
- Soporte de japones, ingles y codigo fuente como dominios de entrenamiento declarados.
- Modo chat mediante el checkpoint `chat.galois` de la fase 2.
- Generacion especulativa reportada (`spec_k = 4` con 49,8 % de aceptacion y resultado 100 % exacto).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Procesamiento de texto en japones en entornos con memoria acotada: el modelo mantiene 18,83 MiB de estado fijo con `cap_kv = 64`, lo que permite servir conversaciones largas en dispositivos con poca VRAM sin que la cache crezca.
- Clasificacion y generacion sobre codigo fuente: con 0,5591 BPB en el dominio de codigo durante el preentrenamiento, es util para tareas de autocompletado y transformacion de codigo en pipelines internos donde se quiera evitar un tokenizador de subpalabras.
- Procesado de flujos de bytes donde el corte de UTF-8 es critico: el DFA RFC-3629 con `EOS = 256` evita particiones invalidas en cargas mixtas de texto japones multibyte y ASCII, por ejemplo en tuberias de log o de scraping.
- Investigacion sobre tokenizacion libre: sirve como referencia reproducible para comparar troceado dinamico MDL frente a esquemas de chunking de paso fijo (`Fixed-4B`, `Fixed-24B`) en el eje de invarianza a desplazamientos de prefijo.
- Experimentos de memoria constante en secuencias largas: al no crecer el estado con la longitud, es adecuado para estudios de atencion a largo plazo con presupuesto de VRAM fijo.
- Despliegue embebido o en hardware modesto: sus 252,73 M de parametros y su motor en Rust y CUDA sin dependencias externas permiten integrarlo en un unico equipo de 16 GB de VRAM para prototipos de chat bilingue japones-ingles.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en la model card (BPB de validacion, tasa de salto del tronco y velocidad de streaming en una RTX 5060 Ti de 16 GB):

| Checkpoint | Paso | Loss / BPB de validacion | Tasa de salto del tronco | Velocidad en GPU | Estado de runtime |
|---|---|---|---|---|---|
| `best.galois` (fase 1 base) | 24.491 (final 25.861) | 1,1313 BPB de validacion (EN 1,5249; JA 0,9443; Code 0,5591) | 87,9 % | 485,3-579,5 B/s (366,3 B/s denso 3 dominios; 343,6 B/s con `spec_k = 4` a 49,8 % de aceptacion) | 18,83 MiB (`cap_kv = 64`) / 23,48 MiB (`cap_kv = 256`) |
| `chat.galois` (fase 2 chat y codigo) | 25.951 (1.460 pasos SFT) | 0,9082-0,9246 BPB | 86,5 %-89,5 % | 485,3 B/s (chat JA) - 579,5 B/s (codigo) | 18,83 MiB (`cap_kv = 64`) / 23,48 MiB (`cap_kv = 256`) |

Benchmark de invarianza a desplazamiento de prefijo y memoria persistente (`flagship_runner shift-bench`, sobre `chat.galois`):

| Metodo / perturbacion | Resincronizacion de frontera | Cortes a mitad de UTF-8 | Coseno de claves `MES-KV` | Coseno de estado `DTPR-H` | Coincidencia top-1 en cola |
|---|---|---|---|---|---|
| `Fixed-4B` (estilo MegaByte) | 0,00 % | 202 | no disponible | no disponible | no disponible |
| `Fixed-24B` (estilo PixelOmni) | 0,00 % | 16 | no disponible | no disponible | no disponible |
| Galois-00 (255M), desplazamiento de +1 byte (espacio) | 100,00 % (3,3 B de retardo de bloqueo) | 0 | 0,9861 | 0,9935 | 100,0 % |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan ~2,0 GB en el repositorio en formato `.galois` y el estado de runtime es de 18,83-23,48 MiB.
- GPU recomendadas: el autor valida el modelo en una NVIDIA GeForce RTX 5060 Ti de 16 GB (`sm_120`); no se documentan otras GPU.
- Cabe en GPU de consumo: si, al menos en la RTX 5060 Ti de 16 GB; no hay datos para tarjetas de menos VRAM.
- Opciones de despliegue: motor propio en Rust y CUDA del repositorio `mikan-919/galois` (con `flagship_runner`, `shift-bench` y `FlagshipStreamState`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 485,3-579,5 B/s de streaming en GPU segun tarea; 366,3 B/s en modo denso de 3 dominios y 343,6 B/s con generacion especulativa `spec_k = 4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Galois-00 (255M) / `galois-0.1-255m` | 252,73 M | O(1) de estado constante (SWA local de 256) | Sin tokenizador, bytes + MoE de memoria constante | MIT | Hugging Face, 0 descargas |
| `Fixed-4B` (estilo MegaByte) | no disponible | no disponible | Chunking de bytes de paso fijo | no disponible | linea base citada en el benchmark del autor |
| `Fixed-24B` (estilo PixelOmni) | no disponible | no disponible | Chunking de bytes de paso fijo | no disponible | linea base citada en el benchmark del autor |

No hay en la informacion disponible datos de parametros, contexto, rendimiento ni licencia de los dos modelos de linea base mas alla de su comportamiento en el `shift-bench`.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en la fecha de consulta, y no hay evidencia externa de uso en produccion.
- La model card se refiere al modelo como `mikan-919/galois-00`, mientras que este repositorio es `mikan-919/galois-0.1-255m`; hay que verificar que checkpoint corresponde a cada medida.
- No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la calidad en tareas generales no se puede comparar con modelos de referencia.
- El tamano de 252,73 M de parametros es pequeno para razonamiento complejo y para generacion de codigo de larga extension; los usos declarados son de investigacion y prototipado.
- El soporte linguistico declarado se limita a japones, ingles y codigo; no hay datos de rendimiento en castellano ni en otras lenguas.
- No se documenta alineacion por RLHF o DPO; la fase 2 usa SFT enmascarado sobre 12.000 turnos, por lo que el riesgo de respuestas no deseadas o alucinaciones no esta caracterizado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo depende de un formato de pesos propietario (`.galois`, `GALFLAG1`) y de un runtime propio en Rust y CUDA; no hay conversiones a GGUF ni safetensors documentadas.
- El rendimiento declarado se midio en una unica configuracion (RTX 5060 Ti 16 GB con CUDA `sm_120`), por lo que no hay garantia de extrapolacion a otras GPU.
- La codificacion UTF-8 garantizada por DFA elimina cortes invalidos, pero no garantiza correccion semantica del texto generado.

## Enlaces

- Hugging Face: https://huggingface.co/mikan-919/galois-0.1-255m
- Repositorio del proyecto: https://github.com/mikan-919/galois
- Paper I (MES-KV): https://doi.org/10.5281/zenodo.25060605
- Paper II (MES-MoE): https://doi.org/10.5281/zenodo.25129971
- Paper III (ICENet v2): https://doi.org/10.5281/zenodo.25142663
- DOI de concepto de la trilogia: https://doi.org/10.5281/zenodo.25141387
- Referencia Altena (2026) citada en el benchmark: https://doi.org/10.5281/zenodo.25148415
