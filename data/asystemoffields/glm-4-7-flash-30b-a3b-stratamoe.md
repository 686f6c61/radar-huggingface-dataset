# Asystemoffields/GLM-4.7-Flash-30B-A3B-StrataMoE

## Resumen

`Asystemoffields/GLM-4.7-Flash-30B-A3B-StrataMoE` es una distribucion cuantizada en formato GGUF del modelo `zai-org/GLM-4.7-Flash` de Zhipu AI, un Mixture-of-Experts de 29,94B parametros totales con 3B activos, 47 capas y ventana de contexto de 131K. El modelo base esta orientado a razonamiento, generacion de codigo y uso agentico, con licencia MIT.

El aporte especifico de este repositorio no es un ajuste fino, sino un empaquetado no estandar: separa el GGUF en dos ficheros, un `spine.gguf` de 1,437 GiB con cabecera, tokenizador, embeddings, capa densa 0, atencion MLA, normas, expertos compartidos y routers, y un contenedor `.v2.stmoe` de 15,618 GiB con los expertos enrutados pre-empaquetados en bitplanes progresivos alineados a 4 KiB. El objetivo declarado es ejecutar el modelo en equipos con 8 GB de RAM sin GPU dedicada evitando el crecimiento de la cache de paginas del sistema operativo.

La relevancia practica es que demuestra una via de ejecucion de un MoE de ~30B en hardware muy limitado manteniendo reconstruccion bit-exacta de los tensores cuantizados `Q4_K` y `Q6_K` en el modo sin perdidas, a costa de requerir un runtime especifico y no estandar: el `spine.gguf` no se puede cargar con `llama.cpp` convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con Multi-Head Latent Attention (MLA); 47 capas (capa 0 densa + 46 capas MoE) |
| Parametros totales | 29,94B |
| Parametros activos | 3B (~3,43B de media en modo `adaptive` segun el autor) |
| Longitud de contexto | 131K tokens |
| Tipos de cuantizacion | `Q4_K_M` (mayoria de expertos, `MSB-Q4_K`) y `Q6_K` (22 tensores de `down`, `MSB-Q6_K`); niveles progresivos de bitplanes: `b=2` (base), `b=3` (+P1) y `b=4` (+P0, sin perdidas) |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (`GLM-4.7-Flash-Q4_K_M.spine.gguf`) + contenedor propietario `.v2.stmoe`; libreria `llama.cpp` modificada |
| Configuracion MoE | 64 expertos enrutados por capa, `top-4` activo mas experto compartido |
| Tamano del repositorio | 18,3 GB (18,31 GB entre ambos ficheros, sin duplicacion) |
| Runtime requerido | StrataMoE (fork de `llama.cpp` con `CPU_STRATAMOE`), Linux x86_64 AVX2 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE con atencion Multi-Head Latent Attention, que reduce el tamano de la cache KV mediante proyecciones latentes. Cuenta con una capa inicial densa y 46 capas MoE, cada una con 64 expertos enrutados, enrutado `top-4` y un experto compartido adicional, lo que da lugar a los 29,94B parametros totales con solo 3B activos por token. La cache KV compacta de MLA es lo que permite una ventana de contexto de 131K y, segun el autor de la cuantizacion, es compatible con la funcionalidad de rollback de `BitAudit`.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens vistos, ni sobre si se aplicaron etapas de RLHF, DPO u otras tecnicas de alineacion: esos datos no aparecen en la informacion proporcionada. La innovacion tecnica documentada corresponde al empaquetado StrataMoE, no al entrenamiento: extraccion de los 15,62 GiB de expertos enrutados fuera del GGUF hacia bitplanes progresivos (`MSB-Q4_K` y `MSB-Q6_K`) ubicados en un contenedor alineado a 4 KiB, lectura con `io_uring` `READV` + `O_DIRECT` para evitar bloat de page cache, asignacion de bitplanes normalizada por `top_k`, cache de bitplanes de doble pool y rollback certificado por `BitAudit`. El autor reporta 138 de 138 tensores de expertos cubiertos y 0,00% de duplicacion de pesos en disco.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento de varios pasos, con modo de razonamiento desactivable mediante etiquetas think (en la ejecucion de ejemplo se usa `--reasoning off`).
- Generacion de codigo; el autor documenta una prueba interactiva con `llama-cli` que produce una implementacion de cache LRU en Python.
- Uso agentico: el modelo base publica resultados en τ²-Bench y SWE-bench Verified, lo que indica soporte practico de tareas de agentes y resolucion de incidencias en repositorios.
- Matematica de competicion: el modelo base reporta AIME 25.
- Razonamiento cientifico de nivel avanzado: GPQA.
- Contexto largo de 131K tokens, util para documentos extensos y conversaciones prolongadas.
- No se documentan capacidades de vision, audio ni tool calling nativo en la informacion disponible.

