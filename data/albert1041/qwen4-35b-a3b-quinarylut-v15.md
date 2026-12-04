# albert1041/Qwen4-35B-A3B-QuinaryLUT-v15

## Resumen

Qwen4-35B-A3B-QuinaryLUT-v15 es una cuantización extrema experimental del modelo MoE Qwen/Qwen4-35B-A3B, desarrollada por el usuario albert1041 mediante su librería propia `quinarylut`. El objetivo declarado es comprimir un modelo de aproximadamente 57B parámetros en BF16 (105,8 GiB) hasta unos 7,53 GiB de VRAM activa en GPU, es decir, una ratio de compresión de 14,1x, para que quepa en tarjetas gráficas de consumo de 8 GB como la RTX 4060. Emplea una técnica propietaria denominada V4-Trellis con codebooks LUT de emisión vectorial y cuantización a nivel de aproximadamente 1,27 bits por peso (BPW).

El checkpoint se presenta explícitamente como una rama de investigación ("v15.0-experimental") y no como un artefacto de producción. El propio autor recomienda, para calidad equiparable a BF16 en GPUs de 12-16 GB, usar su hermano superior v14.6, con 11,06 GiB y una perplejidad de 7,562. Esta v15 prioriza la huella de memoria y la velocidad de decodificación (hasta 415,8 tok/s en L40S con decodificación especulativa EAGLE-3) por encima de la fidelidad respecto al modelo base.

