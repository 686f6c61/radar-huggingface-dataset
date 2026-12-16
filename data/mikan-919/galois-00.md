# mikan-919/galois-00

## Resumen

Galois-00 es un modelo de lenguaje de 252,73 millones de parámetros desarrollado por mikan-919, publicado en Hugging Face bajo licencia MIT. Su rasgo diferencial es que prescinde por completo de un tokenizador estático de subpalabras: opera directamente sobre bytes mediante un mecanismo de chunking dinámico regularizado por MDL (ICENet v2), lo que elimina los problemas clásicos de fragmentación de tokens y de división inválida de secuencias UTF-8.

El modelo combina esa capa de bytes con un trunk híbrido de memoria constante (MES-MoE) que mantiene un estado de ejecución acotado de 18,83 MiB independientemente de la longitud de la secuencia, frente al crecimiento lineal O(T) de las cachés KV convencionales. Está entrenado y servido íntegramente en Rust sin crates externos y CUDA C++ propio, y cubre japonés, inglés y código fuente.

Es relevante ahora porque propone una arquitectura alternativa a la escala masiva para contextos largos: en lugar de ampliar la ventana de contexto, mantiene memoria estrictamente O(1) con routing de expertos y evicción por mínima entropía, todo entrenado en una única GPU de consumo (RTX 5060 Ti de 16 GB). El autor lo respalda con tres artículos depositados en Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida ICENet v2 (shell de bytes con chunking dinámico MDL) × MES-MoE (trunk de memoria constante con 4 expertos) |
| Parametros totales | 252,73 M |
| Parametros activos | No disponible (el trunk alterna capas SWA densas y capas MoE de 4 expertos en los índices [2, 5, 8, 11, 14, 17]; no se detalla el número de parámetros activos por token) |
| Longitud de contexto | No disponible como ventana fija; el estado de runtime es constante (18,83 MiB con cap_kv=64) para longitud de secuencia ilimitada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés, japonés y código fuente |
| Licencia | MIT |
| Formato de pesos | GALFLAG1 (.galois), formato binario atómico propio |

## Arquitectura y entrenamiento

La arquitectura se organiza en dos subsistemas. El shell exterior ICENet v2 procesa bytes con d_local = 384, un bloque encoder y dos decoder LocalBlock (con Canon-4, Key-Shift y SWA local) y un Byte Engram polinómico de 4 cabezas. El chunking dinámico ICENet-Toll (H0 = 5,6 bits) con pérdida auxiliar desacoplada y dechunking de sub-chunks de 4 slots consigue que entre el 86,5 % y el 89,5 % de los bytes salten el trunk en Stage-2. La decodificación usa un DFA UTF-8 de 8 estados conforme a RFC-3629 con EOS = 256 y cabeza de 272 vías, lo que garantiza por construcción cero divisiones UTF-8 inválidas.

El trunk MES-MoE tiene d_trunk = 1024, H = 16 (d_head = 64), ffn_d = 3072 y 20 capas: 14 capas SWA(256) más 6 capas MoE sin banco de 4 expertos en los índices [2, 5, 8, 11, 14, 17]. Los expertos combinan dos MES-KV Pure-NoPE y dos QAKS DTPR-H sin banco. El estado de runtime total es de 18,83 MiB con cap_kv = 64, ampliable post-hoc a 23,48 MiB con --elastic-cap 256 y hasta cap_kv = 1024 sin reentrenar. El entrenamiento usó optimizador NorMuon por lotes, grad_ckpt por capas bit-exacto y un motor FlagshipStreamState residente en GPU sin PCIe.

El pretraining Stage-1 duró unos 210 minutos continuos hasta el paso 24.491 (final 25.861), con 1,1313 Val BPB (EN = 1,5249, JA = 0,9443, Code = 0,5591). El Stage-2 de SFT de chat y código se hizo en 10 minutos con lr = 8,0e-5 y 12.000 turnos abiertos (6k japonés, 3k código, 3k inglés), alcanzando 0,9082–0,9246 BPB con la pérdida enmascarada sobre la respuesta del asistente y EOS = 256. Los datasets son 100 % abiertos (ApolloCorpus-ja, cnn-dailymail-27k-ja, databricks-dolly-15k-ja, amenokaku-code-instruct, oasst2-33k-ja/en, CodeAlpaca-20k), sin destilación de LLM propietarios.

## Capacidades

- Generación de texto en inglés y japonés con modelado a nivel de byte y decodificación UTF-8 exacta.
- Generación de código fuente, con pérdida de validación específica de código de 0,5591 BPB.
- Memoria persistente de contexto con estado constante O(1), sin crecimiento con la longitud de secuencia.
- Invarianza a desplazamientos de prefijo: re-sincronización de fronteras del 100 % ante desplazamientos de +1 byte ASCII y +3 bytes UTF-8 multibyte.
- Routing de expertos con evicción por mínima entropía (MES-KV) y estado rápido DTPR-H.
- Decodificación especulativa (spec_k = 4) con 49,8 % de aceptación y salida 100 % exacta.
- Modo chat tras SFT (checkpoint chat.galois).
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio.

## Casos de uso