## Casos de uso

- Asistencia de codigo en equipos sin GPU: el modelo puede generar y revisar codigo en un portatil de 8 GB de RAM gracias a que solo 3B parametros estan activos por token y el spine residente ocupa 1,44 GiB, con velocidades de decodificacion de 2,3 a 3,3 tok/s.
- Analisis de repositorios y documentos largos: la ventana de 131K tokens permite cargar ficheros completos o historiales extensos en una sola peticion, aunque la velocidad de prefill en el portatil de referencia es de ~5 t/s en modo interactivo y ~11,8 t/s en `llama-bench`.
- Prototipado offline y en entornos air-gapped: al requerir solo CPU x86_64 con AVX2 y Linux, puede desplegarse en maquinas sin GPU y sin conexion, con un runtime que se compila en unos 2 minutos segun el autor.
- Evaluacion de tecnicas de cuantizacion progresiva: es un banco de pruebas para comparar reconstruccion bit-exacta (`exact`) frente a modos con perdida controlada (`adaptive`, `bitaudit`) sobre un MoE real con 138 tensores de expertos.
- Tareas agenticas de resolucion de bugs: el modelo base obtiene 59,2 en SWE-bench Verified, por lo que puede emplearse en flujos de parcheo automatico con verificacion posterior, midiendo latencia con `llama-bench` antes de llevarlo a produccion.
- Razonamiento matemático y cientifico asistido: los resultados del modelo base (91,6 en AIME 25 y 75,2 en GPQA) lo hacen adecuado para tutoria o generacion de soluciones paso a paso en un entorno local sin coste de API.
- Docencia y demostraciones: la combinacion de bitplanes progresivos permite mostrar en directo el compromiso entre precision y uso de memoria, con auditorias `BitAudit` y rollback de cache KV verificados por el autor.

## Benchmarks y rendimiento

Resultados del modelo base reportados por el autor del repositorio (procedentes de la model card upstream):

| Benchmark | Resultado |
|---|---|
| AIME 25 | 91,6 |
| GPQA | 75,2 |
| SWE-bench Verified | 59,2 |
| τ²-Bench | 79,5 |

Rendimiento de inferencia medido por el autor en un Dell Inspiron 14 7435 2-in-1 (AMD Ryzen 5 7530U, 6c/12t, AVX2, 8 GiB LPDDR4X, sin GPU dedicada, NVMe KIOXIA BG5 Gen3 x4, Linux, `-t 6 -ctk q8_0 -ctv q8_0 --reserve 900`):

| Modo | `pp128` prefill | `tg64` decode | Acierto de base desde cache | Lectura NVMe por token | RAM libre |
|---|---:|---:|---:|---:|---:|
| `adaptive` (0 expertos omitidos, 3,43B media) | 11,70 t/s | 3,30 t/s | 51,5% (19,8% cacheado) | 348,8 MiB (-23%) | 2.530 MiB (0 MiB swap) |
| `exact` (sin perdidas, 4,00b) | 11,84 t/s | 2,74 t/s | 46,1% (15,3% cacheado) | 451,2 MiB | 2.542 MiB (0 MiB swap) |

Prueba interactiva con `llama-cli` (`--reasoning off --temp 0 --seed 42`):

| Modo | Prefill de prompt | Decode | Acierto de base | NVMe por token | Fidelidad | RAM libre |
|---|---:|---:|---:|---:|---|---:|
| `adaptive` | 4,9 t/s | 3,0 t/s | 55,9% | 370,0 MiB | `AvgBits=3,27b`, cache LRU en Python correcta | 2.555 MiB |
| `bitaudit` | 5,0 t/s | 2,6 t/s | 55,7% | 390,3 MiB | `Audit=17/129`, rollback de cache KV MLA verificado | 2.526 MiB |
| `exact` | 5,0 t/s | 2,3 t/s | 49,2% | 520,3 MiB | `Q4_K`/`Q6_K` 100% bit-exacto | 2.585 MiB |

Compresion y reconstruccion de bitplanes por tipo de tensor, segun el autor:

| Formato de tensor experto | Tensores | Base (`b=2`) | +P1 (`b=3`) | +P0 (`b=4`, sin perdidas) |
|---|---:|---|---|---|
| `MSB-Q4_K` (`gate/up/down`) | 116 | 2,5 bpw (SNR 10,48 dB) | 3,5 bpw (SNR 17,49 dB) | 4,5 bpw `Q4_K` bit-exacto (err < 1e-4) |
| `MSB-Q6_K` (`down`) | 22 | 2,56 bpw (SNR 10,15 dB) | 4,56 bpw (SNR 22,70 dB) | 6,56 bpw `Q6_K` bit-exacto (err < 1e-4) |

No hay terceros independientes que hayan replicado estas cifras; todas ellas proceden del autor de la cuantizacion y de la model card del modelo base.

