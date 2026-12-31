# Asystemoffields/DeepSeek-V2-Lite-Chat-StrataMoE

## Resumen

DeepSeek-V2-Lite-Chat-StrataMoE es un paquete de cuantizacion y empaquetado especializado del modelo conversacional DeepSeek-V2-Lite-Chat (15,71B parametros totales, 2,4B activos) publicado por el usuario Asystemoffields. No se trata de un modelo nuevo, sino de una redistribucion en formato GGUF fragmentado en dos ficheros (`.spine.gguf` y `.v2.stmoe`) disenada para ejecutar el MoE original en equipos con solo 8 GB de RAM y sin GPU dedicada.

El modelo base, desarrollado por DeepSeek-AI, es un transformer sparse MoE de 27 capas (1 capa densa mas 26 capas MoE con 64 expertos enrutados top-6 y 2 expertos compartidos) que emplea Multi-head Latent Attention (MLA) con ventana de contexto de 32K tokens. El empaquetado StrataMoE v3 separa la "spine residente" (atencion, embeddings, expertos compartidos, routers, capa 0 densa) de los expertos enrutados, almacenados en un contenedor de bitplanes alineado a 4 KiB con reconstruccion sin perdida de tensores Q4_K, Q5_0 y Q8_0.

Su relevancia radica en que demuestra la ejecucion de un modelo de 15,71B con 2,4B activos en hardware de consumo extremadamente limitado: el autor reporta 4,10-5,28 tok/s de decodificacion y 18,5 tok/s de prefill en un portatil con Ryzen 5 7530U y 8 GiB de LDRAM. La contrapartida es que requiere el runtime propietario StrataMoE (un fork parcheado de llama.cpp) y no funciona con llama.cpp estandar. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sparse MoE con Multi-head Latent Attention (MLA); 27 capas (1 densa + 26 MoE) |
| Parametros totales | 15,71B |
| Parametros activos | 2,4B (64 expertos enrutados top-6 + 2 expertos compartidos) |
| Longitud de contexto | 32.768 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (contenedor v3: 52 tensores Q4_K en bitplanes MSB-Q4_K, 14 Q5_0, 12 Q8_0) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | DeepSeek Model License ("other", con license_name: deepseek) |
| Formato de pesos | GGUF v3 fragmentado (`.spine.gguf` + `.v2.stmoe`), 10,36 GB totales |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V2-Lite-Chat, un MoE disperso de 15,71B parametros totales y 2,4B activos distribuidos en 27 capas: una capa densa (capa 0) y 26 capas MoE con 64 expertos enrutados (top-6 activos por token) mas 2 expertos compartidos. La atencion utiliza Multi-head Latent Attention (MLA), que comprime las claves y valores en un espacio latente para reducir la huella de la KV-cache. El empaquetado StrataMoE no modifica los pesos: el fichero `.spine.gguf` (299 tensores, 0,780 GiB) contiene cabecera GGUF v3, tokenizador, embeddings, FFN denso de la capa 0, atencion MLA, expertos compartidos, normas y routers; el fichero `.v2.stmoe` (9,527 GB) contiene los 26 x 64 expertos enrutados (78 tensores) preempaquetados en un contenedor alineado a 4 KiB.

El autor declara reconstruccion "100% bit-exact lossless" de las cuantizaciones Q4_K, Q5_0 y Q8_0 mediante un contenedor de bitplanes con tres modos de ejecucion: `adaptive` (3,30 bits promedio, 0 expertos descartados), `exact` (4,00 bits, sin perdida total) y `bitaudit` (3,17 bits, certificacion por margen de logits con soporte de rebobinado de KV-cache MLA). No se dispone de informacion sobre los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional multilingue en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base DeepSeek-V2-Lite-Chat; no se detallan en la ficha proporcionada).
- Ejecucion en CPU exclusivamente (sin GPU dedicada) con 8 GB de RAM mediante el runtime StrataMoE.
- Servidor compatible con API OpenAI con interfaz web de chat integrada (`stratamoe serve`, puerto 8080 por defecto).
- Modo de chat interactivo por terminal con certificacion sin perdida (`stratamoe run --preset bitaudit`).
- Gestion de KV-cache en cuantizacion Q8_0 (`-ctk q8_0 -ctv q8_0`).
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Ejecucion local de LLM en portatiles modestos: el bundle esta disenado para correr un MoE de 15,71B en 8 GB de RAM sin GPU; la spine residente ocupa 0,78 GiB y se reservan unos 2,7-3,1 GiB libres para el sistema operativo.
- Servidor de chat local con API compatible con OpenAI: `stratamoe serve` expone un endpoint HTTP local utilizable por aplicaciones que ya consumen la API de OpenAI, con interfaz web incluida.
- Asistentes en ingles o chino online/offline en entornos sin conectividad GPU: el modelo soporta ambos idiomas y el runtime funciona sobre CPU x86_64 con AVX2.
- Pruebas de cuantizacion e investigacion de MoE: los modos `adaptive`, `exact` y `bitaudit` permiten comparar el impacto de la reconstruccion de bitplanes en la fidelidad de logits frente a la cuantizacion estandar.
- Prototipado y demos en maquinas de desarrollo sin acelerador: prefill de 18,5 tok/s y decodificacion de 3-5 tok/s permiten conversaciones interactivas con contexto de 8K-32K en hardware de gama baja.
- Evaluacion de despliegue en disco NVMe: el autor reporta lecturas de 257-384 MiB por token desde NVMe en Gen3 x4, util para analizar rendimiento de inferencia con pesos fuera de RAM en escenarios de memoria restringida.