- Procesamiento de flujos de bytes sin tokenizador: integrar el modelo en pipelines que reciben datos crudos (logs, binarios textuales, protocolos) donde un tokenizador fijo introduciría fragmentación; el chunking MDL y el DFA UTF-8 evitan divisiones inválidas por construcción.
- Servicio de chat en japonés e inglés con memoria acotada: desplegar chat.galois en entornos con VRAM limitada donde el estado de 18,83 MiB permite sesiones largas sin crecimiento de memoria, a 485,3 B/s en japonés.
- Generación de código en entornos embebidos o de recursos restringidos: el modelo cabe en una GPU de consumo y produce código a 579,5 B/s, adecuado para autocompletado local sin dependencia de la nube.
- Investigación en arquitecturas sin tokenizador: usar los checkpoints y el código Rust/CUDA como base reproducible para experimentar con chunking dinámico y routing MoE de memoria constante.
- Evaluación de invarianza a desplazamientos de prefijo: el benchmark shift-bench incluido permite medir re-sincronización de fronteras y consistencia de estado ante perturbaciones de prefijo, útil para validar técnicas de memoria persistente.
- Prototipado de asistentes conversacionales multilingües (JA/EN) en una sola RTX 5060 Ti de 16 GB, con el checkpoint chat.galois y el motor FlagshipStreamState sin tráfico PCIe.
- Análisis de secuencias muy largas con cota de memoria: aplicaciones donde el coste de una caché KV lineal es prohibitivo y basta un estado de 18,83–23,48 MiB, como monitorización continua de streams de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos medidos por el autor son métricas internas de entrenamiento e inferencia:

| Metrica | Valor |
|---|---|
| Val BPB (Stage-1, best.galois) | 1,1313 (EN 1,5249 / JA 0,9443 / Code 0,5591) |
| BPB (Stage-2, chat.galois) | 0,9082 – 0,9246 |
| Trunk skip rate | 87,9 % Stage-1 / 86,5 % – 89,5 % Stage-2 |
| Velocidad GPU (RTX 5060 Ti 16 GB) | 485,3 – 579,5 B/s (366,3 B/s denso 3 dominios; 343,6 B/s spec_k=4) |
| Estado de runtime | 18,83 MiB (cap_kv=64) / 23,48 MiB (cap_kv=256) |
| Re-sincronización de fronteras (+1B ASCII) | 100,00 % (3,3 B de latencia de bloqueo), 0 divisiones UTF-8 |
| MES-KV Key Cos / DTPR-H State Cos | 0,9861 / 0,9935 |
| Tail Top-1 Agree | 100,0 % |

Frente a baselines de chunking de paso fijo, Fixed-4B y Fixed-24B obtienen 0,00 % de re-sincronización de fronteras y 202 y 16 divisiones UTF-8 respectivamente.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 252,73 M de parámetros (repo de 2,0 GB); el autor lo entrenó y sirvió en una RTX 5060 Ti de 16 GB. No se publica una estimación de VRAM de inferencia por cuantización.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida por el autor, CUDA sm_120); no se documentan pruebas en A100, H100 ni otras GPU.
- GPU de consumo: sí, cabe en una RTX 5060 Ti de 16 GB; no se confirma compatibilidad con GPU de menos VRAM.
- Opciones de despliegue: motor propio en Rust + CUDA C++ (repositorio mikan-919/galois) con FlagshipStreamState y runner shift-bench. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 485,3 B/s en chat JA y 579,5 B/s en código; 366,3 B/s en modo denso de 3 dominios; 343,6 B/s con decodificación especulativa spec_k=4 (49,8 % de aceptación, salida exacta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Galois-00 (255M) | 252,73 M | Estado O(1) constante, longitud ilimitada | Byte-level sin tokenizador + MES-MoE | MIT | Hugging Face + GitHub |
| Fixed-4B (estilo MegaByte) | No disponible | Paso fijo | Chunking de bytes fijo | No disponible | Baseline citado en el paper |
| Fixed-24B (estilo PixelOmni) | No disponible | Paso fijo | Chunking de bytes fijo | No disponible | Baseline citado en el paper |

No se dispone de datos de modelos comparables de la misma categoría (sin tokenizador, memoria constante) más allá de los baselines de chunking fijo usados en el benchmark shift-bench, donde Galois-00 supera a ambos en re-sincronización de fronteras (100 % frente a 0,00 %) y divisiones UTF-8 (0 frente a 202 y 16).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; los datasets de entrenamiento son mayoritariamente japonés e inglés, con posible sesgo hacia esos dominios.
- Riesgo de alucinación: no hay evaluación publicada de fidelidad factual; el tamaño de 252,73 M limita la capacidad de conocimiento del mundo.
- Limitaciones de contexto e idioma: solo inglés, japonés y código; no se documenta soporte de otros idiomas. La "ventana" no es fija sino de estado constante, lo que implica olvido selectivo por evicción MES-KV (cap_kv = 64 por defecto).
- Restricciones de licencia: MIT, permisiva para uso comercial, con la obligación de mantener el aviso de copyright.
- Caveats para producción: el formato de pesos GALFLAG1 (.galois) es propietario y solo lo carga el motor Rust/CUDA del autor; no hay integración con ecosistemas estándar (vLLM, llama.cpp, transformers). El modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026, por lo que no hay validación independiente. Las métricas provienen exclusivamente del autor y de una única GPU de consumo. No se detalla el número de parámetros activos del MoE, lo que dificulta estimar coste por token.

## Enlaces

- Hugging Face: https://huggingface.co/mikan-919/galois-00
- Repositorio GitHub: https://github.com/mikan-919/galois
- Paper I (MES-KV): https://doi.org/10.5281/zenodo.25060605
- Paper II (MES-MoE): https://doi.org/10.5281/zenodo.25129971
- Paper III (ICENet v2): https://doi.org/10.5281/zenodo.25142663
- Concept DOI de la trilogía: https://doi.org/10.5281/zenodo.25141387
- Benchmark de referencia Altena (2026): https://doi.org/10.5281/zenodo.25148415