La relevancia de esta ficha es doble: por un lado, documenta un enfoque de cuantización poco convencional (trellis con LUT y codebooks diferenciables) que se aparta del estándar GGUF/AWQ/GPTQ; por otro, advierte de que los resultados de calidad publicados son todavía limitados y alejados del modelo original, por lo que su uso en producción requiere cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B) con cuantización V4-Trellis sobre pesos enrutados; capas 256-expert, atención con QSA, DeltaNet y Hyper-Connections según la model card |
| Parametros totales | 2.672.225.443 según safetensors del repo; el autor declara un modelo base de 57B en BF16 (105,8 GiB) con 32,21B parámetros enrutados MoE |
| Parametros activos | A3B (aproximadamente 3B activos por token, según nomenclatura del modelo base); no se detalla desglose adicional |
| Longitud de contexto | 128K nativo, con extensión a 256K (QSA); el autor reporta 130K de KV en 8,066 GiB |
| Tipos de cuantizacion | QuinaryLUT V4-Trellis a ~1,27 BPW (rango 0,50-2,00 BPW), KV cache GC-FWHT-Q4 (0 bits), pesos Q4 y W8 mixtos, PLE en mmap o int8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `quinarylut`), kernels CUDA propios (`qlut_v15_v4moe.cu`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 256 expertos por capa y aproximadamente 3B parámetros activos por token. Sobre él, esta versión aplica una cuantización post-entrenamiento (PTQ) sin reentrenamiento del modelo original, denominada V4-Trellis: cada transición de trellis emite un `int32` empaquetado (4 x int8) desde un codebook de 4 KB en memoria compartida, procesado directamente con `__dp4a`. Esto reduce a la mitad las transiciones e hashes respecto a la versión anterior. Los 32,21B parámetros enrutados se comprimen a 4,938 GiB mediante Routing-Mass × Hessian Shannon RWF y Lookahead-LDLQ de 16 columnas.

El proceso de calibración incluye varias innovaciones: preconditioning de Fisher bilateral Cauchy-Schwarz (CS-BFP) fusionado en la etapa Perm+FWHT_256+INT8 sin coste adicional de bits ni FLOPs; un H-SRT Q4 de rango 16 sobre `W_down` (0,239 GiB) con optimización de 419,4M parámetros STE contra los logits Top-64 del profesor BF16 (0,00 CE); y una destilación KL multi-escala (512 y 2048 tokens). Además, incorpora un adaptador especulativo EAGLE-3 de 5 pasos (5,43 MiB) con StateBridge y LoRAs 6x r=24, y una KV cache GC-FWHT-Q4 con debiasing analítico Lloyd-Max (`sm_scale *= 1.00959`). No se documenta RLHF ni DPO; el ajuste es puramente de compresión y calibración.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B, aunque con degradación medible por la cuantización extrema.
- Generación de código: el autor reporta 8/15 en HumanEval (15) en esta versión experimental.
- Razonamiento matemático: 2/6 en pruebas de Olimpiada/AIME (Suite B) con verificador numérico exacto.
- Razonamiento multi-turno y multi-archivo en contexto largo: 4/8 en 32K y 6/8 en 128K en la evaluación de repositorio multi-fichero.
- Recuperación en contexto largo: supera la prueba Needle-in-a-Haystack a 32K en L40S (190,3 tok/s).
- Decodificación especulativa EAGLE-3 integrada, con 100% de coincidencia bit-exacta en modo greedy.
- Soporte de KV cache comprimida a 0 bits (GC-FWHT-Q4) con V-skip exacto.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible explícitamente; la evaluación multi-fichero sugiere cierta capacidad, pero no se detalla.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Inferencia en GPUs de 8 GB: el caso principal declarado por el autor es ejecutar un MoE de 57B en una RTX 4060 con 7,53 GiB de VRAM activa, algo imposible con el modelo BF16 original. Útil para laboratorios con hardware limitado que quieran experimentar con arquitecturas MoE grandes.
- Investigación en cuantización extrema: sirve como banco de pruebas para técnicas V4-Trellis, codebooks diferenciables y KV cache de 0 bits, comparando con v14.6 y con cuantizaciones estándar como Q4_K_M.
- Evaluación de decodificación especulativa: el adaptador EAGLE-3 integrado permite medir tasas de aceptación y aceleración en pipelines de generación con `dk=3..4`, con verificación bit-exacta.
- Prototipado de asistentes de código en local: con 8/15 en HumanEval y soporte de contexto de 128K, puede usarse para autocompletado o revisión de parches en entornos sin GPU de gama alta, asumiendo menor precisión que el modelo base.
- Análisis de repositorios multi-fichero: la evaluación a 32K y 128K (4/8 y 6/8) indica utilidad para tareas de localización de bugs entre módulos, aunque con latencia alta a 128K (10,1 tok/s).
- Despliegue en estaciones de 32 GB de RAM: el modo `ple_mode="int8"` permite 19,3 GiB residentes en RAM para PCs de 32 GB, habilitando ejecución sin GPU dedicada de gran capacidad.
- Servicio de generación de texto de bajo coste: en L40S alcanza 353-415 tok/s, lo que permite atender cargas moderadas con una sola GPU de gama media-alta.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| WikiText-2 TEST PPL (32 x 512, cabeza Q4) | 8,936 | PTQ sin entrenamiento: 10,651; con KL multi-escala + H-SRT-KL: 8,936; cabeza BF16: 8,744 frente a 7,7406 del BF16 |
| Needle-in-a-Haystack 32K (L40S) | Acierto | 190,3 tok/s, 16,1 ms/paso |
| Olimpiada/AIME (Suite B) | 2/6 | Verificador numérico exacto, CUDA Graph greedy |
| HumanEval (15) | 8/15 | Ejecución real de Python |
| Systems Coding (MVCC) | 0/1 | Ejecución real de Python |
| Repo multi-fichero 32K | 4/8 | 4 módulos Python enterrados + corrección cross-file; 79,4 tok/s |
| Repo multi-fichero 128K | 6/8 | 10,1 tok/s |
| Velocidad L4 (300 GB/s, bit-exacta) | 181,7 tok/s (coding EAGLE-3); 207,6 tok/s (refactor+PLD) | +31% más rápido que v14.5 con 3,54 GiB menos de VRAM |
| Velocidad L40S (864 GB/s, bit-exacta) | 353,1 / 367,9 tok/s (math/code); 415,8 tok/s (refactor+PLD) | 24/24 comprobaciones idénticas a B=1; media 337,0 tok/s en 4 dominios |

## Requisitos de hardware

- VRAM activa: 7,528 GiB con KV de 36K y EAGLE-3 MTP; 8,066 GiB con KV de 130K; aproximadamente 8,73 GiB a 256K de contexto.
- GPU de consumo: cabe en RTX 4060 de 8 GB (caso declarado); con 128K-256K requiere 12 GB (RTX 3060/4070) con 3,2+ GiB de margen.
- GPU profesionales: L4 (300 GB/s) y L40S (864 GB/s) son las plataformas de referencia con benchmarks publicados.
- RAM del sistema: modo `mmap` con 1-4 GiB residentes y arranque de 0,05 s; modo `int8` con 19,3 GiB residentes para PCs de 32 GB.
- Opciones de despliegue: runtime propio `quinarylut` con kernels CUDA (`qlut_v15_v4moe.cu`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 181,7-207,6 tok/s en L4; 353,1-415,8 tok/s en L40S; 10,1 tok/s a 128K en evaluación de repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QuinaryLUT-v15 | 57B MoE (3B activos), ~1,27 BPW | 128K-256K | 8,936 | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-QuinaryLUT-v14 (v14.6) | 57B MoE, mayor BPW | 128K-256K | 7,562 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 57B MoE (3B activos) | 128K-256K | 7,7406 | Apache-2.0 | Hugging Face |
| Cuantización Q4_K_M del modelo base | 57B MoE | 128K-256K | No disponible | Apache-2.0 | Depende del runtime |

La comparación directa muestra que v15 sacrifica aproximadamente 1,2 puntos de perplejidad frente al BF16 y 1,37 frente a v14.6 a cambio de reducir la VRAM activa de 11,06 GiB a 7,53 GiB. Frente a una hipotética Q4_K_M, el autor afirma que v15 aún no alcanza paridad en código y Olimpiada, y sitúa esa paridad como objetivo de la hoja de ruta.

## Limitaciones y advertencias

- Checkpoint explícitamente experimental: el autor recomienda v14.6 para producción con paridad BF16.
- Calidad degradada: PPL de 8,936 frente a 7,7406 del BF16; HumanEval 8/15 y Olimpiada 2/6, con 0/1 en Systems Coding.
- Riesgo de alucinación incrementado por la compresión a ~1,27 BPW; no se han publicado evaluaciones de sesgo ni de robustez factual.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingüe.
- Dependencia de un runtime propietario (`quinarylut`) y de kernels CUDA propios; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La model card contiene afirmaciones técnicas no verificadas de forma independiente (compresión 14,1x, 100% bit-exactitud, 0,00 CE); conviene tratarlas como resultados del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validación de la comunidad.
- Aunque la licencia es Apache-2.0, el uso comercial debe considerar la ausencia de garantías de calidad y la dependencia del runtime propio.
- El tamaño del repo (8,0 GB) y los 2.672.225.443 parámetros reportados por safetensors no coinciden con la cifra de 57B del modelo base; probablemente reflejan solo los tensores cuantizados almacenados, pero la discrepancia no se explica en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/albert1041/Qwen4-35B-A3B-QuinaryLUT-v15
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano superior v14.6: https://huggingface.co/albert1041/Qwen4-35B-A3B-QuinaryLUT-v14
- Repositorio de código y kernels CUDA: https://github.com/AlbertCodex/quinarylut
