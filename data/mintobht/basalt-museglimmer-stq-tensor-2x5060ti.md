# MintoBHT/basalt-museglimmer-stq-tensor-2x5060ti

## Resumen

Repositorio de configuracion y parches para ejecutar el modelo `Muse-Glimmer-1.5-30B-Coder393-EfficientThink-STQ-3.00bpw-Attn3.50` en formato Basalt con cuantizacion STQ_PAIR1 a 3.00 bits por peso sobre dos GPU RTX 5060 Ti de 16 GB en modo tensor parallel real. Lo publica el usuario MintoBHT y **no contiene pesos del modelo**: distribuye unicamente parametros de arranque, tres parches de codigo sobre el motor Basalt v0.11.0 (rama basada en el PR #4358) e informes de rendimiento A/B medidos.

El aporte tecnico es permitir que los paquetes STQ-Trellis (que el PR upstream rechazaba en modo tensor: "STQ-Trellis packs run on one card or split mode") se repartan entre dos tarjetas, e incorporar dos optimizaciones de decodificacion: fusion del all-reduce con el epilogo (`add_norm_pack` / `ffn_end`) y reparto del LM Head entre ambas GPU. El contexto configurado alcanza 1.048.576 tokens con KV en int8 y decodificacion especulativa de 16 tokens.

Es relevante porque demuestra que un modelo de 30B en cuantizacion de ~3 bits puede servirse con dos GPU de gama consumer de 16 GB (VRAM total 32 GB) alcanzando 113-143 tok/s en generacion, y documenta de forma reproducible los cuellos de botella reales (enlace PCIe Gen4 vs Gen5, ausencia de P2P, coste del all-reduce via memoria de host).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion GQA (h128 / 32 cabezas Q / 2 KV, agregadas a GQA 16) y sliding window attention de 2048 tokens; reportado en la model card como STQ_PAIR1 |
| Parametros totales | ~30B (segun nombre del modelo: 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (`--max-context 1048576`) |
| Tipos de cuantizacion | STQ 3.00 bits por peso (pack STQ_PAIR1, atencion a 3.50 bpw segun nombre); decodificacion con KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (formato nativo del motor Basalt; no GGUF ni safetensors) |

Nota: este repositorio **no es un modelo** sino un conjunto de configuracion; los datos anteriores corresponden al modelo destinatario (`Muse-Glimmer-1.5-30B-Coder393-EfficientThink-STQ-3.00bpw-Attn3.50.basalt`) referenciado por el autor.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de aproximadamente 30B parametros con atencion por ventana deslizante (SWA 2048) y GQA con 16 grupos. El reparto tensor-parallel implementado por los parches divide: qgkv por bandas de filas, gate/up por mitades de filas, y attn_output/ffn_down por mitades de la dimension K. Los pesos no se convierten ni re-cuantizan: solo se realizan operaciones de corte y concatenacion alineadas a 128 filas/columnas.

En cuanto al entrenamiento del modelo, el repositorio no aporta informacion sobre datos, tokens, RLHF o DPO: **no disponible**. Lo que si documenta son dos optimizaciones bit-exactas sobre el motor de inferencia: (1) fusionar el all-reduce de decodificacion con el epilogo (`add_norm_pack` y `ffn_end`) en un unico kernel de grid fijo, replicando exactamente la disposicion de hilos, arbol de suma y redondeo de `glue.cu`, con los parciales en registro; y (2) repartir el LM Head entre las dos GPU (816x128 filas en GPU0, 104448-202112 filas en GPU1, reutilizando lo ya cargado para el drafter). La decodificacion especulativa usa 16 tokens de borrador (`--spec 16`, dflash2) y `--reasoning-effort medium` activa un modo de razonamiento (etiquetas think).

## Capacidades

- Generacion de texto en dominios abiertos y de codigo; el autor distingue explicitamente ambos tipos de carga en sus mediciones.
- Modo de razonamiento configurable (`--reasoning-effort medium`).
- Vision en modo dinamico (`--vision dynamic`), es decir, carga de componente multimodal cuando se requiere.
- Decodificacion especulativa con drafter de 16 tokens (`--spec 16`), con tasa de aceptacion dependiente de la sesion.
- Servicio HTTP compatible con cliente OpenAI-style mediante `basalt-headsplit serve --host 0.0.0.0 --port 8000 --alias muse393`.
- Dos slots concurrentes (`--max-running 2`, hasta 1M de contexto cada uno).
- KV cache en int8 para permitir el contexto de 1M tokens en 2x16 GB.
- Contexto extendido de hasta 1.048.576 tokens.
- Tensor parallel real en dos GPU (solo con los parches aplicados).
- Capacidades de idiomas y de tool calling: no disponibles en la informacion facilitada.

## Casos de uso

- Servicio de generacion local con contexto muy largo: con 1M de tokens de ventana y KV int8, permite procesar documentos completos o historiales de conversacion extensos en un servidor domesticado de dos GPU de 16 GB, algo normalmente reservado a GPUs de datacenter.
- Asistente de programacion en local: el autor mide una carga de "codigo LRU cache" alcanzando 131-143 tok/s, lo que encaja con autocompletado y generacion de funciones en IDE o scripts de refactor.
- Automatizacion de tareas sobre repositorios: el contexto de 1M permite pasar varios ficheros fuente y generar cambios coherentes sin trocear.
- Laboratorio de evaluacion de cuantizacion: el repositorio documenta ABBA con `temperature=0` y verificacion bit-exact por sha256 de salida greedy, util para validar que optimizaciones de sistema no alteran los logits.
- Referencia para despliegue en Windows: contiene un `.bat` de arranque completo con parametros probados, util para quien integra inferencia local en estaciones Windows 11 con drivers recientes (610.88).
- Base para portar STQ-tensor a otros motores o modelos: los tres commits muestran el patron de comunicacion `tp_allreduce_f32` (decode) y `tp_packed_*` (prompt) reutilizable por otros modelos cuantizados con STQ.
- Benchmarking de interconexion PCIe: los datos permiten reproducir la diferencia Gen4 vs Gen5 en all-reduce de 416 KiB (69.7 µs vs 41.2 µs) y calibrar expectativas de throughput en placas sin P2P.
- Validacion de multimodalidad con `--vision dynamic` para tareas que requieran entrada de imagen junto con texto.

## Benchmarks y rendimiento

No hay benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion proporcionada. Los datos que aporta el autor son de throughput de inferencia en su configuracion:

| Configuracion | Texto abierto (tok/s) | Codigo (tok/s) |
|---|---|---|
| GPU0 en PCIe Gen4 x8 (antes de corregir BIOS) | ~99-101 | no disponible |
| Dual Gen5 x8, baseline `pre-p1` | 113.26 | 131.16 |
| Dual Gen5 x8 + P1 (fusion all-reduce) | 113.63 (+0.36%) | 131.53 (+0.32%) |
| Dual Gen5 x8, P1 vs P1+Head Split (otra sesion) | 121.94 vs 123.53 (+1.31%) | 141.06 vs 142.74 (+1.18%) |
| S3 (experimento descartado) | 113.44 (-0.22%) | 131.20 (-0.29%) |

Datos de comunicacion: 416 KiB de all-reduce FP32 en GPU0 Gen4 x8 tarda 69.7 µs; en dual Gen5 x8, 41.2 µs. Suelo teorico actual sin P2P (via memoria de host): 30-31 µs por all-reduce. Correctitud: salida greedy bit-exacta con sha256 `5dd272b4f316b776`, `19581e27de7ced00` y `0daadf7a5631057b` en las tres pruebas fijas.

## Requisitos de hardware

- VRAM: model weights cargados 2.8 GiB al inicio; en uso real GPU0 ~10.5-11.8 GiB y GPU1 ~7.5-7.9 GiB con el pool KV de 1M tokens a demanda.
- GPU: probado con 2x NVIDIA GeForce RTX 5060 Ti 16 GB. H100, A100 u otras no aparecen medidas; no disponible.
- CPU y placa del test: Ryzen 7 9700X, MS-iCraft B850 AIGA (BIOS E2.4D), Windows 11 Pro, driver 610.88.
- Requisito de BIOS: forzar Gen5 en ambas ranuras x16; con Auto se observo degradacion silenciosa a Gen4 en GPU0 y perdida de 11-15% de throughput.
- Despliegue: motor propio `basalt-headsplit.exe` (Basalt v0.11.0 + PARCHEs). No hay soporte mencionado para vLLM, llama.cpp, Ollama ni TGI, y el formato `.basalt` no es estandar.
- Comunicacion: sin P2P en esta generacion, todo all-reduce pasa por memoria de host (staging pinned de 12.5 MB en GPU1).
- Latencia: el main head costeaba ~1.8-2.0 ms por ventana en una GPU y baja a ~1.3-1.5 ms repartido entre dos.

## Comparativa con modelos similares

No se dispone de datos de un modelo equivalente en el mismo formato `.basalt` ni de benchmarks que permitan comparar frente a alternativas como Llama-3.x-30B, Qwen-2.5-32B, Gemma-3-27B, Mixtral o Mistral en cuantizacion GGUF; no disponible. La unica comparativa presentada por el autor es interna: baseline vs P1 vs S3 vs Head Split sobre el mismo binario y modelo (ver tabla de benchmarks).

## Limitaciones y advertencias

- El repositorio **no contiene el modelo**: es preciso obtener el fichero `Muse-Glimmer-1.5-30B-Coder393-EfficientThink-STQ-3.00bpw-Attn3.50.basalt` por separado; el autor no facilita el enlace.
- Prompt path y decode path no son interchangables en terminos de precision: la comparacion bit-exact se limita al decode tensor path; no se garantiza igualdad de logits en prompt entre modo tensor y modo single-GPU.
- El prompt path usa comunicacion packed de 12 bits heredada del motor, que es cuantizacion adicional, aunque no introducida por estos parches.
- Sensibilidad severa al enlace PCIe: `nvidia-smi` puede reportar gen 1/2 en idle y ocultar una degradacion a Gen4; hay que verificar bajo carga (`gen=5, width=8`).
- Dependencia fuerte del fork y de los parches: requiere aplicar los tres parches sobre el snapshot `ec81fa8223917b2872ca833ee140957e45f5faee` del PR #4358, no sobre HEAD actual; la reproducibilidad futura no esta garantizada.
- Plataforma Windows 11 y binarios precompilados; no hay datos de funcionamiento en Linux/MacROS ni en CUDA/Docker.
- No hay informacion sobre sesgos, alucinaciones, seguridad, ni soporte real de idiomas del modelo subyacente en la informacion disponible.
- Licencia MIT del repositorio de configuracion; la licencia de los pesos del modelo original no se indica aqui (no disponible).
- No se ha validado estabilidad prolongada ni concurrencia real con `--max-running 2` bajo carga intensa; los datos ABBA se hicieron con peticiones secuenciales alternando slot.
- Latencia absoluta entre sesiones varia notablemente (113.6 vs 121.9 tok/s en configuraciones equivalentes): solo fiable la diferencia relativa dentro del mismo ABBA.

## Enlaces

- Hugging Face: https://huggingface.co/MintoBHT/basalt-museglimmer-stq-tensor-2x5060ti
- Rama GitHub con los parches: https://github.com/MintoBHT1/basalt/tree/museglimmer-stq-tensor
- Repositorio upstream Basalt (con PR #4358): https://github.com/Anonym0usWork1221/basalt
- PR base `glimmer-tensor-exchange` (snapshot `ec81fa8223917b2872ca833ee140957e45f5faee`)
- Plantilla de arranque: `config/start-stq-3.00bpw-tensor.bat` dentro del repo de Hugging Face