## Benchmarks y rendimiento

El autor publica mediciones propias de rendimiento (no de calidad del modelo) ejecutadas en un Dell Inspiron 14 7435 2-in-1 con AMD Ryzen 5 7530U (6c/12t, Zen 3, AVX2), 8 GiB LPDDR4X (7,03 GiB disponibles), sin GPU, NVMe KIOXIA BG5 Gen3 x4, con `-t 6 -ctk q8_0 -ctv q8_0 --reserve 900`:

| Modo | Prefill `pp128` | Decode `tg64` | Bits promedio | Acierto de base | Lectura NVMe/token | RAM libre |
|---|---:|---:|---:|---:|---:|---:|
| `adaptive` | 18,50 ± 1,68 t/s | 5,28 ± 0,70 t/s | 3,30b | 55,7% (21,5% cacheado) | 257,7 MiB | 2.694 MiB |
| `exact` | 18,26 ± 1,51 t/s | 4,10 ± 0,52 t/s | 4,00b | 48,9% (16,6% cacheado) | 384,5 MiB | 3.143 MiB |
| `bitaudit` | 18,52 ± 1,80 t/s | 3,03 ± 0,22 t/s (bench aleatorio) | 3,17b (chat) | 62,2% (21,5% cacheado) | 255,0 MiB | 2.726 MiB |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se publican mediciones en GPU ni comparativas de calidad frente al Q4_K_M upstream.

## Requisitos de hardware

- VRAM estimada: no aplica; el runtime esta orientado a inferencia en CPU. En GPU no hay datos publicados.
- RAM: 8 GB como objetivo de diseno (7,03 GiB utiles medidos); la spine residente ocupa 0,78 GiB (799 MiB) y el cache de expertos calientes aproximadamente 2,3 GiB en modo `adaptive` (21,5% de expertos fijados en RAM).
- Almacenamiento: 10,36 GB de pesos totales; se recomienda NVMe (el autor usa un KIOXIA BG5 Gen3 x4). Se reportan 255-385 MiB de lectura por token.
- CPU: x86_64 con AVX2 (requisito del runtime StrataMoE, Linux); medido con Ryzen 5 7530U de 6 nucleos y 12 hilos.
- GPU recomendadas: no disponible; el bundle esta planteado para funcionar sin GPU dedicada.
- Opciones de despliegue: unicamente el runtime StrataMoE (`stratamoe pull`, `stratamoe run`, `stratamoe serve`), que parchea llama.cpp. El fichero `.spine.gguf` no se puede cargar con llama.cpp estandar porque los expertos enrutados residen en `.v2.stmoe`.
- Latencia y throughput: 18,5 tok/s de prefill y 3,0-5,3 tok/s de decodificacion en el hardware citado; no hay datos para otros sistemas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V2-Lite-Chat-StrataMoE (este) | 15,71B totales / 2,4B activos | 32K | DeepSeek Model License | GGUF fragmentado (`.spine.gguf` + `.v2.stmoe`), runtime StrataMoE | Orientado a 8 GB RAM sin GPU |
| deepseek-ai/DeepSeek-V2-Lite-Chat (original) | 15,71B / 2,4B | 32K | DeepSeek Model License | Safetensors en Hugging Face | Pesos completos en BF16; requiere hardware de inferencia adecuado |
| mradermacher/DeepSeek-V2-Lite-Chat-GGUF | 15,71B / 2,4B | 32K | DeepSeek Model License | GGUF estandar | Compatible con llama.cpp estandar; Q4_K_M como referencia de este bundle |
| Mixtral-8x7B-Instruct (comparativa catalogica) | 46,7B / 12,9B | 32K | Apache 2.0 | GGUF, safetensors | Dato de referencia de la categoria MoE; no comparable en requisitos de memoria a 8 GB |

No se dispone de comparativas de calidad (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el runtime StrataMoE y un fork parcheado de llama.cpp; el fichero `.spine.gguf` no carga en llama.cpp estandar (`CPU_STRATAMOE`).
- Solo soporta Linux x86_64 con AVX2 segun la documentacion del runtime; otras plataformas no estan soportadas.
- La cuantizacion Q4_K_M y el preempaquetado no garantizan equivalencia funcional demostrada con el modelo original; las certificaciones "lossless" son de reconstruccion de pesos y de margen de logits, no evaluaciones de calidad.
- El modelo base declara soporte unicamente en ingles y chino; el rendimiento en castellano no esta documentado.
- Heredado del modelo base: no hay informacion publicada sobre sesgos, riesgo de alucinacion ni datos de entrenamiento.
- Licencia DeepSeek Model License: existen restricciones de uso comercial y condiciones especificas en el enlace de licencia; es necesario revision legal antes de uso en produccion.
- Repositorio con 0 descargas y 0 likes y creado el mismo dia de la consulta (2026-12-31): no existe validacion comunitaria independiente de los resultados publicados.
- El rendimiento en CPU (3-5 tok/s de decode) limita la latencia en aplicaciones interactivas con respuestas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Asystemoffields/DeepSeek-V2-Lite-Chat-StrataMoE
- Repositorio del runtime StrataMoE: https://github.com/asystemoffields/stratamoe
- GGUF de origen: https://huggingface.co/mradermacher/DeepSeek-V2-Lite-Chat-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat
- Licencia: https://huggingface.co/deepseek-ai/DeepSeek-V2-Lite-Chat/blob/main/LICENSE