## Requisitos de hardware

- RAM: el autor reporta ejecucion funcional en un portatil con 8 GiB de LPDDR4X (7,03 GiB utilizables), con un spine residente de 1,44 GiB y entre 2.526 y 2.585 MiB de RAM libre durante las mediciones, sin uso de swap.
- Almacenamiento: 18,31 GB de descarga para los dos ficheros; se recomienda SSD NVMe, ya que las mediciones se tomaron con un NVMe Gen3 x4 y el acceso a bitplanes es intensivo en E/S.
- GPU: no es necesaria ni se documenta el uso de GPU; no hay datos de rendimiento en A100, H100 ni RTX 4090.
- CPU: x86_64 con AVX2; la prueba usa `-t 6` en un Ryzen 5 7530U de 6 nucleos y 12 hilos. No se documenta soporte ARM u otras arquitecturas.
- Sistema operativo: Linux, por el uso de `io_uring` con `READV` y `O_DIRECT`.
- Despliegue: exclusivamente mediante StrataMoE (`github.com/asystemoffields/stratamoe`, compilacion del `llama.cpp` parcheado con `CPU_STRATAMOE` en ~2 minutos). `llama.cpp` estandar, vLLM, TGI y Ollama no pueden cargar el `spine.gguf` segun la propia documentacion del repositorio.
- Latencia y throughput: decodificacion de 2,3 a 3,3 tok/s y prefill de 4,9 a 11,84 t/s segun modo y tipo de carga; 349 a 520 MiB de lectura NVMe por token generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|
| `zai-org/GLM-4.7-Flash` | 29,94B totales / 3B activos | 131K | MIT | AIME 25 91,6; GPQA 75,2; SWE-bench Verified 59,2; τ²-Bench 79,5 | Pesos originales en Hugging Face |
| `unsloth/GLM-4.7-Flash-GGUF` (`Q4_K_M.gguf`) | 29,94B totales / 3B activos | 131K | MIT | Mismo modelo base | GGUF estandar, cargable en `llama.cpp` convencional |
| `Asystemoffields/GLM-4.7-Flash-30B-A3B-StrataMoE` (este) | 29,94B totales / 3B activos | 131K | MIT | Mismo modelo base; 2,3-3,3 tok/s en CPU de 8 GB con StrataMoE | GGUF + `.stmoe`, solo con runtime StrataMoE |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante aqui es entre el GGUF estandar de Unsloth y el empaquetado StrataMoE: ambos ocupan aproximadamente el mismo espacio en disco (18,31 GB), pero el segundo exige un runtime modificado a cambio de no saturar la cache de paginas en equipos con RAM muy limitada. No hay datos en la informacion proporcionada sobre modelos de otros fabricantes con el mismo tamano o la misma tarea.

## Limitaciones y advertencias

- Dependencia de un runtime no estandar: el `spine.gguf` no carga con `llama.cpp` sin el flag `CPU_STRATAMOE`; cualquier pipeline de produccion basado en `llama.cpp` upstream, Ollama, TGI o vLLM queda fuera de juego sin trabajo adicional.
- Plataforma: soporte documentado unicamente para Linux x86_64 con AVX2; no hay informacion sobre Windows, macOS ni ARM.
- Idiomas limitados a ingles y chino; el rendimiento en castellano y en otros idiomas no esta documentado.
- Velocidad muy baja: 2,3-3,3 tok/s de decodificacion. Es usable de forma interactiva pero insuficiente para aplicaciones de tiempo real o alto volumen sin GPU.
- Consumo de E/S: entre 349 y 520 MiB de lectura NVMe por token; en almacenamiento SATA o mecánico el rendimiento caera previsiblemente, y no hay datos que lo cuantifiquen.
- Modos con perdida: el modo `adaptive` usa una media de 3,27 bpw con SNR declarado de 10-22 dB en los bitplanes base, por lo que la salida no es equivalente a la del `exact`. Para evaluaciones reproducibles conviene usar el modo `exact` o `bitaudit`.
- Riesgo de alucinacion: como cualquier modelo generativo de 3B parametros activos, no hay una evaluacion publicada de tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan analisis de sesgos del modelo base; los sesgos derivados de los datos de entrenamiento no son evaluables con la informacion proporcionada.
- Popularidad y validacion: el repositorio tiene 0 descargas y 0 likes en el momento del registro, por lo que no existe validacion independiente del empaquetado ni de sus cifras de rendimiento.
- Licencia: el modelo base y el empaquetado se declaran MIT, lo que en principio permite uso comercial, pero conviene revisar tambien la licencia del runtime StrataMoE en su repositorio, no incluida en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asystemoffields/GLM-4.7-Flash-30B-A3B-StrataMoE
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- GGUF de origen: https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF
- Runtime StrataMoE: https://github.com/asystemoffields/stratamoe
