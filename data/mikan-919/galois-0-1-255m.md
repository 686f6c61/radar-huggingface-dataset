# mikan-919/galois-0.1-255m

## Resumen

Galois 0.1 (255M) es un modelo de lenguaje de 252,73 millones de parámetros desarrollado por el autor independiente mikan-919. Su propuesta principal es eliminar dos componentes convencionales de los LLM actuales: el tokenizador estático de subpalabras y la caché KV de crecimiento lineal. Para ello combina una arquitectura híbrida denominada ICENet v2 × MES-MoE, que procesa bytes directamente y mantiene un estado de ejecución estrictamente constante de 18,83 MiB, independientemente de la longitud de la secuencia.

El modelo está entrenado y servido de extremo a extremo con Rust sin dependencias externas y CUDA C++ propio, sobre una única GPU de consumo (NVIDIA GeForce RTX 5060 Ti de 16 GB). Cubre tres dominios: inglés, japonés y código fuente. Toda la preetrenamiento y el ajuste de alineación se realizaron con conjuntos de datos abiertos y sin destilación de LLM propietarios.

Es relevante por su enfoque de investigación: tres artículos publicados en Zenodo (MES-KV, MES-MoE e ICENet v2) documentan las técnicas de evicción de caché KV por entropía mínima, enrutamiento heterogéneo de mezcla de expertos con memoria constante y fragmentación dinámica de bytes regularizada por MDL con decodificación UTF-8 exacta. Su tamaño reducido y su estado de memoria acotado lo orientan a entornos con restricciones severas de VRAM y a flujos de longitud ilimitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida ICENet v2 (shell de bytes dinámico) × MES-MoE (tronco de memoria constante), transformer con 20 capas |
| Parametros totales | 252,73 M |
| Parametros activos | No aplica como MoE denso convencional; 4 expertos enrutados en 6 capas (2 MES-KV Pure-NoPE + 2 QAKS DTPR-H bank-free) |
| Longitud de contexto | No disponible como ventana fija; estado de ejecución constante con `cap_kv = 64` (ampliable post-hoc a `cap_kv = 256` y hasta 1024) |
| Tipos de cuantizacion | No disponible (formato nativo `GALFLAG1` `.galois`; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés, japonés y código fuente |
| Licencia | MIT |
| Formato de pesos | `.galois` (binario atómico `GALFLAG1`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura elimina el tokenizador mediante un shell exterior de bytes (ICENet v2) con `d_local = 384`, un codificador y dos decodificadores LocalBlock (Canon-4, Key-Shift y SWA local) y un Byte Engram polinómico de 4 cabezas. La fragmentación dinámica MDL (ICENet-Toll, con entropía `H_0 = 5,6 bits`) logra una tasa de omisión del tronco del 87,9 % en la etapa 1 y del 86,5 %–89,5 % en la etapa 2, con dechunking de subfragmentos de 4 ranuras. La decodificación UTF-8 exacta se garantiza con un autómata `Utf8Dfa` de 8 estados conforme a RFC-3629, `EOS = 256` y una cabeza de 272 vías, de modo que no se producen divisiones inválidas de UTF-8 por construcción.

El tronco es estrictamente O(1): `d_trunk = 1024`, 16 cabezas (`d_head = 64`), `ffn_d = 3072` y 20 capas, con 14 capas SWA(256) y 6 capas MesMoe sin banco en los índices [2, 5, 8, 11, 14, 17]. El estado de ejecución total es de 18,83 MiB con `cap_kv = 64` y 23,48 MiB con `--elastic-cap 256`, sin crecimiento con la longitud de secuencia. El entrenamiento usó el optimizador NorMuon por lotes, checkpointing de gradientes por capas bit-exacto y un motor de streaming 100 % residente en GPU sin PCIe (`FlagshipStreamState`). La etapa 1 se extendió unos 210 minutos hasta el paso 24.491 (BPB de validación 1,1313; EN 1,5249, JA 0,9443, Code 0,5591). La etapa 2 realizó SFT sobre 12.000 turnos abiertos (6k JA, 3k código, 3k EN) durante 1.460 pasos con `lr = 8,0e-5`, alcanzando 0,9082–0,9246 BPB con la pérdida enmascarada a la respuesta del asistente y `EOS = 256`.

## Capacidades

- Generación de texto en inglés y japonés a nivel de byte, sin tokenizador.
- Generación de código fuente, con buen rendimiento relativo (BPB de validación de 0,5591 en la etapa 1).
- Conversación multi-turno mediante el checkpoint `chat.galois` ajustado con SFT.
- Procesamiento de secuencias de longitud ilimitada con memoria constante (18,83 MiB).
- Decodificación UTF-8 exacta garantizada por autómata, sin secuencias inválidas.
- Invariancia de desplazamiento de prefijo: re-sincronización de fronteras del 100 % ante desplazamientos de +1 byte ASCII y +3 bytes multibyte UTF-8, con 0 divisiones a mitad de UTF-8.
- Memoria persistente mediante bancos KV episódicos y núcleos de estado de pesos rápidos (MES-KV, DTPR-H).
- Capacidad elástica post-hoc: ampliación de `cap_kv` sin reentrenamiento hasta 1024 en memoria de GPU.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Procesamiento de flujos de texto de longitud ilimitada: el estado O(1) de 18,83 MiB permite ingerir documentos o logs sin crecimiento de memoria, algo imposible con cachés KV lineales.
- Inferencia en GPU de gama baja: con 252,73 M de parámetros y estado acotado, cabe en GPUs de consumo modestas y en entornos con VRAM muy limitada.
- Generación de código en pipelines locales: el dominio de código alcanza el mejor BPB del modelo (0,5591) y puede integrarse en herramientas de autocompletado o generación de fragmentos en Rust/CUDA.
- Asistente conversacional en japonés: el SFT incluyó 6k turnos JA y el modelo rinde mejor en japonés (BPB 0,9443) que en inglés (1,5249), adecuado para chatbots de nicho en ese idioma.
- Investigación en tokenización libre: sirve como banco de pruebas reproducible para comparar fragmentación dinámica de bytes frente a tokenizadores BPE estáticos.
- Evaluación de memoria persistente: el benchmark `shift-bench` y los bancos KV episódicos permiten estudiar invariancia de prefijo y recuperación de estado en secuencias largas.
- Despliegue embebido o de borde: el binario Rust sin dependencias externas y el formato atómico `.galois` facilitan el empaquetado en sistemas con recursos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos verificados son métricas internas de entrenamiento y del benchmark de invariancia de prefijo:

| Metrica | Valor |
|---|---|
| BPB de validación (etapa 1, paso 24.491) | 1,1313 |
| BPB por dominio (EN / JA / Code) | 1,5249 / 0,9443 / 0,5591 |
| BPB tras SFT (etapa 2) | 0,9082 – 0,9246 |
| Tasa de omisión del tronco (etapa 1 / etapa 2) | 87,9 % / 86,5 % – 89,5 % |
| Velocidad de streaming (RTX 5060 Ti) | 485,3 – 579,5 B/s (366,3 B/s denso 3 dominios; 343,6 B/s con `spec_k=4` a 49,8 % de aceptación) |
| Estado de ejecución | 18,83 MiB (`cap_kv=64`) / 23,48 MiB (`cap_kv=256`) |

En el benchmark de invariancia de prefijo (`flagship_runner shift-bench`), frente a baselines de fragmentación fija:

| Metodo | Re-sincronización de fronteras | Divisiones a mitad de UTF-8 | Coseno de claves MES-KV | Coseno de estado DTPR-H | Acuerdo Top-1 en cola |
|---|---|---|---|---|---|
| Fixed-4B (estilo MegaByte) | 0,00 % | 202 | — | — | — |
| Fixed-24B (estilo PixelOmni) | 0,00 % | 16 | — | — | — |
| Galois 0.1 (255M), +1B espacio | 100,00 % (latencia de bloqueo 3,3 B) | 0 | 0,9861 | 0,9935 | 100,0 % |

## Requisitos de hardware

- VRAM estimada: no se publica un desglose de pesos por cuantización; el checkpoint ocupa 2,0 GB en el repositorio y el estado de ejecución es de 18,83–23,48 MiB.
- GPU recomendada: el autor verificó el modelo en una NVIDIA GeForce RTX 5060 Ti de 16 GB (CUDA `sm_120`, NixOS).
- GPU de consumo: sí, cabe en GPUs de consumo; el requisito real lo marca el motor Rust/CUDA propio, no el tamaño del modelo.
- Opciones de despliegue: motor propio `mikan-919/galois` (Rust + CUDA, binario `flagship_runner`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.
- Latencia y throughput: 485,3 B/s en chat JA y 579,5 B/s en código; 366,3 B/s en modo denso de 3 dominios; 343,6 B/s con decodificación especulativa `spec_k=4` (49,8 % de aceptación, 100 % exacta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Galois 0.1 (255M) | 252,73 M | Estado constante O(1), sin ventana fija | Byte-level sin tokenizador, memoria constante | MIT | Hugging Face + GitHub |
| Fixed-4B (estilo MegaByte) | No disponible | Fragmentación fija de 4 bytes | Baseline de fragmentación fija | No disponible | Referencia en paper |
| Fixed-24B (estilo PixelOmni) | No disponible | Fragmentación fija de 24 bytes | Baseline de fragmentación fija | No disponible | Referencia en paper |

No se dispone de datos de benchmarks comparables con modelos de parámetros similares (por ejemplo, variantes de 250–300 M con tokenizador BPE) en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Tamaño muy reducido (252,73 M): capacidad de razonamiento y conocimiento factual limitada frente a modelos de miles de millones de parámetros; riesgo elevado de alucinación en dominios no cubiertos por los datos de SFT.
- Cobertura de idiomas restringida a inglés, japonés y código; no se documenta castellano ni otros idiomas.
- El SFT se hizo sobre 12.000 turnos abiertos, un volumen pequeño que puede producir respuestas poco robustas fuera de distribución.
- No hay soporte documentado de tool calling, function calling, agentes, visión ni audio.
- No se publican safetensors ni GGUF: el uso requiere el motor Rust/CUDA propio, lo que limita la portabilidad y la integración con ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI).
- El formato `.galois` (`GALFLAG1`) es propietario del autor y no está estandarizado fuera de su repositorio.
- La licencia MIT permite uso comercial, pero no se documentan garantías, evaluaciones de seguridad ni sesgos medidos.
- El modelo se entrenó en una única GPU de consumo durante unas 3,5 horas de preetrenamiento más 10 minutos de SFT; la escala de datos y la validación externa son limitadas.
- El contexto no se define como ventana fija: la gestión de memoria depende de `cap_kv` y de la evicción por entropía mínima, lo que puede degradar la recuperación de información muy lejana en la secuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-919/galois-0.1-255m
- Repositorio GitHub: https://github.com/mikan-919/galois
- Paper I (MES-KV): https://doi.org/10.5281/zenodo.25060605
- Paper II (MES-MoE): https://doi.org/10.5281/zenodo.25129971
- Paper III (ICENet v2): https://doi.org/10.5281/zenodo.25142663
- DOI conceptual de la trilogía: https://doi.org/10.5281/zenodo.25141387
- Referencia de invariancia de prefijo (Altena, 2026): https://doi.org/10.5281/zenodo.25148415
