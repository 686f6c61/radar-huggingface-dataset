# mitomtuna/Ergo-MXFP4-FLARE

## Resumen

Ergo-MXFP4-FLARE es un paquete de ejecución preparado para el motor NVIDIA FLARE del modelo Amazon-FMR/Ergo, un transformer de tipo mezcla de expertos (MoE) de gran escala (1,1 billones de parámetros totales, 55 mil millones activos) cuantizado en MXFP4. Lo publica el usuario mitomtuna como artefacto derivado del modelo base de Amazon-FMR, e incluye los pesos cuantizados por rango, kernels CUDA compilados para SM120 (Blackwell) y 172 grafos de ejecución capturados por rango, todo firmado con Ed25519 y listo para servir sobre 8 GPU NVIDIA SM120 de 96 GB de VRAM.

El problema que resuelve es la puesta en marcha de un modelo de escala trillonaria con contexto de 1.048.576 tokens y concurrencia de 16 peticiones sin necesidad de compilar en tiempo de ejecución ni de usar Python: el paquete se ejecuta directamente sobre el motor Rust `flare` de NVIDIA. Emplea paralelismo tensorial en atención (TP8) y paralelismo de expertos (EP8), cuantización MXFP4 con CSF sin pérdida y decodificación especulativa mediante el modelo DSpark (cuerpo y cabeza en MXFP8, cabeza de Markov en FP8).

Es relevante porque demuestra un formato de distribución empaquetado y firmado para inferencia de gran escala en hardware Blackwell, con métricas medidas de prefill y decodificación, además de incluir el decodificador especulativo acoplado. No obstante, el paquete no es cargable con Transformers, vLLM, SGLang ni llama.cpp: está atado al motor `flare` y a un binario concreto del repositorio hyperflare-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion TP8 y expertos EP8, cuantizacion MXFP4 + CSF, kernels SM120 (Blackwell) |
| Parametros totales | 1,1 billones (1.1T) segun la model card; el indice safetensors del paquete declara 108.370.027 entradas de tensor |
| Parametros activos | 55 mil millones (55B) |
| Longitud de contexto | 1.048.576 tokens (chunk de prefill de 4.096) |
| Tipos de cuantizacion | MXFP4 (pesos MoE con CSF sin perdida), MXFP8 (cuerpo y cabeza del drafter DSpark), FP8 (cabeza de Markov del drafter) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (otra, ver LICENSE.md) |
| Formato de pesos | FLARE runtime package (safetensors como manifiesto/indice + pesos por rango en `weights/tp8/rank-0..7`); no compatible con GGUF ni safetensors estandar de Transformers |

## Arquitectura y entrenamiento

La model card describe un transformer MoE de 1,1 billones de parámetros totales con 55 mil millones activos, servido con paralelismo tensorial en la atención (TP8) y paralelismo de expertos (EP8) sobre 8 rangos. Los pesos se cuantizan en MXFP4 con CSF sin pérdida, y el paquete incluye 172 grafos CUDA capturados por rango para SM120, además de un presupuesto fijo de memoria por dispositivo de 73,38–73,45 GiB. El vocabulario es de 262.144 tokens.

La decodificación especulativa se delega a Amazon-FMR/Ergo-dspark, con cuerpo y cabeza en MXFP8 y cabeza de Markov en FP8, y anchuras de especulación 1 y 9 (configurado con `--mtp-draft-tokens 8` y un presupuesto máximo de verificación de 128 tokens, con verificación adaptativa). El prefill usa un códec DMA por PCIe en modo `fp8_ring` (0,50× el ancho de transmisión), mientras que la decodificación permanece íntegramente en BF16 sin pérdida. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de contexto largo, con ventana de hasta 1.048.576 tokens.
- Razonamiento multiherramienta y uso de herramientas: la model card reporta una prueba de agente de 624k tokens con 20 herramientas, 12/12 correctas y 14/14 llamadas válidas, con argumentos JSON de hasta 12,5 KB.
- Recuperación en contexto largo: prueba needle de 118k tokens con 30/30 aciertos y consistencia LAVD a 48k con 10/10.
- Decodificación especulativa integrada mediante DSpark, con anchura configurable.
- Servicio concurrente de hasta 16 peticiones por despliegue.
- Muestreo con temperatura, top_p y top_k fijos (1, 0.99, -1) y semilla controlada por petición.
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes autónomos de muchas herramientas: el modelo puede encadenar decenas de llamadas a funciones con argumentos JSON grandes (hasta 12,5 KB en las pruebas reportadas) y mantener el estado en contextos de cientos de miles de tokens, lo que encaja en orquestadores de agentes con planificación multi-paso.
- Análisis de documentación extensa: con 1.048.576 tokens de contexto y buen rendimiento en pruebas needle, sirve para resumir, comparar o extraer cláusulas de contratos, expedientes o corpus técnicos completos en una sola pasada.
- Asistentes de código en producción: la ventana larga permite incluir repositorios completos o grandes diffs; el soporte de tool calling facilita integrarlo en pipelines de CI/CD para revisión automática y generación de parches.
- Atención al cliente con memoria prolongada: la concurrencia de 16 peticiones y el contexto masivo permiten conversaciones multi-turno con historial extenso y recuperación de políticas internas sin truncar.
- Investigación sobre razonamiento de contexto largo: útil para experimentos de consistencia y recuperación a 48k–118k tokens, con métricas de referencia ya publicadas en la model card.
- Despliegue de inferencia a gran escala en clúster Blackwell: el paquete firmado y los grafos precompilados simplifican la puesta en producción en 8 GPU SM120 de 96 GB, con prefill de 6.720–7.598 tok/s y decodificación sostenida de 130–570 tok/s según concurrencia.
- Evaluación de decodificación especulativa: permite medir el impacto de DSpark y del códec DMA FP8 en latencia y calidad (KL_mean 0,00714, Top-1 97,37 %) frente a una referencia BF16 exacta.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 8× RTX PRO 6000 Blackwell con PCIe Gen5 x16:

| Metrica | Resultado |
|---|---|
| Prefill en frio C=1, 32k / 64k / 128k | 7.598 / 7.299 / 6.720 tok/s cliente (7.668 / 7.367 / 6.814 servidor) |
| Aceleracion frente a Pure-TP8 | 2,78–3,10× |
| Decodificacion sostenida C=1, 0k / 64k / 128k | 130,3 / 117,4 / 119,2 tok/s |
| Decodificacion sostenida C=4 | 277,2 / 270,8 / 266,4 tok/s |
| Decodificacion sostenida C=8 | 392,6 / 385,5 / 374,1 tok/s |
| Decodificacion sostenida C=16 | 569,6 / 534,7 / 519,7 tok/s |
| Needle 118k (Estonia) | 30/30 (100 %) |
| Consistencia LAVD 48k | 10/10 (100 %, 90,7 tok/s por peticion) |
| Hotel Lights | 29/30 (96,7 %) |
| Sonda de agente 624k tokens, 20 herramientas | 12/12 (14/14 llamadas validas) |
| Códec DMA de prefill (fp8_ring) | 0,50× ancho de transmision; decodificacion BF16 sin perdida |
| KLD frente a referencia BF16 (64 capas) | KL_mean 0,00714, KL_max 0,0597, Top-1 97,37 %, Top-5 100 %, ΔPPL +0,023 |
| Pool de KV cache en GPU | 155,1 GiB (3.104.768 tokens KV) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 8 GPU SM120 de 96 GB cada una; memoria fija por rango de 73,38–73,45 GiB, con unos 75,0 GiB cargados por GPU y unos 19,4 GiB de presupuesto de KV cache por GPU.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB); el paquete está compilado para SM120 (Blackwell), por lo que no funciona en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo: requiere 8 aceleradores profesionales Blackwell con 96 GB de VRAM.
- Despliegue: exclusivamente mediante el motor Rust `flare` del repositorio NVIDIA/hyperflare-inference (commit cc0a49d2), compilado con `cargo build --release`. No es compatible con vLLM, SGLang, Transformers ni llama.cpp.
- Ajustes del sistema: `nofile` >= 65536 y `memlock=unlimited`; opciones de servicio `--max-concurrency 16`, `--prefix-cache-memory 128G`, `--mtp-draft-tokens 8`.
- Latencia y throughput: prefill de 6.720–7.598 tok/s y decodificación de 130,3 tok/s (C=1) hasta 569,6 tok/s (C=16) según las mediciones del autor.
- Tamaño del paquete: aproximadamente 566,4 GiB en 554 archivos; el repositorio ocupa 608,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato y despliegue |
|---|---|---|---|---|
| Ergo-MXFP4-FLARE (este paquete) | 1,1T / 55B | 1.048.576 | amazon-ergo-open-weight-license | FLARE runtime, motor `flare`, 8× SM120 |
| Amazon-FMR/Ergo (modelo base) | 1,1T / 55B | no disponible en la informacion | amazon-ergo-open-weight-license | Pesos originales; requiere cuantizacion y empaquetado propio |
| Amazon-FMR/Ergo-dspark | no disponible | no disponible | no disponible | Drafter de decodificacion especulativa, integrado en este paquete |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El paquete solo se ejecuta con el motor `flare` compilado desde un commit concreto (cc0a49d2); cualquier otro runtime fallará al cargarlo.
- La firma procede del publicador de desarrollo `local-development`; para arrancarlo hay que pasar `--dangerously-approve-key` y `--dangerously-accept-publisher`, lo que implica aceptar explícitamente una clave no verificada en producción.
- Requiere hardware muy específico (8× SM120 de 96 GB) y ajustes de sistema (`memlock`, `nofile`); sin ellos el servicio no arranca.
- El muestreo está fijado a temperatura 1, top_p 0,99 y top_k -1; no se documenta la posibilidad de modificarlo.
- El prefill usa un códec DMA FP8 con pérdida (KL_mean 0,00714, Top-1 97,37 %); no es una ruta exacta BF16, aunque la decodificación sí lo es.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- No hay datos publicados de sesgos, tasas de alucinación ni evaluaciones académicas independientes.
- La licencia amazon-ergo-open-weight-license es de tipo "other": hay que revisar LICENSE.md antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validación comunitaria de su funcionamiento.
- El índice safetensors declara 108.370.027 entradas, muy por debajo de los 1,1T parámetros indicados en la model card: conviene verificar la integridad del manifiesto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/mitomtuna/Ergo-MXFP4-FLARE
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Drafter de decodificacion especulativa: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Notas de construccion y benchmarks: https://github.com/tunamitom/ergo-run-note
- Motor de inferencia: https://github.com/NVIDIA/hyperflare-inference (commit cc0a49d2)
